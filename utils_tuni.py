"""Funciones comunes del proyecto TUNI: descarga, lectura, limpieza y consultas.

Lo usan los dos notebooks: crear_base_datos.ipynb y analisis_tuni.ipynb.
"""
import os
import re
import unicodedata

import pandas as pd

# ---------------------------------------------------------------------------
# 1. Fuentes oficiales (Sunedu, Plataforma Nacional de Datos Abiertos)
# ---------------------------------------------------------------------------
FUENTES = {
    "data/licenciamiento_inicial.csv": {
        "pagina": "https://www.datosabiertos.gob.pe/dataset/sunedu-licenciamiento-institucional",
        "palabra": "Licenciamiento",
        "urls": [
            "https://www.datosabiertos.gob.pe/sites/default/files/Licenciamiento%20Institucional_18.csv",
        ],
    },
    "data/programas_inicial.csv": {
        "pagina": "https://www.datosabiertos.gob.pe/dataset/sunedu-programas-acad%C3%A9micos",
        "palabra": "Programas",
        "urls": [
            "https://www.datosabiertos.gob.pe/sites/default/files/Programas%20de%20Universidades_9.csv",
            "https://www.datosabiertos.gob.pe/sites/default/files/Programas%20de%20Universidades_8.csv",
        ],
    },
}

# Columnas según los diccionarios oficiales de Sunedu
COLS_LIC = [
    "CODIGO_ENTIDAD", "NOMBRE", "TIPO_GESTION", "ESTADO_LICENCIAMIENTO",
    "FECHA_INICIO_LICENCIAMIENTO", "FECHA_FIN_LICENCIAMIENTO", "PERIODO_LICENCIAMIENTO",
    "DEPARTAMENTO", "PROVINCIA", "DISTRITO", "UBIGEO", "LATITUD", "LONGITUD", "FECHA_CORTE",
]
COLS_PROG = [
    "CODIGO_ENTIDAD", "NOMBRE", "TIPO_GESTION", "ESTADO_LICENCIAMIENTO", "PERIODO_LICENCIAMIENTO",
    "CODIGO_FILIAL", "NOMBRE_FILIAL", "DEPARTAMENTO_FILIAL", "PROVINCIA_FILIAL",
    "CODIGO_LOCAL", "DEPARTAMENTO_LOCAL", "PROVINCIA_LOCAL", "DISTRITO_LOCAL",
    "LATITUD_UBICACION", "LONGITUD_UBICACION", "TIPO_AUTORIZACION_LOCAL",
    "DENOMINACION_PROGRAMA", "TIPO_NIVEL_ACADEMICO", "NIVEL_ACADEMICO",
    "CODIGO_CLASE_PROGRAMA_N2", "NOMBRE_CLASE_PROGRAMA_N2",
    "TIPO_AUTORIZACION_PROGRAMA", "TIPO_AUTORIZACION_PROGRAMA_LOCAL",
]
# La tabla programa no repite los datos que ya están en universidad
COLS_PROG_TABLA = [c for c in COLS_PROG if c not in
                   ("NOMBRE", "TIPO_GESTION", "ESTADO_LICENCIAMIENTO", "PERIODO_LICENCIAMIENTO")]


# ---------------------------------------------------------------------------
# 2. Descarga
# ---------------------------------------------------------------------------
def _urls_de_la_pagina(pagina, palabra):
    """Busca en la página del dataset los enlaces .csv (por si cambia el sufijo _9, _10...)."""
    import requests
    html = requests.get(pagina, headers={"User-Agent": "Mozilla/5.0"}, timeout=60).text
    enlaces = re.findall(r'href="([^"]+?\.csv)"', html)
    enlaces = [e if e.startswith("http") else "https://www.datosabiertos.gob.pe" + e for e in enlaces]
    return [e for e in enlaces if palabra.lower() in e.lower()]


def descargar_datasets(forzar=False):
    """Descarga los dos CSV a data/. Si ya existen, no los vuelve a bajar."""
    import requests
    os.makedirs("data", exist_ok=True)
    for ruta, fuente in FUENTES.items():
        if os.path.exists(ruta) and os.path.getsize(ruta) > 1000 and not forzar:
            print(f"OK (ya existía) {ruta}: {os.path.getsize(ruta):,} bytes")
            continue
        candidatas = []
        try:
            candidatas += _urls_de_la_pagina(fuente["pagina"], fuente["palabra"])
        except Exception as e:
            print("No se pudo leer la página del dataset:", e)
        candidatas += [u for u in fuente["urls"] if u not in candidatas]
        for url in candidatas:
            try:
                r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=180)
                if r.status_code == 200 and len(r.content) > 1000:
                    with open(ruta, "wb") as f:
                        f.write(r.content)
                    print(f"OK {ruta}: {len(r.content):,} bytes  <- {url}")
                    break
            except Exception as e:
                print("Falló", url, "->", e)
        else:
            raise RuntimeError(
                f"No se pudo descargar {ruta}. Descárgalo a mano desde {fuente['pagina']} "
                f"y guárdalo como {ruta}")


# ---------------------------------------------------------------------------
# 3. Lectura y limpieza
# ---------------------------------------------------------------------------
def normalizar(texto):
    """'Código Entidad' -> 'CODIGO_ENTIDAD'"""
    texto = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^A-Za-z0-9]+", "_", texto).strip("_").upper()


def _texto(serie, funcion):
    """Aplica la función solo a valores de texto; los vacíos quedan vacíos."""
    return serie.map(lambda x: funcion(x) if isinstance(x, str) else x)


def leer_csv(ruta, columnas):
    """Lee un CSV de la PNDA.

    Los archivos de Sunedu usan '|' como separador, vienen en latin-1 y algunos textos
    van entre comillas porque contienen '|'. Si un día cambian el separador, se detecta solo.
    """
    df = None
    for codificacion in ("utf-8-sig", "latin-1"):
        try:
            df = pd.read_csv(ruta, sep="|", quotechar='"', encoding=codificacion, dtype=str)
            if df.shape[1] < 5:     # no era '|': detectar el separador
                df = pd.read_csv(ruta, sep=None, engine="python", encoding=codificacion, dtype=str)
            break
        except UnicodeDecodeError:
            continue
    df.columns = [normalizar(c) for c in df.columns]
    faltan = [c for c in columnas if c not in df.columns]
    if faltan:
        print(f"Aviso: {ruta} no trae {faltan}; se crean vacías.")
        for c in faltan:
            df[c] = None
    df = df[columnas].astype(object)
    for c in columnas:
        df[c] = _texto(df[c], lambda x: x.strip() or None)
    return df


def _sin_punto_cero(x):
    return re.sub(r"\.0$", "", x)


def _codigo(serie, largo):
    return _texto(serie, lambda x: _sin_punto_cero(x).zfill(largo))


def _numero(serie):
    return pd.to_numeric(_texto(serie, lambda x: x.replace(",", ".")), errors="coerce").astype(float)


def _coordenada(serie, limite):
    v = _numero(serie)
    return v.where(v.between(-limite, limite))


def _fecha(serie):
    s = _texto(serie, _sin_punto_cero)
    f = pd.to_datetime(s, format="%Y%m%d", errors="coerce")
    if f.isna().all() and s.notna().any():          # por si viene en otro formato
        f = pd.to_datetime(s, errors="coerce", dayfirst=True)
    return f.dt.strftime("%Y-%m-%d")


def _gestion(serie):
    mapa = {"PUBLICO": "Público", "PUBLICA": "Público", "PRIVADO": "Privado", "PRIVADA": "Privado"}
    return _texto(serie, lambda x: mapa.get(normalizar(x), x.title()))


def limpiar_licenciamiento(df):
    df = df.copy()
    df["CODIGO_ENTIDAD"] = _codigo(df["CODIGO_ENTIDAD"], 3)
    df["UBIGEO"] = _codigo(df["UBIGEO"], 6)
    df["TIPO_GESTION"] = _gestion(df["TIPO_GESTION"])
    for c in ("FECHA_INICIO_LICENCIAMIENTO", "FECHA_FIN_LICENCIAMIENTO", "FECHA_CORTE"):
        df[c] = _fecha(df[c])
    p = _numero(df["PERIODO_LICENCIAMIENTO"])
    df["PERIODO_LICENCIAMIENTO"] = p.where(p >= 0)
    df["LATITUD"] = _coordenada(df["LATITUD"], 90)
    df["LONGITUD"] = _coordenada(df["LONGITUD"], 180)
    df = df.dropna(subset=["CODIGO_ENTIDAD"]).drop_duplicates("CODIGO_ENTIDAD")
    return df.reset_index(drop=True)


def limpiar_programas(df):
    df = df.copy()
    df["CODIGO_ENTIDAD"] = _codigo(df["CODIGO_ENTIDAD"], 3)
    df["TIPO_GESTION"] = _gestion(df["TIPO_GESTION"])
    p = _numero(df["PERIODO_LICENCIAMIENTO"])
    df["PERIODO_LICENCIAMIENTO"] = p.where(p >= 0)
    df["LATITUD_UBICACION"] = _coordenada(df["LATITUD_UBICACION"], 90)
    df["LONGITUD_UBICACION"] = _coordenada(df["LONGITUD_UBICACION"], 180)
    df = df.dropna(subset=["CODIGO_ENTIDAD", "DENOMINACION_PROGRAMA"]).drop_duplicates()
    return df.reset_index(drop=True)


# ---------------------------------------------------------------------------
# 4. Consultas a las DOS entidades (universidad y programa)
# ---------------------------------------------------------------------------
CONSULTAS = {
    "universidades_por_gestion_y_estado": """
        SELECT COALESCE(tipo_gestion, 'Sin dato') AS tipo_gestion,
               COALESCE(estado_licenciamiento, 'Sin dato') AS estado_licenciamiento,
               COUNT(*) AS n_universidades
        FROM universidad
        GROUP BY 1, 2
        ORDER BY n_universidades DESC""",
    "top15_universidades_por_programas": """
        SELECT u.nombre, COALESCE(u.tipo_gestion, 'Sin dato') AS tipo_gestion,
               COUNT(DISTINCT p.denominacion_programa) AS n_programas
        FROM universidad u
        JOIN programa p ON p.codigo_entidad = u.codigo_entidad
        GROUP BY u.codigo_entidad
        ORDER BY n_programas DESC
        LIMIT 15""",
    "programas_por_nivel": """
        SELECT COALESCE(u.tipo_gestion, 'Sin dato') AS tipo_gestion,
               COALESCE(p.tipo_nivel_academico, 'Sin dato') AS tipo_nivel_academico,
               COALESCE(p.nivel_academico, 'Sin dato') AS nivel_academico,
               COUNT(*) AS n_ofertas
        FROM programa p
        JOIN universidad u ON u.codigo_entidad = p.codigo_entidad
        GROUP BY 1, 2, 3""",
    "programas_por_area": """
        SELECT COALESCE(nombre_clase_programa_n2, 'Sin clasificar') AS area_cine,
               COUNT(*) AS n_ofertas
        FROM programa
        GROUP BY 1
        ORDER BY n_ofertas DESC""",
    "ofertas_por_departamento": """
        SELECT COALESCE(departamento_local, 'Sin dato') AS departamento,
               COUNT(*) AS n_ofertas,
               COUNT(DISTINCT codigo_entidad) AS n_universidades
        FROM programa
        GROUP BY 1
        ORDER BY n_ofertas DESC""",
    "resumen_por_universidad": """
        SELECT u.codigo_entidad,
               COUNT(p.id_programa) AS n_ofertas,
               COUNT(DISTINCT p.denominacion_programa) AS n_programas,
               COUNT(DISTINCT CASE WHEN UPPER(p.tipo_nivel_academico) LIKE 'PRE%'
                                   THEN p.denominacion_programa END) AS n_pregrado,
               COUNT(DISTINCT CASE WHEN UPPER(p.tipo_nivel_academico) LIKE 'POS%'
                                   THEN p.denominacion_programa END) AS n_posgrado,
               COUNT(DISTINCT p.departamento_local) AS n_departamentos,
               COUNT(DISTINCT p.codigo_local) AS n_locales
        FROM universidad u
        LEFT JOIN programa p ON p.codigo_entidad = u.codigo_entidad
        GROUP BY u.codigo_entidad""",
}
