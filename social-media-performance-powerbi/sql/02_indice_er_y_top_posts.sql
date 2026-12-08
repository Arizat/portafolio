-- Índice de rendimiento por publicación: ER del post / mediana de ER de su marca y plataforma.
-- 1,0 = en la mediana de la cuenta. Sirve para comparar sin mezclar redes distintas.

WITH er_post AS (
  SELECT
    post_id, marca, plataforma, formato, tema, objetivo, es_pauta, hito,
    fecha_publicacion, alcance,
    SAFE_DIVIDE(interacciones, alcance) AS er
  FROM `mi-proyecto.social_demo.fact_posts`
),
con_indice AS (
  SELECT
    *,
    PERCENTILE_CONT(er, 0.5) OVER (PARTITION BY marca, plataforma) AS er_mediana
  FROM er_post
)
SELECT
  *,
  SAFE_DIVIDE(er, er_mediana) AS indice_er,
  RANK() OVER (
    PARTITION BY marca, DATE_TRUNC(fecha_publicacion, MONTH)
    ORDER BY SAFE_DIVIDE(er, er_mediana) DESC
  ) AS ranking_mes
FROM con_indice
QUALIFY ranking_mes <= 3
ORDER BY marca, fecha_publicacion DESC, ranking_mes;
