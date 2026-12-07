# portada.py <video.mp4> <segundo> <salida.jpg> "LÍNEA 1|LÍNEA 2|LÍNEA 3" "PALABRA_AMARILLA"
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
vid, sec, out, lines, accent = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split('|'), sys.argv[5]
if vid.endswith('.png'): src = vid
else:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', sec, '-i', vid, '-frames:v', '1', '/tmp/_f.png'], check=True); src = '/tmp/_f.png'
im = Image.open(src).convert('RGB').resize((1080, 1920))
im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(1))).enhance(0.8)
ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(1920):  # degradado oscuro arriba y abajo
    a = int(170 * max(0, 1 - y / 700) + 170 * max(0, (y - 1300) / 620)); d.line([(0, y), (1080, y)], fill=(5, 8, 18, min(220, a)))
im = Image.alpha_composite(im.convert('RGBA'), ov); d = ImageDraw.Draw(im)
T = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
Y = (255, 210, 63)
# aro del 30
cx, cy, r = 540, 470, 120
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(5, 8, 18, 230), outline=Y, width=22)
f30 = ImageFont.truetype(T, 120); d.text((cx, cy + 4), '30', font=f30, fill=Y, anchor='mm')
# título: el tamaño se ajusta al ancho
y = 700
for ln in lines:
    size = 130
    while size > 60 and ImageFont.truetype(T, size).getlength(ln) > 960: size -= 4
    f = ImageFont.truetype(T, size)
    words = ln.split(' '); total = f.getlength(ln); x = 540 - total / 2
    for i, w in enumerate(words):
        col = Y if accent and accent.upper() in w.upper() else (255, 255, 255)
        d.text((x, y), w, font=f, fill=col, stroke_width=14, stroke_fill=(5, 8, 18))
        x += f.getlength(w + ' ')
    y += int(size * 1.18)
fb = ImageFont.truetype(T, 54)
d.text((540, 1560), 'TE LO EXPLICO EN 30', font=fb, fill=(255, 255, 255), anchor='mm', stroke_width=8, stroke_fill=(5, 8, 18))
im.convert('RGB').save(out, quality=92)
print(out)
