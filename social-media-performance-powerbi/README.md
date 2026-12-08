# Social Media y Performance: del dato a la decisión (Power BI + SQL + BigQuery)

> **Datos 100 % simulados.** Las marcas, cifras y comentarios son ficticios. Este proyecto no contiene información de ningún cliente ni empleador.

Tablero que integra **Instagram, Facebook, TikTok, YouTube, pauta digital (Meta, TikTok y YouTube Ads) y Google Analytics 4**, y lo convierte en **decisiones concretas** para el equipo de contenido, estrategia y medios.

![Resumen ejecutivo](docs/capturas/01_resumen.png)
<!-- Agrega aquí las capturas del tablero una vez construido en Power BI -->

## Qué problema resuelve
Los equipos suelen mirar reportes hacia atrás: cuánto alcance hubo, cuántos likes. Este proyecto responde otra pregunta: **¿qué hacemos el próximo mes y por qué?**

Para cada marca y mes, el tablero entrega:
- Un **semáforo de cumplimiento** de metas (alcance, seguidores, ER).
- Un **índice de rendimiento** por publicación, comparado con la mediana de su propia cuenta.
- **Decisiones** con su evidencia y la forma de medir si funcionaron (hoja *Decisiones del mes*).

## Qué demuestra

| Habilidad | Dónde se ve |
|---|---|
| Integrar datos de Meta, TikTok, YouTube y GA4 | `data/` (estructura tipo Supermetrics) y el modelo en estrella |
| SQL y BigQuery | `sql/` (esquema particionado, ventanas, `UNNEST` sobre GA4) |
| Dashboards (Power BI) | `powerbi/` (medidas DAX, tema, guía de páginas) |
| Métricas de social media y paid media | alcance, ER (dos bases), frecuencia, CPM, CTR, CPC, CPA, ROAS |
| Insights y recomendaciones | `src/generar_decisiones.py` y página *Decisiones del mes* |
| Automatización | scripts reproducibles con semilla fija |

## Arquitectura (cómo sería con datos reales)

```
Instagram · Facebook · TikTok · YouTube · Meta/TikTok/YouTube Ads · GA4
                  │  (Supermetrics: conectores programados)
                  ▼
             BigQuery  ── tablas particionadas por fecha (sql/00_esquema_bigquery.sql)
                  │
                  ▼
        Power BI (modelo en estrella + medidas DAX)
                  │
                  ▼
     Decisiones del mes (reglas con muestra mínima) ──► equipos de contenido y medios
```

En este repositorio la capa de extracción se reemplaza por un **generador de datos simulados** con la misma estructura.

## Cómo reproducirlo

```bash
pip install -r requirements.txt
python src/generar_datos.py        # crea los CSV en data/
python src/generar_decisiones.py   # crea data/decisiones_mes.csv
```

Luego sigue [`powerbi/guia_construccion.md`](powerbi/guia_construccion.md) para armar el tablero.
Para usar BigQuery, ejecuta `sql/00_esquema_bigquery.sql`, carga los CSV y prueba las consultas `01` a `06`.

## Los datos

| Tabla | Contenido | Filas aprox. |
|---|---|---|
| `fact_posts` | Una fila por publicación, con formato, tema, objetivo, hito, alcance, interacciones, video y clics | 2.300 |
| `fact_cuenta_dia` | Seguidores, alcance e interacciones por día, plataforma y marca | 4.400 |
| `fact_pauta` | Campañas de pauta por día: gasto, impresiones, clics, conversiones | 4.700 |
| `fact_ga4` | Sesiones, interacción y eventos clave por fuente y medio | 11.000 |
| `fact_comentarios` | Comentarios clasificados por sentimiento y tema | 12.000 |
| `metas_kpi`, `dim_*`, `calendario_hitos` | Metas, dimensiones y fechas especiales | pocas |

Periodo: diciembre de 2025 a noviembre de 2026, tres marcas ficticias (Andina Café, Pulso Fit, Casa Verde).
Detalle en [`docs/diccionario_datos.md`](docs/diccionario_datos.md) y [`docs/supuestos.md`](docs/supuestos.md).

## Hallazgos sembrados (para que el análisis tenga qué mostrar)
- **Casa Verde** destina cerca del 40 % de sus publicaciones a alcance y sus seguidores quedan por debajo de la meta varios meses. La decisión propuesta es mover publicaciones a contenido de captación.
- **Crisis de reputación simulada** en agosto de 2026 (Casa Verde): sube el sentimiento negativo y el tema dominante es *Envío*.
- **Hitos mediáticos** (Mundial 2026, Día de la Madre, Black Friday) elevan el alcance. El análisis aclara que coincidir con un hito no prueba que lo causó.
- **Reconciliación**: las sesiones de GA4 son menos que los clics reportados por las plataformas, como ocurre en la práctica.
- **ROAS**: el total mezcla campañas de reconocimiento; se separa *ROAS (solo conversión)*.

## Decisiones de diseño
- **ER con dos bases**, sobre alcance y sobre seguidores, siempre rotuladas. Una sola cifra sin su base engaña.
- **Comparación contra la propia cuenta** (índice contra la mediana) y no entre redes en bruto.
- **Muestra mínima**: no se decide con menos de 5 publicaciones por categoría.
- **Separar pauta de orgánico** antes de atribuir un buen resultado al contenido.

## Limitaciones y siguientes pasos
- Los datos son simulados: las relaciones entre variables son supuestos, no evidencia del mundo real.
- Siguiente paso: conectar con datos reales vía Supermetrics a BigQuery y automatizar la carga y la validación con Python.
- Con 12 meses o más de historial real, sumar un pronóstico de rendimiento y un modelo de mezcla de medios.

## Autora
**Leydi Ariza** · Analista de Datos · [LinkedIn](https://www.linkedin.com/in/leydi-tamara-ariza-cabrejo-556a601a9/)
