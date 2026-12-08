-- Métricas de pauta y reconciliación entre clics de las plataformas y sesiones de GA4.

-- A) Costos y ROAS por plataforma de pauta y mes
SELECT
  plataforma_ads,
  DATE_TRUNC(fecha, MONTH)                                  AS mes,
  SUM(gasto_cop)                                            AS gasto,
  SAFE_DIVIDE(SUM(gasto_cop), SUM(impresiones)) * 1000      AS cpm,
  SAFE_DIVIDE(SUM(clics), SUM(impresiones))                 AS ctr,
  SAFE_DIVIDE(SUM(gasto_cop), SUM(clics))                   AS cpc,
  SAFE_DIVIDE(SUM(gasto_cop), SUM(conversiones))            AS cpa,
  SAFE_DIVIDE(SUM(valor_conversion_cop), SUM(gasto_cop))    AS roas
FROM `mi-proyecto.social_demo.fact_pauta`
GROUP BY plataforma_ads, mes
ORDER BY plataforma_ads, mes;

-- B) ¿Cuántas sesiones de GA4 llegan por cada clic reportado por las plataformas? (por marca y mes)
WITH clics AS (
  SELECT marca, DATE_TRUNC(fecha, MONTH) AS mes, SUM(clics) AS clics_pauta
  FROM `mi-proyecto.social_demo.fact_pauta` GROUP BY marca, mes
),
clics_org AS (
  SELECT marca, DATE_TRUNC(fecha_publicacion, MONTH) AS mes, SUM(clics_enlace) AS clics_organico
  FROM `mi-proyecto.social_demo.fact_posts` GROUP BY marca, mes
),
ses AS (
  SELECT marca, DATE_TRUNC(fecha, MONTH) AS mes, SUM(sesiones) AS sesiones_redes
  FROM `mi-proyecto.social_demo.fact_ga4`
  WHERE medio IN ('social', 'paid_social')
  GROUP BY marca, mes
)
SELECT
  s.marca, s.mes, s.sesiones_redes,
  c.clics_pauta, o.clics_organico,
  SAFE_DIVIDE(s.sesiones_redes, c.clics_pauta + o.clics_organico) AS sesiones_por_clic
FROM ses s
JOIN clics c USING (marca, mes)
JOIN clics_org o USING (marca, mes)
ORDER BY s.marca, s.mes;
