# INSTRUCTIVO — Trabajo final paso a paso

Tiempo aproximado: **1 a 1,5 horas**.
Todo el código ya está hecho y probado. Tú solo ejecutas, revisas y subes.

---

## Paso 1. Revisar Python

1. Abre **cmd** (tecla Windows → escribe `cmd` → Enter).
2. Escribe:
   ```
   python --version
   ```
3. Si sale **Python 3.10 o mayor**, sigue al Paso 2.
4. Si sale error: instala Python desde https://www.python.org/downloads/ y marca **"Add python.exe to PATH"**. Cierra y abre cmd otra vez.

## Paso 2. Instalar las librerías

En cmd, copia y pega estas líneas (una por una):

```
F:
cd "F:\Maestria\Herramientas para IA\Trabajo Final"
pip install -r requirements.txt
```

Espera a que termine.

## Paso 3. Abrir Jupyter Lab

En la misma ventana de cmd:

```
jupyter lab
```

Se abre el navegador dentro de tu carpeta. **No cierres cmd** mientras trabajas.

## Paso 4. Poner tu usuario de GitHub

Si todavía no tienes repositorio, haz primero el **Paso 9** (solo crear el repositorio) y vuelve aquí.

En **los dos notebooks**, en la **primera celda de código**, cambia:

```python
GITHUB_USUARIO = "TU_USUARIO"        # <- tu usuario de GitHub
GITHUB_REPO = "tuni-ia-analisis"     # <- el nombre de tu repositorio
```

Guarda con **Ctrl+S**.

## Paso 5. Ejecutar `crear_base_datos.ipynb`

1. Doble clic en `crear_base_datos.ipynb`.
2. Menú **Run → Run All Cells**.
3. Revisa estas salidas:
   - **Paso 1:** dos líneas `OK data/...csv` con su tamaño.
   - **Paso 2:** el tamaño de los dos datasets. La "proporción de programas..." debe estar cerca de **1**.
   - **Paso 5:** una tabla con las filas de `universidad` y `programa`, y el mensaje **"Errores de llave foránea: 0"**.
4. Guarda con **Ctrl+S**.

**Si falla la descarga:** entra a estas páginas, descarga el CSV a mano y guárdalo en la carpeta `data` con el nombre exacto:

| Página | Guardar como |
|---|---|
| https://www.datosabiertos.gob.pe/dataset/sunedu-licenciamiento-institucional | `data\licenciamiento_inicial.csv` |
| https://www.datosabiertos.gob.pe/dataset/sunedu-programas-acad%C3%A9micos | `data\programas_inicial.csv` |

Luego vuelve a hacer **Run → Run All Cells**.

## Paso 6. Ejecutar `analisis_tuni.ipynb`

1. Doble clic en `analisis_tuni.ipynb`.
2. Menú **Run → Run All Cells**.
3. Revisa que aparezca todo esto:
   - Tablas de las consultas.
   - **V1, V2, V3** (Matplotlib).
   - **V4, V5** (Bokeh).
   - **V6** (PyGWalker).
   - **V7** mapa y **V8** gráfico solar (Plotly).
   - **V9** codo y grupos de K-Means.
4. **Gráfico del codo (V9a):** mira dónde la curva deja de bajar fuerte. Si no es en 3, cambia `K = 3` en la celda de abajo y ejecuta desde esa celda hasta el final (**Run → Run Selected Cell and All Below**).
5. Guarda con **Ctrl+S**.

## Paso 7. Capturas de los gráficos interactivos

La última celda te dice qué imágenes faltan en `img/`. Normalmente son estas:

| Captura de | Guardar en `img\` como |
|---|---|
| V4 Bokeh (áreas) | `04_bokeh_areas.png` |
| V5 Bokeh (dispersión) | `05_bokeh_dispersion.png` |
| V6 PyGWalker (arma un gráfico arrastrando columnas) | `06_pygwalker.png` |
| V7 Mapa (solo si no se creó solo) | `07_mapa.png` |
| V8 Gráfico solar (solo si no se creó solo) | `08_sunburst.png` |

Cómo: **Win + Shift + S** → recorta el gráfico → se abre la notificación → **Guardar como**.

Después, **vuelve a ejecutar solo la última celda** del notebook (paso 10). Así la wiki incluye todas las imágenes.

## Paso 8. Revisar la carpeta

Debe quedar así:

```
Trabajo Final\
├── data\   licenciamiento_inicial.csv, programas_inicial.csv, tuni.db, dataset_final.csv
├── sql\    crear_bd.sql, insertar_datos.sql, consultas.sql, tuni_dump.sql
├── img\    imágenes .png y gráficos .html
├── wiki\   plantilla_wiki.md, Home.md
├── utils_tuni.py
├── crear_base_datos.ipynb
├── analisis_tuni.ipynb
├── requirements.txt
├── README.md
└── INSTRUCTIVO.md
```

## Paso 9. Subir a GitHub

1. Entra a https://github.com e inicia sesión.
2. Arriba a la derecha: **+ → New repository**.
3. Nombre: `tuni-ia-analisis` (el mismo que pusiste en `GITHUB_REPO`).
4. Visibilidad: **Public**.
5. **No** marques "Add a README file" (ya tienes uno).
6. **Create repository**.
7. En la página que aparece, clic en **"uploading an existing file"**.
8. Desde el Explorador de Windows, arrastra **todo el contenido** de la carpeta `Trabajo Final` (carpetas y archivos).
9. Espera a que carguen y presiona **Commit changes**.
10. Revisa que se vean las carpetas `data`, `sql`, `img` y `wiki` con sus archivos.

## Paso 10. Crear la wiki

1. En tu repositorio: **Settings → General → Features → marca Wikis**.
2. Pestaña **Wiki → Create the first page**.
3. Título: `Home`.
4. Abre `wiki\Home.md` con el Bloc de notas, **copia todo** y pégalo.
5. **Save page**.
6. Revisa que se vean las imágenes. Si no se ven:
   - Revisa que el repositorio sea **Public**.
   - Si tu rama se llama `master`, cambia `/main/` por `/master/` en los enlaces de las imágenes.

## Paso 11. Leer y ajustar la wiki

La wiki ya trae tus números reales y conclusiones escritas a partir de los datos.
**Léela completa** y ajusta con tus palabras lo que quieras, sobre todo la introducción y las conclusiones.
Es tu informe y lo vas a defender tú.

## Paso 12. Entregar

En la tarea pega:

- Repositorio: `https://github.com/TU_USUARIO/tuni-ia-analisis`
- Wiki: `https://github.com/TU_USUARIO/tuni-ia-analisis/wiki`

Antes de enviar, abre los dos enlaces en una **ventana de incógnito**. Si ves todo sin iniciar sesión, el profesor también lo verá.

---

## Checklist contra la rúbrica

- [ ] `sql/crear_bd.sql` crea las **2 entidades** con todos sus atributos, PK, FK, índices y vista.
- [ ] `sql/insertar_datos.sql` llena **las 2 entidades** y salen **0 errores** de llave foránea.
- [ ] `sql/consultas.sql` consulta **las 2 entidades** y Pandas las ejecuta (`read_sql`).
- [ ] Dataset 1 se lee desde **CSV** (`read_csv`) y dataset 2 desde la **base de datos**.
- [ ] Visualizaciones con **Matplotlib, Bokeh, PyGWalker** (las pedidas) + **Plotly** (extra).
- [ ] En GitHub están: dataset inicial, SQL, notebook que crea la BD, notebook de análisis y dataset final.
- [ ] La wiki tiene las **6 secciones** y se ven las imágenes.

## Si algo falla

Copia el error rojo completo (o una captura) y pásamelo.
