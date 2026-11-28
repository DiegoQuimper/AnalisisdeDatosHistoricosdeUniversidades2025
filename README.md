# Oferta universitaria e ingresantes 2025 del Perú — TUNI.pe (Sunedu)

Trabajo final del curso **Herramientas para IA** (Maestría en IA Aplicada): aplicación de análisis
de datos e inteligencia artificial con librerías de software libre (pandas, SQLite, Matplotlib, Bokeh,
Plotly, PyGWalker y scikit-learn) y herramientas colaborativas (Jupyter / Google Colab y GitHub).

- **Informe completo:** pestaña **Wiki** de este repositorio.
- **Fuente de los datos:** Sunedu, TUNI.pe – Base de datos (https://tuni.pe/datos): archivos
  *2025 – Ingresante* y *Sin periodo – Oferta universitaria*, descargados el 27/11/2026.

## Cómo ejecutarlo

Requisitos: **Python 3.10 o superior** y **git**.

**Windows (PowerShell)**
```powershell
git clone https://github.com/DiegoQuimper/AnalisisdeDatosHistoricosdeUniversidades2025.git
cd AnalisisdeDatosHistoricosdeUniversidades2025
py -3 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m jupyterlab
```

**Linux / macOS**
```bash
git clone https://github.com/DiegoQuimper/AnalisisdeDatosHistoricosdeUniversidades2025.git
cd AnalisisdeDatosHistoricosdeUniversidades2025
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m jupyterlab
```

En Jupyter Lab ejecuta, en este orden, **Run → Run All Cells**:
1. `notebooks/01_crear_base_datos.ipynb` — crea `db/tuni.db` y `sql/02_inserts.sql`.
2. `notebooks/02_analisis_visualizaciones_ia.ipynb` — consultas, dataset final, visualizaciones y K-Means.

> Usa `python -m jupyterlab` (no `jupyter lab`) para asegurarte de abrir el Jupyter del entorno virtual.

**Google Colab:** *Archivo → Abrir notebook → GitHub*, pega la URL del repositorio, abre el notebook y
ejecuta todo. La primera celda clona el repositorio e instala las dependencias.

## Contenido

| Ruta | Descripción |
|---|---|
| `data/raw/ingresante_2025.csv.zip` | Dataset inicial 1 (CSV): Ingresantes 2025, tal como lo publica TUNI.pe |
| `data/raw/oferta_universitaria.csv.zip` | Dataset inicial 2: Oferta universitaria (origen de la base de datos) |
| `sql/01_schema.sql` | Crea la base de datos (tablas, claves, restricciones, índices y vistas) |
| `sql/02_inserts.sql` | Ingresa los datos (generado por el notebook 01) |
| `sql/03_consultas.sql` | Consultas a la base de datos (ejecutadas con pandas en el notebook 02) |
| `db/tuni.db` | Base de datos SQLite resultante |
| `tuni_utils.py` | Funciones de lectura y clase `RepositorioTUNI` (métodos de acceso a las entidades) |
| `notebooks/` | Notebook que genera la base de datos y notebook de análisis, visualizaciones e IA |
| `data/final/dataset_final.csv` | Dataset final (ingresantes 2025 integrados con la base de datos) |
| `data/final/perfil_instituciones_clusters.csv` | Resultado del modelo K-Means |
| `figuras/` | Visualizaciones V1–V9: PNG (para la wiki) y HTML interactivos |

Los notebooks regeneran todo lo anterior a partir de `data/raw/`, salvo las imágenes PNG de las
visualizaciones interactivas V5–V9, que son capturas de los HTML.
