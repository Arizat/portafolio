# Supuestos de la simulación

Los datos se generan con `src/generar_datos.py` y semilla fija (`SEED = 2026`), por lo que son reproducibles.
**Son ficticios: las relaciones entre variables son supuestos de diseño, no resultados del mundo real.**

## Marcas
Tres marcas inventadas, cada una con dos líneas de negocio y seguidores distintos por plataforma. Casa Verde tiene mayor peso de publicaciones de alcance (≈ 40 %) y menor captación de seguidores.

## Publicaciones
- Frecuencia de publicación por plataforma y un poco mayor durante hitos.
- El alcance depende de los seguidores, la plataforma, el formato, el hito y un componente aleatorio (con publicaciones virales ocasionales). La pauta multiplica el alcance.
- El ER depende de plataforma, formato, tema y objetivo. Las publicaciones con pauta tienen ER menor por tener un alcance más diluido.
- Retención de video: baja con la duración; los videos largos tienen un porcentaje visto menor.

## Seguidores
Crecimiento orgánico mensual por plataforma, más los seguidores ganados por las publicaciones, menos bajas diarias.

## Pauta
Campañas siempre activas (reconocimiento, tráfico, video, TikTok) y campañas de temporada (Navidad, Día de la Madre, Mundial, Amor y Amistad, Black Friday). CPM por plataforma, CTR y conversión por objetivo. Las campañas de reconocimiento tienen ROAS bajo a propósito.

## GA4
- Las sesiones desde redes se derivan de los clics de publicaciones y pauta: llega entre el 60 y 80 % como sesión.
- Otras fuentes (búsqueda orgánica, directo, correo, búsqueda pagada) siguen una base diaria con estacionalidad por hitos.
- Las conversiones de GA4 y de las plataformas de pauta no coinciden, como pasa por las distintas ventanas y modelos de atribución.

## Comentarios y reputación
Muestra de hasta 6 comentarios por publicación. Distribución base de sentimiento y tema, con una **crisis simulada de envíos en Casa Verde** del 10 al 31 de agosto de 2026.

## Metas
Se calculan a partir de la mediana mensual histórica de cada marca y plataforma (×1,05 para alcance, ×1,08 para seguidores, ×1,02 para ER). Son metas de demostración.

## Hitos
Calendario con fechas comerciales, temporadas y un evento mediático (Mundial 2026). El "impulso" es un factor de simulación.

## Reglas de decisión (`src/generar_decisiones.py`)
- No se decide con menos de 5 publicaciones por categoría.
- Seguidores por debajo del 90 % de la meta con más del 30 % de publicaciones de alcance → mover publicaciones a captación.
- Formato y línea de negocio: se compara el índice ER mediano de los últimos 3 meses.
- Publicación destacada: se indica si coincidió con un hito, sin afirmar que sea la causa.
- Reputación: alerta si el sentimiento negativo sube 5 puntos o más contra el mes anterior.
