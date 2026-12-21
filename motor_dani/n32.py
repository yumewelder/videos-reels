"""21/12 habituales «qué significa…»: h_ciclo (ciclo de trabajo), h_diam (diámetro del electrodo y amperaje), h_tobera (número de la tobera TIG)."""
import math, random
from n27 import *
from n27 import _bg, _lbl, _dot, _ok, _ko
from n28 import _gas
from n29 import _gauge
from n31 import _elec, _row, _hotbar

GRY = (120, 124, 138)
GRNT = (140, 255, 180)

def _lab(c, s, x, y, size=46, col=WHITE, a=1.0):
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a)); text(c, s, x, y, font("black", size), col, 1, align="c", stroke=8); c.restore()

# ================================================================ h_ciclo
def _plate(c, x, y, k, T, hl=0.0):
    c.save(); c.translate(x, y); c.scale(k, k)
    card(c, -400, -200, 400, 200, 1, tint=(34, 38, 54), edge=(150, 160, 190))
    text(c, "SOLDADORA", 0, -120, font("black", 40), GRY, 1, align="c", stroke=0)
    text(c, "200 A", -190, 40, font("black", 110), WHITE, 1, align="c", stroke=9)
    f = 1 + .06 * hl * math.sin(T * 7)
    c.save(); c.translate(190, 20); c.scale(f, f)
    if hl > 0: glow(c, 0, 0, 200, ORANGE, .35 * hl)
    text(c, "60 %", 0, 20, font("black", 120), ORANGE, 1, align="c", stroke=9); c.restore()
    text(c, "CICLO DE TRABAJO", 190, 120, font("black", 28), GRY, 1, align="c", stroke=0)
    c.restore()

def ci_hook(c, t, T, D, s):
    c.save(); _bg(c, T)
    k = pop(t, 0, .4); _plate(c, 540, 1000, 1.1 * k, T, hl=clamp((t - .6) / .4))
    tq = vw(D, s, 1, 0)
    if t > tq - .05:
        q = pop(t, tq, .3); text(c, "?", 880, 800, font("black", int(220 * q)), RED, 1, align="c", stroke=12)
    c.restore()

def _ring(c, cx, cy, r, f_ok, f_ko, w=60):
    c.drawArc(R(cx - r, cy - r, cx + r, cy + r), 0, 360, False, P((50, 56, 76), 1, stroke=w))
    if f_ok > 0: c.drawArc(R(cx - r, cy - r, cx + r, cy + r), -90, 216 * f_ok, False, P((60, 200, 110), 1, stroke=w))
    if f_ko > 0: c.drawArc(R(cx - r, cy - r, cx + r, cy + r), -90 + 216, 144 * f_ko, False, P((232, 52, 52), 1, stroke=w))

def ci_medir(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "10 MINUTOS", ORANGE)
    t1 = vw(D, s, 1, 0)
    f1 = eio(clamp((t - .4) / 1.8)); f2 = eio(clamp((t - t1) / 1.4)) if t > t1 else 0
    _ring(c, 540, 930, 270, f1, f2)
    text(c, "10", 540, 970, font("black", 150), WHITE, 1, align="c", stroke=10); text(c, "MIN", 540, 1040, font("black", 44), GRY, 1, align="c", stroke=0)
    if f1 > .6: pill(c, "6 SOLDANDO", 250, 1250, pop(t, 1.4, .3), 44, rgb=(120, 255, 170), border=GRN)
    if f2 > .6: pill(c, "4 DESCANSO", 830, 1250, pop(t, t1 + 1.0, .3), 44, rgb=(255, 150, 150), border=RED)
    c.restore()

def ci_bajar(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "MENOS AMPERAJE", (120, 255, 170))
    rows = ((650, "200 A", .6, "60 %", (60, 200, 110), .15), (1000, "POCO A", 1.0, "SIN PARAR", (90, 200, 255), vw(D, s, 1, 0)))
    for y, lab, fr, val, col, t0 in rows:
        a = pop(t, t0, .3)
        if a <= 0: continue
        c.save(); c.translate(540, y + 120); c.scale(a, a); c.translate(-540, -(y + 120))
        card(c, 60, y, 1020, y + 260, 1, tint=(24, 30, 44), edge=(90, 100, 130))
        text(c, lab, 240, y + 90, font("black", 60), WHITE, 1, align="c", stroke=8)
        rrect(c, 60 + 40, y + 140, 980, y + 220, 20, P((50, 56, 76)))
        w = 880 * fr * clamp((t - t0 - .2) / 1.0); rrect(c, 100, y + 140, 100 + w, y + 220, 20, P(col))
        text(c, val, 760, y + 90, font("black", 56), ORANGE if fr < 1 else col, 1, align="c", stroke=8); c.restore()
    c.restore()

def ci_pasar(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "SE PARA SOLA", RED)
    h = clamp((t - .3) / 2.4)
    # termómetro
    rrect(c, 300, 620, 380, 1240, 40, P((50, 56, 76))); rrect(c, 312, 1240 - 600 * h, 368, 1240, 28, P((232, 52 + 90 * (1 - h), 52)))
    c.drawCircle(340, 1280, 70, P((232, 52, 52))); c.drawCircle(340, 1280, 70, P(INK, 1, stroke=6))
    # máquina y luz de protección
    card(c, 520, 760, 980, 1180, 1, tint=(34, 38, 54), edge=(150, 160, 190))
    lit = h > .95 and int(T * 4) % 2 == 0
    c.drawCircle(750, 900, 64, P((232, 52, 52) if lit else (80, 40, 44)));
    if lit: glow(c, 750, 900, 200, RED, .5)
    text(c, "PARADA", 750, 1070, font("black", 52), RED if h > .95 else GRY, 1, align="c", stroke=8)
    if h > .95: pill(c, "PROTECCIÓN TÉRMICA", 540, 1330, pop(t, 2.8, .3), 40, rgb=(255, 150, 150), border=RED)
    c.restore()

def ci_res(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "ANTES DE COMPRAR", (120, 255, 170))
    def i_a(c, x, y, T): _gauge(c, x, y + 30, 64, .6, T)
    def i_c(c, x, y, T):
        c.drawArc(R(x - 56, y - 26, x + 56, y + 86), -90, 216, False, P((60, 200, 110), 1, stroke=20)); c.drawArc(R(x - 56, y - 26, x + 56, y + 86), 126, 144, False, P((232, 52, 52), 1, stroke=20))
    _row(c, 650, pop(t, .15, .3), i_a, "TU AMPERAJE", True, T)
    _row(c, 900, pop(t, vw(D, s, 0, .5), .3), i_c, "SU CICLO", True, T)
    c.restore()

reg("h_ciclo", "Qué significa el ciclo de trabajo", [
    SH("hook", sh_hook([("¿60 % DE QUÉ?", WHITE), ("EN TU MÁQUINA", ORANGE)], ci_hook), sfx=[(0, "pop"), ("v1.0", "ding")]),
    SH("medir", ci_medir, tr="whip", min=7.0, sfx=[(.2, "pop"), ("v1.0", "pop")]),
    SH("bajar", ci_bajar, tr="whip", min=5.5, sfx=[(.2, "pop"), ("v1.0", "pop")]),
    SH("pasar", ci_pasar, tr="flash", min=5.0, sfx=[(.2, "pop"), (2.8, "buzz")]),
    SH("res", ci_res, tr="whip", min=4.5, sfx=[(.2, "pop"), ("v0.5", "pop"), ("v0.9", "ding")]),
    SH("close", sh_despedida("¡MÁNDASELO!", "A QUIEN VA A COMPRAR UNA MÁQUINA", "asentir", "enviar"), tr="zoom", min=5.0, sfx=[(.15, "impact"), (.7, "pop"), ("v1.0", "ding")]),
], None)

# ================================================================ h_diam
SIZES = ((2.5, "2,5 mm", "60-90 A", 26), (3.2, "3,2 mm", "90-130 A", 34), (4.0, "4 mm", "130-180 A", 44))

def di_hook(c, t, T, D, s):
    c.save(); _bg(c, T)
    k = pop(t, 0, .4)
    c.save(); c.translate(540, 980); c.scale(k, k); c.translate(-540, -980)
    card(c, 100, 760, 980, 1200, 1, tint=(120, 84, 40), edge=(196, 150, 90))
    text(c, "ELECTRODOS 6013", 540, 860, font("black", 56), WHITE, 1, align="c", stroke=8)
    text(c, "Ø 3,2 mm", 540, 1010, font("black", 110), ORANGE, 1, align="c", stroke=10)
    tb = vw(D, s, 1, 0)
    if t > tb - .05:
        b = pop(t, tb, .3); pill(c, "90-130 A", 540, 1130, b, 56, rgb=(255, 214, 40), border=ORANGE)
    c.restore(); c.restore()

def di_rangos(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "UN RANGO CADA UNO", ORANGE)
    for i, (d, nm, rg, th) in enumerate(SIZES):
        y = 560 + i * 240; a = pop(t, .15 if i == 0 else vw(D, s, i, 0), .3)
        if a <= 0: continue
        c.save(); c.translate(540, y + 100); c.scale(a, a); c.translate(-540, -(y + 100))
        card(c, 50, y, 1030, y + 200, 1, tint=(24, 30, 44), edge=(90, 100, 130))
        _elec(c, (90, y + 100), 0, L=440, d=th * 2)
        text(c, nm, 800, y + 80, font("black", 54), WHITE, 1, align="c", stroke=8)
        text(c, rg, 800, y + 160, font("black", 54), ORANGE, 1, align="c", stroke=8)
        c.restore()
    c.restore()

def di_chapa(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "ADAPTA EL GROSOR", ORANGE)
    for i, (x, nm, th, el) in enumerate(((290, "CHAPA FINA", 30, 26), (790, "PIEZA GRUESA", 120, 52))):
        a = pop(t, .15 + i * vw(D, s, 0, .5), .3)
        if a <= 0: continue
        c.save(); c.translate(x, 960); c.scale(a, a); c.translate(-x, -960)
        card(c, x - 230, 640, x + 230, 1290, 1, tint=(24, 30, 44), edge=(90, 100, 130))
        rrect(c, x - 160, 1080, x + 160, 1080 + th, 6, P((150, 158, 174)))
        _elec(c, (x - 140, 960), 0, L=280, d=el * 1.5)
        _lab(c, nm, x, 740, 36, WHITE); _lab(c, "FINO" if i == 0 else "GRUESO", x, 1230, 40, ORANGE)
        c.restore()
    c.restore()

def di_fallo(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "FUERA DE RANGO", RED)
    t1 = vw(D, s, 1, 0)
    a1 = pop(t, .15, .3); a2 = pop(t, t1, .3)
    for a, y, nm, col, hot in ((a1, 620, "POCO: SE PEGA", RED, 0.0), (a2, 960, "MUCHO: SE PONE ROJO", RED, 1.0)):
        if a <= 0: continue
        c.save(); c.translate(540, y + 140); c.scale(a, a); c.translate(-540, -(y + 140))
        card(c, 50, y, 1030, y + 280, 1, tint=(40, 28, 32), edge=(150, 70, 80))
        _elec(c, (90, y + 140), 0, L=470, d=80, hot=hot)
        _lab(c, nm, 800, y + 170, 36, (255, 160, 160)); _ko(c, 960, y + 60)
        c.restore()
    c.restore()

reg("h_diam", "Diámetro del electrodo y amperaje", [
    SH("hook", sh_hook([("EL GROSOR MANDA", WHITE), ("EL AMPERAJE", ORANGE)], di_hook), sfx=[(0, "pop"), ("v1.0", "ding")]),
    SH("rangos", di_rangos, tr="whip", min=9.0, sfx=[(.2, "pop"), ("v1.0", "pop"), ("v1.5", "pop")]),
    SH("chapa", di_chapa, tr="whip", min=4.5, sfx=[(.2, "pop"), ("v0.5", "pop")]),
    SH("fallo", di_fallo, tr="flash", min=6.0, sfx=[(.2, "pop"), ("v0.5", "buzz")]),
    SH("close", sh_despedida("¡GUÁRDALO!", "Y MIRA LA CAJA", "asentir", "guardar"), tr="zoom", min=5.0, sfx=[(.15, "impact"), (.7, "pop"), ("v1.0", "ding")]),
], None)

# ================================================================ h_tobera
CUPS = ((4, "1/4\"", "6,4"), (5, "5/16\"", "8"), (6, "3/8\"", "9,5"), (7, "7/16\"", "11"), (8, "1/2\"", "12,7"))

def _cup(c, x, y, w, T, gas=1.0, a=1.0, num=None):
    """tobera TIG de frente en corte: boca ancha w, tungsteno al centro"""
    c.save()
    pa = skia.Path(); pa.moveTo(x - w * .5, y); pa.lineTo(x - w * .3, y - 150); pa.lineTo(x + w * .3, y - 150); pa.lineTo(x + w * .5, y); pa.close()
    c.drawPath(pa, P((236, 170, 190), a)); c.drawPath(pa, P(INK, a, stroke=6))
    rrect(c, x - 8, y - 130, x + 8, y + 40, 4, P((196, 198, 208), a))
    if gas > 0:
        for i in range(7):
            off = (i - 3) / 3 * w * .42; ph = (T * 1.4 + i * .17) % 1
            c.drawLine(x + off, y + 20 + ph * 70, x + off * 1.15, y + 60 + ph * 70, P((140, 210, 255), .6 * a * gas * (1 - ph), stroke=7))
    if num is not None: text(c, f"#{num}", x, y - 70, font("black", 44), INK, a, align="c", stroke=0)
    c.restore()

def to_hook(c, t, T, D, s):
    c.save(); _bg(c, T)
    k = pop(t, 0, .4)
    c.save(); c.translate(540, 1000); c.scale(2.2 * k, 2.2 * k); c.translate(-540, -1000); _cup(c, 540, 1020, 190, T, num=6); c.restore()
    tb = vw(D, s, 1, 0)
    if t > tb - .05:
        b = pop(t, tb, .3); pill(c, "6/16 DE PULGADA", 540, 1270, b, 50, rgb=(255, 214, 40), border=ORANGE)
    c.restore()

def to_escala(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "DEL 4 AL 8", ORANGE)
    for i, (n, inch, mm) in enumerate(CUPS):
        x = 130 + i * 205; a = pop(t, .15 + i * .25, .3)
        if a <= 0: continue
        c.save(); c.translate(x, 1000); c.scale(a, a); c.translate(-x, -1000)
        _cup(c, x, 1000, float(mm.replace(',', '.')) * 13.5, T, gas=0, num=n)
        c.restore()
        _lab(c, mm, x, 1130, 40, WHITE, a); _lab(c, "mm", x, 1180, 28, GRY, a)
    tb = vw(D, s, 1, 0)
    if t > tb - .1: pill(c, "MÁS ALTO, MÁS ANCHA", 540, 1290, pop(t, tb, .3), 44, rgb=(255, 214, 40), border=ORANGE)
    c.restore()

def to_uso(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "¿CUÁL USO?", ORANGE)
    for i, (x, nm, w, a0, sub) in enumerate(((290, "ESTRECHA", 120, .15, "VES Y LLEGAS"), (790, "ANCHA", 230, vw(D, s, 1, 0), "MÁS PROTECCIÓN"))):
        a = pop(t, a0, .3)
        if a <= 0: continue
        c.save(); c.translate(x, 960); c.scale(a, a); c.translate(-x, -960)
        card(c, x - 230, 640, x + 230, 1290, 1, tint=(24, 30, 44), edge=(90, 100, 130))
        _cup(c, x, 960, w, T, gas=1.0)
        _lab(c, nm, x, 740, 44, WHITE); _lab(c, sub, x, 1230, 30, ORANGE)
        c.restore()
    c.restore()

def to_caudal(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "MÁS ANCHA, MÁS GAS", (140, 210, 255))
    k = pop(t, 0, .4)
    c.save(); c.translate(540, 1000); c.scale(1.6 * k, 1.6 * k); c.translate(-540, -1000); _cup(c, 540, 1040, 210, T, gas=1.0); c.restore()
    p = pop(t, vw(D, s, 0, .4), .3)
    if p > 0: pill(c, "ALGO MÁS DE CAUDAL", 540, 1290, p, 44, rgb=(140, 210, 255), border=(90, 170, 255))
    c.restore()

reg("h_tobera", "Número de la tobera TIG", [
    SH("hook", sh_hook([("EL NÚMERO", WHITE), ("DE TU TOBERA", ORANGE)], to_hook), sfx=[(0, "pop"), ("v1.0", "ding")]),
    SH("escala", to_escala, tr="whip", min=7.0, sfx=[(.2, "pop"), (.5, "pop"), (.8, "pop"), ("v1.0", "ding")]),
    SH("uso", to_uso, tr="whip", min=5.5, sfx=[(.2, "pop"), ("v1.0", "pop")]),
    SH("caudal", to_caudal, tr="flash", min=4.0, sfx=[(.2, "gas"), ("v0.5", "pop")]),
    SH("close", sh_despedida("¡MÁNDASELO!", "A QUIEN NO SABE QUÉ TOBERA LLEVA", "pensar", "enviar"), tr="zoom", min=5.0, sfx=[(.15, "impact"), (.7, "pop"), ("v1.0", "ding")]),
], None)
