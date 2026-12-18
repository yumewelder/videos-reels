# mezcla.py <id> -> <id>/assets/audio.wav (voz + música rítmica con ducking + efectos), -14 LUFS aprox.
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, lfilter, resample_poly
vid = sys.argv[1]; D = f'/home/claude/noche/{vid}'
T = json.load(open(f'{D}/timeline.json'))
SR = 48000; N = int((T['duration']) * SR)
voz24, _ = sf.read(f'{D}/assets/voz.wav'); voz = resample_poly(voz24, 2, 1); voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
rng = np.random.default_rng(5)
def tt(d): return np.arange(int(d * SR)) / SR
def env(n, a=.003, r=.2): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)
def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return lfilter(b, a, x)
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def put(o, x, t, g=1.0):
    i = int(t * SR); j = min(len(o), i + len(x))
    if i < len(o) and j > i: o[i:j] += g * x[:j - i]
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
# ---------- música: 100 BPM, pad + bajo + bombo suave + charles
BPM = {'airbag': 104, 'nudillos': 96, 'tunel': 90, 'estornudo': 100, 'cerradura': 94, 'hielo': 92, 'agujero': 84, 'sol': 88, 'nevera': 98, 'barco': 92, 'estela': 100}.get(vid, 96); B = 60 / BPM
KEY = {'airbag': [57, 53, 48, 55], 'nudillos': [50, 46, 53, 48], 'tunel': [52, 48, 55, 50], 'estornudo': [55, 52, 48, 50], 'cerradura': [53, 50, 46, 48], 'hielo': [57, 55, 52, 50], 'agujero': [45, 41, 48, 43], 'sol': [52, 48, 45, 47], 'nevera': [55, 50, 52, 48], 'barco': [50, 53, 48, 45], 'estela': [57, 52, 55, 50]}.get(vid, [50, 46, 53, 48])
mus = np.zeros(N)
end_music = T['duration'] - 0.3
t = 0.0; bar = 0
while t < end_music:
    root = KEY[bar % 4]
    for iv in (0, 7, 12, 16):                       # acorde de pad
        d = 4 * B; x = tt(d); f = mtof(root + iv)
        pad = (np.sin(2 * np.pi * f * x) + .3 * np.sin(2 * np.pi * 2.003 * f * x)) * np.minimum(1, x / .4) * np.minimum(1, (d - x) / .5)
        put(mus, pad * .028, t)
    for b in range(4):                              # bajo y percusión
        tb = t + b * B
        if tb < T['intro'][1] - 0.2: continue
        x = tt(B * .9); put(mus, np.sin(2 * np.pi * mtof(root - 12) * x) * env(len(x), .005, .25) * .12, tb)
        k = tt(.25); f = 120 * np.exp(-k * 20) + 45; put(mus, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k * 14) * .22, tb)
        h = rng.standard_normal(int(.04 * SR)); put(mus, bp(h, 6000, 12000) * env(len(h), .001, .012) * .05, tb + B / 2)
        if b % 2 == 1: s = rng.standard_normal(int(.15 * SR)); put(mus, bp(s, 900, 5000) * env(len(s), .002, .05) * .06, tb)
    t += 4 * B; bar += 1
mus *= np.minimum(1, (T['duration'] - tt(T['duration'])[:N]) / 1.0)
# ducking: la música baja cuando hay voz
e = np.abs(voz); e = lp(e, 8); e = e / (e.max() + 1e-9)
duck = 1 - 0.6 * np.clip(e * 6, 0, 1)
mus *= duck
# ---------- efectos
fx = np.zeros(N)
def whoosh(d=.45, g=.5):
    n = int(d * SR); x = bp(rng.standard_normal(n), 400, 4000); return x * np.sin(np.pi * np.arange(n) / n) ** 2 * g
def impact():
    k = tt(.6); return (np.sin(2 * np.pi * (55 + 80 * np.exp(-k * 25)) * k) * np.exp(-k * 7) + lp(rng.standard_normal(len(k)), 800) * np.exp(-k * 18) * .5) * .6
def tick(): x = tt(.03); return np.sin(2 * np.pi * 1900 * x) * env(len(x), .001, .008) * .12
def pop(f=900): x = tt(.12); return np.sin(2 * np.pi * f * (1 + 3 * np.exp(-x * 40)) * x) * env(len(x), .002, .04) * .35
def ding():
    x = tt(1.4); return sum(np.sin(2 * np.pi * f * x) * g for f, g in ((1318, 1), (2637, .3))) * env(len(x), .002, .45) * .3
put(fx, impact(), 0.05, .8); put(fx, whoosh(.5, .6), 0.0)
bs, be = T['body_start'], T['body_end']
for s in range(30): put(fx, tick(), bs + s * (be - bs) / 30)        # tic del contador
for i, seg in enumerate(T['body']):
    if i > 0: put(fx, whoosh(.35, .35), seg[0] - .25)
put(fx, ding(), be); put(fx, pop(1200), T['outro'][0] + .1); put(fx, pop(800), T['outro'][0] + 1.4)
S = [s[0] for s in T['body']]
if vid == 'airbag':
    put(fx, impact(), S[0] + .3, 1.0)                                  # choque
    x = tt(.08); put(fx, bp(rng.standard_normal(len(x)), 2000, 8000) * env(len(x), .001, .02) * .6, S[2] + .4)   # chispa
    x = tt(.7); boom = lp(rng.standard_normal(len(x)), 1500) * env(len(x), .002, .18) * 1.2; put(fx, boom, S[4] + .2)  # inflado
    x = tt(1.2); put(fx, bp(rng.standard_normal(len(x)), 300, 2500) * np.exp(-x * 2.2) * .25, S[5] + .9)            # desinflado (siseo)
if vid == 'nudillos':
    for tc in (S[2] + 1.0, 0.9):
        x = tt(.05); put(fx, (bp(rng.standard_normal(len(x)), 1500, 7000) * env(len(x), .0005, .008)) * 1.4, tc)     # crac
    x = tt(.4); put(fx, np.sin(2 * np.pi * (300 + 600 * x) * x) * env(len(x), .01, .15) * .15, S[2] + .9)          # burbuja
if vid == 'estornudo':
    x = tt(1.0); put(fx, bp(rng.standard_normal(len(x)), 300, 2000) * np.minimum(1, x / .8) * .3, S[2] + .2)          # inspiración
    x = tt(.9); put(fx, lp(rng.standard_normal(len(x)), 3000) * env(len(x), .003, .25) * 1.3, S[3] + .5)             # ¡achís!
    put(fx, whoosh(1.2, .6), S[5] + .3)
if vid == 'cerradura':
    def clk(): x = tt(.05); return (bp(rng.standard_normal(len(x)), 2500, 9000) * env(len(x), .0005, .01)) * 1.0
    for i in range(5): put(fx, clk(), S[3] + .4 + i * .35)
    put(fx, clk(), S[4] + 1.6, 1.4); put(fx, clk(), S[4] + 1.7, 1.4)
    x = tt(.5); put(fx, bp(rng.standard_normal(len(x)), 150, 900) * env(len(x), .01, .15) * .6, S[5] + 1.5)        # tope, no gira
if vid == 'hielo':
    for i in range(14):
        x = tt(.03); put(fx, bp(rng.standard_normal(len(x)), 3000, 10000) * env(len(x), .0005, .006) * (0.4 + 0.6 * rng.random()), S[3] + .3 + i * .09 + rng.random() * .05)
    x = tt(.8); put(fx, lp(rng.standard_normal(len(x)), 1800) * env(len(x), .005, .2) * .8, S[4] + .3)
    put(fx, ding(), S[3] + 1.8, .5)
if vid == 'agujero':
    x = tt(T['duration']); rum = lp(rng.standard_normal(len(x)), 90) * 2.2 + np.sin(2 * np.pi * 38 * x) * .05
    put(fx, rum * np.minimum(1, x / 2), 0)
    x = tt(2.4); put(fx, np.sin(2 * np.pi * np.cumsum(300 + 900 * (x / 2.4) ** 2) / SR) * env(len(x), .3, 1.6) * .08, S[2] + .2)   # estiramiento
    x = tt(3.0); put(fx, np.sin(2 * np.pi * np.cumsum(500 * np.exp(-x)) / SR) * np.exp(-x * .8) * .09, S[4] + .4)               # se apaga
if vid == 'sol':
    put(fx, impact(), S[2] + .3, 1.2); put(fx, whoosh(1.0, .6), S[2] + 1.6)
    x = tt(4.0); put(fx, bp(rng.standard_normal(len(x)), 200, 2500) * np.minimum(1, x / 1.5) * .12, S[4] + .2)   # viento helado
if vid == 'nevera':
    x = tt(4.5); hum = (np.sin(2 * np.pi * 50 * x) + .5 * np.sin(2 * np.pi * 100 * x)) * .08 * np.minimum(1, x / .3) * np.minimum(1, (4.5 - x) / .5); put(fx, hum, S[3] + .2)
    x = tt(1.2); put(fx, bp(rng.standard_normal(len(x)), 2000, 8000) * env(len(x), .05, .5) * .25, S[1] + .6)   # siseo al evaporarse
if vid == 'barco':
    x = tt(.8); put(fx, lp(rng.standard_normal(len(x)), 1200) * env(len(x), .005, .25) * .9, S[0] + 1.2)    # chapuzón del bloque
    x = tt(2.0); put(fx, bp(rng.standard_normal(len(x)), 300, 1500) * env(len(x), .4, .9) * .25, S[3] + .5)  # agua
    x = tt(1.6); put(fx, lp(rng.standard_normal(len(x)), 600) * env(len(x), .2, .8) * .6, S[5] + 1.0)        # se hunde
if vid == 'estela':
    x = tt(T['duration']); put(fx, bp(rng.standard_normal(len(x)), 120, 900) * .05 * np.minimum(1, x / 1.5), 0)  # rumor de motor
    for i in range(10): put(fx, tick(), S[3] + .5 + i * .07, .8)
if vid == 'tunel':
    x = tt(be - S[1]); wind = bp(rng.standard_normal(len(x)), 200, 3000) * .18
    sp = np.clip(1 - np.abs((x - (S[2] + 1 - S[1])) / 9), 0.15, 1); put(fx, wind * sp, S[1])                       # viento
    put(fx, whoosh(.8, .7), S[2] + .2)

import importlib.util
_sp = importlib.util.spec_from_file_location('esc', f'/home/claude/noche/escenas/{vid}.py'); _E = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_E)
if hasattr(_E, 'CUTS'):
    CU = _E.CUTS(T)
    for c in CU[1:]: put(fx, whoosh(.3, .4), c - .08)
    if vid == 'fruta':
        for k in range(14):                                                      # niebla (spray)
            pass
        x = tt(1.2); put(fx, bp(rng.standard_normal(len(x)), 3000, 9000) * env(len(x), .05, .4) * .35, 3.3)
        put(fx, tick(), CU[1] + .5, 1.5)
        for j in range(4): put(fx, pop(700 + 120 * j), CU[2] + .25 + j * .2)
        for j in range(5): put(fx, pop(900 + 100 * j), CU[2] + 1.0 + j * .15)
        for b_ in (CU[3] + 1.0, CU[3] + 1.12):
            x = tt(.12); put(fx, np.sin(2 * np.pi * 1800 * x) * env(len(x), .002, .06) * .5, b_)        # pitido de caja
        for j in range(3): put(fx, pop(600 + 200 * j), CU[4] + .2 + j * .3)
        for i_ in range(28): put(fx, tick(), CU[5] + .1 + i_ * .083, .7)                                  # dados
        for tx in (CU[6] + .9, CU[6] + 1.5): put(fx, impact(), tx, .8)                                    # sellos de NO
        put(fx, ding(), CU[8] + .9, .8); put(fx, ding(), CU[10] + .8, 1.0)
        x = tt(.9); put(fx, bp(rng.standard_normal(len(x)), 500, 3000) * env(len(x), .1, .3) * .3, CU[9] + .5)   # se despega

    if vid == 'boli':
        for j in range(3): put(fx, pop(800 + 150 * j), CU[2] + .2 + j * .25)
        put(fx, impact(), CU[4] + .5, .6); put(fx, ding(), CU[4] + 1.2, .6)
        x = tt(.06); put(fx, bp(rng.standard_normal(len(x)), 1500, 7000) * env(len(x), .0005, .01) * 1.3, CU[5] + 1.2)
        x = tt(2.0); put(fx, bp(rng.standard_normal(len(x)), 300, 2500) * np.minimum(1, x / .5) * np.minimum(1, (2.0 - x) / .4) * .25, CU[3] + .1)
        put(fx, impact(), CU[6] + 1.6, .7)
        x = tt(2.5); put(fx, bp(rng.standard_normal(len(x)), 300, 2500) * np.minimum(1, x / .4) * np.minimum(1, (2.5 - x) / .5) * .22, CU[7] + .4)
        put(fx, impact(), CU[8] + .2, 1.0); put(fx, ding(), CU[8] + 1.2, 1.0)
    if vid == 'surtidor':
        for tt_ in (CU[2] + .2,): put(fx, pop(900), tt_)
        x = tt(1.4); put(fx, np.sin(2 * np.pi * np.cumsum(90 + 60 * np.minimum(1, x)) / SR) * np.minimum(1, x / .3) * .12, CU[6] + .1)
        put(fx, ding(), CU[6] + 2.2, .9); put(fx, impact(), CU[7] + .7, .7); put(fx, ding(), CU[8] + .5, .9)
    if vid == 'saltar':
        W_ = T['words']
        def wtm(pat, after):
            for w_ in W_:
                if w_[1] >= after - .05 and w_[0].lower().strip('.,¿?¡!') in pat: return w_[1]
            return None
        Jt = wtm(('saltan',), CU[2]) or CU[2] + 2.0
        for n_, pat in enumerate((('tres', '3'), ('dos', '2'), ('uno', '1'))):
            tc_ = wtm(pat, CU[2]) or Jt - 1.2 + n_ * .4
            put(fx, pop(500 + 120 * n_), tc_, 1.0)
        for i_ in range(16): put(fx, tick(), CU[1] + .5 + i_ * ((CU[2] - CU[1] - 1.2) / 16), .9)          # contador de personas
        x = tt(.6); put(fx, bp(rng.standard_normal(len(x)), 200, 2500) * np.minimum(1, x / .3) * .35, Jt - .3)   # impulso
        put(fx, whoosh(.7, .5), Jt)
        put(fx, impact(), Jt + .75, 1.3)                                                                        # aterrizaje
        x = tt(CU[4] - CU[3]); put(fx, lp(rng.standard_normal(len(x)), 140) * 2.0 * np.minimum(1, x / .6) * np.minimum(1, (len(x) / SR - x) / .1), CU[3])  # retumbar
        x = tt(CU[4] - CU[3] - .3); put(fx, np.sin(2 * np.pi * np.cumsum(120 + 700 * (x / x[-1]) ** 2) / SR) * .08 * np.minimum(1, x / .5), CU[3] + .2)    # alejarse
        put(fx, impact(), CU[3] + .9, .7)
        put(fx, ding(), CU[4] + .3, .6)                                                                         # calma
        x = tt(1.2); put(fx, np.sin(2 * np.pi * np.cumsum(180 * np.exp(x * 2.6)) / SR) * np.minimum(1, x / .2) * .09, CU[6] + .0)   # zoom al átomo
        put(fx, whoosh(.8, .6), CU[6] + .1); put(fx, pop(1100), CU[6] + 1.1, 1.2)
        for a_ in (CU[6] + 2.0, CU[6] + 2.5): put(fx, pop(500), a_, .7)
        put(fx, ding(), CU[7] + .5, 1.0)
    if vid == 'luna':
        x = tt(CU[3] - CU[2] - 0.4); put(fx, np.sin(2 * np.pi * np.cumsum(110 + 520 * (x / x[-1]) ** 2) / SR) * .08 * np.minimum(1, x / .4), CU[2] + .4)   # la Luna se acerca
        put(fx, pop(1000), CU[2] + 1.7, .8)
        x = tt(CU[4] - CU[3]); put(fx, lp(rng.standard_normal(len(x)), 170) * 2.2 * np.minimum(1, x / 1.0) * np.minimum(1, (len(x) / SR - x) / .12), CU[3])   # retumbar de la ola
        put(fx, whoosh(1.2, .6), CU[3] + .6); put(fx, impact(), CU[3] + 2.0, 1.1)
        x = tt(CU[6] - CU[4]); put(fx, lp(rng.standard_normal(len(x)), 900) * (0.12 + 0.1 * np.sin(2 * np.pi * x / 3.2)) * np.minimum(1, x / .6), CU[4])   # mar en calma
        put(fx, ding(), CU[4] + .25, .7); put(fx, pop(1200), CU[4] + 2.4, .8)
        for d_ in range(27): put(fx, tick(), CU[6] + .2 + d_ * ((CU[7] - CU[6] - .6) / 27), .8)                   # días del mes
        put(fx, pop(900), CU[6] + .4, .8); put(fx, ding(), CU[7] + .4, .8)
    if vid == 'tierra':
        x = tt(CU[2] - CU[1]); put(fx, np.sin(2 * np.pi * np.cumsum(90 + 60 * x / x[-1]) / SR) * .06 * np.minimum(1, x / .5), CU[1])      # giro
        Jt = None
        for w_ in T['words']:
            if w_[1] >= CU[2] - .05 and w_[0].lower().strip('.,¿?¡!') == 'frena': Jt = w_[1]; break
        Jt = Jt or CU[2] + 1.0
        put(fx, impact(), Jt, 1.5); put(fx, whoosh(.5, .5), Jt - .1)
        x = tt(CU[5] - CU[3]); put(fx, bp(rng.standard_normal(len(x)), 300, 3500) * (0.1 + 0.28 * np.minimum(1, x / 5.0)) * np.minimum(1, (len(x) / SR - x) / .2), CU[3] - .1)    # viento
        x = tt(CU[6] - CU[5]); put(fx, lp(rng.standard_normal(len(x)), 180) * 2.4 * np.minimum(1, x / 1.2) * np.minimum(1, (len(x) / SR - x) / .15), CU[5]); put(fx, whoosh(1.4, .7), CU[5] + .4)
        put(fx, impact(), CU[5] + 1.6, 1.0)
        put(fx, ding(), CU[6] + .3, .8)
        for m_ in range(12): put(fx, tick(), CU[6] + .2 + m_ * ((CU[7] - CU[6] - .6) / 12), .9)
        put(fx, pop(900), CU[6] + .5, .8); put(fx, ding(), CU[7] + .4, .8)
    if vid == 'hormiga':
        x = tt(1.8); put(fx, np.sin(2 * np.pi * np.cumsum(200 + 900 * (x / x[-1]) ** 2) / SR) * .09 * np.minimum(1, x / .2), 2.0 + 0.0); put(fx, whoosh(.9, .6), 2.0); put(fx, pop(1300), 2.0, 1.0)
        x = tt(CU[3] - CU[2]); put(fx, bp(rng.standard_normal(len(x)), 3000, 9000) * .06 * np.minimum(1, x / 1.5), CU[2])    # lluvia
        Ht = None
        for w_ in T['words']:
            if w_[1] >= CU[2] - .05 and w_[0].lower().strip('.,¿?¡!') == 'bomba': Ht = w_[1] + .35; break
        Ht = Ht or CU[2] + 2.8
        x = tt(1.2); put(fx, np.sin(2 * np.pi * np.cumsum(900 - 600 * x / x[-1]) / SR) * .06, Ht - 1.3); put(fx, impact(), Ht, 1.3); put(fx, bp(rng.standard_normal(int(.6 * SR)), 500, 5000) * np.linspace(1, 0, int(.6 * SR)) * .3, Ht)
        Jm = CU[3] + .9
        x = tt(1.5); put(fx, np.sin(2 * np.pi * np.cumsum(700 - 350 * x / x[-1]) / SR) * .05, Jm); put(fx, whoosh(1.4, .35), Jm)
        put(fx, impact(), Jm + 1.5, .6); put(fx, ding(), Jm + 1.7, .7)
        put(fx, pop(500), CU[4] + .1, 1.0); put(fx, ding(), CU[4] + .35, .8)
        x = tt(CU[5] - CU[4]); put(fx, np.sin(2 * np.pi * np.cumsum(180 + 120 * np.minimum(1, x / 1.0)) / SR) * .07 * np.minimum(1, x / .4), CU[4])
        put(fx, ding(), CU[5] + .25, .6)
        for j_ in range(7): put(fx, pop(300 + 80 * (j_ % 3)), CU[5] + .6 + j_ * .4, .9)
        x = tt(CU[7] - CU[6]); put(fx, bp(rng.standard_normal(len(x)), 250, 2500) * .13 * np.minimum(1, x / .6), CU[6])
        for j_ in range(36): put(fx, tick(), CU[6] + .2 + j_ * ((CU[7] - CU[6] - .5) / 36), 1.1)
        put(fx, pop(900), CU[6] + .4, .8); put(fx, ding(), CU[7] + .4, .8)
    if vid == 'mar':
        for i_ in range(14): put(fx, bp(rng.standard_normal(int(.22 * SR)), 400, 5000) * env(int(.22 * SR), .004, .07) * .5, CU[1] + .3 + i_ * .12 + .03 * (i_ % 3), .8)   # chapuzones
        put(fx, whoosh(.8, .5), CU[1] + .2)
        x = tt(CU[3] - CU[2]); put(fx, lp(rng.standard_normal(len(x)), 170) * 2.2 * np.minimum(1, x / 1.0) * np.minimum(1, (len(x) / SR - x) / .12), CU[2])   # ola imaginada
        put(fx, whoosh(1.2, .6), CU[2] + .6); put(fx, impact(), CU[2] + 2.0, 1.1)
        put(fx, ding(), CU[3] + .3, .8); put(fx, pop(1100), CU[3] + 1.9, .9); put(fx, impact(), CU[3] + .0, .7)
        x = tt(2.6); put(fx, np.sin(2 * np.pi * np.cumsum(180 * np.exp(x * 1.8)) / SR) * np.minimum(1, x / .2) * .08, CU[4])    # zoom out
        put(fx, whoosh(1.0, .5), CU[4] + .1); put(fx, pop(1300), CU[4] + 2.7, 1.0)
        put(fx, whoosh(.6, .4), CU[5] + .1); put(fx, pop(800), CU[5] + .3, .8); put(fx, ding(), CU[5] + 1.7, .9)
        put(fx, ding(), CU[6] + .4, .8)
    if vid == 'coches':
        for i_ in range(30): put(fx, tick(), CU[1] + .3 + i_ * (2.3 / 30), .8)
        x = tt(CU[3] - CU[2]); put(fx, bp(rng.standard_normal(len(x)), 120, 900) * .12 * np.minimum(1, x / .8), CU[2])      # motores
        put(fx, whoosh(.9, .5), CU[2] + .2); put(fx, ding(), CU[2] + 1.8, .6)
        put(fx, whoosh(.8, .5), CU[3] + .0)
        for i_ in range(34): put(fx, tick(), CU[3] + .5 + i_ * ((CU[4] - CU[3] - 1.2) / 34), .8)
        put(fx, impact(), CU[3] + .6, .6); put(fx, ding(), CU[4] - .4, .7)
        put(fx, whoosh(1.2, .6), CU[4] + .0)
        x = tt(2.4); put(fx, np.sin(2 * np.pi * np.cumsum(140 + 500 * (x / x[-1]) ** 2) / SR) * .07 * np.minimum(1, x / .4), CU[4] + .2)
        put(fx, pop(1000), CU[4] + 2.7, .9)
        put(fx, whoosh(.6, .4), CU[5] + .0)
        for j_ in range(17): put(fx, pop(500 + 35 * j_), CU[5] + .3 + j_ * .15, .7)
        put(fx, ding(), CU[5] + 2.9, .9); put(fx, ding(), CU[6] + .4, .8)
    if vid == 'oro':
        for j_ in range(5): put(fx, ding(), CU[0] + .5 + j_ * .5, .35)
        for k_, off_ in enumerate((.9, 1.8, 2.7, 3.6)): put(fx, pop(700 + 150 * k_), CU[1] + off_, .9)
        put(fx, whoosh(.7, .5), CU[2] - .7); put(fx, ding(), CU[2] - .1, .8)
        x = tt(1.4); put(fx, np.sin(2 * np.pi * np.cumsum(90 + 120 * np.minimum(1, x)) / SR) * np.minimum(1, x / .3) * .1, CU[2] + .1)
        x = tt(CU[3] - CU[2]); put(fx, lp(rng.standard_normal(len(x)), 160) * 1.8 * np.minimum(1, x / 1.0), CU[2])
        put(fx, impact(), CU[2] + 1.4, .9)
        put(fx, impact(), CU[3] + .0, .8); put(fx, ding(), CU[3] + .3, .9); put(fx, pop(1100), CU[3] + 1.9, .9)
        put(fx, whoosh(.6, .4), CU[4] + .0)
        for j_ in range(7): put(fx, tick(), CU[4] + .3 + j_ * .33, 1.0)
        put(fx, ding(), CU[4] + 2.7, .8)
        for j_ in range(8): put(fx, pop(600 + 70 * j_), CU[5] + .2 + j_ * .31, .6)
        put(fx, ding(), CU[5] + 2.8, .9); put(fx, ding(), CU[6] + .4, .8)
    if vid == 'moneda':
        rel = CU[1] + 1.2
        x = tt(CU[3] - .5 - CU[2]); put(fx, np.sin(2 * np.pi * np.cumsum(200 + 900 * (x / x[-1]) ** 2) / SR) * .08 * np.minimum(1, x / .3), CU[2])
        put(fx, impact(), CU[3] - .5, 1.3); put(fx, whoosh(.6, .5), CU[3] - .55)
        x = tt(CU[4] - CU[3]); put(fx, bp(rng.standard_normal(len(x)), 300, 2500) * .07 * np.minimum(1, x / .6), CU[3]); put(fx, ding(), CU[3] + .3, .6)
        put(fx, pop(900), CU[4] + .4, .8); put(fx, pop(1200), CU[5] + 1.6, .8); put(fx, impact(), CU[6] + 1.2, .5); put(fx, pop(1500), CU[6] + 1.3, 1.0); put(fx, ding(), CU[7] - .2, .8)
    if vid == 'ciudad':
        for j_ in range(14): put(fx, tick(), CU[1] + .4 + j_ * ((CU[2] - CU[1] - 1.0) / 14), .9)
        for j_ in range(10): put(fx, pop(500 + 60 * j_), CU[2] + .3 + j_ * ((CU[3] - CU[2] - .9) / 10), .5)
        put(fx, impact(), CU[2] + .1, .6); put(fx, ding(), CU[3] + .3, .8)
        x = tt(CU[4] - CU[3] - 1.2); put(fx, np.sin(2 * np.pi * np.cumsum(140 + 500 * (x / x[-1]) ** 2) / SR) * .07 * np.minimum(1, x / .4), CU[3] + 1.1)
        put(fx, pop(1000), CU[4] + .4, .9); put(fx, pop(800), CU[5] + .5, .8); put(fx, ding(), CU[5] + 2.0, .8); put(fx, ding(), CU[6] + 1.2, .9)
    def lib(n):  # sonidos de la librería sfx/ del repo (44,1 kHz) -> 48 kHz
        a_, sr_ = sf.read(f'/home/claude/noche/sfx/{n}.wav')
        return resample_poly(a_, 160, 147)
    if vid == 'pelota':
        Wd = T['words']
        def wtm(pat, after, fb):
            import re as _re
            for w_ in Wd:
                if w_[1] >= after - .05 and _re.fullmatch(pat, _re.sub(r'[^\wáéíóúñ]', '', w_[0].lower())): return w_[1]
            return fb
        x = tt(CU[1]); put(fx, lp(rng.standard_normal(len(x)), 160) * 1.4 * np.minimum(1, x / .3) * (1 - x / x[-1]), 0)            # la Tierra se encoge
        put(fx, whoosh(.9, .6), .1); put(fx, lib('ding_acierto'), 1.5, .4)                                                          # regla 50 cm
        for j_ in range(3): put(fx, lp(rng.standard_normal(int(.08 * SR)), 900) * env(int(.08 * SR), .002, .03) * .5, CU[1] + .2 + j_ * .3)   # pasos en la arena
        k2 = CU[2] + .22; x = tt(.4); put(fx, np.sin(2 * np.pi * np.cumsum(250 + 700 * x / .4) / SR) * env(len(x), .005, .25) * .35, k2)  # ¡boing! (imaginado)
        put(fx, whoosh(.6, .6), k2 + .05)
        k3 = CU[3] + .2; put(fx, lib('impacto_grave'), k3, 1.0); put(fx, impact(), k3, .9)                                         # patada contra 360 kg
        w360 = wtm('360|trescientos', CU[2], CU[3] + 1.2)
        for j_ in range(10): put(fx, lib('clic_contador'), w360 - .45 + j_ * .045, .5)
        put(fx, lib('ding_acierto'), w360 + .02, .7)
        put(fx, lib('impacto_grave'), CU[4] + .05, .4); x = tt(1.8); put(fx, lp(rng.standard_normal(len(x)), 120) * .5 * np.minimum(1, x / .3) * (1 - x / x[-1]), CU[4])   # núcleo
        put(fx, pop(900), CU[4] + .6, .8); put(fx, pop(700), CU[4] + .9, .8)
        x = tt(.6); put(fx, bp(rng.standard_normal(len(x)), 1500, 5000) * env(len(x), .01, .2) * .3, CU[5] + .1)                    # cinta métrica
        put(fx, pop(1100), wtm('medio', CU[5], CU[5] + .7), 1.0)
        put(fx, pop(500), CU[6] + .7, .6); w25 = wtm('25|veinticinco', CU[6], CU[6] + 1.2)
        for j_ in range(12): put(fx, lib('clic_contador'), w25 + j_ * .042, .45)
        put(fx, lib('ding_acierto'), w25 + .5, .6)
        wg = wtm('grano', CU[7], CU[7] + .5); put(fx, pop(1600), wg + .2, .7)                                                    # suelta el grano
        tch = wtm('caer', CU[8], CU[9] - .6) + .3
        for j_ in range(22): put(fx, lib('clic_contador'), CU[8] + .1 + j_ * (tch - CU[8] - .2) / 22, .4)                           # cronómetro
        put(fx, pop(350), tch, 1.0)
        put(fx, pop(1800), CU[9] + .35, .9); x = tt(CU[10] - CU[9] - .5); put(fx, np.sin(2 * np.pi * np.cumsum(900 - 500 * x / x[-1]) / SR) * env(len(x), .05, 1.2) * .07, CU[9] + .4)   # se escapa
        put(fx, ding(), wtm('pierde', CU[9], CU[9] + 2.5), .5)
        put(fx, lib('escaner_rayos'), CU[10] + .2, .35); put(fx, lib('ding_acierto'), wtm('tercio', CU[10], CU[10] + 2), .6)       # lupa
    if vid == 'voyager':
        Wd = T['words']
        def wtm(pat, after, fb):
            import re as _re
            for w_ in Wd:
                if w_[1] >= after - .05 and _re.fullmatch(pat, _re.sub(r'[^\wáéíóúñ]', '', w_[0].lower())): return w_[1]
            return fb
        x = tt(CU[1]); put(fx, bp(rng.standard_normal(len(x)), 200, 2500) * .16 * np.minimum(1, x / .3) * (1 - x / x[-1]), 0)      # espacio profundo
        put(fx, whoosh(1.2, .6), .2); put(fx, pop(1300), .3, .8)                                                                  # sale el mensaje
        for j_ in range(6): put(fx, lp(rng.standard_normal(int(.03 * SR)), 4000) * env(int(.03 * SR), .001, .01) * .4, CU[1] + .5 + j_ * .14)   # tecleo
        put(fx, pop(1400), CU[2] + .15, .9); put(fx, pop(1700), CU[2] + .3, .9); put(fx, lib('ding_acierto'), CU[2] + .9, .6)       # doble check instantáneo (imaginado)
        put(fx, impact(), CU[3] + .02, .8)
        for j_ in range(14): put(fx, lib('clic_contador'), CU[3] + .2 + j_ * (CU[4] - CU[3] - .4) / 14, .45)                         # reloj 24 h
        put(fx, lib('ding_acierto'), wtm('día', CU[3], CU[3] + 1.2), .6)
        put(fx, whoosh(.8, .6), CU[4] + .1); x = tt(CU[6] - CU[4] - .2); put(fx, np.sin(2 * np.pi * np.cumsum(600 + 900 * x / x[-1]) / SR) * .05 * np.minimum(1, x / .2), CU[4] + .1)   # pulso de luz
        put(fx, ding(), wtm('luna', CU[5], CU[5] + .7) + .15, .6)
        put(fx, lib('impacto_grave'), CU[6] + .05, .3); put(fx, ding(), wtm('sol', CU[6], CU[7] - .6), .5)
        put(fx, whoosh(.7, .5), CU[7] + .05); put(fx, lib('ding_acierto'), wtm('horas', CU[7], CU[7] + .3), .6)
        put(fx, pop(500), wtm('20|veinte', CU[8], CU[9] - .8), 1.0)
        put(fx, whoosh(1.0, .6), CU[9] + .05); put(fx, impact(), wtm('voyager', CU[9], CU[9] + .6), .7)                            # llega a la antena
        w26 = wtm('26|veintiséis', CU[9], CU[9] + 1.9)
        for j_ in range(16): put(fx, lib('clic_contador'), w26 + j_ * .044, .45)
        for k_, tt_ in enumerate((CU[10] + .6, wtm('pasado', CU[10], CU[10] + 1.5) - .1)): x = tt(.25); put(fx, bp(rng.standard_normal(len(x)), 1500, 6000) * env(len(x), .005, .08) * .5, tt_)   # hoja de calendario
        wl = wtm('lees', CU[10], CU[10] + 1.2)
        for j_ in range(3): x = tt(.12); put(fx, np.sin(2 * np.pi * 180 * x) * np.sign(np.sin(2 * np.pi * 30 * x)) * env(len(x), .005, .08) * .35, wl + j_ * .16)   # vibra el móvil
        put(fx, lib('ding_acierto'), wl + .5, .6)
        x = tt(T['duration'] - CU[11]); put(fx, bp(rng.standard_normal(len(x)), 200, 1500) * .1 * np.minimum(1, x / .5) * np.minimum(1, (x[-1] - x) / .5), CU[11])
    if vid == 'estacion':
        Wd = T['words']
        def wtm(pat, after, fb):
            import re as _re
            for w_ in Wd:
                if w_[1] >= after - .05 and _re.fullmatch(pat, _re.sub(r'[^\wáéíóúñ]', '', w_[0].lower())): return w_[1]
            return fb
        x = tt(CU[1]); put(fx, lp(rng.standard_normal(len(x)), 300) * .3 + np.sin(2 * np.pi * 60 * x) * .015, 0)            # zumbido de la estación
        put(fx, impact(), .05, .5); put(fx, lib('impacto_grave'), .5, .4)                                                       # «¿0 G?»
        x = tt(CU[2] - CU[1]); put(fx, lp(rng.standard_normal(len(x)), 500) * .18 + np.sin(2 * np.pi * 120 * x) * .01, CU[1])   # dentro del módulo
        put(fx, pop(500), CU[2] + .3, .7); put(fx, whoosh(.6, .5), wtm('tierra', CU[2], CU[2] + 1.1) - .1)                       # la Tierra tira
        w90 = wtm('90|noventa', CU[3], CU[4] - 1.2)
        for j_ in range(10): put(fx, lib('clic_contador'), w90 - .55 + j_ * .055, .5)                                          # báscula 100 -> 90
        put(fx, lib('ding_acierto'), w90, .7)
        stop = CU[4] + .75; x = tt(.7); put(fx, bp(rng.standard_normal(len(x)), 1200, 5000) * np.minimum(1, x / .05) * np.exp(-x * 4) * .5, stop - .5)   # frenazo
        put(fx, impact(), stop, .7)
        x = tt(CU[6] - CU[5]); put(fx, np.sin(2 * np.pi * np.cumsum(900 - 600 * x / x[-1]) / SR) * .07 * np.minimum(1, x / .2), CU[5])   # caída
        x = tt(CU[7] - CU[6]); put(fx, bp(rng.standard_normal(len(x)), 300, 3000) * .22 * np.minimum(1, x / .2) * np.minimum(1, (x[-1] - x) / .3), CU[6])   # velocidad
        w28 = wtm('28000|28|veintiocho', CU[6], CU[6] + 1.6)
        for j_ in range(14): put(fx, lib('clic_contador'), CU[6] + .1 + j_ * (w28 - CU[6] - .1) / 14, .45)
        put(fx, lib('ding_acierto'), w28, .6)
        for k_, d_ in enumerate((.1, .55, 1.0)): put(fx, impact(), CU[7] + d_, .55)                                            # cañonazos
        put(fx, pop(300), CU[7] + .9, .7); put(fx, whoosh(1.4, .5), CU[8] + .1); put(fx, lib('ding_acierto'), CU[8] + 1.2, .5)
        put(fx, pop(800), CU[9] + .4, .6); put(fx, pop(800), CU[9] + .45, .6)
        wc = wtm('cable', CU[10], CU[10] + 1.1); x = tt(.12); put(fx, bp(rng.standard_normal(len(x)), 2000, 8000) * env(len(x), .001, .03) * .9, wc)   # se corta el cable
        x = tt(CU[11] - CU[10]); put(fx, lp(rng.standard_normal(len(x)), 700) * .25 * np.minimum(1, x / .3), CU[10])           # ascensor cayendo
        put(fx, lib('ding_acierto'), wtm('caída', CU[11], CU[11] + 2.2), .7)
mix = voz * 1.0 + mus * 0.9 + fx * 0.8
mix = np.tanh(mix * 1.2) / np.tanh(1.2)
sf.write(f'{D}/assets/audio_pre.wav', (mix / np.abs(mix).max() * .9).astype(np.float32), SR)
import subprocess
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{D}/assets/audio_pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', f'{D}/assets/audio.wav'])
print(vid, 'ok')
