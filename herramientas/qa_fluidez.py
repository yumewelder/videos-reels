"""Detecta tirones por fotogramas repetidos (vídeo de 30 fps que se ve a menos).
python3 qa_fluidez.py a.mp4 b.mp4 ...  -> por vídeo: OK/REVISAR, % de segundos afectados y cuáles.
Mira por zonas (rejilla 6x10): un rótulo que se mueve no tapa un fondo que va a saltos."""
import subprocess,sys,numpy as np,cv2
W,H=180,320
def mira(f):
    p=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-i",f,"-an","-vf",f"scale={W}:{H}:flags=area,format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
    prev=None; D=[]
    while True:
        b=p.stdout.read(W*H)
        if len(b)<W*H: break
        g=np.frombuffer(b,np.uint8).reshape(H,W)
        if prev is not None: D.append(cv2.resize(cv2.absdiff(g,prev).astype(np.float32),(6,10),interpolation=cv2.INTER_AREA))
        prev=g
    D=np.array(D); malos=[]
    for s in range(len(D)//30):
        w=D[s*30:s*30+30]; hi=np.percentile(w,80,axis=0); low=w<.2*hi
        saltos=(low[1:]!=low[:-1]).sum(0)
        z=(hi>.8)&(low.sum(0)>=9)&(saltos>=10)
        if z.sum()>=16: malos.append(s)   # 16+ de 60 zonas: va a saltos la imagen, no solo un rótulo
    return len(D)//30,malos
if __name__=="__main__":
    for f in sys.argv[1:]:
        n,m=mira(f); pc=100*len(m)/max(1,n)
        print(f"{'REVISAR' if pc>=10 else 'OK':8}{pc:5.1f}%  {f}  {m[:20] if m else ''}")
