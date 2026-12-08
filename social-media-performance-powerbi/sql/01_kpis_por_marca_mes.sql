-- KPIs de social media por marca, plataforma y mes (BigQuery, SQL estándar).
-- Alcance, interacciones, ER sobre alcance, ER medio sobre seguidores y variación contra el mes anterior.

WITH base AS (
  SELECT
    marca,
    plataforma,
    DATE_TRUNC(fecha_publicacion, MONTH) AS mes,
    COUNT(*)                              AS publicaciones,
    SUM(alcance)                          AS alcance,
    SUM(impresiones)                      AS impresiones,
    SUM(interacciones)                    AS interacciones,
    AVG(SAFE_DIVIDE(interacciones, seguidores_al_publicar)) AS er_seguidores_medio
  FROM `mi-proyecto.social_demo.fact_posts`
  GROUP BY marca, plataforma, mes
)
SELECT
  *,
  SAFE_DIVIDE(interacciones, alcance)      AS er_alcance,
  SAFE_DIVIDE(impresiones, alcance)        AS frecuencia,
  LAG(alcance) OVER (PARTITION BY marca, plataforma ORDER BY mes) AS alcance_mes_anterior,
  SAFE_DIVIDE(
    alcance - LAG(alcance) OVER (PARTITION BY marca, plataforma ORDER BY mes),
    LAG(alcance) OVER (PARTITION BY marca, plataforma ORDER BY mes)
  )                                        AS var_alcance
FROM base
ORDER BY marca, plataforma, mes;
