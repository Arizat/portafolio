"""
Convierte los datos de cada mes en DECISIONES concretas:
hallazgo -> evidencia -> decision -> como medimos.

Uso:
    python src/generar_decisiones.py            # todos los meses con mes anterior disponible
    python src/generar_decisiones.py 2026-08    # un solo mes

Escribe data/decisiones_mes.csv, que se carga en la pagina "Decisiones del mes" de Power BI
(con un segmentador por mes y por marca).
"""
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
MIN_POSTS = 5  # no se decide con menos publicaciones que esto

posts = pd.read_csv(DATA / "fact_posts.csv", parse_dates=["fecha_publicacion"])
cuenta = pd.read_csv(DATA / "fact_cuenta_dia.csv", parse_dates=["fecha"])
metas = pd.read_csv(DATA / "metas_kpi.csv")
com = pd.read_csv(DATA / "fact_comentarios.csv", parse_dates=["fecha"])

posts["mes"] = posts.fecha_publicacion.dt.strftime("%Y-%m")
cuenta["mes"] = cuenta.fecha.dt.strftime("%Y-%m")
com["mes"] = com.fecha.dt.strftime("%Y-%m")

# Indice de rendimiento: ER del post / mediana de ER de su plataforma (se compara contra la propia cuenta)
posts["er"] = posts.interacciones / posts.alcance
posts["indice_er"] = posts.er / posts.groupby(["marca", "plataforma"]).er.transform("median")

MESES = sorted(posts.mes.unique())
filas = []


def analizar(mes):
    mes_prev = (pd.Period(mes) - 1).strftime("%Y-%m")
    meses3 = [m for m in MESES if m <= mes][-3:]

    def agregar(marca, tipo, hallazgo, evidencia, decision, medicion, prioridad):
        filas.append(dict(marca=marca, mes=mes, tipo=tipo, hallazgo=hallazgo, evidencia=evidencia,
                          decision=decision, como_medimos=medicion, prioridad=prioridad))

    for marca in sorted(posts.marca.unique()):
        pm = posts[(posts.marca == marca) & (posts.mes == mes)]
        if pm.empty:
            continue

        # 1) Mezcla de objetivos frente al cumplimiento de seguidores
        share_alc = (pm.objetivo == "Alcance").mean()
        meta_seg = metas[(metas.marca == marca) & (metas.kpi == "Seguidores nuevos mensuales")].meta.sum()
        seg = cuenta[(cuenta.marca == marca) & (cuenta.mes == mes)].seguidores_nuevos.sum()
        cumpl = seg / meta_seg if meta_seg else float("nan")
        if cumpl < 0.90 and share_alc > 0.30:
            mover = max(int(round(len(pm) * (share_alc - 0.25))), 1)
            agregar(marca, "Mezcla de objetivos",
                    f"El {share_alc:.0%} de las publicaciones buscó alcance y los seguidores van en rojo",
                    f"{len(pm)} posts; seguidores nuevos {seg:,.0f} frente a meta {meta_seg:,.0f} ({cumpl:.0%})",
                    f"Mover {mover} publicaciones de alcance a contenido que capte seguidores el mes siguiente",
                    "Cumplimiento de seguidores nuevos a 30 días", "Alta")
        elif cumpl < 0.90:
            agregar(marca, "Mezcla de objetivos", "Los seguidores nuevos quedaron por debajo de la meta",
                    f"Seguidores nuevos {seg:,.0f} frente a meta {meta_seg:,.0f} ({cumpl:.0%}); "
                    f"solo el {share_alc:.0%} de los posts buscó alcance",
                    "Revisar el contenido de captación (formato y llamado a seguir) antes de cambiar la mezcla",
                    "Cumplimiento de seguidores nuevos a 30 días", "Media")
        elif cumpl >= 1.0:
            agregar(marca, "Mezcla de objetivos", "La meta de seguidores se cumplió",
                    f"Seguidores nuevos {seg:,.0f} frente a meta {meta_seg:,.0f} ({cumpl:.0%})",
                    "Mantener la mezcla actual y probar subir el peso de interacción o tráfico",
                    "Cumplimiento de seguidores y de interacción", "Baja")

        # 2) Formato con mejor rendimiento (ultimos 3 meses, con minimo de muestra)
        p3 = posts[(posts.marca == marca) & posts.mes.isin(meses3)]
        f = p3.groupby("formato").agg(n=("post_id", "size"), idx=("indice_er", "median")).query("n >= @MIN_POSTS")
        if len(f) > 1:
            mejor, peor = f.idx.idxmax(), f.idx.idxmin()
            agregar(marca, "Formato",
                    f"{mejor} rinde por encima de la mediana de la cuenta; {peor} rinde por debajo",
                    f"Índice ER (3 meses): {mejor} {f.idx[mejor]:.2f} ({int(f.n[mejor])} posts), "
                    f"{peor} {f.idx[peor]:.2f} ({int(f.n[peor])} posts)",
                    f"Subir el peso de {mejor} y revisar el enfoque de {peor}",
                    "Índice ER por formato el mes siguiente", "Media")

        # 3) Publicacion destacada y coincidencia con un hito
        top = pm.sort_values("indice_er", ascending=False).iloc[0]
        hay_hito = isinstance(top.hito, str) and top.hito != ""
        causa = f"Coincidió con {top.hito}" if hay_hito else "No coincidió con un hito del calendario"
        dec = ("Anticipar contenido para el próximo hito similar y programarlo 1 a 2 semanas antes" if hay_hito
               else f"Replicar el tema ({top.tema}) y el formato ({top.formato}) con una variación")
        agregar(marca, "Publicación destacada",
                f"La mejor publicación fue {top.plataforma} / {top.formato} / {top.tema} "
                f"({'con pauta' if top.es_pauta else 'orgánica'})",
                f"{top.indice_er:.1f} veces la mediana de su plataforma; alcance {top.alcance:,.0f}. {causa}. "
                "Coincidir con un hito no prueba que lo causó",
                dec, "Índice ER de publicaciones similares el mes siguiente", "Media")

        # 4) Linea de negocio con mejores resultados
        pl = pm.groupby("linea_negocio").agg(n=("post_id", "size"), idx=("indice_er", "median")).query("n >= @MIN_POSTS")
        if len(pl) > 1:
            mejor_l, peor_l = pl.idx.idxmax(), pl.idx.idxmin()
            agregar(marca, "Línea de negocio", f"La línea {mejor_l} rinde más que {peor_l}",
                    f"Índice ER {pl.idx[mejor_l]:.2f} ({int(pl.n[mejor_l])} posts) frente a "
                    f"{pl.idx[peor_l]:.2f} ({int(pl.n[peor_l])} posts)",
                    f"Dar más espacio a {mejor_l} y revisar el contenido de {peor_l}",
                    "Índice ER por línea el mes siguiente", "Baja")

        # 5) Reputacion: sentimiento negativo frente al mes anterior
        c_act = com[(com.marca == marca) & (com.mes == mes)]
        c_prev = com[(com.marca == marca) & (com.mes == mes_prev)]
        if len(c_act) >= 30 and len(c_prev) >= 30:
            neg, neg_p = (c_act.sentimiento == "Negativo").mean(), (c_prev.sentimiento == "Negativo").mean()
            if neg - neg_p >= 0.05:
                tema = c_act[c_act.sentimiento == "Negativo"].tema_comentario.value_counts().idxmax()
                agregar(marca, "Reputación", f"Subió el sentimiento negativo (+{(neg - neg_p) * 100:.0f} puntos)",
                        f"{neg:.0%} frente a {neg_p:.0%} del mes anterior; tema más frecuente: {tema}",
                        f"Revisar con el cliente el tema {tema}; preparar respuestas y contenido aclaratorio",
                        "% de comentarios negativos a 30 días", "Alta")


objetivo = [sys.argv[1]] if len(sys.argv) > 1 else MESES[1:]
for m in objetivo:
    analizar(m)

out = pd.DataFrame(filas)
orden = {"Alta": 0, "Media": 1, "Baja": 2}
out["_o"] = out.prioridad.map(orden)
out = out.sort_values(["mes", "marca", "_o"]).drop(columns="_o")
out.to_csv(DATA / "decisiones_mes.csv", index=False, encoding="utf-8-sig")
print(f"{len(out)} decisiones en {out.mes.nunique()} meses -> {DATA / 'decisiones_mes.csv'}")
print(out.groupby(["tipo", "prioridad"]).size().to_string())
