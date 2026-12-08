# Diccionario de datos

Todos los CSV están en `data/`, con codificación UTF-8 y fechas `AAAA-MM-DD`. Montos en pesos colombianos (COP).

## fact_posts (una fila por publicación)
| Columna | Descripción |
|---|---|
| post_id | Identificador (prefijo de plataforma + número) |
| plataforma | Instagram, Facebook, TikTok, YouTube |
| marca, linea_negocio | Marca ficticia y su línea de negocio |
| fecha_publicacion, hora | Momento de publicación |
| formato | Reel, Carrusel, Imagen, Video, Enlace, Short, Video largo |
| tema | Educativo, Promoción, Producto, Entretenimiento, Coyuntura |
| objetivo | Alcance, Interacción, Seguidores, Tráfico |
| es_pauta | 1 si la publicación tuvo impulso pagado, 0 si fue orgánica |
| hito | Nombre del hito del calendario vigente ese día (vacío si no hay) |
| duracion_seg | Duración del video (0 si no es video) |
| impresiones, alcance | Veces mostrado y cuentas únicas |
| interacciones | me_gusta + comentarios + compartidos + guardados |
| vistas_video, tiempo_medio_visto_seg, pct_visto_promedio | Métricas de video |
| clics_enlace | Clics al enlace |
| seguidores_ganados | Seguidores atribuidos a la publicación |
| seguidores_al_publicar | Seguidores totales de la cuenta ese día (base del ER sobre seguidores) |

## fact_cuenta_dia
`fecha, plataforma, marca, seguidores_total, seguidores_nuevos, seguidores_perdidos, alcance_dia, impresiones_dia, interacciones_dia, vistas_video_dia, visitas_perfil`

## fact_pauta (campañas por día)
`fecha, plataforma_ads (Meta Ads, TikTok Ads, YouTube Ads), marca, campana, objetivo_campana (Reconocimiento, Tráfico, Conversión), gasto_cop, impresiones, alcance, clics, vistas_video, conversiones, valor_conversion_cop`

## fact_ga4 (por día, marca, fuente y medio)
`fecha, marca, fuente, medio (social, paid_social, organic, cpc, email, (none)), sesiones, usuarios, usuarios_nuevos, sesiones_con_interaccion, duracion_promedio_seg, eventos_clave, ingresos_cop`

## fact_comentarios (muestra de hasta 6 comentarios por publicación)
`comentario_id, post_id, fecha, plataforma, marca, sentimiento (Positivo, Neutro, Negativo), tema_comentario (Precio, Servicio, Producto, Promoción, Envío, Otro)`

## metas_kpi
`marca, plataforma, kpi (Alcance mensual, Seguidores nuevos mensuales, ER sobre alcance), meta`

## decisiones_mes (generada por `src/generar_decisiones.py`)
`marca, mes (AAAA-MM), tipo, hallazgo, evidencia, decision, como_medimos, prioridad (Alta, Media, Baja)`

## Dimensiones y calendario
- `dim_marca` (marca, sector), `dim_plataforma` (plataforma, tipo), `dim_plataforma_ads` (plataforma_ads).
- `dim_fecha`: calendario diario con año, mes (AAAA-MM), nombre del mes, semana ISO, día de la semana y fin de semana.
- `calendario_hitos`: hito, tipo, fecha_inicio, fecha_fin, impulso (factor usado en la simulación).

## Métricas calculadas (resumen)
- **ER sobre alcance** = interacciones / alcance. **ER sobre seguidores** = interacciones / seguidores al publicar.
- **Índice ER** = ER de la publicación / mediana de ER de su marca y plataforma.
- **Frecuencia** = impresiones / alcance. **CPM** = gasto / impresiones × 1000. **CTR** = clics / impresiones.
- **CPC**, **CPA** = gasto / clics, gasto / conversiones. **ROAS** = valor de conversión / gasto.
- **Tasa de interacción GA4** = sesiones con interacción / sesiones.
