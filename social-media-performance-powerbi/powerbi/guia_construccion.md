# Guía para construir el tablero en Power BI Desktop

Tiempo estimado: 2 a 4 horas. Si tienes poco tiempo, haz solo las páginas **1, 2 y 7** (marcadas con ⭐).

## Paso 1. Cargar los datos
1. Power BI Desktop → **Obtener datos → Texto o CSV**. Carga los archivos de la carpeta `data/` (codificación UTF-8, 65001):
   `fact_posts`, `fact_cuenta_dia`, `fact_pauta`, `fact_ga4`, `fact_comentarios`, `metas_kpi`, `decisiones_mes`,
   `dim_marca`, `dim_plataforma`, `dim_plataforma_ads`, `dim_fecha`, `calendario_hitos`.
2. Revisa tipos: fechas como **Fecha**, `hora` y conteos como **Número entero**, `pct_visto_promedio` y `er` como **Decimal**.
3. Pasa los nombres a un solo estilo y no cambies los nombres de columnas (las medidas DAX dependen de ellos).

## Paso 2. Modelo en estrella
Relaciones (uno a varios, filtro en una dirección):

| Desde (uno) | Hacia (varios) |
|---|---|
| `dim_fecha[fecha]` | `fact_posts[fecha_publicacion]`, `fact_cuenta_dia[fecha]`, `fact_pauta[fecha]`, `fact_ga4[fecha]`, `fact_comentarios[fecha]` |
| `dim_marca[marca]` | `fact_posts[marca]`, `fact_cuenta_dia[marca]`, `fact_pauta[marca]`, `fact_ga4[marca]`, `fact_comentarios[marca]`, `metas_kpi[marca]`, `decisiones_mes[marca]` |
| `dim_plataforma[plataforma]` | `fact_posts[plataforma]`, `fact_cuenta_dia[plataforma]`, `fact_comentarios[plataforma]`, `metas_kpi[plataforma]` |
| `dim_plataforma_ads[plataforma_ads]` | `fact_pauta[plataforma_ads]` |

- Marca `dim_fecha` como **tabla de fechas** (columna `fecha`).
- `calendario_hitos` no necesita relación: se usa para anotar fechas especiales o en una tabla de apoyo.
- Oculta las columnas de llave en las tablas de hechos para que el panel de campos quede limpio.

## Paso 3. Medidas y tema
1. Crea `_Medidas` y pega las medidas de [`medidas_dax.md`](medidas_dax.md).
2. Agrega las dos columnas calculadas (`er`, `indice_er`) a `fact_posts`.
3. **Vista → Temas → Examinar temas** → carga [`tema_portafolio.json`](tema_portafolio.json).

## Paso 4. Páginas
Segmentadores comunes (sincronizados): **Marca**, **Plataforma** y **Mes** (`dim_fecha[mes]`).

### ⭐ Página 1. Resumen ejecutivo
- Tarjetas: Alcance, ER sobre alcance, Seguidores netos, Gasto, ROAS (solo conversión), Sesiones, Índice de reputación, cada una con su variación contra el mes anterior.
- Matriz por marca con `Cumplimiento` de alcance, seguidores y ER y el color del semáforo (formato condicional).
- Línea de alcance por semana con las fechas de hito (columna `hito` de `fact_posts` o `calendario_hitos`).

### ⭐ Página 2. Redes sociales
- Matriz plataforma × marca: Alcance, Interacciones, ER sobre alcance, ER sobre seguidores, Seguidores nuevos, Cumplimiento.
- Línea de `Seguidores totales (cierre)` por plataforma.
- Barras: `Índice ER (mediana)` por formato.
- Mapa de calor (matriz): formato × tema con `Índice ER (mediana)`.

### Página 3. Contenido
- Tabla de las 10 mejores publicaciones (`post_id`, plataforma, formato, tema, objetivo, `indice_er`, alcance, hito). Filtro: Top N por `indice_er`.
- Barras 100 % apiladas: `% de posts por objetivo` por marca (¿cuánto del contenido busca alcance frente a seguidores?).
- Tarjetas: `% posts con pauta`, `% posts en hito`.

### Página 4. Pauta (medios)
- Tarjetas: Gasto, CPM, CTR pauta, CPC, CPA, ROAS (solo conversión).
- Tabla por campaña con todas las métricas de costo y el semáforo de ROAS.
- Columnas: Gasto por plataforma de ads y por mes.

### Página 5. Sitio web (GA4)
- Sesiones por `fuente / medio`, tasa de interacción y tasa de conversión web.
- Embudo: clics (redes + pauta) → sesiones desde redes → eventos clave.
- Tarjeta de reconciliación: `Sesiones por clic (reconciliación)`, con una nota que explique por qué no es 1.

### Página 6. Reputación
- Barras 100 % de sentimiento por mes y marca.
- Barras de temas negativos (`tema_comentario`).
- Línea de `% negativos` por marca: se ve el pico de **Casa Verde en agosto** (tema Envío).

### ⭐ Página 7. Decisiones del mes
- Tabla desde `decisiones_mes`: tipo, hallazgo, evidencia, decisión, cómo medimos y prioridad (color con `Color prioridad`).
- Segmentadores: mes y marca. Ordena por prioridad.
- Título sugerido: *"Qué hacer el próximo mes y por qué"*.

## Paso 5. Calidad y publicación
- Revisa que ninguna tarjeta muestre 0 o error con los filtros por defecto.
- Cada página debe decir **"Datos simulados, demostración"** en el pie.
- Guarda el archivo como `powerbi/Social_Performance_Demo.pbix`.
- Toma capturas de cada página (1920 × 1080) y guárdalas en `docs/capturas/`.
- Opcional: exporta a PDF (Archivo → Exportar) y súbelo a `docs/`.
- **Publicar en la web** es opcional. Como los datos son simulados, es seguro, pero requiere una cuenta de Power BI y la opción puede estar bloqueada por una cuenta corporativa. No uses una cuenta ni un entorno de tu empresa para este portafolio.

## Qué te preguntarán y qué responder
- *¿De dónde salen los datos?* De una simulación que replica la estructura de Supermetrics. Mostrar `src/generar_datos.py`.
- *¿Cómo se conectaría a datos reales?* Con Supermetrics → BigQuery (tablas como las de `sql/00_esquema_bigquery.sql`) y Power BI sobre BigQuery.
- *¿Qué decisiones salen del tablero?* La página 7 y `src/generar_decisiones.py`.
