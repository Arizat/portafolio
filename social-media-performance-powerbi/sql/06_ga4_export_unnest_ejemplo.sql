-- Ejemplo de consulta sobre la exportación real de GA4 a BigQuery (eventos anidados + UNNEST).
-- Usa el dataset público de ejemplo de la tienda de GA4. Verifica en la documentación de Google
-- que el dataset y el rango de fechas sigan disponibles:
--   bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*

-- Sesiones, sesiones con interacción y compras por fuente y medio de tráfico
WITH eventos AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date)                                         AS fecha,
    user_pseudo_id,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') AS ga_session_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'session_engaged') AS session_engaged,
    event_name,
    traffic_source.source                                                    AS fuente,
    traffic_source.medium                                                    AS medio
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20201101' AND '20201130'
),
sesiones AS (
  SELECT
    fecha, fuente, medio,
    CONCAT(user_pseudo_id, '-', CAST(ga_session_id AS STRING)) AS id_sesion,
    MAX(IF(session_engaged = '1', 1, 0))                       AS con_interaccion,
    MAX(IF(event_name = 'purchase', 1, 0))                     AS con_compra
  FROM eventos
  WHERE ga_session_id IS NOT NULL
  GROUP BY fecha, fuente, medio, id_sesion
)
SELECT
  fuente, medio,
  COUNT(*)                                   AS sesiones,
  SUM(con_interaccion)                       AS sesiones_con_interaccion,
  SAFE_DIVIDE(SUM(con_interaccion), COUNT(*)) AS tasa_interaccion,
  SUM(con_compra)                            AS sesiones_con_compra
FROM sesiones
GROUP BY fuente, medio
ORDER BY sesiones DESC
LIMIT 20;
