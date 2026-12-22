import yaml,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
k=Kokoro("/home/claude/voces/kokoro-v1.0.onnx","/home/claude/voces/voices-v1.0.bin"); st=.5*k.get_voice_style("am_adam")+.5*k.get_voice_style("em_alex")
Y=yaml.safe_load(open("/home/claude/escenas/h3d_tres_amperajes.yaml")); LEAD,GAP,TAIL=.12,.20,.28; sr=24000
tl=[];t=0;parts=[]
from faster_whisper import WhisperModel
W=WhisperModel("small",device="cpu",compute_type="int8")
for p in Y["planos"]:
    t0=t; seg=[np.zeros(int(LEAD*sr))]
    for i,x in enumerate(p["voz"]):
        a,_=k.create(x,voice=st,speed=1.08,lang="es"); nz=np.where(abs(a)>.008)[0]; a=a[max(0,nz[0]-900):nz[-1]+1500]
        if i: seg.append(np.zeros(int(GAP*sr)))
        seg.append(a)
    tail=TAIL if p["id"]!="ficha" else 2.0
    seg.append(np.zeros(int(tail*sr))); s=np.concatenate(seg); d=round(len(s)/sr*30)/30; s=np.pad(s,(0,max(0,int(d*sr)-len(s))))[:int(d*sr)]
    a16=resample_poly(s,2,3).astype(np.float32); ws=[(w.word.strip(),round(w.start,2),round(w.end,2)) for g in W.transcribe(a16,language="es",word_timestamps=True)[0] for w in g.words]
    tl.append(dict(id=p["id"],t0=round(t0,3),dur=round(d,3),words=ws)); parts.append(s); t+=d
sf.write("voz.wav",np.concatenate(parts),sr); json.dump(tl,open("tl.json","w"),ensure_ascii=False,indent=0)
for x in tl: print(x["id"],x["t0"],x["dur"]," ".join(f"{w[0]}@{w[1]}" for w in x["words"]))
print("total",t)
