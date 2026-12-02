"""Sonidos del arco MIG por diagnóstico (fritura, palomitas, siseo, irregular) y barrido de escáner.
Uso: python3 generar_sfx_mig.py <carpeta_salida>   (generados por código, sin licencia ni créditos)"""
import numpy as np, soundfile as sf, os, sys
from scipy import signal

SR = 44100
rng = np.random.default_rng(1109)
out = sys.argv[1]
os.makedirs(out, exist_ok=True)

def t(d): return np.arange(int(SR * d)) / SR
def noise(n): return rng.standard_normal(n)
def bp(x, lo, hi, o=4): return signal.sosfilt(signal.butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=4): return signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=4): return signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x)
def norm(x, peak=0.89): x = x - np.mean(x); return x / (np.max(np.abs(x)) + 1e-9) * peak
def fade(x, a=0.004, b=0.03):
    x = x.copy(); na, nb = int(SR * a), int(SR * b); x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb); return x
def loopify(x, xf=0.25):
    n = int(SR * xf); body = x[:-n].copy(); w = np.linspace(0, 1, n); body[:n] = body[:n] * w + x[-n:] * (1 - w); return body
def save(name, x, loop=False):
    x = loopify(x) if loop else fade(x); x = norm(x)
    sf.write(os.path.join(out, name + '.wav'), x.astype(np.float32), SR, subtype='PCM_16')

def clicks(d, rate, dur=(0.002, 0.006), amp=(0.3, 1.0), band=(1200, 8000), rate_fn=None):
    """chisporroteo: ráfagas cortas de ruido con llegada de Poisson"""
    n = int(SR * d); x = np.zeros(n); tt = 0.0
    while True:
        r = rate_fn(tt) if rate_fn else rate
        tt += rng.exponential(1 / max(r, 1e-3))
        if tt >= d: break
        L = int(SR * rng.uniform(*dur)); i = int(tt * SR)
        b = noise(L) * np.exp(-np.arange(L) / (L / 3)) * rng.uniform(*amp)
        x[i:i + L] += b[:max(0, min(L, n - i))]
    return bp(x, *band)

def hum(d, f=100, g=.08):
    tt = t(d); return sum(np.sin(2 * np.pi * f * k * tt + rng.uniform(0, 6)) / k for k in range(1, 6)) * g

# 1. fritura (bien ajustado, cortocircuito): chisporroteo denso y constante, como beicon
def fritura(d=5.0):
    x = clicks(d, 140, amp=(0.25, 1.0)) + clicks(d, 60, dur=(0.004, 0.012), amp=(0.2, .6), band=(600, 3500)) * .8
    return x + hum(d, 100, .05) + bp(noise(int(SR * d)), 2500, 9000) * .03

# 2. palomitas (sobra hilo): base floja y estallidos irregulares y graves
def palomitas(d=5.0):
    x = clicks(d, 35, amp=(0.1, .4)) * .7
    n = int(SR * d); tt = 0.0
    while True:
        tt += rng.uniform(0.09, 0.32)
        if tt >= d: break
        L = int(SR * .07); i = int(tt * SR); k = np.arange(L) / SR
        thump = np.sin(2 * np.pi * rng.uniform(140, 260) * k) * np.exp(-k / .018) * 1.4
        crack = bp(noise(L), 900, 6000) * np.exp(-k / .008) * 2.2
        seg = (thump + crack) * rng.uniform(.6, 1.0); m = min(L, n - i); x[i:i + m] += seg[:m]
    return x + hum(d, 100, .03)

# 3. siseo (falta hilo / arco largo): soplido continuo, pocas crepitaciones y alguna gota
def siseo(d=5.0):
    n = int(SR * d); tt = t(d)
    s = bp(noise(n), 2200, 9500) * (0.55 + 0.1 * np.sin(2 * np.pi * 3.1 * tt)) + bp(noise(n), 700, 2200) * .12
    s += clicks(d, 8, amp=(.2, .5)) * .5
    for k in range(int(d * 1.2)):          # gotas que caen
        i = int(rng.uniform(.1, d - .2) * SR); L = int(SR * .06); kk = np.arange(L) / SR
        s[i:i + L] += np.sin(2 * np.pi * (500 - 2500 * kk) * kk) * np.exp(-kk / .02) * .5
    return s + hum(d, 100, .06)

# 4. irregular (mucho hilo fuera): el chisporroteo cambia de densidad y de tono a ratos
def irregular(d=5.0):
    n = int(SR * d); tt = t(d)
    mod = 0.5 + 0.5 * np.sin(2 * np.pi * 0.75 * tt + 1.0) * np.sin(2 * np.pi * 0.31 * tt)
    a = clicks(d, 0, rate_fn=lambda q: 30 + 150 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.75 * q + 1.0)))
    b = bp(noise(n), 2500, 9000) * .35
    return (a * (0.1 + 1.4 * mod) + b * (1.3 - mod) * .6 + hum(d, 100, .05) * (0.6 + mod)) * (0.35 + 0.9 * mod)

# 5. barrido de escáner (interfaz): tono suave que sube con trémolo
def escaner(d=2.2):
    tt = t(d); f = 260 + 520 * tt / d; ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.clip(tt / .08, 0, 1) * np.clip((d - tt) / .3, 0, 1)
    x = (np.sin(ph) + .3 * np.sin(2 * ph) + .15 * np.sin(3.01 * ph)) * (0.75 + 0.25 * np.sin(2 * np.pi * 14 * tt)) * env
    return x + bp(noise(len(tt)), 3000, 6000) * .04 * env

save('arco_mig_fritura', fritura(), loop=True)
save('arco_mig_palomitas', palomitas(), loop=True)
save('arco_mig_siseo', siseo(), loop=True)
save('arco_mig_irregular', irregular(), loop=True)
save('escaner_rayos', escaner())
print(sorted(f for f in os.listdir(out) if f.startswith(('arco_mig', 'escaner'))))
