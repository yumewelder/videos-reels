import sys; sys.path.insert(0, "/home/claude/video/v7")
import largo_el as E
from largo_el import *
from PIL import Image
E.CUR["sid"] = "hook"
def scene(c):
    t = 9.0; T = 9.0
    def draw(c, t, T):
        X = [2400, 2800, 3200]; N = ["6013", "7018", "6010"]; RGB = [GRN_C, ORANGE, YEL]
        for x, n, r in zip(X, N, RGB):
            chalk_rect(c, x - 175, 730, x + 175, 950, 1.0)
            chalk_text(c, n, x, 880, 110, 1.0, r, align="c")
        pass
    cam = Cam([(0, 2480, 790, .8), (20, 2480, 790, .8)], shake=0, seed=1)
    board_scene(c, t, T, 20, draw, [], dani_x=1830, free=[(0, 20, "sorpresa")], cam=cam)
    f1 = font("black", 190); f2 = font("black", 190)
    text(c, "ELECTRODOS", 70, 250, f1, ORANGE, 1, stroke=36); text(c, "¿CUÁL ELEGIR?", 70, 450, f2, WHITE, 1, stroke=36)
    text(c, "ES EL TUYO?", 80, 525, f2, WHITE, 1, stroke=34) if False else None
c = E.SURF.getCanvas(); c.clear(col((10, 12, 18))); scene(c)
img = E.SURF.makeImageSnapshot(); img.save("/tmp/th_raw.png", skia.kPNG)
Image.open("/tmp/th_raw.png").convert("RGB").resize((1280, 720), Image.LANCZOS).save("/home/claude/largo_el/miniatura_electrodos.jpg", quality=92)
