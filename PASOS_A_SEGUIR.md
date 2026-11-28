# Pasos a seguir — Trabajo final (Herramientas para IA)

Esta carpeta (`F:\Maestria\Herramientas para IA\EntornoTrabajoFinal`) es a la vez:
- tu **entorno de Python** (`Include`, `Lib`, `Scripts`, `etc`, `share`, `pyvenv.cfg`), y
- un **clon de tu repositorio** https://github.com/DiegoQuimper/AnalisisdeDatosHistoricosdeUniversidades2025

El `.gitignore` evita que se suban el entorno y `wiki/Home.md`. La carpeta `wiki/plantilla_wiki.md`
del repositorio se conserva tal cual.

## 1. Ejecutar los notebooks (PowerShell)
```powershell
cd "F:\Maestria\Herramientas para IA\EntornoTrabajoFinal"
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\Scripts\Activate.ps1
python -m jupyterlab
```
En Jupyter: `notebooks/01_crear_base_datos.ipynb` → **Run → Run All Cells**; luego `02_analisis_visualizaciones_ia.ipynb`.

## 2. Subir los cambios a GitHub (PowerShell, en la misma carpeta)
```powershell
git status
git add -A
git commit -m "Trabajo final: Ingresantes 2025 + Oferta universitaria (TUNI)"
git push
```
- `git status` debe mostrar como borrados los archivos de la versión anterior
  (`analisis_tuni.ipynb`, `crear_base_datos.ipynb`, `utils_tuni.py`, `INSTRUCTIVO.md`, `sql/crear_bd.sql`)
  y como nuevos los de esta versión. **No** debe aparecer `Lib/`, `Scripts/` ni `wiki/Home.md`.
- Si git dice *dubious ownership*, ejecuta lo que el propio mensaje indica
  (`git config --global --add safe.directory ...`) y repite.
- Si `git push` pide iniciar sesión, usa tu cuenta de GitHub en la ventana que se abre.

## 3. Entregar
En el aula virtual, **Presentar tarea** y pega:
- `https://github.com/DiegoQuimper/AnalisisdeDatosHistoricosdeUniversidades2025`
- `https://github.com/DiegoQuimper/AnalisisdeDatosHistoricosdeUniversidades2025/wiki`

Fecha límite: **sábado 28/11/2026, 23:59**.

## Qué cumple cada parte de la rúbrica
| Criterio | Dónde está |
|---|---|
| Crear la base de datos (2,5) | `sql/01_schema.sql`: 4 tablas con PK, FK, UNIQUE, CHECK, índices y 2 vistas; clase `RepositorioTUNI` con métodos por entidad |
| Ingresar información (2,5) | `sql/02_inserts.sql` (21 221 INSERT) generado y ejecutado en el notebook 01, con validación de conteos e integridad |
| Consultar con la librería de manipulación (2,5) | `sql/03_consultas.sql`: 10 consultas con `pandas.read_sql_query`, JOINs y consulta parametrizada |
| Visualizaciones (2,5) | 9 visualizaciones con Matplotlib (4), Bokeh (2), Plotly (2) y PyGWalker (1) |
