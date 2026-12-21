import json, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
info = json.loads([l for l in subprocess.run([sys.executable, "/home/claude/video/v7/largo_el.py", "events"], capture_output=True, text=True, cwd="/home/claude/video/v7").stdout.splitlines() if l.startswith("{")][-1])
SR = 44100; DUR = info["dur"]; N = int(SR * DUR) + SR; rng = np.random.default_rng(3)
def filt(x, k, f, o=2): return sosfilt(butter(o, f, k, fs=SR, output="sos"), x)
def tt(d): return np.arange(int(d * SR)) / SR
def add(buf, sig, t, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(sig))
    if 0 <= i < len(buf): buf[i:j] += sig[:j - i] * g
def load(n):
    a, sr = sf.read(f"/home/claude/sfx_out/{n}.wav"); a = a.mean(1) if a.ndim > 1 else a
    return resample_poly(a, SR, sr) if sr != SR else a
def loop(a, d):
    n = int(d * SR); r = np.tile(a, n // len(a) + 1)[:n]; f = min(n // 4, int(.08 * SR)); r[:f] *= np.linspace(0, 1, f); r[-f:] *= np.linspace(1, 0, f); return r
def tiza(d):
    t = tt(d); x = filt(rng.standard_normal(len(t)), "band", [2500, 7000]) * (.5 + .5 * (np.sin(2 * np.pi * 7 * t) > 0))
    return x * np.clip(t / .03, 0, 1) * np.clip((d - t) / .05, 0, 1) * .25
def tap():
    t = tt(.12); return (np.sin(2 * np.pi * 900 * t) * .6 + filt(rng.standard_normal(len(t)), "band", [600, 3000]) * .5) * np.exp(-t * 60) * .7
def viento(d):
    t = tt(d); x = filt(rng.standard_normal(len(t)), "band", [200, 1400]); m = .55 + .45 * np.sin(2 * np.pi * .35 * t + 1) * np.sin(2 * np.pi * .13 * t)
    return x * m * np.clip(t / .5, 0, 1) * np.clip((d - t) / .4, 0, 1) * .5
mus = np.zeros(N); sfx = np.zeros(N); voz = np.zeros(N)
arc = load("arco_soldadura_loop")
for t, n, d in info["events"]:
    if n == "tiza": add(sfx, tiza(d), t)
    elif n == "tap": add(sfx, tap(), t)
    elif n == "viento": add(sfx, viento(d), t, .9)
    elif n == "arco_mig": add(sfx, loop(arc, d), t, .35)
    elif n == "arco_elec": add(sfx, loop(arc, d), t, .45)
    elif n == "arco_tig": add(sfx, filt(loop(arc, d), "low", 3000), t, .3)
    else: add(sfx, load(n), max(0, t), .5)
def note(m): return 440 * 2 ** ((m - 69) / 12)
BEAT = 60 / 96; PROG = [(57, 60, 64), (53, 57, 60), (60, 64, 67), (55, 59, 62)]
for b in range(0, int(DUR / BEAT) + 1, 4):
    T = b * BEAT; ch = PROG[(b // 4) % 4]
    for s in range(8):
        tp = tt(.45); f = note(ch[[0, 2, 1, 2, 0, 2, 1, 0][s]] + 12)
        add(mus, (np.sin(2 * np.pi * f * tp) + .3 * np.sin(4 * np.pi * f * tp)) * np.exp(-tp * 7) * .06, T + s * BEAT / 2)
    tb = tt(4 * BEAT); add(mus, np.sin(2 * np.pi * note(ch[0] - 24) * tb) * np.exp(-tb * .9) * .2, T)
t_ = tt(.4); kick = np.sin(2 * np.pi * (48 * t_ + 4 * (1 - np.exp(-t_ * 30)))) * np.exp(-t_ * 9)
for b in range(4, int(DUR / BEAT)): add(mus, kick, b * BEAT, .35 if b % 2 == 0 else .2)
e = int(DUR * SR); fo = int(1.2 * SR); mus[e - fo:e] *= np.linspace(1, 0, fo); mus[e:] = 0
for t, f in info["voice"]:
    a, sr = sf.read(f); add(voz, resample_poly(a, SR, sr) if sr != SR else a, t)
sf.write("/home/claude/largo_el/a_mus.wav", mus[:e], SR); sf.write("/home/claude/largo_el/a_sfx.wav", sfx[:e], SR); sf.write("/home/claude/largo_el/a_voz.wav", voz[:e], SR)
