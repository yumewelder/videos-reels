import yaml, json, re, difflib, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
d=yaml.safe_load(open('/home/claude/escenas/electrodos_largo.yaml'))
m=WhisperModel("small",device="cpu",compute_type="int8")
norm=lambda s: re.sub(r"[^\wáéíóúñü]","",s.lower())

ONLY=__import__('os').environ.get('ONLY','').split(',')
import os
out=json.load(open('words.json')) if os.path.exists('words.json') else {}
for p in d['planos']:
    if ONLY!=[''] and p['id'] not in ONLY: continue
    if 'voz' not in p: continue
    a,sr=sf.read(f"vozp/{p['id']}.wav"); a=resample_poly(a,2,3).astype(np.float32)
    segs,_=m.transcribe(a,language="es",word_timestamps=True)
    ww=[(w.word.strip(),w.start,w.end) for s in segs for w in s.words]
    sc=" ".join(p['voz']).split()
    sm=difflib.SequenceMatcher(None,[norm(x) for x in sc],[norm(x[0]) for x in ww],autojunk=False)
    tm=[None]*len(sc)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=="equal":
            for k in range(i2-i1): tm[i1+k]=(ww[j1+k][1],ww[j1+k][2])
        elif j2>j1:
            s0,e0=ww[j1][1],ww[j2-1][2]; n=i2-i1
            for k in range(n): tm[i1+k]=(s0+(e0-s0)*k/n,s0+(e0-s0)*(k+1)/n)
    # interpola huecos
    for i in range(len(tm)):
        if tm[i] is None:
            prv=next((tm[j][1] for j in range(i-1,-1,-1) if tm[j]),0.0)
            nxt=next((tm[j][0] for j in range(i+1,len(tm)) if tm[j]),prv+.3)
            tm[i]=(prv,max(prv+.05,min(nxt,prv+.3)))
    out[p['id']]=[[w,round(a,2),round(b,2)] for w,(a,b) in zip(sc,tm)]
    r=sm.ratio(); print(p['id'],len(sc),len(ww),f"{r:.0%}")
json.dump(out,open('words.json','w'),ensure_ascii=False)
