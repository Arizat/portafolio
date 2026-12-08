-- Semáforo de cumplimiento de metas por marca y mes (alcance y seguidores nuevos).
-- Verde >= 100 %, amarillo 80-99 %, rojo < 80 %.

WITH real_mes AS (
  SELECT
    marca,
    DATE_TRUNC(fecha, MONTH) AS mes,
    SUM(alcance_dia)         AS alcance,
    SUM(seguidores_nuevos)   AS seguidores_nuevos
  FROM `mi-proyecto.social_demo.fact_cuenta_dia`
  GROUP BY marca, mes
),
meta_marca AS (
  SELECT
    marca,
    SUM(IF(kpi = 'Alcance mensual', meta, 0))               AS meta_alcance,
    SUM(IF(kpi = 'Seguidores nuevos mensuales', meta, 0))   AS meta_seguidores
  FROM `mi-proyecto.social_demo.metas_kpi`
  GROUP BY marca
),
calc AS (
  SELECT
    r.marca, r.mes, r.alcance, m.meta_alcance, r.seguidores_nuevos, m.meta_seguidores,
    SAFE_DIVIDE(r.alcance, m.meta_alcance)                 AS cumpl_alcance,
    SAFE_DIVIDE(r.seguidores_nuevos, m.meta_seguidores)    AS cumpl_seguidores
  FROM real_mes r
  JOIN meta_marca m USING (marca)
)
SELECT
  *,
  CASE WHEN cumpl_alcance >= 1 THEN 'Verde' WHEN cumpl_alcance >= 0.8 THEN 'Amarillo' ELSE 'Rojo' END
    AS semaforo_alcance,
  CASE WHEN cumpl_seguidores >= 1 THEN 'Verde' WHEN cumpl_seguidores >= 0.8 THEN 'Amarillo' ELSE 'Rojo' END
    AS semaforo_seguidores
FROM calc
ORDER BY marca, mes;
