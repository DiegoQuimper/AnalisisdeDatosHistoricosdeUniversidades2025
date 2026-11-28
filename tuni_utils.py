"""Utilidades del proyecto TUNI: lectura de los datasets de TUNI.pe y acceso a la base SQLite.

Se usa desde los dos notebooks del proyecto:
  - leer_ingresantes(): lee el CSV de Ingresantes (separado por '|', puede venir comprimido en .zip).
  - leer_oferta(): lee el CSV de Oferta universitaria. Ese archivo usa la coma como separador
    y también como separador decimal, sin comillas, por lo que se reconstruye cada fila con una
    expresión regular (ver la explicación en la wiki, sección 3.3).
  - RepositorioTUNI: clase con los métodos de acceso a las entidades de la base de datos.
"""
import io
import re
import sqlite3
import unicodedata
import zipfile
from contextlib import closing
from pathlib import Path

import numpy as np
import pandas as pd

VALORES_NULOS = ['', '<NULL>', 'NULL', 'null', 'None']


# ---------------------------------------------------------------------------
# Funciones generales
# ---------------------------------------------------------------------------
def normalizar_columna(nombre):
    """'TIPO_AUTORIZACIÓN' -> 'tipo_autorizacion' (minúsculas, sin tildes ni espacios)."""
    texto = unicodedata.normalize('NFKD', str(nombre)).encode('ascii', 'ignore').decode('ascii')
    texto = re.sub(r'[^0-9a-zA-Z]+', '_', texto.strip().lower())
    return texto.strip('_')


def leer_bytes(ruta):
    """Devuelve el contenido del archivo. Si es .zip, devuelve el primer archivo de datos interno."""
    ruta = Path(ruta)
    if ruta.suffix.lower() == '.zip':
        with zipfile.ZipFile(ruta) as zf:
            internos = [n for n in zf.namelist() if not n.endswith('/')]
            datos = [n for n in internos if n.lower().endswith(('.csv', '.txt'))] or internos
            contenido = zf.read(datos[0])
            if datos[0].lower().endswith('.zip'):            # zip dentro de zip
                with zipfile.ZipFile(io.BytesIO(contenido)) as zf2:
                    contenido = zf2.read(zf2.namelist()[0])
            return contenido
    return ruta.read_bytes()


def decodificar(contenido):
    """Prueba UTF-8 y, si falla, Latin-1 (los archivos de TUNI vienen en Latin-1)."""
    for codificacion in ('utf-8-sig', 'latin-1'):
        try:
            return contenido.decode(codificacion), codificacion
        except UnicodeDecodeError:
            continue
    raise ValueError('No se pudo decodificar el archivo')


def buscar_archivo(carpeta, patron):
    """Busca en 'carpeta' el primer archivo cuyo nombre contenga 'patron' (sin importar mayúsculas)."""
    candidatos = sorted(p for p in Path(carpeta).glob('*')
                        if p.is_file() and patron.lower() in p.name.lower())
    return candidatos[0] if candidatos else None


def limpiar_codigo(serie):
    """Normaliza códigos: texto, sin espacios y sin un '.0' final."""
    return serie.astype('string').str.strip().str.replace(r'\.0$', '', regex=True)


def a_numero(serie):
    """'5,00' -> 5.0 ; '-77,0844' -> -77.0844"""
    return pd.to_numeric(serie.astype('string').str.replace(',', '.', regex=False), errors='coerce')


# ---------------------------------------------------------------------------
# Dataset 1: Ingresantes
# ---------------------------------------------------------------------------
def leer_ingresantes(ruta, columnas=None):
    """Lee el CSV de Ingresantes de TUNI (separador '|', Latin-1, nulos como '<NULL>')."""
    texto, _ = decodificar(leer_bytes(ruta))
    cabecera = texto[:texto.find('\n')]
    separador = max(['|', ';', ',', '\t'], key=cabecera.count)
    filtro = (lambda c: normalizar_columna(c) in columnas) if columnas else None
    df = pd.read_csv(io.StringIO(texto), sep=separador, dtype=str, usecols=filtro,
                     na_values=VALORES_NULOS, keep_default_na=False)
    df.columns = [normalizar_columna(c) for c in df.columns]
    for c in df.columns:
        df[c] = df[c].str.strip()
    return df


# ---------------------------------------------------------------------------
# Dataset 2: Oferta universitaria
# ---------------------------------------------------------------------------
_NUM = r'-?\d+(?:,\d+)?'
PATRON_OFERTA = re.compile(
    r'^(?P<entidad_codigo_inei>[0-9A-Z]+),(?P<entidad_nombre_entidad>[^,]+),'
    r'(?P<entidad_tipo_entidad>[^,]*),(?P<entidad_tipo_autorizacion>[^,]*),'
    r'(?P<entidad_tipo_constitucion>[^,]*),(?P<entidad_tipo_gestion>[^,]*),'
    r'(?P<entidad_fecha_resolucion_entidad>[^,]*),(?P<entidad_duracion_licenciamiento>\d*),'
    r'(?P<programa_codigo>\d+),(?P<programa_codigo_grupo_1>\d*),(?P<programa_nombre_grupo_1>.*?),'
    r'(?P<programa_codigo_grupo_3>\d*),(?P<_grupo3_y_nombre>.*),'
    r'(?P<programa_nivel_academico>Carrera Profesional|Maestría|Doctorado|Segunda Especialidad),'
    r'(?P<programa_duracion>\d+(?:,\d+)?|),(?P<programa_tipo_autorizacion_local>[^,]*),'
    r'(?P<local_codigo>[^,]*),(?P<local_departamento>[^,]*),(?P<local_provincia>[^,]*),'
    r'(?P<local_distrito>[^,]*),(?P<local_direccion>.*),(?P<local_es_principal>SI|NO),'
    r'(?P<local_longitud_ubicacion>' + _NUM + r'|),(?P<local_latitud_ubicacion>' + _NUM + r'|),'
    r'(?P<local_codigo_ubigeo_inei_local>\d{5,6}|),(?P<local_modalidad_estudio>[^,]*)$')


def leer_oferta(ruta):
    """Lee la Oferta universitaria de TUNI.

    El CSV oficial separa los campos con coma, pero también usa la coma como separador decimal
    (por ejemplo, '5,00' o '-77,0844') y algunos textos tienen comas sin comillas. Por eso
    pd.read_csv no puede leerlo directamente: cada línea se reconstruye con PATRON_OFERTA.
    Devuelve (DataFrame, lista_de_lineas_no_reconocidas).
    """
    texto, _ = decodificar(leer_bytes(ruta))
    lineas = texto.splitlines()
    filas, rechazadas = [], []
    for linea in lineas[1:]:
        if not linea.strip():
            continue
        m = PATRON_OFERTA.match(linea)
        (filas.append(m.groupdict()) if m else rechazadas.append(linea))
    df = pd.DataFrame(filas)

    # Separar 'nombre del grupo de 3 dígitos' y 'nombre del programa' (ambos pueden tener comas).
    # Se aprende el nombre de cada grupo con las filas que no son ambiguas (una sola coma).
    combinado = df.pop('_grupo3_y_nombre')
    simples = combinado.str.count(',') == 1
    nombres_grupo3 = (pd.DataFrame({'g3': df.loc[simples, 'programa_codigo_grupo_3'],
                                    'n3': combinado[simples].str.split(',', n=1).str[0]})
                      .query("g3 != ''").groupby('g3')['n3'].agg(lambda s: s.mode().iat[0]).to_dict())

    def separar(codigo_g3, texto_comb):
        if codigo_g3 == '':
            return '', texto_comb[1:] if texto_comb.startswith(',') else texto_comb
        conocido = nombres_grupo3.get(codigo_g3)
        if conocido and texto_comb.startswith(conocido + ','):
            return conocido, texto_comb[len(conocido) + 1:]
        partes = texto_comb.split(',', 1)
        return (partes[0], partes[1]) if len(partes) == 2 else ('', partes[0])

    pares = [separar(g, t) for g, t in zip(df['programa_codigo_grupo_3'], combinado)]
    df['programa_nombre_grupo_3'] = [p[0] for p in pares]
    df['programa_nombre'] = [p[1] for p in pares]

    df = df.replace({'': np.nan})
    for c in df.columns:
        if df[c].dtype == object:
            df[c] = df[c].str.strip().str.strip('"').str.strip()
    df['local_codigo_ubigeo_inei_local'] = df['local_codigo_ubigeo_inei_local'].str.zfill(6)
    return df, rechazadas


def cargar_consultas(ruta):
    """Lee un .sql con bloques '-- name: nombre' y devuelve {nombre: sql}."""
    consultas, nombre, bloque = {}, None, []
    for linea in Path(ruta).read_text(encoding='utf-8').splitlines():
        if linea.startswith('-- name:'):
            if nombre:
                consultas[nombre] = '\n'.join(bloque).strip()
            nombre, bloque = linea.split(':', 1)[1].strip(), []
        elif nombre:
            bloque.append(linea)
    if nombre:
        consultas[nombre] = '\n'.join(bloque).strip()
    return consultas


# ---------------------------------------------------------------------------
# Capa de acceso a datos
# ---------------------------------------------------------------------------
class RepositorioTUNI:
    """Capa de acceso a datos. Cada método encapsula una operación sobre las entidades."""

    TABLAS = ('institucion', 'programa', 'local_estudio', 'programa_local')

    def __init__(self, ruta_db):
        self.ruta_db = str(ruta_db)

    def _conectar(self):
        con = sqlite3.connect(self.ruta_db)
        con.execute('PRAGMA foreign_keys = ON;')
        return con

    # ---------- Métodos generales ----------
    def ejecutar_script(self, ruta_sql):
        script = Path(ruta_sql).read_text(encoding='utf-8')
        with closing(self._conectar()) as con:
            con.executescript(script)
            con.commit()

    def consulta(self, sql, params=None):
        with closing(self._conectar()) as con:
            return pd.read_sql_query(sql, con, params=params)

    def contar_registros(self):
        filas = [(t, int(self.consulta(f'SELECT COUNT(*) AS n FROM {t}')['n'].iat[0]))
                 for t in self.TABLAS]
        return pd.DataFrame(filas, columns=['tabla', 'registros'])

    def verificar_integridad(self):
        with closing(self._conectar()) as con:
            return con.execute('PRAGMA foreign_key_check;').fetchall()

    # ---------- Entidad INSTITUCION ----------
    def listar_instituciones(self, tipo_gestion=None):
        if tipo_gestion:
            return self.consulta('SELECT * FROM institucion WHERE tipo_gestion = ?',
                                 params=(tipo_gestion,))
        return self.consulta('SELECT * FROM institucion')

    def resumen_instituciones(self):
        return self.consulta('SELECT * FROM v_resumen_institucion ORDER BY n_programas DESC')

    # ---------- Entidad PROGRAMA ----------
    def programas_de_institucion(self, codigo_inei):
        return self.consulta('SELECT * FROM programa WHERE codigo_inei = ? ORDER BY nombre',
                             params=(codigo_inei,))

    def buscar_programas(self, texto):
        sql = ('SELECT p.*, i.nombre AS institucion FROM programa p '
               'JOIN institucion i ON i.codigo_inei = p.codigo_inei '
               'WHERE p.nombre LIKE ? ORDER BY i.nombre')
        return self.consulta(sql, params=(f'%{texto}%',))

    # ---------- Entidad LOCAL_ESTUDIO ----------
    def locales_por_departamento(self, departamento):
        return self.consulta('SELECT * FROM local_estudio WHERE UPPER(departamento) = UPPER(?)',
                             params=(departamento,))
