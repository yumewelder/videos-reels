import yaml, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/voces/kokoro-v1.0.onnx','/home/claude/voces/voices-v1.0.bin')
v = (k.get_voice_style('am_adam')+k.get_voice_style('em_alex'))/2
d = yaml.safe_load(open('/home/claude/escenas/electrodos_largo.yaml'))
sr=24000; tot=0
import os; os.makedirs('vozp',exist_ok=True)
ONLY=__import__('os').environ.get('ONLY','').split(',')
import os
out=json.load(open('vozp/dur.json')) if os.path.exists('vozp/dur.json') else {}
for p in d['planos']:
    if ONLY!=[''] and p['id'] not in ONLY: continue
    if 'voz' not in p: continue
    segs=[]
    for i,t in enumerate(p['voz']):
        a,sr=k.create(t,voice=v,speed=1.08,lang='es')
        segs.append(a); segs.append(np.zeros(int(.22*sr)))
    a=np.concatenate(segs); sf.write(f"vozp/{p['id']}.wav",a,sr)
    out[p['id']]=round(len(a)/sr,1); tot+=len(a)/sr
json.dump(out,open('vozp/dur.json','w'),indent=1)
print(out); print('TOTAL s',round(tot,1),'min',round(tot/60,2))
