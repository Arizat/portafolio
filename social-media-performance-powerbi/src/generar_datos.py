"""
Genera datos SIMULADOS con la estructura que se obtendria de Supermetrics
(Instagram, Facebook, TikTok, YouTube, plataformas de pauta y GA4).

Todas las marcas, cifras y comentarios son ficticios. Semilla fija: los mismos
datos se pueden reproducir con `python src/generar_datos.py`.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2026
rng = np.random.default_rng(SEED)

OUT = Path(__file__).resolve().parent.parent / "data"
OUT.mkdir(exist_ok=True)

START, END = pd.Timestamp("2025-12-01"), pd.Timestamp("2026-11-30")
DATES = pd.date_range(START, END, freq="D")

PLAT = ["Instagram", "Facebook", "TikTok", "YouTube"]
OBJ = ["Alcance", "Interacción", "Seguidores", "Tráfico"]
TEMAS = ["Educativo", "Promoción", "Producto", "Entretenimiento", "Coyuntura"]
TEMAS_P = [0.22, 0.22, 0.22, 0.24, 0.10]

# Marcas ficticias. "obj" = mezcla de objetivos de las publicaciones (Alcance, Interaccion, Seguidores, Trafico)
MARCAS = {
    "Andina Café": dict(sector="Alimentos y bebidas", lineas=["Cafetería", "Tienda en línea"],
                        seg={"Instagram": 85000, "Facebook": 60000, "TikTok": 40000, "YouTube": 12000},
                        aov=78000, sesiones=1200, escala=1.0, seg_mult=1.0, obj=[0.28, 0.34, 0.18, 0.20]),
    "Pulso Fit": dict(sector="Bienestar y deporte", lineas=["Gimnasios", "Nutrición"],
                      seg={"Instagram": 120000, "Facebook": 50000, "TikTok": 95000, "YouTube": 30000},
                      aov=145000, sesiones=1800, escala=1.4, seg_mult=0.9, obj=[0.25, 0.40, 0.15, 0.20]),
    # Casa Verde: 42 % de los posts buscan alcance y los seguidores crecen poco (hallazgo sembrado)
    "Casa Verde": dict(sector="Hogar y jardín", lineas=["Hogar", "Jardín"],
                       seg={"Instagram": 45000, "Facebook": 70000, "TikTok": 15000, "YouTube": 8000},
                       aov=210000, sesiones=700, escala=0.7, seg_mult=0.55, obj=[0.42, 0.30, 0.08, 0.20]),
}

FREQ = {"Instagram": 0.72, "Facebook": 0.55, "TikTok": 0.55, "YouTube": 0.16}
FORMATOS = {
    "Instagram": (["Reel", "Carrusel", "Imagen"], [0.40, 0.30, 0.30]),
    "Facebook": (["Video", "Imagen", "Enlace"], [0.30, 0.40, 0.30]),
    "TikTok": (["Video"], [1.0]),
    "YouTube": (["Short", "Video largo"], [0.60, 0.40]),
}
FMT_REACH = {("Instagram", "Reel"): 1.6, ("Instagram", "Carrusel"): 1.0, ("Instagram", "Imagen"): 0.7,
             ("Facebook", "Video"): 1.3, ("Facebook", "Imagen"): 0.8, ("Facebook", "Enlace"): 0.6,
             ("TikTok", "Video"): 1.0, ("YouTube", "Short"): 1.4, ("YouTube", "Video largo"): 0.8}
FMT_ER = {"Reel": 1.2, "Carrusel": 1.3, "Imagen": 0.8, "Video": 1.1, "Enlace": 0.6, "Short": 1.1, "Video largo": 0.9}
TEMA_ER = {"Entretenimiento": 1.3, "Educativo": 1.1, "Promoción": 0.8, "Producto": 0.9, "Coyuntura": 1.4}
REACH_RATE = {"Instagram": 0.10, "Facebook": 0.04, "TikTok": 0.35, "YouTube": 0.06}
ER_BASE = {"Instagram": 0.05, "Facebook": 0.025, "TikTok": 0.06, "YouTube": 0.04}
SPLIT = {"Instagram": [0.80, 0.06, 0.07, 0.07], "Facebook": [0.82, 0.07, 0.09, 0.02],
         "TikTok": [0.78, 0.05, 0.12, 0.05], "YouTube": [0.85, 0.10, 0.03, 0.02]}
CTR_LINK = {"Instagram": 0.004, "Facebook": 0.008, "TikTok": 0.005, "YouTube": 0.003}
GROWTH_M = {"Instagram": 0.008, "Facebook": 0.002, "TikTok": 0.015, "YouTube": 0.006}
FOLLOW_PLAT = {"Instagram": 1.0, "Facebook": 0.4, "TikTok": 1.4, "YouTube": 0.8}
OBJ_FOLLOW = {"Alcance": 0.7, "Interacción": 1.0, "Seguidores": 3.0, "Tráfico": 0.5}
VIDEO_FORMATS = {"Reel", "Video", "Short", "Video largo"}

# Hitos mediaticos / calendario (nombre, tipo, inicio, fin, impulso)
HITOS = [
    ("Navidad", "Temporada", "2025-12-01", "2025-12-25", 1.25),
    ("Reto de año nuevo", "Temporada", "2026-01-02", "2026-01-20", 1.15),
    ("San Valentín", "Fecha comercial", "2026-02-07", "2026-02-14", 1.10),
    ("Día de la Mujer", "Fecha comercial", "2026-03-05", "2026-03-08", 1.10),
    ("Semana Santa", "Temporada", "2026-03-29", "2026-04-05", 1.10),
    ("Día de la Madre", "Fecha comercial", "2026-05-01", "2026-05-10", 1.30),
    ("Día del Padre", "Fecha comercial", "2026-06-14", "2026-06-21", 1.15),
    ("Mundial 2026", "Evento mediático", "2026-06-11", "2026-07-19", 1.35),
    ("Amor y Amistad", "Fecha comercial", "2026-09-10", "2026-09-19", 1.20),
    ("Halloween", "Fecha comercial", "2026-10-25", "2026-10-31", 1.10),
    ("Black Friday y Cyber Monday", "Fecha comercial", "2026-11-20", "2026-11-30", 1.40),
]
HITOS = [(n, t, pd.Timestamp(a), pd.Timestamp(b), m) for n, t, a, b, m in HITOS]


def hito_de(fecha):
    mejor = ("", 1.0)
    for n, _, a, b, m in HITOS:
        if a <= fecha <= b and m > mejor[1]:
            mejor = (n, m)
    return mejor


def ln(sigma, size=None):
    return rng.lognormal(0, sigma, size)


# ----------------------------------------------------------------- publicaciones
rows = []
contador = 0
for marca, cfg in MARCAS.items():
    for plat in PLAT:
        fmts, fp = FORMATOS[plat]
        for fecha in DATES:
            # un poco mas de publicaciones en fechas de hito
            hito, boost = hito_de(fecha)
            p = min(FREQ[plat] * (1.15 if hito else 1.0), 0.95)
            if rng.random() > p:
                continue
            contador += 1
            fmt = rng.choice(fmts, p=fp)
            objetivo = rng.choice(OBJ, p=cfg["obj"])
            if hito and rng.random() < 0.35:
                tema = "Coyuntura"
            else:
                tema = rng.choice(TEMAS, p=TEMAS_P)
            linea = rng.choice(cfg["lineas"])
            p_paid = 0.15 + 0.25 * (objetivo == "Tráfico") + 0.10 * (tema == "Promoción") + 0.10 * bool(hito)
            if plat == "YouTube":
                p_paid *= 0.5
            es_pauta = bool(rng.random() < min(p_paid, 0.7))

            meses = (fecha - START).days / 30
            seg_est = cfg["seg"][plat] * (1 + GROWTH_M[plat] * meses)
            alcance = seg_est * REACH_RATE[plat] * FMT_REACH[(plat, fmt)] * boost * ln(0.55)
            alcance *= {"Alcance": 1.15, "Interacción": 0.95, "Seguidores": 1.0, "Tráfico": 0.9}[objetivo]
            if rng.random() < 0.02:  # viral
                alcance *= rng.uniform(3, 8)
            if es_pauta:
                alcance *= rng.uniform(2.2, 4.0)
            alcance = max(int(alcance), 50)
            impresiones = int(alcance * (rng.uniform(1.6, 2.8) if es_pauta else rng.uniform(1.05, 1.5)))

            er = ER_BASE[plat] * FMT_ER[fmt] * TEMA_ER[tema] * (1.15 if objetivo == "Interacción" else 1.0)
            er *= 0.7 if es_pauta else 1.0
            inter = max(int(alcance * er * ln(0.25)), 1)
            likes, coms, shares, saves = rng.multinomial(inter, SPLIT[plat])

            if fmt in VIDEO_FORMATS:
                dur = {"Reel": rng.uniform(8, 45), "Video": rng.uniform(15, 90), "Short": rng.uniform(15, 59),
                       "Video largo": rng.uniform(240, 900)}.get(fmt) if plat != "TikTok" else rng.uniform(10, 60)
                if dur >= 240:
                    pct = float(np.clip(rng.normal(0.32, 0.06), 0.12, 0.55))
                else:
                    pct = float(np.clip(0.62 * np.exp(-dur / 55) + rng.normal(0, 0.04), 0.04, 0.9))
                vistas = int(alcance * rng.uniform(0.9, 1.4))
                dur, pct = round(float(dur)), round(pct, 4)
                tmedio = round(dur * pct, 1)
            else:
                dur, pct, vistas, tmedio = 0, 0.0, 0, 0.0

            ctr = CTR_LINK[plat] * (2.5 if objetivo == "Tráfico" else 1.0) * (1.4 if es_pauta else 1.0) * ln(0.3)
            clics = int(impresiones * ctr)
            seg_gan = int(alcance * 0.0012 * OBJ_FOLLOW[objetivo] * cfg["seg_mult"] * FOLLOW_PLAT[plat] * ln(0.4))

            rows.append(dict(
                post_id=f"{plat[:2].upper()}{contador:05d}", plataforma=plat, marca=marca, linea_negocio=linea,
                fecha_publicacion=fecha.date(), hora=int(rng.choice(range(8, 22))), formato=fmt, tema=tema,
                objetivo=objetivo, es_pauta=int(es_pauta), hito=hito, duracion_seg=dur,
                impresiones=impresiones, alcance=alcance, interacciones=int(inter), me_gusta=int(likes),
                comentarios=int(coms), compartidos=int(shares), guardados=int(saves),
                vistas_video=vistas, tiempo_medio_visto_seg=tmedio, pct_visto_promedio=pct,
                clics_enlace=clics, seguidores_ganados=seg_gan))

posts = pd.DataFrame(rows)

# ------------------------------------------------------------- cuenta por dia
cuenta_rows = []
for marca, cfg in MARCAS.items():
    for plat in PLAT:
        sub = posts[(posts.marca == marca) & (posts.plataforma == plat)]
        agg = sub.groupby("fecha_publicacion").agg(
            a=("alcance", "sum"), i=("impresiones", "sum"), x=("interacciones", "sum"),
            v=("vistas_video", "sum"), s=("seguidores_ganados", "sum"))
        seg = float(cfg["seg"][plat])
        for fecha in DATES:
            d = fecha.date()
            a = agg.a.get(d, 0); i_ = agg.i.get(d, 0); x = agg.x.get(d, 0); v = agg.v.get(d, 0); s = agg.s.get(d, 0)
            organico = seg * GROWTH_M[plat] / 30 * ln(0.5) * cfg["seg_mult"]
            nuevos = int(s + organico)
            perdidos = int(seg * 0.0002 * ln(0.4))
            seg = seg + nuevos - perdidos
            alc_dia = int(a + seg * 0.012 * ln(0.3))
            cuenta_rows.append(dict(
                fecha=d, plataforma=plat, marca=marca, seguidores_total=int(seg), seguidores_nuevos=nuevos,
                seguidores_perdidos=perdidos, alcance_dia=alc_dia, impresiones_dia=int(max(i_, alc_dia) * 1.1),
                interacciones_dia=int(x + seg * 0.0005 * ln(0.4)), vistas_video_dia=int(v),
                visitas_perfil=int(alc_dia * 0.02 * ln(0.3))))
cuenta = pd.DataFrame(cuenta_rows)

posts = posts.merge(
    cuenta[["fecha", "plataforma", "marca", "seguidores_total"]].rename(
        columns={"fecha": "fecha_publicacion", "seguidores_total": "seguidores_al_publicar"}),
    on=["fecha_publicacion", "plataforma", "marca"], how="left")

# ------------------------------------------------------------------- pauta
CAMPS = lambda k: [
    ("Always on Reconocimiento", "Meta Ads", "Reconocimiento", "2025-12-01", "2026-11-30", 180000 * k),
    ("Tráfico Web", "Meta Ads", "Tráfico", "2025-12-01", "2026-11-30", 120000 * k),
    ("Video Awareness", "YouTube Ads", "Reconocimiento", "2025-12-01", "2026-11-30", 90000 * k),
    ("TikTok Spark", "TikTok Ads", "Reconocimiento", "2025-12-01", "2026-11-30", 110000 * k),
    ("Navidad Conversión", "Meta Ads", "Conversión", "2025-12-01", "2025-12-24", 300000 * k),
    ("Día de la Madre", "Meta Ads", "Conversión", "2026-05-01", "2026-05-10", 350000 * k),
    ("Mundial Tráfico", "TikTok Ads", "Tráfico", "2026-06-11", "2026-07-19", 200000 * k),
    ("Amor y Amistad", "Meta Ads", "Conversión", "2026-09-10", "2026-09-19", 250000 * k),
    ("Black Friday", "Meta Ads", "Conversión", "2026-11-20", "2026-11-30", 500000 * k),
]
CPM = {"Meta Ads": 13000, "TikTok Ads": 9500, "YouTube Ads": 16000}
CTR_OBJ = {"Reconocimiento": 0.004, "Tráfico": 0.011, "Conversión": 0.009}
CR_OBJ = {"Conversión": 0.060, "Tráfico": 0.020, "Reconocimiento": 0.006}

pauta_rows = []
for marca, cfg in MARCAS.items():
    for nombre, plat_ads, obj, a, b, presup in CAMPS(cfg["escala"]):
        for fecha in pd.date_range(a, b):
            gasto = presup * ln(0.15) * (1.1 if fecha.weekday() >= 5 else 1.0)
            imp = gasto / (CPM[plat_ads] * ln(0.1)) * 1000
            alc = imp / rng.uniform(1.3, 2.2)
            ctr = CTR_OBJ[obj] * (0.8 if plat_ads == "TikTok Ads" else 1.0) * ln(0.15)
            clics = imp * ctr
            vistas = imp * (0.25 if (plat_ads != "Meta Ads" or obj == "Reconocimiento") else 0.10)
            cr = CR_OBJ[obj] * (0.75 if plat_ads == "TikTok Ads" else 1.0) * ln(0.2)
            conv = clics * cr
            valor = conv * cfg["aov"] * ln(0.15)
            pauta_rows.append(dict(
                fecha=fecha.date(), plataforma_ads=plat_ads, marca=marca, campana=f"{nombre} - {marca}",
                objetivo_campana=obj, gasto_cop=int(gasto), impresiones=int(imp), alcance=int(alc),
                clics=int(clics), vistas_video=int(vistas), conversiones=int(conv), valor_conversion_cop=int(valor)))
pauta = pd.DataFrame(pauta_rows)

# --------------------------------------------------------------------- GA4
def clics_dia(df, plat):
    return df[df.plataforma == plat].groupby(["marca", "fecha_publicacion"]).clics_enlace.sum()

ADS_A_ORIGEN = {"Meta Ads": [("instagram", 0.6), ("facebook", 0.4)], "TikTok Ads": [("tiktok", 1.0)],
                "YouTube Ads": [("youtube", 1.0)]}
INT_RATE = {"social": 0.72, "paid_social": 0.50, "organic": 0.70, "(none)": 0.68, "email": 0.70, "cpc": 0.60}
CV_RATE = {"social": 0.008, "paid_social": 0.012, "organic": 0.018, "(none)": 0.020, "email": 0.030, "cpc": 0.020}

pauta_clics = pauta.groupby(["marca", "fecha", "plataforma_ads"]).clics.sum()
ga4_rows = []
for marca, cfg in MARCAS.items():
    for fecha in DATES:
        d = fecha.date()
        _, boost = hito_de(fecha)
        dow = 0.85 if fecha.weekday() >= 5 else 1.0
        base = cfg["sesiones"] * dow * boost
        fuentes = []
        # redes organicas (derivadas de los clics de las publicaciones, ~70 % llega como sesion)
        for plat in PLAT:
            c = clics_dia(posts[posts.marca == marca], plat).get((marca, d), 0)
            fuentes.append((plat.lower(), "social", c * rng.uniform(0.62, 0.80)))
        # pauta
        for ads, reparto in ADS_A_ORIGEN.items():
            c = pauta_clics.get((marca, d, ads), 0)
            for origen, share in reparto:
                fuentes.append((origen, "paid_social", c * share * rng.uniform(0.60, 0.80)))
        fuentes += [("google", "organic", base * 0.35 * ln(0.12)), ("(direct)", "(none)", base * 0.25 * ln(0.12)),
                    ("newsletter", "email", base * 0.06 * ln(0.2)), ("google", "cpc", base * 0.12 * ln(0.15))]
        for fuente, medio, ses in fuentes:
            ses = int(ses)
            if ses <= 0:
                continue
            clave = medio
            ir = INT_RATE[clave] * (0.85 if fuente == "tiktok" else 1.0) * ln(0.05)
            ir = min(ir, 0.95)
            con_int = int(ses * ir)
            ev = int(con_int * CV_RATE[clave] * ln(0.2))
            ga4_rows.append(dict(
                fecha=d, marca=marca, fuente=fuente, medio=medio, sesiones=ses, usuarios=int(ses * 0.82),
                usuarios_nuevos=int(ses * 0.45), sesiones_con_interaccion=con_int,
                duracion_promedio_seg=int(rng.normal(95, 20) * (0.8 if fuente == "tiktok" else 1.0)),
                eventos_clave=ev, ingresos_cop=int(ev * cfg["aov"] * ln(0.15))))
ga4 = pd.DataFrame(ga4_rows)

# -------------------------------------------------------------- comentarios
SENT = ["Positivo", "Neutro", "Negativo"]
TEMA_C = ["Precio", "Servicio", "Producto", "Promoción", "Envío", "Otro"]
com_rows = []
cid = 0
for _, r in posts.iterrows():
    n = min(int(r.comentarios), 6)
    for _ in range(n):
        cid += 1
        p_sent = [0.55, 0.30, 0.15]
        p_tema = [0.18, 0.15, 0.25, 0.17, 0.10, 0.15]
        f = pd.Timestamp(r.fecha_publicacion)
        if r.marca == "Casa Verde" and pd.Timestamp("2026-08-10") <= f <= pd.Timestamp("2026-08-31"):
            p_tema = [0.08, 0.12, 0.10, 0.07, 0.55, 0.08]  # crisis simulada de envios
            p_sent = [0.25, 0.25, 0.50]
        tema_c = rng.choice(TEMA_C, p=p_tema)
        sent = rng.choice(SENT, p=p_sent)
        com_rows.append(dict(comentario_id=f"C{cid:06d}", post_id=r.post_id, fecha=r.fecha_publicacion,
                             plataforma=r.plataforma, marca=r.marca, sentimiento=sent, tema_comentario=tema_c))
comentarios = pd.DataFrame(com_rows)

# -------------------------------------------------------------------- metas
mes = lambda s: pd.to_datetime(s).dt.to_period("M")
cuenta["mes"] = mes(cuenta.fecha)
posts["mes"] = mes(posts.fecha_publicacion)
m_alc = cuenta.groupby(["marca", "plataforma", "mes"]).alcance_dia.sum().groupby(["marca", "plataforma"]).median()
m_seg = cuenta.groupby(["marca", "plataforma", "mes"]).seguidores_nuevos.sum().groupby(["marca", "plataforma"]).median()
m_er = posts.groupby(["marca", "plataforma", "mes"]).apply(
    lambda g: g.interacciones.sum() / g.alcance.sum()).groupby(["marca", "plataforma"]).median()
metas = []
for (marca, plat), v in m_alc.items():
    metas.append(dict(marca=marca, plataforma=plat, kpi="Alcance mensual", meta=int(v * 1.05)))
    metas.append(dict(marca=marca, plataforma=plat, kpi="Seguidores nuevos mensuales", meta=int(m_seg[(marca, plat)] * 1.08)))
    metas.append(dict(marca=marca, plataforma=plat, kpi="ER sobre alcance", meta=round(float(m_er[(marca, plat)]) * 1.02, 4)))
metas = pd.DataFrame(metas)

# ------------------------------------------------------------- dimensiones
dim_marca = pd.DataFrame([dict(marca=m, sector=c["sector"]) for m, c in MARCAS.items()])
dim_plataforma = pd.DataFrame(dict(plataforma=PLAT, tipo=["Red social"] * 4))
dim_plataforma_ads = pd.DataFrame(dict(plataforma_ads=["Meta Ads", "TikTok Ads", "YouTube Ads"]))
dim_fecha = pd.DataFrame(dict(fecha=DATES.date))
dim_fecha["anio"] = DATES.year
dim_fecha["mes_num"] = DATES.month
dim_fecha["mes"] = DATES.strftime("%Y-%m")
dim_fecha["nombre_mes"] = DATES.month.map({1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr", 5: "May", 6: "Jun", 7: "Jul",
                                           8: "Ago", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic"})
dim_fecha["semana_iso"] = DATES.isocalendar().week.values
dim_fecha["dia_semana"] = DATES.day_of_week + 1
dim_fecha["es_fin_de_semana"] = (DATES.day_of_week >= 5).astype(int)
calendario = pd.DataFrame([dict(hito=n, tipo=t, fecha_inicio=a.date(), fecha_fin=b.date(), impulso=m)
                           for n, t, a, b, m in HITOS])

# ------------------------------------------------------------------ guardar
posts = posts.drop(columns=["mes"]); cuenta = cuenta.drop(columns=["mes"])
archivos = {"fact_posts": posts, "fact_cuenta_dia": cuenta, "fact_pauta": pauta, "fact_ga4": ga4,
            "fact_comentarios": comentarios, "metas_kpi": metas, "dim_marca": dim_marca,
            "dim_plataforma": dim_plataforma, "dim_plataforma_ads": dim_plataforma_ads,
            "dim_fecha": dim_fecha, "calendario_hitos": calendario}
for nombre, df in archivos.items():
    df.to_csv(OUT / f"{nombre}.csv", index=False, encoding="utf-8-sig")
    print(f"{nombre:18s} {len(df):>7,d} filas")
