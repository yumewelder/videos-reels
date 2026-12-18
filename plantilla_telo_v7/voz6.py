# voz.py <id>  -> <id>/assets/voz.wav, <id>/timeline.json (intro, body, outro, palabras)
import sys, json, re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
vid = sys.argv[1]
G = json.load(open('/home/claude/noche/guiones.json'))[vid]
k = Kokoro("/home/claude/voces/kokoro-v1.0.onnx", "/home/claude/voces/voices-v1.0.bin")
ST = 0.5 * k.get_voice_style("am_adam") + 0.5 * k.get_voice_style("em_alex")
SR = 24000
def tts(t, sp):
    a, sr = k.create(t, voice=ST, speed=sp, lang="es")
    nz = np.where(np.abs(a) > 0.004)[0]
    return a[max(0, nz[0] - int(__import__('os').environ.get('PRE', '1500'))): nz[-1] + 900]
TARGET = float(__import__('os').environ.get('TARGET','22.5'))
sp = 1.12
for _ in range(4):                       # ajusta la velocidad para que la explicación dure ~30 s
    body = [tts(t, sp) for t in G['body']]
    dur = sum(len(b) for b in body) / SR + 0.28 * (len(body) - 1) + 0.6
    if TARGET-0.7 <= dur <= TARGET+0.6: break
    sp = max(1.0, min(1.32, sp * dur / TARGET))
gap = max(0.12, (TARGET - 0.6 - sum(len(b) for b in body) / SR) / (len(body) - 1))
gap = min(gap, 0.6)
IOSP = float(__import__('os').environ.get('IOSP', '1.15'))
_io = IOSP if __import__('os').environ.get('IOFORCE') else min(IOSP, sp)
intro = tts(G['intro'], _io); outro = tts(G['outro'], _io)
parts = []; t = 0.0; tl = {'speed': round(sp, 3)}
def add(a, key):
    global t
    parts.append(a); s = t; t += len(a) / SR; return [round(s, 3), round(t, 3)]
def sil(d):
    global t
    parts.append(np.zeros(int(d * SR))); t += d
sil(0.15); tl['intro'] = add(intro, 'intro'); sil(0.45)
tl['body_start'] = round(t - 0.15, 3); tl['body'] = []
for i, b in enumerate(body):
    tl['body'].append(add(b, i)); sil(gap if i < len(body) - 1 else 0.45)
tl['body_end'] = round(t - 0.2, 3)
tl['outro'] = add(outro, 'outro'); sil(0.5)
tl['duration'] = round(t, 2)
v = np.concatenate(parts).astype(np.float32)
import os; os.makedirs(f'/home/claude/noche/{vid}/assets', exist_ok=True)
sf.write(f'/home/claude/noche/{vid}/assets/voz.wav', v, SR)
# palabras con Whisper
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(resample_poly(v, 2, 3).astype(np.float32), language='es', word_timestamps=True)
W = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
tl['words'] = W
tl['texto'] = ' '.join(x[0] for x in W)
json.dump(tl, open(f'/home/claude/noche/{vid}/timeline.json', 'w'), ensure_ascii=False, indent=1)
print(vid, 'speed', round(sp, 3), 'gap', round(gap, 2), 'intro', tl['intro'], 'body', tl['body_start'], '->', tl['body_end'],
      '(', round(tl['body_end'] - tl['body_start'], 2), 's ) total', tl['duration'])
print(tl['texto'])
