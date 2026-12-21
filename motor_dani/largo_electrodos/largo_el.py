"""Largo «Electrodos explicados» en formato pizarra (21/12).
Voz aprobada: /home/claude/largo/vozp/<plano>.wav, tiempos por palabra en words.json.
Uso: python3 largo_pizarra.py times | hoja | at sid frac.. | render a b tag | events"""
import sys, os, math, json, subprocess
sys.path.insert(0, "/home/claude/video/v7"); sys.path.insert(1, "/home/claude/largo")
import numpy as np, soundfile as sf
_cwd = os.getcwd()
import largo as V1                      # panel() con los planos verticales (cortes y POV)
os.chdir(_cwd)
import largo_lib as LL
from largo_lib import (skia, P, R, col, clamp, eo, eio, lerp, font, text, rrect, glow, pop, ORANGE, WHITE, GREEN, RED, CHALK,
                       Cam, with_cam, actor, chalk_path, chalk_text, chalk_arrow, chalk_check, chalk_fill, chalk_rect, FLOOR, word_t, INK)
import escenas_largo as EL
import dani_lib as DL
import world as Wd
from series import make_grain

FPS = 30; LW, LH = 1920, 1080
L = "/home/claude/largo_el/"
WORDS = json.load(open(L + "words.json"))
LEAD = EL.LEAD
YEL, BLU, RED_C, GRN_C = (250, 210, 140), (150, 205, 255), (255, 140, 130), (150, 235, 160)

ORDER = ["hook", "leer", "celulosicos", "seis_mil_trece", "siete_mil_dieciocho", "humedad", "inox", "error_inox", "diametro", "regla_chapa", "ajuste", "matriz", "cierre"]
TAIL = {"cierre": 1.6, "hook": .6, "humedad": .6}
SC = []; _T = 0.0
for sid in ORDER:
    d = LEAD + sf.info(f"{L}vozp/{sid}.wav").duration + TAIL.get(sid, .5); d = round(d * FPS) / FPS
    SC.append(dict(id=sid, t0=_T, dur=d)); _T += d
TOTAL = _T

ENV = {}
for s in SC:
    a, sr = sf.read(f"{L}vozp/{s['id']}.wav"); a = a.mean(1) if a.ndim > 1 else a; hop = sr // FPS
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)]); ENV[s["id"]] = np.clip(e / np.percentile(e, 90), 0, 1)
CUR = {"sid": "hook"}
def talk(t):
    e = ENV[CUR["sid"]]; i = int((t - LEAD) * FPS)
    return float(e[i]) if 0 <= i < len(e) else 0.0
EL.talkf = talk

def W(): return WORDS[CUR["sid"]]
def wt(w, k=0, d=0.0): return LEAD + word_t(W(), w, k, d - LEAD)

# ================================================================== motor de escena de pizarra
BX0, BY0, BX1, BY1 = LL.BX0, LL.BY0, LL.BX1, LL.BY1
MB = (2050, 440, 2650, 960)               # monitor rodante delante de la parte izquierda de la pizarra
FREE = {"facepalm", "sorpresa", "confusion", "presentar", "saludar", "careta", "negar", "encogerse", "pulgar_arriba", "celebrar", "pensar"}

def monitor(c, segs, t, dur, T):
    l, tp, r, b = MB
    for xx in (l + 80, r - 80): c.drawRect(R(xx - 10, b, xx + 10, FLOOR - 30), P((60, 64, 78))); c.drawCircle(xx, FLOOR - 22, 20, P((30, 32, 40)))
    c.drawRect(R(l + 80, FLOOR - 140, r - 80, FLOOR - 126), P((60, 64, 78)))
    rrect(c, l - 22, tp - 22, r + 22, b + 22, 26, P((24, 26, 34)))
    V1.panel(c, segs, t, dur, T, box=MB)
    c.drawCircle(r + 4, b + 10, 5, P((120, 255, 160)))

def auto_cam(seq, dani_x, dur, start=None, end_z=.72):
    """cámara: plano general al principio y luego encuadra a Dani + el objetivo que señala"""
    keys = [(0, *(start or (2250, 760, .64)))]
    last = 0
    for ti, (tx, ty) in seq:
        if ti < last + .9 or ti > dur - .6: continue
        span = abs(tx - dani_x) + 520
        z = clamp(1600 / span, .74, 1.12); cx = (dani_x + 60 + tx) / 2; cy = clamp(ty + 40, 640, 820)
        keys.append((ti + .45, cx, cy, z)); last = ti
    keys.append((dur, keys[-1][1] - 80, keys[-1][2] + 30, min(keys[-1][3], end_z + .1)))
    return Cam(keys, shake=5, seed=hash(CUR["sid"]) % 97)

def board_scene(c, t, T, dur, draw, seq, dani_x=1820, free=(), cam=None, segs=None, enter=False, extra=None, start=None):
    """draw(c, t, T) dibuja la tiza; seq = [(t, (x, y))] objetivos del puntero; free = [(t0, t1, anim)] gestos sin puntero"""
    cam = cam or auto_cam(seq, dani_x, dur, start)
    def world(c):
        LL.set_aula(c, T)
        if segs: monitor(c, segs, t, dur, T)
        draw(c, t, T)
        tgt = (2200, 600); taps = []
        for ti, p in seq:
            if t >= ti - .35: tgt = p
            taps.append(ti)
        x = dani_x + 6 * math.sin(t * .8)
        fr = next((f for f in free if f[0] <= t < f[1]), None)
        if enter and t < 1.6:
            wk = eio(clamp(t / 1.6)); x = lerp(1150, dani_x, wk)
            st = DL.state("caminar", t, x=0); st["x"] = x; st["handF"] = ("w", (x + 120, FLOOR - 300)); st["mask"] = 1; actor(c, st, "dani")
            LL.pointer(c, (x + 120, FLOOR - 300), (x + 420, FLOOR - 420))
        elif fr:
            st = DL.state(fr[2], t - fr[0], x=x); st["mask"] = 1
            if talk(t) > .05 and fr[2] not in ("facepalm",): st["mouth"] = "o"; st["mopen"] = .3 + .7 * talk(t)
            actor(c, st, "dani")
        else:
            LL.dani_pointing(c, t, x, tgt, anim="respirar", tap=LL.tap_k(t, taps), talk=talk(t), handB=("l", (-30 + 20 * math.sin(t * 3), -90)))
        if extra: extra(c, t, T)
    with_cam(c, cam, t, world)

def G(t, ti, d=.7): return clamp((t - ti) / d)
def clist(c, t, items, x, y0, dy=78, size=42, check_x=None):
    """lista a tiza: items = [(texto, t, kind, rgb)] kind: ok | bad | None"""
    pts = []
    for i, it in enumerate(items):
        txt, ti = it[0], it[1]; kind = it[2] if len(it) > 2 else None; rgb = it[3] if len(it) > 3 else CHALK
        y = y0 + i * dy
        chalk_text(c, txt, x, y, size, G(t, ti, .15 + .03 * len(txt)), rgb)
        if kind: chalk_check(c, check_x or (x + font("bold", size).measureText(txt) + 50), y - 14, G(t, ti + .5, .4), ok=(kind == "ok"), s=.9)
        pts.append((ti, (x + 60, y - 14)))
    return pts

def chalk_bottle(c, x, y, prog, cross=0.0):
    p = skia.Path(); p.addRoundRect(R(x - 40, y - 170, x + 40, y), 22, 22); p.addRect(R(x - 12, y - 200, x + 12, y - 170))
    chalk_path(c, p, prog, CHALK, 6)
    if cross > 0: chalk_check(c, x, y - 90, cross, ok=False, s=2.0)

def pill(c, t, txt, ti, tout, rgb=WHITE, x=960, y=170, size=50): EL.pill(c, txt, t, ti, tout, rgb, x, y, size)


# ================================================================== planos de pizarra (electrodos)
GRY = (210, 210, 210)
def wide(dur, seed=5, cx=2640, z0=.74, z1=.80): return Cam([(0, cx, 760, z0), (dur, cx + 40, 780, z1)], shake=4, seed=seed)
def title(c, t, txt, ti, y=470, size=46, rgb=YEL, x=2750): chalk_text(c, txt, x, y, size, G(t, ti, .6), rgb, align="c")
def hline(c, x0, x1, y, k, rgb=CHALK, w=6):
    p = skia.Path(); p.moveTo(x0, y); p.lineTo(x1, y + 2); chalk_path(c, p, k, rgb, w)
def rod(c, x0, y, L, th, k, rgb=YEL, coat=True):
    """electrodo horizontal: alma + revestimiento (th = mitad del grosor del alma)"""
    hline(c, x0 + L * .0, x0 + L + 70, y, k, rgb, max(6, th * 2))
    if coat: chalk_rect(c, x0, y - th * 2.2, x0 + L, y + th * 2.2, k, CHALK, 5)
def pores(c, t, ti, xs, y, r=11):
    for i, x in enumerate(xs): c.drawCircle(x, y + (i % 2) * 6 - 3, r + (i % 3) * 3, P((30, 24, 22), G(t, ti + .12 * i, .2), stroke=0)); 
def section(c, t, ti, cx, y, w, depth, rgb=(255, 170, 80)):
    """placa en corte + zona fundida (depth = penetración)"""
    hline(c, cx - w, cx + w, y, G(t, ti, .6))
    p = skia.Path(); p.moveTo(cx - w * .55, y); p.quadTo(cx, y + depth * 2, cx + w * .55, y)
    chalk_path(c, p, G(t, ti + .3, .7), rgb, 6); chalk_fill(c, p, G(t, ti + .5, .8), rgb, .35)
    b = skia.Path(); b.addOval(R(cx - w * .5, y - 26, cx + w * .5, y + 2)); chalk_path(c, b, G(t, ti + .2, .6), rgb, 5)

def sc_hook(c, t, T, dur):
    tt13, t18, t10, tpo, tpe, tpr, tco = wt("trece"), wt("dieciocho"), wt("diez"), wt("poros"), wt("pegado"), wt("próximos"), wt("casi")
    X = [2230, 2750, 3270]; N = ["6013", "7018", "6010"]; TI = [tt13, t18, t10]
    def draw(c, t, T):
        for x, n, ti in zip(X, N, TI):
            k = G(t, ti - .5, .7); chalk_rect(c, x - 200, 520, x + 200, 700, k)
            chalk_text(c, n, x, 640, 110, G(t, ti - .3, .5), YEL, align="c")
        chalk_text(c, "¿?", 2750, 480, 56, G(t, tco, .5), RED_C, align="c")
        # cordón poroso a la izquierda y electrodo pegado a la derecha
        hline(c, 2080, 2620, 900, G(t, tpo - .6, .6)); pores(c, t, tpo, [2200, 2290, 2370, 2470, 2550], 886)
        chalk_text(c, "POROSO", 2350, 980, 46, G(t, tpo, .4), RED_C, align="c")
        hline(c, 2880, 3420, 900, G(t, tpe - .6, .6))
        p = skia.Path(); p.moveTo(3040, 760); p.lineTo(3130, 892); chalk_path(c, p, G(t, tpe - .4, .6), YEL, 12)
        chalk_text(c, "PEGADO", 3150, 980, 46, G(t, tpe, .4), RED_C, align="c"); chalk_check(c, 3290, 800, G(t, tpe + .4, .4), ok=False, s=1.4)
    seq = [(tt13, (X[0], 660)), (t18, (X[1], 660)), (t10, (X[2], 660)), (tpo, (2350, 890)), (tpe, (3130, 880))]
    cam = Cam([(0, 1600, 760, .62), (1.8, 2200, 760, .66), (tt13, 2400, 720, .84), (t10 + .5, 2900, 720, .84), (tpo, 2600, 800, .9), (tpr, 2400, 760, .76), (dur, 2300, 760, .7)], shake=5, seed=1)
    board_scene(c, t, T, dur, draw, seq, enter=True, free=[(tpr, tpr + 2.2, "presentar")], cam=cam)
    pill(c, t, "COMENTA: ¿CUÁL USAS?", 7.4, tpr - .1, ORANGE, 960, 170, 46)
    pill(c, t, "QUÉ SIGNIFICA CADA CIFRA", tpr, dur + 1, ORANGE)

def sc_leer(c, t, T, dur):
    te, t7, tpo, tre, tun, tdo, ttod = wt("electrodo"), wt("setenta"), wt("posiciones"), wt("revestimiento"), wt("uno"), wt("dos", 1), wt("todas")
    ti_all = wt("siete")
    def draw(c, t, T):
        chalk_text(c, "E", 2150, 640, 150, G(t, ti_all - .4, .3), CHALK)
        chalk_text(c, "70", 2290, 640, 150, G(t, ti_all - .2, .4), YEL)
        chalk_text(c, "1", 2590, 640, 150, G(t, tpo - .6, .3), GRN_C)
        chalk_text(c, "8", 2680, 640, 150, G(t, tre - .6, .3), BLU)
        rows = [(te, "E", "electrodo", CHALK, 760), (t7, "70", "resistencia mínima 70 ksi (≈ 480 MPa)", YEL, 840),
                (tpo, "1", "todas las posiciones  ·  2 = plano y horizontal", GRN_C, 920), (tre, "18", "revestimiento + corriente", BLU, 1000)]
        for ti, k_, txt, rgb, y in rows:
            chalk_text(c, k_, 2080, y, 44, G(t, ti, .3), rgb); chalk_text(c, "→  " + txt, 2200, y, 40, G(t, ti + .2, .8), GRY)
        chalk_check(c, 3380, 905, G(t, tdo + .5, .3), ok=True, s=.7)
    seq = [(te, (2150, 600)), (t7, (2330, 600)), (tpo, (2590, 600)), (tre, (2640, 600))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))
    pill(c, t, "E7018", ti_all, tre - .5, ORANGE)

def sc_celulosicos(c, t, T, dur):
    tce, tga, tpe, ttu, tra, tco, tal, tsa, tto = wt("celulósicos"), wt("gas"), wt("penetrante"), wt("tubería"), wt("raíz"), wt("continua"), wt("alterna"), wt("salpican"), wt("tosco")
    t10 = wt("diez")
    it = [("TUBERÍA", ttu, "ok"), ("PASADA DE RAÍZ", tra, "ok"), ("6010: SOLO DC+", tco, None, YEL), ("6011: DC+ O AC", tal, None, BLU), ("SALPICA Y TOSCO", tsa, "bad", RED_C)]
    def draw(c, t, T):
        title(c, t, "CELULÓSICOS  6010 · 6011", tce, 470, 44, YEL, 2650)
        clist(c, t, it, 2080, 590, 100, 42, check_x=2900)
        section(c, t, tpe - .4, 3230, 780, 190, 120)
        chalk_text(c, "PENETRA A FONDO", 3230, 960, 38, G(t, tpe, .5), (255, 170, 80), align="c")
        for i in range(5):
            ph = (T * .9 + i / 5) % 1; q = skia.Path(); q.addCircle(3130 + i * 50 + 10 * math.sin(T * 3 + i), 700 - 90 * ph, 8 + 6 * ph); chalk_path(c, q, G(t, tga, .5) * (1 - ph), BLU, 4)
    seq = [(tce, (2650, 460))] + [(x[1], (2120, 576 + i * 100)) for i, x in enumerate(it)] + [(tpe, (3230, 840))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_seis_mil_trece(c, t, T, dur):
    tn, tsu, tsa, tes, tal, tpe, tli, tox = wt("seis"), wt("suave"), wt("salpica"), wt("escoria"), wt("alterna"), wt("penetra"), wt("limpia"), wt("óxido")
    it = [("ARCO SUAVE", tsu, "ok"), ("SALPICA POCO", tsa, "ok"), ("ESCORIA FÁCIL", tes, "ok"), ("AC Y DC (CUALQUIER POLARIDAD)", tal, "ok"), ("PENETRA MENOS", tpe, "bad", RED_C)]
    def draw(c, t, T):
        chalk_text(c, "6013", 2200, 490, 70, G(t, tn, .5), YEL)
        chalk_text(c, "el de quien empieza", 2480, 490, 36, G(t, tn + .8, .8), GRY)
        clist(c, t, it, 2080, 610, 100, 40, check_x=3150)
        section(c, t, tpe - .3, 3300, 960, 150, 28)
    seq = [(tn, (2230, 470))] + [(x[1], (2120, 596 + i * 100)) for i, x in enumerate(it)]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))
    pill(c, t, "CHAPA LIMPIA: BIEN", tli, tox - .1, GRN_C); pill(c, t, "ÓXIDO O FUSIÓN PROFUNDA: NO", tox, dur + 1, RED_C, 960, 170, 46)

def sc_siete_mil(c, t, T, dur):
    tn, tba, thi, tme, tre, tal, tse = wt("siete"), wt("básico"), wt("hierro"), wt("medios"), wt("resistente"), wt("alterna"), wt("seco")
    tex = wt("exigencia")
    it = [("REVESTIMIENTO BÁSICO", tba, None, CHALK), ("BAJO HIDRÓGENO + POLVO DE HIERRO", thi, None, YEL), ("ARCO Y PENETRACIÓN MEDIOS", tme, None, CHALK),
          ("CORDÓN MÁS RESISTENTE", tre, "ok"), ("AC  O  DC+", tal, None, BLU)]
    def draw(c, t, T):
        chalk_text(c, "7018", 2200, 490, 70, G(t, tn, .5), YEL)
        chalk_text(c, "el de las estructuras", 2480, 490, 36, G(t, tn + .8, .8), GRY)
        clist(c, t, it, 2080, 610, 86, 40, check_x=3100)
        chalk_rect(c, 2300, 960, 3200, 1010, G(t, tex - .2, .8), RED_C, 6)
        chalk_text(c, "¡TIENE QUE ESTAR SECO!", 2750, 998, 38, G(t, tex + .3, .6), RED_C, align="c")
    seq = [(tn, (2230, 470))] + [(x[1], (2120, 596 + i * 86)) for i, x in enumerate(it)] + [(tse, (2750, 980))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_humedad(c, t, T, dur):
    thu, thi, tpo, tgr, tes, tla, ttr, tfa = wt("humedad"), wt("hidrógeno"), wt("poros"), wt("grietas"), wt("estufa"), wt("lata"), wt("trescientos"), wt("fabricante")
    def draw(c, t, T):
        # electrodo vertical con gotas de humedad
        chalk_rect(c, 2160, 480, 2220, 740, G(t, .3, .6)); hline(c, 2190, 2194, 740, G(t, .3, .6), YEL, 8)
        for i in range(5):
            ph = (T * .8 + i / 5) % 1; k = G(t, thu, .4)
            q = skia.Path(); q.addCircle(2110 + i * 36, 420 + 150 * ph, 9); chalk_path(c, q, k * (1 - ph * .6), BLU, 5)
        chalk_text(c, "HUMEDAD", 2300, 540, 38, G(t, thu, .5), BLU)
        # cordón con hidrógeno, poros y grieta
        hline(c, 2500, 3350, 760, G(t, thi - .5, .6))
        b = skia.Path(); b.addOval(R(2560, 736, 3290, 764)); chalk_path(c, b, G(t, thi - .3, .6), (255, 170, 80), 5)
        for i in range(5):
            ph = (T * .7 + i / 5) % 1; chalk_text(c, "H", 2620 + i * 130, 720 - 80 * ph, 34, G(t, thi, .3) * (1 - ph), BLU)
        pores(c, t, tpo, [2640, 2780, 2900, 3040, 3180], 750)
        zz = skia.Path(); zz.moveTo(2700, 744)
        for i in range(1, 9): zz.lineTo(2700 + i * 70, 744 + (14 if i % 2 else -6) * (1 if i % 2 else 1))
        chalk_path(c, zz, G(t, tgr, .7), RED_C, 6)
        chalk_text(c, "POROS", 2780, 660, 38, G(t, tpo, .4), RED_C); chalk_text(c, "GRIETAS", 3080, 660, 38, G(t, tgr, .4), RED_C)
        # estufa y lata
        chalk_rect(c, 2100, 840, 2680, 1000, G(t, tes - .3, .8)); chalk_rect(c, 2140, 870, 2640, 970, G(t, tes, .6), CHALK, 4)
        for i in range(5): hline(c, 2170, 2610, 890 + i * 16, G(t, tes + .3, .5), YEL, 5)
        chalk_text(c, "ESTUFA", 2390, 830, 34, G(t, tes, .4), YEL, align="c")
        chalk_rect(c, 2840, 850, 2980, 960, G(t, tla - .3, .6)); chalk_text(c, "LATA", 2910, 912, 34, G(t, tla, .4), CHALK, align="c")
        chalk_text(c, "CERRADA", 2910, 1000, 28, G(t, tla + .3, .4), GRY, align="c")
        chalk_text(c, "≈ 300 °C", 3250, 920, 56, G(t, ttr, .5), YEL, align="c")
        chalk_text(c, "según fabricante", 3250, 980, 32, G(t, tfa, .5), GRY, align="c")
    seq = [(thu, (2190, 560)), (thi, (2800, 700)), (tpo, (2780, 690)), (tgr, (3080, 690)), (tes, (2390, 900)), (tla, (2910, 930)), (ttr, (3250, 900))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_inox(c, t, T, dur):
    tin, to8, tru, tcu, tca, tco = wt("inoxidable"), wt("ocho"), wt("rutilo"), wt("cuatro"), wt("carbono"), wt("corrosión")
    def draw(c, t, T):
        chalk_text(c, "308L", 2450, 600, 130, G(t, to8 - .5, .6), YEL, align="c")
        chalk_text(c, "→  inox tipo 304", 2900, 580, 46, G(t, tcu, .6), GRY)
        chalk_text(c, "revestimiento rutilo", 2150, 730, 42, G(t, tru, .6), GRY)
        chalk_text(c, "L", 2160, 900, 90, G(t, tca - .5, .4), GRN_C); chalk_text(c, "= poco carbono", 2260, 900, 46, G(t, tca, .6), GRY)
        chalk_text(c, "cordón resistente a la corrosión", 2150, 990, 38, G(t, tco, .8), GRN_C); chalk_check(c, 3350, 975, G(t, tco + .7, .3), ok=True, s=.8)
        q = skia.Path(); q.addCircle(2185, 880, 55); chalk_path(c, q, G(t, tca, .5), GRN_C, 5)
    seq = [(tin, (2450, 570)), (tru, (2400, 720)), (tca, (2190, 880)), (tco, (2600, 980))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_error_inox(c, t, T, dur):
    thab, tin, tca, tpa, tox = wt("habitual"), wt("inoxidable"), wt("carbono"), wt("parece"), wt("oxidando")
    def draw(c, t, T):
        hline(c, 2100, 3350, 860, G(t, .3, .8)); chalk_text(c, "CHAPA INOX", 2260, 960, 40, G(t, tin, .5), BLU, align="c")
        p = skia.Path(); p.moveTo(2480, 520); p.lineTo(2620, 850); chalk_path(c, p, G(t, tca - .5, .6), YEL, 12)
        chalk_text(c, "ELECTRODO DE ACERO AL CARBONO", 2760, 560, 38, G(t, tca, .7), RED_C); chalk_check(c, 3200, 640, G(t, tca + .7, .3), ok=False, s=1.2)
        b = skia.Path(); b.addOval(R(2560, 836, 3100, 864)); chalk_path(c, b, G(t, tpa - .3, .6), (255, 170, 80), 5)
        chalk_text(c, "parece inoxidable…", 2830, 800, 38, G(t, tpa, .7), GRY, align="c")
        for i in range(9):
            k = G(t, tox + .12 * i, .3); q = skia.Path(); q.addCircle(2600 + i * 58, 850 + (i % 2) * 8, 11); chalk_path(c, q, k, (214, 120, 60), 7)
        chalk_text(c, "ÓXIDO", 2830, 930, 46, G(t, tox, .5), (230, 130, 70), align="c")
    seq = [(tin, (2260, 930)), (tca, (2760, 540)), (tpa, (2830, 800)), (tox, (2830, 900))]
    board_scene(c, t, T, dur, draw, seq, free=[(thab, thab + 2.0, "facepalm")], cam=wide(dur))

def sc_diametro(c, t, T, dur):
    tal, tdo, tcu, tse, tno, tte, tfa = wt("alma"), wt("dos"), wt("cuatro"), wt("sesenta"), wt("noventa", 1), wt("ochenta"), wt("fabricante")
    tre = wt("tres"); T1, T2, T3 = tdo, (tdo + tcu) / 2, tcu
    ROWS = [(590, 7, "2,5 mm", "60 – 90 A", T1, tse), (740, 10, "3,2 mm", "90 – 130 A", T2, tno), (890, 14, "4 mm", "130 – 180 A", T3, tte)]
    def draw(c, t, T):
        title(c, t, "DIÁMETRO DEL ALMA  (sin revestimiento)", tal, 470, 40, YEL, 2750)
        for y, th, d, a, tl, ta in ROWS:
            rod(c, 2080, y, 420, th, G(t, tl - .3, .7)); chalk_text(c, d, 2600, y + 14, 46, G(t, tl, .4), CHALK)
            chalk_arrow(c, (2850, y), (2980, y), G(t, ta - .3, .4), CHALK, 5); chalk_text(c, a, 3000, y + 14, 48, G(t, ta, .5), GRN_C)
        chalk_text(c, "6013 · orientativo: manda la caja", 2750, 1000, 34, G(t, tfa, .6), GRY, align="c")
    seq = [(tal, (2750, 450))] + [(r[4], (2300, r[0])) for r in ROWS] + [(tfa, (2750, 990))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_regla_chapa(c, t, T, dur):
    tre, tfi, tag, tgo, tfn, tta = wt("regla"), wt("fina"), wt("agujerea"), wt("gorda"), wt("fino"), wt("tarda")
    def draw(c, t, T):
        title(c, t, "REGLA: ELECTRODO ≤ CHAPA", tre, 470, 44, YEL, 2750)
        p = skia.Path(); p.moveTo(2750, 540); p.lineTo(2752, 1000); chalk_path(c, p, G(t, tre + .3, .6), CHALK, 5)
        # izquierda: chapa fina + electrodo grueso -> agujero
        hline(c, 2100, 2680, 800, G(t, tfi - .3, .6), CHALK, 7)
        q = skia.Path(); q.addOval(R(2290, 780, 2420, 830)); chalk_path(c, q, G(t, tag, .5), RED_C, 7)
        p = skia.Path(); p.moveTo(2300, 560); p.lineTo(2360, 770); chalk_path(c, p, G(t, tfi, .6), YEL, 22)
        chalk_text(c, "CHAPA FINA", 2390, 890, 38, G(t, tfi, .4), GRY, align="c"); chalk_text(c, "AGUJERO", 2390, 940, 38, G(t, tag, .4), RED_C, align="c")
        chalk_check(c, 2610, 700, G(t, tag + .3, .3), ok=False, s=1.2)
        # derecha: chapa gorda + electrodo fino -> tarda
        chalk_rect(c, 2830, 770, 3420, 850, G(t, tgo - .3, .6), CHALK, 6)
        p = skia.Path(); p.moveTo(3100, 570); p.lineTo(3140, 760); chalk_path(c, p, G(t, tfn, .6), YEL, 8)
        chalk_text(c, "CHAPA GORDA", 3130, 905, 38, G(t, tgo, .4), GRY, align="c"); chalk_text(c, "TARDA Y FUNDE MAL", 3130, 955, 34, G(t, tta, .4), RED_C, align="c")
        chalk_check(c, 3350, 700, G(t, tta + .3, .3), ok=False, s=1.2)
    seq = [(tre, (2750, 450)), (tfi, (2330, 700)), (tag, (2350, 800)), (tgo, (3130, 810)), (tfn, (3120, 680)), (tta, (3130, 930))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_ajuste(c, t, T, dur):
    tse, tpe, tco, tro, tde, tso = wt("señal"), wt("pega"), wt("corta"), wt("rojo"), wt("desprende"), wt("sobra")
    tfa = wt("falta")
    def draw(c, t, T):
        title(c, t, "¿CUÁNTA CORRIENTE?", tse, 470, 44, YEL, 2750)
        p = skia.Path(); p.moveTo(2750, 540); p.lineTo(2752, 1000); chalk_path(c, p, G(t, tse + .3, .6), CHALK, 5)
        hline(c, 2100, 2680, 900, G(t, tse, .6))
        p = skia.Path(); p.moveTo(2300, 560); p.lineTo(2400, 890); chalk_path(c, p, G(t, tpe - .5, .6), YEL, 14)
        chalk_text(c, "SE PEGA", 2390, 980, 46, G(t, tpe, .4), BLU, align="c")
        chalk_text(c, "el arco se corta", 2560, 700, 36, G(t, tco, .5), GRY, align="c")
        chalk_text(c, "FALTA", 2200, 530, 46, G(t, tfa, .4), BLU)
        hline(c, 2820, 3400, 900, G(t, tse, .6))
        p = skia.Path(); p.moveTo(3030, 560); p.lineTo(3100, 860); chalk_path(c, p, G(t, tro - .5, .6), RED_C, 16)
        glow(c, 3070, 720, 70, (255, 80, 60), .25 * G(t, tro, .6))
        for i in range(3):
            k = G(t, tde + .15 * i, .4); q = skia.Path(); q.addCircle(3150 + 40 * i, 780 + 40 * i + 12 * math.sin(T * 5 + i), 12); chalk_path(c, q, k, (214, 140, 80), 6)
        chalk_text(c, "AL ROJO", 3120, 980, 46, G(t, tro, .4), RED_C, align="c")
        chalk_text(c, "SOBRA", 2900, 530, 46, G(t, tso, .4), RED_C)
    seq = [(tse, (2750, 460)), (tpe, (2400, 880)), (tco, (2390, 800)), (tro, (3070, 780)), (tde, (3190, 800))]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_matriz(c, t, T, dur):
    tde, tap, tpe, tes, tdi, tpn, tce, tin = wt("decidir"), wt("aprendiendo"), wt("perdona"), wt("estructural"), wt("dieciocho"), wt("penetrar"), wt("celulósicos"), wt("inoxidable")
    R_ = [("APRENDIENDO · CHAPA LIMPIA", tap, "6013", tpe), ("PIEZA ESTRUCTURAL", tes, "7018 SECO", tdi), ("PENETRAR A FONDO · TUBERÍA", tpn, "6010 · 6011", tce), ("INOXIDABLE", tin, "308L", tin + .3)]
    def draw(c, t, T):
        title(c, t, "¿CUÁL ELEGIR?", tde, 470, 48, YEL, 2750)
        for i, (a, ti, res, tr_) in enumerate(R_):
            y = 610 + i * 120
            chalk_text(c, a, 2080, y, 40, G(t, ti, .7)); chalk_arrow(c, (2870, y - 12), (3010, y - 12), G(t, tr_ - .3, .4), CHALK, 5)
            chalk_text(c, res, 3040, y, 46, G(t, tr_, .4), GRN_C)
    seq = [(tde, (2750, 460))] + [(r[1], (2150, 596 + i * 120)) for i, r in enumerate(R_)]
    board_scene(c, t, T, dur, draw, seq, cam=wide(dur))

def sc_cierre(c, t, T, dur):
    tgu, tco, tcu, tus, tgui, tper = wt("guárdalo"), wt("comprar"), wt("cuéntame"), wt("usas"), wt("guía"), wt("perfil")
    X = [2150, 2520, 2890, 3260]; N = ["6010", "6013", "7018", "308L"]
    def draw(c, t, T):
        chalk_text(c, "TU PRÓXIMA CAJA DE ELECTRODOS", 2750, 480, 44, G(t, tgu, .8), YEL, align="c")
        for i, (x, n) in enumerate(zip(X, N)):
            k = G(t, tco + .2 * i, .6); chalk_rect(c, x - 140, 580, x + 140, 760, k)
            chalk_text(c, n, x, 700, 70, G(t, tco + .2 * i + .3, .4), GRN_C, align="c")
            chalk_rect(c, x - 30, 840, x + 30, 900, G(t, tcu + .25 * i, .3), ORANGE, 5)
        chalk_text(c, "¿cuál usas tú?", 2750, 980, 40, G(t, tus, .6), ORANGE, align="c")
    seq = [(tgu, (2750, 480)), (tco, (2600, 680)), (tcu, (2200, 880)), (tus, (2750, 970))]
    cam = Cam([(0, 2300, 760, .7), (tgu + .5, 2450, 720, .86), (tco + 1.2, 2500, 760, .82), (tcu, 2250, 780, .72), (dur, 2150, 790, .66)], shake=5, seed=23)
    board_scene(c, t, T, dur, draw, seq, cam=cam, free=[(tper, dur + 1, "saludar"), (tgu, tgu + 1.8, "pulgar_arriba")])
    if t > tgu:
        k = pop(t, tgu, .35); c.save(); c.translate(330, 380); c.scale(k, k)
        pth = skia.Path(); pth.moveTo(-50, -70); pth.lineTo(50, -70); pth.lineTo(50, 70); pth.lineTo(0, 36); pth.lineTo(-50, 70); pth.close()
        c.drawPath(pth, P(ORANGE)); text(c, "GUÁRDALO", 0, 130, font("black", 44), WHITE, 1, align="c", stroke=8); c.restore()
    pill(c, t, "GUÍA GRATIS EN MI PERFIL", tgui, dur + 1, ORANGE, 960, 170, 48)
    ts = tper + .2
    if t > ts:
        k = pop(t, ts, .35); press = math.sin(math.pi * clamp((t - ts - .6) / .25)) if .6 < t - ts < .85 else 0; done = t > ts + .75
        c.save(); c.translate(1640, 130); c.scale(.85 * k * (1 - .08 * press), .85 * k * (1 - .08 * press))
        rrect(c, -260, -62, 260, 62, 62, P((60, 66, 84) if done else (230, 40, 40))); text(c, "SUSCRITO" if done else "SUSCRIBIRSE", 0, 20, font("black", 52), WHITE, 1, align="c"); c.restore()
    if t > dur - .6: c.drawRect(R(0, 0, LW, LH), P((0, 0, 0), (t - (dur - .6)) / .6))

FN = {"hook": sc_hook, "leer": sc_leer, "celulosicos": sc_celulosicos, "seis_mil_trece": sc_seis_mil_trece, "siete_mil_dieciocho": sc_siete_mil,
      "humedad": sc_humedad, "inox": sc_inox, "error_inox": sc_error_inox, "diametro": sc_diametro, "regla_chapa": sc_regla_chapa, "ajuste": sc_ajuste,
      "matriz": sc_matriz, "cierre": sc_cierre}

SURF = skia.Surface(LW, LH)
def frame(T, GR, fi):
    c = SURF.getCanvas(); c.clear(col((10, 12, 18)))
    k = max(i for i in range(len(SC)) if SC[i]["t0"] <= T + 1e-9); s = SC[k]; t = T - s["t0"]; CUR["sid"] = s["id"]
    c.save()
    if k > 0 and t < .25: c.translate((1 - eo(t / .25)) * LW * .5, 0)
    FN[s["id"]](c, t, T, s["dur"]); c.restore()
    if k > 0 and t < .25:
        a = 1 - t / .25
        for j in range(12): y = 40 + j * 90; c.drawLine(0, y, LW, y + 14, P(WHITE, .12 * a, stroke=14))
    if k == 0 and t < .3: c.drawRect(R(0, 0, LW, LH), P((0, 0, 0), 1 - t / .3))
    vg = skia.Paint(); vg.setShader(skia.GradientShader.MakeLinear([(0, 930), (0, LH)], [col((0, 0, 0), 0), col((0, 0, 0), .7)])); c.drawRect(R(0, 930, LW, LH), vg)
    LL.subs16(c, t - LEAD, WORDS[s["id"]])
    vig = skia.Paint(); vig.setShader(skia.GradientShader.MakeRadial((LW / 2, LH / 2), 1250, [col((0, 0, 0), 0), col((0, 0, 0), .45)], [.55, 1])); c.drawRect(R(0, 0, LW, LH), vig)
    if GR:
        gp = skia.Paint(); gp.setBlendMode(skia.BlendMode.kOverlay); gp.setAlphaf(.08)
        c.drawImageRect(GR[fi % len(GR)], R(0, 0, 1080, 1920), R(0, 0, LW, LH), skia.SamplingOptions(), gp)
    return SURF

# ================================================================== sonido
def events():
    ev, voice = [], []
    for s in SC:
        CUR["sid"] = s["id"]; t0 = s["t0"]; d = s["dur"]; sid = s["id"]
        voice.append([t0 + LEAD, f"{L}vozp/{sid}.wav"])
        if t0 > 0: ev.append([t0 - .15, "whoosh_metal", .5])
        last = -9
        for w, a, b in WORDS[sid]:
            tt_ = LEAD + a
            if tt_ - last > 2.5 and len(w) > 5: ev.append([t0 + tt_, "tiza", .9]); last = tt_
        if sid == "cierre": ev.append([t0 + wt("perfil") + .9, "ding_acierto", .5])
    return dict(dur=TOTAL, events=ev, voice=voice)

def main():
    m = sys.argv[1]
    if m == "times":
        for s in SC: print(f"{s['t0']:7.2f} {s['dur']:6.2f} {s['id']}")
        print("total", round(TOTAL, 2)); return
    if m == "events": print(json.dumps(events())); return
    out = L + "st2/"; os.makedirs(out, exist_ok=True)
    if m == "hoja":       # un still por plano (fracción f) -> hoja de contacto
        f = float(sys.argv[2]) if len(sys.argv) > 2 else .6
        only = sys.argv[3:] or ORDER
        for s in SC:
            if s["id"] not in only: continue
            frame(s["t0"] + s["dur"] * f, None, 0).makeImageSnapshot().save(f"{out}{ORDER.index(s['id']):02d}_{s['id']}.jpg", skia.kJPEG, 80)
            print("ok", s["id"], flush=True)
        return
    if m == "at":
        sid = sys.argv[2]; s = next(x for x in SC if x["id"] == sid)
        for f in sys.argv[3:]:
            frame(s["t0"] + s["dur"] * float(f), None, 0).makeImageSnapshot().save(f"{out}{sid}_{f}.jpg", skia.kJPEG, 80)
        return
    if m == "render":
        GR = make_grain(3)
        a, b, tag = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{LW}x{LH}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"{tag}.tmp.mp4"], stdin=subprocess.PIPE)
        for fi in range(round(a * FPS), round(min(b, TOTAL) * FPS)):
            s = frame(fi / FPS, GR, fi); pr.stdin.write(s.toarray().tobytes())
        pr.stdin.close()
        if pr.wait() == 0: os.replace(f"{tag}.tmp.mp4", f"{tag}.mp4")

if __name__ == "__main__": main()
