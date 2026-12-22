# Música de ambiente suave (pad + bajo + arpegio suave, sin percusión). Uso: python3 ambient.py out.wav dur [semilla]
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000; out = sys.argv[1]; dur = float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
PROGS = [[(52,55,59),(48,52,55),(50,53,57),(47,50,54)], [(57,60,64),(53,57,60),(60,64,67),(55,59,62)], [(55,59,62),(52,55,59),(57,60,64),(50,53,57)], [(53,57,60),(50,53,57),(55,59,62),(48,52,55)]]
PR = PROGS[seed % 4]; BEAT = 60 / 84
note = lambda m: 440 * 2 ** ((m - 69) / 12)
N = int(dur * SR); m = np.zeros(N + SR * 6)
def add(x, T): i = int(T * SR); m[i:i + len(x)] += x[:len(m) - i]
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
for b in range(0, int(dur / BEAT) + 5, 4):
    T = b * BEAT; ch = PR[(b // 4) % 4]; d = 4 * BEAT + .1; t = np.arange(int(d * SR)) / SR
    if T >= dur: break
    x = sum(np.sin(2 * np.pi * note(n) * k * t) for n in ch for k in (.997, 1.003)) * np.clip(t / .8, 0, 1) * np.clip((d - t) / .5, 0, 1)
    add(lp(x, 900) * .05, T)
    add(np.sin(2 * np.pi * note(ch[0] - 24) * t) * np.clip(t / .3, 0, 1) * np.clip((d - t) / .5, 0, 1) * .18, T)
    for s in range(4):
        tt = np.arange(int(1.2 * SR)) / SR; f = note(ch[[0, 2, 1, 2][s]] + 12)
        add((np.sin(2 * np.pi * f * tt) + .2 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 3.5) * .06, T + s * BEAT)
m = m[:N]; k = int(1.2 * SR); m[:k] *= np.linspace(0, 1, k); m[-k:] *= np.linspace(1, 0, k)
sf.write(out, (m / np.abs(m).max() * .5).astype(np.float32), SR)
