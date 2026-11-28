# Oferta universitaria del Perú con datos abiertos de Sunedu

> Proyecto final del curso Herramientas para IA. Repositorio: https://github.com/{{USUARIO}}/{{REPO}}

## 1. Introducción

Este proyecto analiza la oferta universitaria del Perú con datos abiertos.
Los datos son de **Sunedu**, la misma fuente de la plataforma **TUNI.pe**.

El proyecto usa **dos datasets**:

- **Dataset 1: Licenciamiento Institucional.** Se lee desde un **archivo CSV**.
- **Dataset 2: Programas de Universidades.** Se guarda en una **base de datos SQLite** y se lee desde ahí.

El objetivo es simple:

1. Guardar los datos en una base de datos con dos entidades.
2. Consultar las dos entidades con Pandas.
3. Unir los dos datasets en un dataset final.
4. Mostrar los resultados con visualizaciones.
5. Agrupar universidades parecidas con una técnica de inteligencia artificial (K-Means).

Todo se hace en **Jupyter Lab / Google Colab** y se comparte en **GitHub**.

## 2. Marco teórico de las tecnologías y librerías usadas

| Tecnología | Qué es | Para qué se usó en el proyecto |
|---|---|---|
| Jupyter Lab / Google Colab | Entorno de notebooks: código, resultados y texto en un solo archivo. | Escribir y ejecutar todo el proyecto. |
| GitHub | Plataforma colaborativa para guardar código y documentación. | Guardar los datos, el SQL, los notebooks y esta wiki. |
| SQLite | Base de datos relacional en un solo archivo, sin servidor. | Guardar las dos entidades: `universidad` y `programa`. |
| Pandas | Librería de Python para trabajar con tablas (DataFrames). | Leer el CSV, consultar la base de datos y unir los datos. |
| Matplotlib | Librería de gráficos estáticos. | Gráficos de barras guardados como imagen. |
| Bokeh | Librería de gráficos interactivos para el navegador. | Gráficos con zoom y datos al pasar el mouse. |
| PyGWalker | Convierte un DataFrame en una interfaz tipo Tableau. | Explorar el dataset final arrastrando columnas. |
| Plotly | Librería de gráficos interactivos. | Mapa del Perú y gráfico solar (sunburst). |
| scikit-learn | Librería de aprendizaje automático. | Agrupar universidades con K-Means. |

**¿Qué es K-Means?**
K-Means es un algoritmo de **aprendizaje no supervisado**.
No necesita etiquetas: agrupa los datos según su parecido.
En este proyecto, K-Means agrupa universidades según cuatro variables:
número de programas, proporción de posgrado, departamentos donde opera y número de locales.

**¿Qué es el método del codo?**
Es una forma de elegir cuántos grupos (k) usar.
Se prueba K-Means con varios valores de k y se mira dónde la curva deja de bajar fuerte.

Todas las librerías son de **software libre**.

## 3. Descripción de los datasets

### Dataset 1: Licenciamiento Institucional (CSV)

- **Fuente:** Sunedu, Plataforma Nacional de Datos Abiertos.
- **Licencia:** Open Data Commons Attribution License.
- **Archivo:** `data/licenciamiento_inicial.csv`
- **Filas después de la limpieza:** {{N_LIC}}
- **Fecha de corte de los datos:** {{FECHA_CORTE}}
- **Columnas (14):** código de entidad, nombre, tipo de gestión, estado de licenciamiento, fecha de inicio, fecha de fin, periodo de licenciamiento (años), departamento, provincia, distrito, ubigeo, latitud, longitud y fecha de corte.
- **Una fila = una universidad.**

### Dataset 2: Programas de Universidades (base de datos)

- **Fuente:** Sunedu, Plataforma Nacional de Datos Abiertos.
- **Licencia:** Open Data Commons Attribution License.
- **Archivo original:** `data/programas_inicial.csv`
- **Filas después de la limpieza:** {{N_PROG}}
- **Columnas principales:** código de entidad, filial, local, ubicación del local, denominación del programa, tipo de nivel (pregrado / posgrado), nivel académico, área CINE y tipo de autorización.
- **Una fila = un programa en un local.**

### Base de datos (`data/tuni.db`)

La base de datos tiene **dos entidades**:

| Entidad | Qué guarda | Llave | Filas |
|---|---|---|---|
| `universidad` | Los 14 atributos del dataset 1. | Llave primaria: `codigo_entidad` | {{N_UNI_BD}} |
| `programa` | Los atributos propios de cada programa. | Llave foránea: `codigo_entidad` | {{N_PROG_BD}} |

- Relación: **una universidad tiene muchos programas** (1 a N).
- Errores de llave foránea: **{{N_FK_ERR}}**.
- Tiene **3 índices** para consultar más rápido.
- Tiene **1 vista** (`v_programa_universidad`) que une las dos entidades.

### Dataset final (`data/dataset_final.csv`)

- **Filas:** {{N_FINAL}} (una fila por universidad).
- **Columnas:** {{N_FINAL_COLS}}.
- Junta los datos del dataset 1 con los conteos del dataset 2: programas, pregrado, posgrado, departamentos, locales y el grupo de K-Means.

## 4. Descripción de los pasos realizados

| Paso | Qué se hizo | Para qué | Archivo |
|---|---|---|---|
| 1 | Descargar los dos CSV de la Plataforma Nacional de Datos Abiertos. | Tener los datos originales. | `data/*_inicial.csv` |
| 2 | Limpiar los datos: nombres de columnas, códigos, fechas, números y coordenadas. | Poder unir los dos datasets por `codigo_entidad`. | `utils_tuni.py` |
| 3 | Crear la base de datos. | Tener las dos entidades con atributos, llaves, índices y vista. | `sql/crear_bd.sql` |
| 4 | Ingresar la información. | Llenar las dos entidades. | `sql/insertar_datos.sql` |
| 5 | Consultar la información con Pandas (`read_csv` y `read_sql`). | Obtener resúmenes de las dos entidades. | `sql/consultas.sql` |
| 6 | Unir los dos datasets. | Tener una fila por universidad. | `analisis_tuni.ipynb` |
| 7 | Hacer visualizaciones. | Ver los resultados de forma clara. | `img/` |
| 8 | Aplicar K-Means. | Encontrar grupos de universidades parecidas. | `analisis_tuni.ipynb` |
| 9 | Guardar el dataset final. | Entregar el resultado. | `data/dataset_final.csv` |

Los pasos 1 a 5 están en `crear_base_datos.ipynb`.
Los pasos 5 a 9 están en `analisis_tuni.ipynb`.

### Consultas a las dos entidades

| Consulta | Entidades que usa | Qué responde |
|---|---|---|
| `universidades_por_gestion_y_estado` | universidad | ¿Cuántas universidades hay por gestión y estado de licenciamiento? |
| `top15_universidades_por_programas` | universidad + programa | ¿Qué universidades tienen más programas? |
| `programas_por_nivel` | universidad + programa | ¿Cuántos programas hay por gestión y nivel académico? |
| `programas_por_area` | programa | ¿Cuántos programas hay por área CINE? |
| `ofertas_por_departamento` | programa | ¿En qué departamentos hay más oferta? |
| `resumen_por_universidad` | universidad + programa | Conteos por universidad para el dataset final. |

### 4.1. Visualizaciones

| N.º | Librería | Qué muestra |
|---|---|---|
| V1 | Matplotlib | Universidades por estado de licenciamiento, separadas por tipo de gestión. |
| V2 | Matplotlib | Las 15 universidades con más programas distintos. |
| V3 | Matplotlib | Programas ofrecidos por departamento. |
| V4 | Bokeh | Programas por área CINE. Al pasar el mouse se ve el número exacto. |
| V5 | Bokeh | Programas vs. departamentos donde opera cada universidad. Al pasar el mouse se ve el nombre. |
| V6 | PyGWalker | Exploración libre del dataset final, arrastrando columnas. |
| V7 | Plotly | Mapa del Perú con el local principal de cada universidad. Color = gestión. Tamaño = programas. |
| V8 | Plotly | Gráfico solar: gestión → tipo de nivel → nivel académico. |
| V9 | scikit-learn + Matplotlib + Plotly | Método del codo y grupos de universidades de K-Means. |

{{IMAGENES}}

## 5. Conclusiones

1. Se usaron **dos datasets**: uno desde un **CSV** y otro desde una **base de datos SQLite**.
2. La base de datos tiene **dos entidades** (`universidad` y `programa`) con todos sus atributos, una llave foránea, índices y una vista. Se cargaron **{{N_UNI_BD}}** universidades y **{{N_PROG_BD}}** programas, con **{{N_FK_ERR}}** errores de llave foránea.
3. **Pandas** permitió **leer, consultar y unir** las dos fuentes.
4. **Licenciamiento:** {{CONC_LICENCIA}}
5. **Gestión:** {{CONC_GESTION}}
6. **Dónde está la oferta:** {{CONC_DEPTO}}
7. **Universidades y áreas:** {{CONC_TOP}}
8. **Niveles:** {{CONC_NIVEL}}
9. **K-Means:** se formaron **{{K}}** grupos. {{CONC_KMEANS}}
10. Todo el proyecto usa **software libre** y está en **GitHub**, así que cualquiera puede repetirlo.

### Promedios por grupo de K-Means

{{TABLA_KMEANS}}

## 6. Bibliografía

- Andina. (s. f.). *Sunedu lanza TUNI.pe, plataforma que te ayuda a decidir sobre tu futuro profesional*. https://andina.pe/ingles/noticia-sunedu-lanza-tunipe-plataforma-te-ayuda-a-decidir-sobre-tu-futuro-profesional-778029.aspx
- Bokeh Development Team. (s. f.). *Bokeh documentation*. https://docs.bokeh.org
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55
- Kanaries. (s. f.). *PyGWalker*. https://github.com/Kanaries/pygwalker
- Kluyver, T., et al. (2016). Jupyter Notebooks: A publishing format for reproducible computational workflows. En F. Loizides y B. Schmidt (Eds.), *Positioning and Power in Academic Publishing* (pp. 87–90). IOS Press.
- MacQueen, J. (1967). Some methods for classification and analysis of multivariate observations. *Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability, 1*, 281–297.
- McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61.
- Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
- Plotly Technologies Inc. (2015). *Collaborative data science*. https://plot.ly
- SQLite. (s. f.). *SQLite documentation*. https://www.sqlite.org/docs.html
- Sunedu. (2026). *SUNEDU - Licenciamiento Institucional* [Conjunto de datos]. Plataforma Nacional de Datos Abiertos. https://www.datosabiertos.gob.pe/dataset/sunedu-licenciamiento-institucional
- Sunedu. (2026). *SUNEDU - Programas Académicos* [Conjunto de datos]. Plataforma Nacional de Datos Abiertos. https://www.datosabiertos.gob.pe/dataset/sunedu-programas-acad%C3%A9micos
