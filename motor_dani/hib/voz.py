"""voz.py <carpeta>: guion.yaml -> voz.wav + tl.json (tiempo de cada palabra del guion)"""
import sys,yaml,json,difflib,re,unicodedata,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
d=sys.argv[1]; Y=yaml.safe_load(open(d+"/guion.yaml")); k=Kokoro("/home/claude/voces/kokoro-v1.0.onnx","/home/claude/voces/voices-v1.0.bin"); st=.5*k.get_voice_style("am_adam")+.5*k.get_voice_style("em_alex"); W=WhisperModel("small",device="cpu",compute_type="int8"); sr=24000; LEAD,GAP,TAIL=.10,.17,.25
nm=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
T=0; tl=[]; P=[]
for p in Y["planos"]:
    seg=[np.zeros(int(LEAD*sr))]; ch=[]; pos=LEAD
    for i,x in enumerate(p["voz"]):
        a,_=k.create(x,voice=st,speed=p.get("vel",1.10),lang="es"); q=np.where(abs(a)>.008)[0]; a=a[max(0,q[0]-900):q[-1]+1500]
        if i: seg.append(np.zeros(int(GAP*sr))); pos+=GAP
        a16=resample_poly(a,2,3).astype(np.float32); w=[(z.word.strip(),z.start,z.end) for g in W.transcribe(np.pad(a16,(3200,3200)),language="es",word_timestamps=True)[0] for z in g.words]; sw=x.split(); L=len(a)/sr
        t=[None]*len(sw)
        for b in difflib.SequenceMatcher(None,[nm(z) for z in sw],[nm(z[0]) for z in w]).get_matching_blocks():
            for j in range(b.size): t[b.a+j]=max(0,w[b.b+j][1]-.2)
        if t[0] is None: t[0]=0.
        n=len(sw); kn=[j for j in range(n) if t[j] is not None]+[n]; tv=[t[j] for j in kn[:-1]]+[L-.05]; t=np.interp(range(n),kn,tv)
        print(p["id"],"|"," ".join(z[0] for z in w)); ch.append(dict(t=round(pos,3),fin=round(pos+L,3),w=[[z,round(pos+float(u),3)] for z,u in zip(sw,t)])); seg.append(a); pos+=L
    seg.append(np.zeros(int(p.get("cola",TAIL)*sr))); s=np.concatenate(seg); dur=round(len(s)/sr*30)/30; s=np.pad(s,(0,999))[:int(round(dur*sr))]
    tl.append(dict(id=p["id"],t0=round(T,4),dur=round(dur,4),fr=ch)); P.append(s); T+=dur
sf.write(d+"/voz.wav",np.concatenate(P),sr); json.dump(tl,open(d+"/tl.json","w"),ensure_ascii=False)
for x in tl: print(x["id"],round(x["t0"],2),round(x["dur"],2),[f["t"] for f in x["fr"]])
print("total",T)
