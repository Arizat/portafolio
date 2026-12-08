-- Reputación: sentimiento por marca y mes, y variación del % negativo contra el mes anterior.

WITH mensual AS (
  SELECT
    marca,
    DATE_TRUNC(fecha, MONTH)                      AS mes,
    COUNT(*)                                      AS comentarios,
    COUNTIF(sentimiento = 'Negativo')             AS negativos,
    COUNTIF(sentimiento = 'Positivo')             AS positivos
  FROM `mi-proyecto.social_demo.fact_comentarios`
  GROUP BY marca, mes
)
SELECT
  marca, mes, comentarios,
  SAFE_DIVIDE(negativos, comentarios)                               AS pct_negativos,
  SAFE_DIVIDE(positivos - negativos, comentarios)                   AS indice_reputacion,
  SAFE_DIVIDE(negativos, comentarios)
    - LAG(SAFE_DIVIDE(negativos, comentarios)) OVER (PARTITION BY marca ORDER BY mes)
                                                                    AS var_pct_negativos
FROM mensual
ORDER BY marca, mes;

-- Tema más frecuente entre los comentarios negativos
SELECT
  marca, DATE_TRUNC(fecha, MONTH) AS mes, tema_comentario, COUNT(*) AS negativos
FROM `mi-proyecto.social_demo.fact_comentarios`
WHERE sentimiento = 'Negativo'
GROUP BY marca, mes, tema_comentario
QUALIFY ROW_NUMBER() OVER (PARTITION BY marca, mes ORDER BY COUNT(*) DESC) = 1
ORDER BY marca, mes;
