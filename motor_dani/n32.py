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
CUPS = ((4, "1/4\"", 6.35, "6,4"), (5, "5/16\"", 7.94, "8"), (6, "3/8\"", 9.53, "9,5"), (7, "7/16\"", 11.1, "11"), (8, "1/2\"", 12.7, "12,7"))
CER = [skia.Color(214, 118, 142), skia.Color(255, 206, 214), skia.Color(246, 160, 178), skia.Color(200, 100, 126)]

def _cup(c, x, yb, w, T, gas=1.0, a=1.0, num=None, h=190, cut=False):
    """tobera TIG en corte: cerámica brillante, cuerpo del difusor, tungsteno y gas; x centro, yb boca"""
    c.save()
    wt = w * .62
    pa = skia.Path(); pa.moveTo(x - w / 2, yb); pa.lineTo(x - wt / 2, yb - h); pa.lineTo(x + wt / 2, yb - h); pa.lineTo(x + w / 2, yb); pa.close()
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(x - w / 2, 0), (x + w / 2, 0)], CER, [0, .3, .65, 1])); g.setAlphaf(a)
    c.drawPath(pa, g)
    if cut:
        ins = 15; pi = skia.Path(); pi.moveTo(x - w / 2 + ins * 1.3, yb); pi.lineTo(x - wt / 2 + ins, yb - h + ins); pi.lineTo(x + wt / 2 - ins, yb - h + ins); pi.lineTo(x + w / 2 - ins * 1.3, yb); pi.close()
        c.drawPath(pi, P((20, 24, 38), a))
        rrect(c, x - wt / 2 + ins - 2, yb - h + ins, x + wt / 2 - ins + 2, yb - h + ins + 40, 4, P((130, 136, 150), a))      # difusor
        if gas > 0:
            for i in range(7):
                off = (i - 3) / 3 * (w * .36); ph = (T * 1.2 + i * .15) % 1
                c.drawLine(x + off * .8, yb - h + 70 + ph * (h * .9), x + off, yb - h + 100 + ph * (h * .9), P((150, 215, 255), .75 * a * gas * (1 - ph * .5), stroke=6))
        c.save(); c.clipPath(pi, True); rrect(c, x - 8, yb - h + ins, x + 8, yb + 34, 4, P((222, 224, 234), a)); c.restore()
        rrect(c, x - 8, yb - 70, x + 8, yb + 34, 4, P((222, 224, 234), a))
    c.drawPath(pa, P(INK, a, stroke=6))
    if not cut:
        for fr in (.18, .3):
            yy = yb - h * (1 - fr) ; wr = wt + (w - wt) * fr
            c.drawLine(x - wr / 2 + 4, yy, x + wr / 2 - 4, yy, P((150, 70, 96), .55 * a, stroke=3))
        c.drawLine(x - w * .30, yb - 14, x - wt * .30, yb - h + 14, P((255, 240, 244), .55 * a, stroke=max(5, w * .035)))
    c.drawOval(R(x - w / 2 - 6, yb - 14, x + w / 2 + 6, yb + 12), P((246, 164, 182), a)); c.drawOval(R(x - w / 2 - 6, yb - 14, x + w / 2 + 6, yb + 12), P(INK, a, stroke=5))
    if not cut:
        c.drawOval(R(x - w / 2 + 12, yb - 8, x + w / 2 - 12, yb + 8), P((46, 20, 32), a)); rrect(c, x - 7, yb - 4, x + 7, yb + 46, 3, P((226, 228, 238), a))
    if gas > 0:
        for i in range(6):
            off = (i - 2.5) / 2.5 * w * .44; ph = (T * 1.3 + i * .17) % 1
            c.drawLine(x + off, yb + 20 + ph * 70, x + off * 1.1, yb + 56 + ph * 70, P((150, 215, 255), .65 * a * gas * (1 - ph), stroke=7))
    if num is not None: text(c, f"#{num}", x, yb - h * .38 + 10, font("black", int(max(34, min(70, w * .28)))), INK, a, align="c", stroke=0)
    c.restore()

def _dim(c, x, y, w, label, col=ORANGE, size=40, a=1.0):
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a))
    c.drawLine(x - w / 2, y, x + w / 2, y, P(col, 1, stroke=5))
    for sx in (-1, 1): c.drawLine(x + sx * w / 2, y - 16, x + sx * w / 2, y + 16, P(col, 1, stroke=5))
    text(c, label, x, y + 58, font("black", size), WHITE, 1, align="c", stroke=7); c.restore()

def to_hook(c, t, T, D, s):
    c.save(); _bg(c, T)
    k = pop(t, 0, .4)
    c.save(); c.translate(540, 900); c.scale(k, k); c.translate(-540, -900)
    _cup(c, 540, 960, 300, T, num=6, h=330)
    c.restore()
    tb = vw(D, s, 1, 0)
    if t > tb - .05:
        b = clamp((t - tb) / .5); w = 300
        rrect(c, 390, 1060, 390 + w * b, 1100, 6, P((60, 70, 96)))
        for i in range(7):
            x = 390 + i * 50
            if x - 390 <= w * b + 1: c.drawLine(x, 1050, x, 1112, P(WHITE if i in (0, 6) else (150, 160, 190), 1, stroke=4))
        _lab(c, "6 × 1/16\"", 540, 1180, 52, ORANGE, clamp(b * 2 - .3))
    c.restore()

def to_escala(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "DEL 4 AL 8", ORANGE)
    for i, (n, inch, mm, lb) in enumerate(CUPS):
        x = 112 + i * 214; a = pop(t, .15 + i * .25, .3)
        if a <= 0: continue
        c.save(); c.translate(x, 960); c.scale(a, a); c.translate(-x, -960)
        _cup(c, x, 980, mm * 15.5, T, gas=0, num=n, h=190)
        c.restore()
        _dim(c, x, 1080, mm * 15.5, lb + " mm", WHITE, 34, a)
    tb = vw(D, s, 1, 0)
    if t > tb - .1: pill(c, "MÁS ALTO, MÁS ANCHA", 540, 1290, pop(t, tb, .3), 44, rgb=(255, 214, 40), border=ORANGE)
    c.restore()

def _plate_h(c, x0, x1, y, th=26, a=1.0): rrect(c, x0, y, x1, y + th, 6, P((150, 158, 174), a)); c.drawLine(x0, y, x1, y, P((226, 230, 240), a, stroke=3))

def to_uso(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "¿CUÁL USO?", ORANGE)
    for i, (x, nm, w, a0, sub) in enumerate(((290, "ESTRECHA", 120, .15, "VES Y LLEGAS"), (790, "ANCHA", 230, vw(D, s, 1, 0), "MÁS PROTECCIÓN"))):
        a = pop(t, a0, .3)
        if a <= 0: continue
        c.save(); c.translate(x, 960); c.scale(a, a); c.translate(-x, -960)
        card(c, x - 230, 640, x + 230, 1290, 1, tint=(24, 30, 44), edge=(90, 100, 130))
        if i == 0:
            _plate_h(c, x - 210, x + 130, 1130); rrect(c, x + 120, 880, x + 146, 1156, 6, P((150, 158, 174)))
            _cup(c, x + 30, 1112, w, T, gas=1.0, h=170)
            glow(c, x + 30, 1118, 50, (255, 235, 190), .5 * pulse(T, 30, .2))
        else:
            _plate_h(c, x - 210, x + 210, 1130)
            _cup(c, x, 1112, w, T, gas=1.0, h=170)
            c.drawOval(R(x - 120, 1118, x + 120, 1146), P((120, 190, 255), .35))
            for sd in (-1, 1): c.drawLine(x + sd * 112, 1108, x + sd * 112, 1142, P((140, 210, 255), .9, stroke=4))
        _lab(c, nm, x, 740, 44, WHITE); _lab(c, sub, x, 1232, 30, ORANGE)
        c.restore()
    c.restore()

def to_caudal(c, t, T, D, s):
    c.save(); _bg(c, T); title_bar(c, t, "MÁS ANCHA, MÁS GAS", (140, 210, 255))
    k = pop(t, 0, .4)
    c.save(); c.translate(540, 1000); c.scale(1.2 * k, 1.2 * k); c.translate(-540, -1000)
    _cup(c, 540, 1000, 250, T, gas=1.4, h=200); _plate_h(c, 190, 890, 1090)
    c.restore()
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
