-- =====================================================================
-- Proyecto : Oferta universitaria e ingresantes 2025 del Perú (TUNI.pe - Sunedu)
-- Archivo  : 01_schema.sql  -> crea la estructura de la base de datos
-- Motor    : SQLite 3
-- Lo ejecuta: notebooks/01_crear_base_datos.ipynb (método RepositorioTUNI.ejecutar_script)
-- =====================================================================
PRAGMA foreign_keys = ON;

DROP VIEW  IF EXISTS v_oferta_completa;
DROP VIEW  IF EXISTS v_resumen_institucion;
DROP TABLE IF EXISTS programa_local;
DROP TABLE IF EXISTS local_estudio;
DROP TABLE IF EXISTS programa;
DROP TABLE IF EXISTS institucion;

-- Entidad 1: INSTITUCION (universidades, escuelas de posgrado, escuelas superiores e institutos)
CREATE TABLE institucion (
    codigo_inei              TEXT PRIMARY KEY,          -- código INEI de la institución
    nombre                   TEXT NOT NULL,
    tipo_entidad             TEXT NOT NULL,             -- Universidad, Escuela de Posgrado, ...
    tipo_gestion             TEXT NOT NULL,             -- Público / Privado
    tipo_autorizacion        TEXT,                      -- Licenciada / Ley de Creación
    tipo_constitucion        TEXT,                      -- Pública, Asociativa, Societaria, ...
    fecha_creacion           TEXT,                      -- fecha de la resolución, formato AAAA-MM-DD
    duracion_licenciamiento  INTEGER                    -- años de licencia otorgados
);

-- Entidad 2: PROGRAMA de estudio
-- El código del programa (SIU) se repite entre instituciones, por eso la clave es institución + código
CREATE TABLE programa (
    id_programa        TEXT PRIMARY KEY,                -- codigo_inei + '-' + codigo_programa
    codigo_inei        TEXT NOT NULL,
    codigo_programa    TEXT NOT NULL,                   -- código SIU del programa
    nombre             TEXT NOT NULL,
    nivel_academico    TEXT NOT NULL,                   -- Carrera Profesional, Maestría, Doctorado, Segunda Especialidad
    codigo_grupo_1     TEXT,
    nombre_grupo_1     TEXT,                            -- campo amplio (Clasificador INEI 2022)
    codigo_grupo_3     TEXT,
    nombre_grupo_3     TEXT,                            -- campo específico
    duracion           REAL CHECK (duracion IS NULL OR duracion > 0),   -- años
    UNIQUE (codigo_inei, codigo_programa),
    FOREIGN KEY (codigo_inei) REFERENCES institucion (codigo_inei)
        ON UPDATE CASCADE ON DELETE CASCADE
);

-- Entidad 3: LOCAL_ESTUDIO (sede principal y filiales)
CREATE TABLE local_estudio (
    id_local           TEXT PRIMARY KEY,                -- codigo_inei + '-' + codigo_local
    codigo_inei        TEXT NOT NULL,
    codigo_local       TEXT NOT NULL,
    es_principal       INTEGER NOT NULL DEFAULT 0 CHECK (es_principal IN (0, 1)),
    departamento       TEXT,
    provincia          TEXT,
    distrito           TEXT,
    direccion          TEXT,
    ubigeo             TEXT,
    latitud            REAL CHECK (latitud  IS NULL OR latitud  BETWEEN -19.0 AND 0.5),
    longitud           REAL CHECK (longitud IS NULL OR longitud BETWEEN -82.0 AND -68.0),
    UNIQUE (codigo_inei, codigo_local),
    FOREIGN KEY (codigo_inei) REFERENCES institucion (codigo_inei)
        ON UPDATE CASCADE ON DELETE CASCADE
);

-- Relación N:M: qué programa se dicta en qué local, en qué modalidad y con qué autorización
CREATE TABLE programa_local (
    id_programa        TEXT NOT NULL,
    id_local           TEXT NOT NULL,
    modalidad_estudio  TEXT NOT NULL DEFAULT 'Sin información',
    tipo_autorizacion  TEXT,                            -- Reconocido por Lic., Declarado por la universidad, ...
    PRIMARY KEY (id_programa, id_local),
    FOREIGN KEY (id_programa) REFERENCES programa (id_programa)    ON DELETE CASCADE,
    FOREIGN KEY (id_local)    REFERENCES local_estudio (id_local)  ON DELETE CASCADE
);

-- Índices para las consultas más frecuentes
CREATE INDEX idx_programa_inei   ON programa (codigo_inei);
CREATE INDEX idx_programa_campo  ON programa (nombre_grupo_1);
CREATE INDEX idx_local_inei      ON local_estudio (codigo_inei);
CREATE INDEX idx_local_depto     ON local_estudio (departamento);
CREATE INDEX idx_pl_local        ON programa_local (id_local);

-- Vista: resumen por institución
CREATE VIEW v_resumen_institucion AS
SELECT i.codigo_inei, i.nombre, i.tipo_entidad, i.tipo_gestion, i.tipo_autorizacion,
       (SELECT COUNT(*) FROM programa p      WHERE p.codigo_inei = i.codigo_inei) AS n_programas,
       (SELECT COUNT(*) FROM local_estudio l WHERE l.codigo_inei = i.codigo_inei) AS n_locales
FROM institucion i;

-- Vista: oferta completa (institución + programa + local + modalidad)
CREATE VIEW v_oferta_completa AS
SELECT i.codigo_inei, i.nombre AS institucion, i.tipo_gestion,
       p.id_programa, p.codigo_programa, p.nombre AS programa, p.nivel_academico, p.nombre_grupo_1,
       l.id_local, l.departamento, l.provincia, l.distrito, l.latitud, l.longitud,
       pl.modalidad_estudio, pl.tipo_autorizacion
FROM programa_local pl
JOIN programa p      ON p.id_programa = pl.id_programa
JOIN institucion i   ON i.codigo_inei = p.codigo_inei
JOIN local_estudio l ON l.id_local    = pl.id_local;
