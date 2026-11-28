# Oferta universitaria e ingresantes 2025 del Perú — TUNI.pe (Sunedu)

Trabajo final del curso **Herramientas para IA** (Maestría en IA Aplicada): aplicación de análisis
de datos e inteligencia artificial con librerías de software libre (pandas, SQLite, Matplotlib, Bokeh,
Plotly, PyGWalker y scikit-learn) y herramientas colaborativas (Jupyter / Google Colab y GitHub).

- **Informe completo:** pestaña **Wiki** de este repositorio.
- **Orden de ejecución:** `notebooks/01_crear_base_datos.ipynb` → `notebooks/02_analisis_visualizaciones_ia.ipynb`.
- **Ejecutar en local:** `pip install -r requirements.txt` y luego `jupyter lab`.
- **Ejecutar en Google Colab:** abre el notebook desde GitHub y escribe tu usuario en `USUARIO_GITHUB` (primera celda).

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
| `figuras/` | Visualizaciones V1–V9 (PNG y HTML interactivos) |
| `wiki/Home.md` | Copia del informe publicado en la wiki |

**Fuente de los datos:** Superintendencia Nacional de Educación Superior Universitaria (Sunedu),
TUNI.pe – Base de datos (https://tuni.pe/datos). Archivos *2025 – Ingresante* y *Sin periodo – Oferta
universitaria*, descargados el 27/11/2026.
