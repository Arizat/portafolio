-- Esquema para cargar los CSV de /data en BigQuery (dataset: social_demo).
-- Carga: BigQuery -> Crear tabla -> Subir CSV -> "Detectar automáticamente" o usa este esquema.
-- Reemplaza `mi-proyecto` por tu proyecto de Google Cloud.

CREATE SCHEMA IF NOT EXISTS `mi-proyecto.social_demo`
OPTIONS (location = 'US');

CREATE TABLE IF NOT EXISTS `mi-proyecto.social_demo.fact_posts` (
  post_id STRING, plataforma STRING, marca STRING, linea_negocio STRING,
  fecha_publicacion DATE, hora INT64, formato STRING, tema STRING, objetivo STRING,
  es_pauta INT64, hito STRING, duracion_seg INT64,
  impresiones INT64, alcance INT64, interacciones INT64, me_gusta INT64, comentarios INT64,
  compartidos INT64, guardados INT64, vistas_video INT64, tiempo_medio_visto_seg FLOAT64,
  pct_visto_promedio FLOAT64, clics_enlace INT64, seguidores_ganados INT64, seguidores_al_publicar INT64
)
PARTITION BY fecha_publicacion
CLUSTER BY marca, plataforma;

CREATE TABLE IF NOT EXISTS `mi-proyecto.social_demo.fact_cuenta_dia` (
  fecha DATE, plataforma STRING, marca STRING, seguidores_total INT64, seguidores_nuevos INT64,
  seguidores_perdidos INT64, alcance_dia INT64, impresiones_dia INT64, interacciones_dia INT64,
  vistas_video_dia INT64, visitas_perfil INT64
)
PARTITION BY fecha
CLUSTER BY marca, plataforma;

CREATE TABLE IF NOT EXISTS `mi-proyecto.social_demo.fact_pauta` (
  fecha DATE, plataforma_ads STRING, marca STRING, campana STRING, objetivo_campana STRING,
  gasto_cop INT64, impresiones INT64, alcance INT64, clics INT64, vistas_video INT64,
  conversiones INT64, valor_conversion_cop INT64
)
PARTITION BY fecha
CLUSTER BY marca, plataforma_ads;

CREATE TABLE IF NOT EXISTS `mi-proyecto.social_demo.fact_ga4` (
  fecha DATE, marca STRING, fuente STRING, medio STRING, sesiones INT64, usuarios INT64,
  usuarios_nuevos INT64, sesiones_con_interaccion INT64, duracion_promedio_seg INT64,
  eventos_clave INT64, ingresos_cop INT64
)
PARTITION BY fecha
CLUSTER BY marca;

CREATE TABLE IF NOT EXISTS `mi-proyecto.social_demo.fact_comentarios` (
  comentario_id STRING, post_id STRING, fecha DATE, plataforma STRING, marca STRING,
  sentimiento STRING, tema_comentario STRING
)
PARTITION BY fecha
CLUSTER BY marca;

CREATE TABLE IF NOT EXISTS `mi-proyecto.social_demo.metas_kpi` (
  marca STRING, plataforma STRING, kpi STRING, meta FLOAT64
);
