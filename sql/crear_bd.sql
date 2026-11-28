-- =====================================================================
-- Base de datos TUNI (SQLite)
-- Entidades: universidad (1) ---- (N) programa
-- Fuente: Sunedu - Plataforma Nacional de Datos Abiertos
-- =====================================================================
PRAGMA foreign_keys = ON;

DROP VIEW  IF EXISTS v_programa_universidad;
DROP TABLE IF EXISTS programa;
DROP TABLE IF EXISTS universidad;

-- ---------------------------------------------------------------------
-- Entidad 1: universidad (los 14 atributos del dataset Licenciamiento)
-- ---------------------------------------------------------------------
CREATE TABLE universidad (
    codigo_entidad               TEXT PRIMARY KEY,
    nombre                       TEXT NOT NULL,
    tipo_gestion                 TEXT,
    estado_licenciamiento        TEXT,
    fecha_inicio_licenciamiento  TEXT,   -- AAAA-MM-DD
    fecha_fin_licenciamiento     TEXT,   -- AAAA-MM-DD
    periodo_licenciamiento       INTEGER CHECK (periodo_licenciamiento IS NULL OR periodo_licenciamiento >= 0),
    departamento                 TEXT,
    provincia                    TEXT,
    distrito                     TEXT,
    ubigeo                       TEXT,
    latitud                      REAL CHECK (latitud  IS NULL OR latitud  BETWEEN -90  AND 90),
    longitud                     REAL CHECK (longitud IS NULL OR longitud BETWEEN -180 AND 180),
    fecha_corte                  TEXT
);

-- ---------------------------------------------------------------------
-- Entidad 2: programa (atributos propios del dataset Programas)
-- ---------------------------------------------------------------------
CREATE TABLE programa (
    id_programa                       INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo_entidad                    TEXT NOT NULL REFERENCES universidad(codigo_entidad),
    codigo_filial                     TEXT,
    nombre_filial                     TEXT,
    departamento_filial               TEXT,
    provincia_filial                  TEXT,
    codigo_local                      TEXT,
    departamento_local                TEXT,
    provincia_local                   TEXT,
    distrito_local                    TEXT,
    latitud_ubicacion                 REAL CHECK (latitud_ubicacion  IS NULL OR latitud_ubicacion  BETWEEN -90  AND 90),
    longitud_ubicacion                REAL CHECK (longitud_ubicacion IS NULL OR longitud_ubicacion BETWEEN -180 AND 180),
    tipo_autorizacion_local           TEXT,
    denominacion_programa             TEXT NOT NULL,
    tipo_nivel_academico              TEXT,
    nivel_academico                   TEXT,
    codigo_clase_programa_n2          TEXT,
    nombre_clase_programa_n2          TEXT,
    tipo_autorizacion_programa        TEXT,
    tipo_autorizacion_programa_local  TEXT
);

-- Índices para consultar más rápido
CREATE INDEX idx_programa_entidad ON programa(codigo_entidad);
CREATE INDEX idx_programa_nivel   ON programa(nivel_academico);
CREATE INDEX idx_programa_depto   ON programa(departamento_local);

-- Vista que une las dos entidades
CREATE VIEW v_programa_universidad AS
SELECT p.*, u.nombre AS universidad, u.tipo_gestion,
       u.estado_licenciamiento, u.periodo_licenciamiento
FROM programa p
JOIN universidad u ON u.codigo_entidad = p.codigo_entidad;
