# Oferta universitaria del Perú con datos abiertos de Sunedu (TUNI)

Proyecto final del curso **Herramientas para IA**.

Se usan dos datasets oficiales de Sunedu (Plataforma Nacional de Datos Abiertos):

- **Dataset 1 (CSV):** Licenciamiento Institucional.
- **Dataset 2 (base de datos SQLite):** Programas de Universidades.

Se consultan con **Pandas**, se visualizan con **Matplotlib, Bokeh, PyGWalker y Plotly**
y se agrupan universidades con **K-Means** (scikit-learn).

El informe completo está en la **Wiki** del repositorio.

## Archivos

| Archivo | Qué es |
|---|---|
| `data/licenciamiento_inicial.csv` | Dataset 1 inicial (CSV). |
| `data/programas_inicial.csv` | Dataset 2 inicial (origen de la base de datos). |
| `data/tuni.db` | Base de datos SQLite. |
| `data/dataset_final.csv` | Dataset final: una fila por universidad. |
| `sql/crear_bd.sql` | Crea las dos entidades, índices y vista. |
| `sql/insertar_datos.sql` | Ingresa la información en las dos entidades. |
| `sql/consultas.sql` | Consultas a las dos entidades. |
| `sql/tuni_dump.sql` | Volcado completo de la base de datos. |
| `utils_tuni.py` | Funciones comunes: descarga, limpieza y consultas. |
| `crear_base_datos.ipynb` | Notebook que genera la base de datos. |
| `analisis_tuni.ipynb` | Notebook de análisis, visualizaciones y K-Means. |
| `img/` | Imágenes y gráficos interactivos (.html). |
| `wiki/Home.md` | Texto de la wiki generado con los resultados. |

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
jupyter lab
```

1. Ejecuta `crear_base_datos.ipynb`.
2. Ejecuta `analisis_tuni.ipynb`.
