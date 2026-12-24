"""Piezas 2D para vídeos híbridos: rótulos, sellos, flechas, pegatina de Dani, subtítulos automáticos, montaje por planos y sonido."""
import sys,json,math,os,subprocess; sys.path[:0]=["/home/claude/video/v7","/home/claude/video/v2","/home/claude/videos-reels/clips3d"]
import numpy as np,cv2,skia
from make import font,P as PT
import dani_lib as DL
from clip3d import Clip
cv2.setNumThreads(1); W,H,FPS=1080,1920,30
ORANGE=(255,138,30);RED=(255,60,50);GREEN=(64,214,120);WHITE=(250,250,250);YEL=(255,214,60);DARK=(16,20,34);CY=(110,205,255)
clamp=lambda x,a=0.,b=1.:max(a,min(b,x)); eo=lambda x:1-(1-clamp(x))**3; ss=lambda t,a,b:(lambda x:x*x*(3-2*x))(clamp((t-a)/(b-a))); lerp=lambda a,b,k:a+(b-a)*k
def back(x): x=clamp(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def pop(t,t0,d=.28): return 0. if t<t0 else max(0.,back((t-t0)/d))
def nz(t,s=0):
    h=lambda n:(math.sin(n*127.1+s*311.7)*43758.5453)%1; i=math.floor(t); f=t-i; f=f*f*(3-2*f); return h(i)*(1-f)+h(i+1)*f
F=lambda s,k="black":font(k,s)
def tx(c,s,x,y,sz,col=WHITE,a=1.,al="c",st=None,k="black"):
    f=F(sz,k); w=f.measureText(s); x=x-w/2 if al=="c" else x-w if al=="r" else x
    c.drawString(s,x+0,y+5,f,PT((0,0,0),a*.55,stroke=(st or sz*.16),blur=6)); c.drawString(s,x,y,f,PT((6,9,18),a*.96,stroke=st or sz*.16)); c.drawString(s,x,y,f,PT(col,a)); return w
def rr(c,l,t,r,b,rad,col,a=1.,stroke=0): c.drawRoundRect(skia.Rect(l,t,r,b),rad,rad,PT(col,a,stroke=stroke) if stroke else PT(col,a))
def pill(c,s,x,y,sz,bg,fg=WHITE,k=1.,a=1.):
    if k<=.01: return
    w=F(sz).measureText(s)+sz*1.1; h=sz*1.62; k*=min(1,1000/w); c.save(); c.translate(x,y); c.scale(k,k); rr(c,-w/2+3,-h/2+8,w/2+3,h/2+8,h/2,(0,0,0),.4*a); rr(c,-w/2,-h/2,w/2,h/2,h/2,bg,a); c.drawString(s,-w/2+sz*.55,sz*.355,F(sz),PT(fg,a)); c.restore()
def stamp(c,ok,x,y,k):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,6,92,PT((0,0,0),.5,blur=10)); c.drawCircle(0,0,90,PT(WHITE)); c.drawCircle(0,0,78,PT(GREEN if ok else RED)); p=skia.Path()
    if ok: p.moveTo(-38,4); p.lineTo(-10,34); p.lineTo(42,-30)
    else: p.moveTo(-30,-30); p.lineTo(30,30); p.moveTo(30,-30); p.lineTo(-30,30)
    c.drawPath(p,PT(WHITE,stroke=22)); c.restore()
def slam(c,s,t,t0,y,col,sz=170,hold=9,X=W/2):
    if t<t0 or t>t0+hold: return
    x=t-t0; k=1+1.3*math.exp(-x*16); a=min(1,x/.06)*(1-ss(t,t0+hold-.18,t0+hold)); c.save(); c.translate(X+8*math.exp(-x*8)*math.sin(x*70),y); c.rotate(-3.5); c.scale(k,k); tx(c,s,0,0,min(sz,sz*930/F(sz).measureText(s)),col,a); c.restore()
def arrow(c,x0,y0,x1,y1,k,col=WHITE):
    k=eo(k)
    if k<=0: return
    x,y=x0+(x1-x0)*k,y0+(y1-y0)*k
    for w,cl,a in((16,(6,9,18),.8),(8,col,1)): c.drawLine(x0,y0,x,y,PT(cl,a,stroke=w))
    c.drawCircle(x,y,17,PT((6,9,18),.9)); c.drawCircle(x,y,11,PT(col))
def sticker(c,name,t,x,y,sc,face=1,**kw):
    s=skia.Surface(760,1000); q=s.getCanvas(); q.clear(0); DL.draw(q,name,t,x=380,y=960,sc=sc,face=face,shadow=False,**kw); im=s.makeImageSnapshot(); p=skia.Paint(AntiAlias=True,ImageFilter=skia.ImageFilters.Dilate(9,9),ColorFilter=skia.ColorFilters.Blend(skia.ColorWHITE,skia.BlendMode.kSrcIn))
    sh=skia.Paint(AntiAlias=True,ImageFilter=skia.ImageFilters.DropShadow(0,10,10,10,skia.ColorSetARGB(150,0,0,0))); c.save(); c.translate(x-380,y-960); c.saveLayer(None,sh); c.drawImage(im,0,0,skia.SamplingOptions(),p); c.drawImage(im,0,0); c.restore(); c.restore()
def badge(c,n,x,y,k,r=62):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,7,r,PT((0,0,0),.5,blur=9)); c.drawCircle(0,0,r,PT(ORANGE)); f=F(r*1.25); c.drawString(str(n),-f.measureText(str(n))/2,r*.44,f,PT(DARK)); c.restore()
def trozos(fr):
    """parte cada frase en bloques cortos, sin dejar palabras sueltas; los signos cierran bloque"""
    o=[]
    for f in fr:
        cur=[]; L=[]
        for i,w in enumerate(f["w"]):
            cur.append(w); n=sum(len(x[0])+1 for x in cur); q=len(f["w"])-i-1
            if q and ((w[0][-1] in ",.?:;" and n>9) or (n>=17 and q>1)): L.append(cur); cur=[]
        L.append(cur); 
        for j,x in enumerate(L): o.append((x,x[0][1],L[j+1][0][1] if j+1<len(L) else f["fin"]+.12))
    return o
def subt(c,P_,t,y=1545,sz=66):
    for ws,a,b in P_["tr"]:
        if a-.04<=t<b:
            f=F(sz); sp=f.measureText(" ")*1.15; w=sum(f.measureText(x[0]) for x in ws)+sp*(len(ws)-1); k=min(1,940/w); act=sum(t>=x[1] for x in ws)-1; c.save(); c.translate(W/2,y); q=(.92+.08*eo((t-a+.04)/.12))*k; c.scale(q,q); x=-w/2
            for i,z in enumerate(ws):
                z=z[0]; c.drawString(z,x,4,f,PT((0,0,0),.6,stroke=16,blur=7)); c.drawString(z,x,0,f,PT((6,9,18),.97,stroke=13)); c.drawString(z,x,0,f,PT(ORANGE if i==act else WHITE)); x+=f.measureText(z)+sp
            c.restore(); return
def cuando(P_,pal,n=0):
    """segundo (en el plano) en que se dice la palabra"""
    v=[w[1] for f in P_["fr"] for w in f["w"] if w[0].lower().strip("¿?.,").startswith(pal)]; return v[n]
def desenfoque(im,k=.42): b=cv2.GaussianBlur(cv2.resize(im,(W//4,H//4)),(0,0),12); return cv2.convertScaleAbs(cv2.resize(b,(W,H)),alpha=k)
def lienzo(im): a=np.ascontiguousarray(cv2.cvtColor(im,cv2.COLOR_BGR2BGRA)); s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),a); return a,s,s.getCanvas()
def chispas(c,x,y,t,n=60,ang=-2.6,ab=.7,v=900,seed=0,col=(255,190,90)):
    for i in range(n):
        h=lambda q:(math.sin(i*91.7+q*37.3+seed)*43758.5453)%1; L=.22+.4*h(1); u=(t/L+h(2))%1; a=ang+(h(3)-.5)*2*ab; s=v*(.4+.8*h(4)); X=lambda q:(x+math.cos(a)*s*q*L,y+math.sin(a)*s*q*L+900*(q*L)**2); p0,p1=X(u),X(max(0,u-.10)); al=(1-u)**.7
        c.drawLine(*p0,*p1,PT(col,al,stroke=2+3*h(5))); c.drawLine(*p0,*p1,PT(col,al*.35,stroke=11,blur=6))
class Montaje:
    def __init__(s,d,planos,cortes=()):
        s.d=d; s.TL=json.load(open(d+"/tl.json")); s.f=planos; s.tot=round((s.TL[-1]["t0"]+s.TL[-1]["dur"])*30); s.cortes=[round(x["t0"]*30) for x in s.TL[1:]]+[round(x*30) for x in cortes]
        for x in s.TL: x["tr"]=trozos(x["fr"])
    def frame(s,f):
        T=f/30; P_=next(x for x in reversed(s.TL) if T>=x["t0"]-1e-3); t=T-P_["t0"]; im,ov=s.f[P_["id"]](t,P_); a,su,c=lienzo(im); ov(c); subt(c,P_,t)
        for q in s.cortes:
            if 0<=f-q<4: c.drawRect(skia.Rect(0,0,W,H),PT((255,245,225),(.5,.28,.13,.05)[f-q]))
        return a
    def stills(s,fs,out="st.jpg",col=5):
        I=[cv2.resize(s.frame(f)[...,:3],(380,676),interpolation=cv2.INTER_AREA) for f in fs]; I+=[I[0]*0]*(-len(I)%col); cv2.imwrite(f"{s.d}/{out}",np.vstack([np.hstack(I[i:i+col]) for i in range(0,len(I),col)]),[1,88])
    def render(s,a,b,o):
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","18","-maxrate","16M","-bufsize","24M","-preset","fast","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(s.frame(f).tobytes())
        p.stdin.close(); p.wait()
def sonido(d,ev,tot,bucles=()):
    """ev=[(sfx,t,gan[,dur])]; bucles=[(sfx,t0,t1,gan)]"""
    import soundfile as sf; from scipy.signal import resample_poly; SR=48000; N=int(tot/30*SR); m=np.zeros(N+SR*6)
    def ld(n): a,s=sf.read(f"/home/claude/videos-reels/sfx/{n}.wav"); a=a if a.ndim==1 else a.mean(1); return resample_poly(a,SR//100,s//100)
    for e in ev:
        a=ld(e[0]); a=a[:int(e[3]*SR)] if len(e)>3 else a; k=min(len(a),1200); a=a.copy(); a[-k:]*=np.linspace(1,0,k); i=int(max(0,e[1])*SR); m[i:i+len(a)]+=a[:len(m)-i]*e[2]
    for n,a0,a1,g in bucles:
        a=ld(n); L=int((a1-a0)*SR); a=np.tile(a,L//len(a)+1)[:L]; k=int(.05*SR); a[:k]*=np.linspace(0,1,k); a[-k:]*=np.linspace(1,0,k); i=int(a0*SR); m[i:i+L]+=a[:len(m)-i]*g
    v,_=sf.read(d+"/voz.wav"); v=resample_poly(v,2,1)[:N]; v=np.pad(v,(0,N-len(v))); sf.write(d+"/voz48.wav",v.astype(np.float32),SR); sf.write(d+"/sfx.wav",np.clip(m[:N],-1,1).astype(np.float32),SR)
def mezcla(d,mudo,out,semilla):
    D=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mudo])); subprocess.run(["python3","/home/claude/video/v7/ambient.py",d+"/mus.wav",str(D),str(semilla)],check=True); x=open("/home/claude/video/b3d/mix.sh").read(); f=x[x.index('"[1:a]')+1:x.index('[a]"')+3]
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",mudo,"-i",d+"/voz48.wav","-i",d+"/sfx.wav","-i",d+"/mus.wav","-filter_complex",f,"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],check=True)
    q=subprocess.run(["python3","/home/claude/videos-reels/herramientas/qa_fluidez.py",out],capture_output=True,text=True).stdout.strip(); print(q)
    if q.startswith("REVISAR"): raise SystemExit("Fotogramas repetidos: no entregar este vídeo")
