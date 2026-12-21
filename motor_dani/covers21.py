"""Portadas 21/12: h_ciclo, h_diam, h_tobera. python3 covers21.py [id...] -> covers/<id>.jpg"""
import sys, os, math
import run_proc
from n17 import *
from covers import bg, headline, brand, zin, WHITE_
from procesos import pill, rrect
from n31 import _elec
from n32 import _cup, _plate, _ring

def cv_ciclo(c):
    bg(c, (20, 24, 38), (8, 10, 16))
    zin(c, 1.0, 540, 1050)
    _plate(c, 540, 930, 1.15, 0, hl=0)
    _ring(c, 330, 1330, 130, 1, 1, w=44); text(c, "10 MIN", 330, 1350, font("black", 50), WHITE_, 1, align="c", stroke=6)
    pill(c, "6 SOLDANDO", 760, 1300, 1, 42, rgb=(120, 255, 170), border=(60, 200, 110))
    pill(c, "4 DESCANSO", 760, 1390, 1, 42, rgb=(255, 150, 150), border=(232, 52, 52))
    c.restore()
    headline(c, [("¿60 % DE QUÉ?", WHITE_), ("EN TU MÁQUINA", ORANGE)], y=300, sz=130); brand(c)

def cv_diam(c):
    bg(c, (24, 22, 30), (8, 10, 16))
    zin(c, 1.0, 540, 1050)
    for i, (nm, rg, th) in enumerate((("2,5 mm", "60-90 A", 40), ("3,2 mm", "90-130 A", 56), ("4 mm", "130-180 A", 76))):
        y = 700 + i * 250
        rrect(c, 60, y, 1020, y + 210, 36, P((26, 30, 44), .95)); rrect(c, 60, y, 1020, y + 210, 36, P((70, 78, 102), stroke=5))
        _elec(c, (100, y + 105), 0, L=520, d=th * 1.6)
        text(c, nm, 830, y + 90, font("black", 60), WHITE_, 1, align="c", stroke=8); text(c, rg, 830, y + 165, font("black", 56), ORANGE, 1, align="c", stroke=8)
    c.restore()
    headline(c, [("EL GROSOR MANDA", WHITE_), ("EL AMPERAJE", ORANGE)], y=300, sz=120); brand(c)

def cv_tobera(c):
    bg(c, (22, 20, 34), (8, 10, 16))
    zin(c, 1.0, 540, 1050)
    for i, (n, mm, lb) in enumerate(((4, 6.35, "6,4"), (5, 7.94, "8"), (6, 9.53, "9,5"), (7, 11.1, "11"), (8, 12.7, "12,7"))):
        x = 130 + i * 205; _cup(c, x, 1000, mm * 17, 0, gas=0, num=n)
        text(c, lb, x, 1120, font("black", 44), WHITE_, 1, align="c", stroke=6)
    text(c, "mm DE BOCA", 540, 1200, font("black", 44), (150, 160, 190), 1, align="c", stroke=0)
    pill(c, "DIECISEISAVOS DE PULGADA", 540, 1330, 1, 44, rgb=(255, 214, 40), border=ORANGE)
    c.restore()
    headline(c, [("EL NÚMERO", WHITE_), ("DE TU TOBERA", ORANGE)], y=300, sz=130); brand(c)

COV = {"h_ciclo": cv_ciclo, "h_diam": cv_diam, "h_tobera": cv_tobera}
if __name__ == "__main__":
    ids = sys.argv[1:] or list(COV); os.makedirs("covers", exist_ok=True)
    surf = skia.Surface(W, H); c = surf.getCanvas()
    for i in ids:
        c.clear(skia.Color(0, 0, 0)); COV[i](c); surf.makeImageSnapshot().save(f"covers/{i}.jpg", skia.kJPEG, 93); print("ok", i)
