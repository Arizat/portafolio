# Medidas y columnas DAX

Crea una tabla vacía llamada `_Medidas` (Inicio → Especificar datos → una columna vacía, cárgala) y guarda allí todas las medidas.
Los nombres de tablas y columnas son los de los CSV de `data/`.

## 1. Columnas calculadas (en `fact_posts`)

```dax
er = DIVIDE ( fact_posts[interacciones], fact_posts[alcance] )
```

```dax
indice_er =
DIVIDE (
    fact_posts[er],
    CALCULATE (
        MEDIAN ( fact_posts[er] ),
        ALLEXCEPT ( fact_posts, fact_posts[marca], fact_posts[plataforma] )
    )
)
```

> `indice_er` compara cada publicación con la mediana de su propia cuenta y plataforma (1,0 = en la mediana; 2,0 = el doble).
> Evita comparar redes distintas en bruto.

## 2. Redes sociales

```dax
Publicaciones = COUNTROWS ( fact_posts )
Alcance = SUM ( fact_posts[alcance] )
Impresiones = SUM ( fact_posts[impresiones] )
Interacciones = SUM ( fact_posts[interacciones] )
Vistas de video = SUM ( fact_posts[vistas_video] )
Clics en enlace = SUM ( fact_posts[clics_enlace] )

Frecuencia = DIVIDE ( [Impresiones], [Alcance] )

ER sobre alcance = DIVIDE ( [Interacciones], [Alcance] )

ER sobre seguidores (medio por post) =
AVERAGEX (
    fact_posts,
    DIVIDE ( fact_posts[interacciones], fact_posts[seguidores_al_publicar] )
)

Índice ER (mediana) = MEDIAN ( fact_posts[indice_er] )

% visto promedio (videos) =
CALCULATE ( AVERAGE ( fact_posts[pct_visto_promedio] ), fact_posts[duracion_seg] > 0 )

% posts con pauta =
DIVIDE ( CALCULATE ( [Publicaciones], fact_posts[es_pauta] = 1 ), [Publicaciones] )

% posts en hito =
DIVIDE (
    CALCULATE ( [Publicaciones], FILTER ( fact_posts, NOT ISBLANK ( fact_posts[hito] ) ) ),
    [Publicaciones]
)

% de posts por objetivo =
DIVIDE ( [Publicaciones], CALCULATE ( [Publicaciones], ALL ( fact_posts[objetivo] ) ) )
```

## 3. Comunidad (seguidores)

```dax
Seguidores nuevos = SUM ( fact_cuenta_dia[seguidores_nuevos] )
Seguidores perdidos = SUM ( fact_cuenta_dia[seguidores_perdidos] )
Seguidores netos = [Seguidores nuevos] - [Seguidores perdidos]

Seguidores totales (cierre) =
CALCULATE ( SUM ( fact_cuenta_dia[seguidores_total] ), LASTDATE ( dim_fecha[fecha] ) )

Crecimiento de seguidores % =
DIVIDE ( [Seguidores netos], [Seguidores totales (cierre)] - [Seguidores netos] )
```

## 4. Comparación con el mes anterior

```dax
Alcance mes anterior = CALCULATE ( [Alcance], DATEADD ( dim_fecha[fecha], -1, MONTH ) )
Var. alcance % = DIVIDE ( [Alcance] - [Alcance mes anterior], [Alcance mes anterior] )

ER mes anterior = CALCULATE ( [ER sobre alcance], DATEADD ( dim_fecha[fecha], -1, MONTH ) )
Var. ER (puntos) = [ER sobre alcance] - [ER mes anterior]

Seguidores netos mes anterior = CALCULATE ( [Seguidores netos], DATEADD ( dim_fecha[fecha], -1, MONTH ) )
Var. seguidores % = DIVIDE ( [Seguidores netos] - [Seguidores netos mes anterior], [Seguidores netos mes anterior] )
```

> Marca `dim_fecha` como tabla de fechas (Herramientas de tabla → Marcar como tabla de fechas, columna `fecha`).

## 5. Metas y semáforo

Relaciones necesarias: `dim_marca[marca]` → `metas_kpi[marca]` y `dim_plataforma[plataforma]` → `metas_kpi[plataforma]`.

```dax
Meses en el filtro = DISTINCTCOUNT ( dim_fecha[mes] )

Meta alcance =
CALCULATE ( SUM ( metas_kpi[meta] ), metas_kpi[kpi] = "Alcance mensual" ) * [Meses en el filtro]

Meta seguidores nuevos =
CALCULATE ( SUM ( metas_kpi[meta] ), metas_kpi[kpi] = "Seguidores nuevos mensuales" ) * [Meses en el filtro]

Meta ER =
CALCULATE ( AVERAGE ( metas_kpi[meta] ), metas_kpi[kpi] = "ER sobre alcance" )

Cumplimiento alcance = DIVIDE ( [Alcance], [Meta alcance] )
Cumplimiento seguidores = DIVIDE ( [Seguidores nuevos], [Meta seguidores nuevos] )
Cumplimiento ER = DIVIDE ( [ER sobre alcance], [Meta ER] )

Semáforo seguidores =
SWITCH ( TRUE (),
    [Cumplimiento seguidores] >= 1, "Verde",
    [Cumplimiento seguidores] >= 0.8, "Amarillo",
    "Rojo" )

Color semáforo seguidores =
SWITCH ( [Semáforo seguidores], "Verde", "#2E7D32", "Amarillo", "#F9A825", "#C62828" )
```

> Repite `Semáforo` y `Color semáforo` para alcance y ER. Úsalos en Formato condicional → Color de fuente / fondo → Valor de campo.

## 6. Pauta (medios)

Relación: `dim_plataforma_ads[plataforma_ads]` → `fact_pauta[plataforma_ads]` y `dim_marca[marca]` → `fact_pauta[marca]`.

```dax
Gasto = SUM ( fact_pauta[gasto_cop] )
Impresiones pauta = SUM ( fact_pauta[impresiones] )
Alcance pauta = SUM ( fact_pauta[alcance] )
Clics pauta = SUM ( fact_pauta[clics] )
Vistas pauta = SUM ( fact_pauta[vistas_video] )
Conversiones = SUM ( fact_pauta[conversiones] )
Valor de conversión = SUM ( fact_pauta[valor_conversion_cop] )

CPM = DIVIDE ( [Gasto], [Impresiones pauta] ) * 1000
CTR pauta = DIVIDE ( [Clics pauta], [Impresiones pauta] )
CPC = DIVIDE ( [Gasto], [Clics pauta] )
CPV = DIVIDE ( [Gasto], [Vistas pauta] )
CPA = DIVIDE ( [Gasto], [Conversiones] )
ROAS = DIVIDE ( [Valor de conversión], [Gasto] )

ROAS (solo conversión) =
CALCULATE ( [ROAS], fact_pauta[objetivo_campana] = "Conversión" )
```

> El ROAS total mezcla campañas de reconocimiento, que no buscan ventas directas. Para comparar, usa `ROAS (solo conversión)`.

## 7. Sitio web (GA4)

```dax
Sesiones = SUM ( fact_ga4[sesiones] )
Usuarios = SUM ( fact_ga4[usuarios] )
Sesiones con interacción = SUM ( fact_ga4[sesiones_con_interaccion] )
Tasa de interacción GA4 = DIVIDE ( [Sesiones con interacción], [Sesiones] )
Tasa de rebote = 1 - [Tasa de interacción GA4]
Eventos clave = SUM ( fact_ga4[eventos_clave] )
Ingresos web = SUM ( fact_ga4[ingresos_cop] )
Tasa de conversión web = DIVIDE ( [Eventos clave], [Sesiones] )

Sesiones desde redes =
CALCULATE ( [Sesiones], fact_ga4[medio] IN { "social", "paid_social" } )

Sesiones por clic (reconciliación) =
DIVIDE ( [Sesiones desde redes], [Clics en enlace] + [Clics pauta] )
```

> `Sesiones por clic` suele estar por debajo de 1: los clics de las plataformas incluyen clics que no cargan el sitio y GA4 aplica sus propias reglas. Úsalo a nivel de marca (GA4 no tiene plataforma).

## 8. Reputación

```dax
Comentarios = COUNTROWS ( fact_comentarios )
Comentarios negativos = CALCULATE ( [Comentarios], fact_comentarios[sentimiento] = "Negativo" )
Comentarios positivos = CALCULATE ( [Comentarios], fact_comentarios[sentimiento] = "Positivo" )
% negativos = DIVIDE ( [Comentarios negativos], [Comentarios] )
% positivos = DIVIDE ( [Comentarios positivos], [Comentarios] )
Índice de reputación = DIVIDE ( [Comentarios positivos] - [Comentarios negativos], [Comentarios] )

% negativos mes anterior = CALCULATE ( [% negativos], DATEADD ( dim_fecha[fecha], -1, MONTH ) )
Var. negativos (puntos) = [% negativos] - [% negativos mes anterior]
```

## 9. Decisiones del mes

`decisiones_mes` se carga tal cual desde el CSV (se genera con `python src/generar_decisiones.py`).
Relación: `dim_marca[marca]` → `decisiones_mes[marca]`. Segmentador por `mes` (texto AAAA-MM).

```dax
Color prioridad =
SWITCH ( SELECTEDVALUE ( decisiones_mes[prioridad] ), "Alta", "#C62828", "Media", "#F9A825", "#2E7D32" )
```
