-- =====================================================================
-- Archivo : 03_consultas.sql -> consultas sobre las entidades de la base de datos
-- Cada consulta empieza con "-- name:" para ejecutarla por nombre desde pandas
-- (función cargar_consultas de tuni_utils.py + pandas.read_sql_query)
-- =====================================================================

-- name: q01_instituciones_por_gestion
SELECT tipo_gestion, tipo_entidad, COUNT(*) AS instituciones
FROM institucion
GROUP BY tipo_gestion, tipo_entidad
ORDER BY instituciones DESC;

-- name: q02_instituciones_por_autorizacion
SELECT tipo_autorizacion, tipo_gestion, COUNT(*) AS instituciones
FROM institucion
GROUP BY tipo_autorizacion, tipo_gestion
ORDER BY instituciones DESC;

-- name: q03_top_instituciones_por_programas
SELECT nombre, tipo_gestion, n_programas, n_locales
FROM v_resumen_institucion
ORDER BY n_programas DESC
LIMIT 15;

-- name: q04_programas_por_nivel_y_gestion
-- JOIN entre las entidades programa e institucion
SELECT p.nivel_academico, i.tipo_gestion, COUNT(*) AS programas
FROM programa p
JOIN institucion i ON i.codigo_inei = p.codigo_inei
GROUP BY p.nivel_academico, i.tipo_gestion
ORDER BY p.nivel_academico, programas DESC;

-- name: q05_programas_por_campo_amplio
SELECT CASE WHEN nombre_grupo_1 IS NULL OR nombre_grupo_1 = 'Sin clasificación' THEN 'Sin clasificar'
            ELSE nombre_grupo_1 END AS campo_amplio,
       COUNT(*) AS programas,
       ROUND(AVG(duracion), 1) AS duracion_promedio_anios
FROM programa
GROUP BY campo_amplio
ORDER BY programas DESC;

-- name: q06_locales_por_departamento
SELECT l.departamento,
       COUNT(DISTINCT l.id_local)     AS locales,
       COUNT(DISTINCT l.codigo_inei)  AS instituciones,
       COUNT(DISTINCT pl.id_programa) AS programas
FROM local_estudio l
LEFT JOIN programa_local pl ON pl.id_local = l.id_local
GROUP BY l.departamento
ORDER BY locales DESC;

-- name: q07_modalidades_de_estudio
SELECT modalidad_estudio, COUNT(*) AS ofertas
FROM programa_local
GROUP BY modalidad_estudio
ORDER BY ofertas DESC;

-- name: q08_locales_con_coordenadas
SELECT l.id_local, i.nombre AS institucion, i.tipo_gestion, l.departamento, l.provincia,
       l.latitud, l.longitud, COUNT(DISTINCT pl.id_programa) AS n_programas
FROM local_estudio l
JOIN institucion i ON i.codigo_inei = l.codigo_inei
LEFT JOIN programa_local pl ON pl.id_local = l.id_local
WHERE l.latitud IS NOT NULL AND l.longitud IS NOT NULL
GROUP BY l.id_local, i.nombre, i.tipo_gestion, l.departamento, l.provincia, l.latitud, l.longitud;

-- name: q09_catalogo_programas
-- Catálogo para unir con el CSV de ingresantes (clave: codigo_inei + codigo_programa)
SELECT p.id_programa, p.codigo_inei, p.codigo_programa, p.duracion,
       p.nombre_grupo_1 AS campo_amplio_bd,
       i.tipo_autorizacion AS autorizacion_institucion
FROM programa p
JOIN institucion i ON i.codigo_inei = p.codigo_inei;

-- name: q10_oferta_por_departamento
-- parámetro :departamento
SELECT DISTINCT institucion, programa, nivel_academico, modalidad_estudio
FROM v_oferta_completa
WHERE departamento = :departamento
ORDER BY institucion, programa;
