"""Largo «TIG desde cero» (25/12/2026). Tres registros que se alternan para no cansar: 3D a cámara lenta en trozos cortos, Dani en pizarra o en el banco, y pantallas quietas con un solo dibujo.
Uso: python3 tig.py times | hoja [n] | at sid t.. | render a b tag | audio"""
import sys,os,math,json,subprocess; sys.path[:0]=["/home/claude/video/hib","/home/claude/video/v7","/home/claude/video/v2","/home/claude/videos-reels/clips3d"]
import numpy as np,cv2,skia,soundfile as sf
import hib_lib as HL, extra4 as X4, largo_lib as LL, escenas_largo as EL, dani_lib as DL, proc_tig as PT
from largo_lib import P,R,col,clamp,eo,eio,lerp,font,text,rrect,glow,pop,ORANGE,WHITE,GREEN,RED,CHALK,Cam,with_cam,actor,chalk_path,chalk_text,chalk_arrow,chalk_check,chalk_fill,chalk_rect,FLOOR
from clip3d import Clip
cv2.setNumThreads(1); L="/home/claude/largo_tig/"; LW,LH,FPS=1920,1080,30; YEL,BLU,RED_C,GRN_C,GRY=(250,210,140),(150,205,255),(255,140,130),(150,235,160),(210,210,210); DARK=(16,20,34)
TLJ=json.load(open(L+"tl.json")); ORDER=[x["id"] for x in TLJ]; PRE={k:1.5 for k in ORDER}; PRE["hook"]=0.; PRE["cierre"]=.8
SC=[]; _T=0.; WORDS={}; FR={}
for x in TLJ:
    p=PRE[x["id"]]; d=round((x["dur"]+p)*FPS)/FPS; SC.append(dict(id=x["id"],t0=_T,dur=d,pre=p,v0=x["t0"],vd=x["dur"])); _T+=d; W=[]; FR[x["id"]]=[f["t"]+p for f in x["fr"]]+[d]
    for f in x["fr"]:
        q=f["w"]; W+=[(w,a+p,(q[i+1][1] if i+1<len(q) else f["fin"])+p) for i,(w,a) in enumerate(q)]
    WORDS[x["id"]]=W
TOTAL=_T; _v,_sr=sf.read(L+"voz.wav"); _h=_sr//FPS; _e=np.array([np.sqrt(np.mean(_v[i:i+_h]**2)) for i in range(0,len(_v),_h)]); _e=np.clip(_e/np.percentile(_e,90),0,1); CUR=dict(sid="hook")
S_=lambda:next(s for s in SC if s["id"]==CUR["sid"])
def talk(t): s=S_(); i=int((t-s["pre"]+s["v0"])*FPS); return float(_e[i]) if t>=s["pre"] and 0<=i<len(_e) and t<s["pre"]+s["vd"] else 0.
EL.talkf=talk
import re; _nm=lambda s:re.sub(r"[^\wáéíóúñü]","",s.lower())
def wt(w,k=0): v=[a for x,a,b in WORDS[CUR["sid"]] if _nm(x).startswith(w)]; return v[k]
G=lambda t,ti,d=.7:clamp((t-ti)/d); SO=skia.SamplingOptions(skia.CubicResampler.Mitchell())
# ---------- 3D
_C={}
def clip(n):
    if n not in _C: _C[n]=Clip(n)
    return _C[n]
class Land(Clip):
    """clip horizontal: se lee del mp4 grande"""
    def __init__(s,n):
        import clip3d; v=cv2.VideoCapture(f"/home/claude/video/b3d/bib/L_{n}.mp4"); s.F=[]
        while True:
            ok,im=v.read()
            if not ok: break
            s.F.append(cv2.imencode(".jpg",im,[1,95])[1])
        s.J=json.load(open(f"/home/claude/video/b3d/bib/L_{n}.cam.json")); s.dur=len(s.F)/30; s._fl={}; s._dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    def img(s,ct):
        import clip3d; clip3d.W,clip3d.H=LW,LH
        try: return s._img(min(max(0,ct*30),len(s.F)-1))
        finally: clip3d.W,clip3d.H=1080,1920
    def punto(s,ct,p,z=1.,cx=.5,cy=.5):
        f=min(max(0,ct*30),len(s.F)-1); I=s.J[int(round(f))]; v=I["view"]; x,y,w=[v[i][0]*p[0]+v[i][1]*p[1]+v[i][2]*p[2]+v[i][3] for i in range(3)]; k=LH/2*I["lens"]/18/max(1e-3,-w); X,Y=LW/2+x*k,LH/2-y*k; return (X-cx*LW)*z+LW/2,(Y-cy*LH)*z+LH/2
def land(n):
    if "L"+n not in _C: _C["L"+n]=Land(n)
    return _C["L"+n]
def im2(c,im,dst,src=None):
    a=np.ascontiguousarray(cv2.cvtColor(im,cv2.COLOR_BGR2BGRA)); I=skia.Image.fromarray(a,skia.kBGRA_8888_ColorType,copy=True); c.drawImageRect(I,src or skia.Rect(0,0,I.width(),I.height()),dst,SO)
def full(c,n,ct,z=1.,cx=.5,cy=.5): w,h=LW/z,LH/z; x=clamp(cx*LW-w/2,0,LW-w); y=clamp(cy*LH-h/2,0,LH-h); im2(c,land(n).img(ct),skia.Rect(0,0,LW,LH),skia.Rect(x,y,x+w,y+h))
PX=1010
def panel(c,n,ct,k=1.,cy=.55,z=1.):
    """trozo 3D a la derecha, sobre fondo tranquilo a la izquierda"""
    g=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,LH)],[col((28,36,58)),col((12,16,28))])); c.drawRect(R(0,0,LW,LH),g); x0=lerp(LW,PX,eio(k)); w,h=(LW-PX)/z,LH/z; sx=540-w/2; sy=clamp(cy*1920-h/2,0,1920-h); c.save(); p=skia.Path(); p.addRoundRect(R(x0,-40,LW+60,LH+40),46,46); c.clipPath(p,True); im2(c,clip(n)._img(min(max(0,ct*30),len(clip(n).F)-1)),skia.Rect(x0,0,x0+LW-PX,LH),skia.Rect(sx,sy,sx+w,sy+h)); c.restore(); c.drawRoundRect(R(x0,-40,LW+60,LH+40),46,46,P(ORANGE,1,stroke=6))
def rot(c,s,x,y,sz=52,a=1.,rgb=WHITE,al="c"): text(c,s,x,y,font("black",sz),rgb,a,align=al,stroke=sz*.2)
def nota(c,s,x,y,k,bg=WHITE,fg=DARK,sz=50): HL.pill(c,s,x,y,sz,bg,fg,k)
def guia(c,s,x0,y0,x1,y1,t,t0,rgb=WHITE,sz=50):
    k=G(t,t0,.35)
    if k<=0: return
    c.drawLine(x0,y0,lerp(x0,x1,eo(k)),lerp(y0,y1,eo(k)),P(INK_,.8,stroke=12)); c.drawLine(x0,y0,lerp(x0,x1,eo(k)),lerp(y0,y1,eo(k)),P(rgb,1,stroke=5)); c.drawCircle(lerp(x0,x1,eo(k)),lerp(y0,y1,eo(k)),10,P(rgb)); nota(c,s,x0,y0,pop(t,t0,.3),rgb,DARK,sz)
INK_=(8,11,20)
# ---------- pizarra
def aula(c,t,T,dur,draw,seq,cam,dx=1820,free=(),enter=False,extra=None):
    def world(c):
        LL.set_aula(c,T); draw(c); tgt=(2200,600); taps=[]
        for ti,p in seq:
            if t>=ti-.35: tgt=p
            taps.append(ti)
        x=dx+6*math.sin(t*.8); fr=next((f for f in free if f[0]<=t<f[1]),None)
        if enter and t<1.6:
            x=lerp(1150,dx,eio(t/1.6)); st=DL.state("caminar",t,x=0); st["x"]=x; st["handF"]=("w",(x+120,FLOOR-300)); st["mask"]=1; actor(c,st,"dani"); LL.pointer(c,(x+120,FLOOR-300),(x+420,FLOOR-420))
        elif fr:
            st=DL.state(fr[2],t-fr[0],x=x); st["mask"]=1
            if talk(t)>.05: st["mouth"]="o"; st["mopen"]=.3+.7*talk(t)
            actor(c,st,"dani")
        else: LL.dani_pointing(c,t,x,tgt,anim="respirar",tap=LL.tap_k(t,taps),talk=talk(t),handB=("l",(-30+20*math.sin(t*3),-90)))
        extra and extra(c)
    with_cam(c,cam,t,world)
lento=lambda dur,a,b,seed=1:Cam([(0,*a),(dur,*b)],shake=3,seed=seed)
# ---------- banco: Dani soldando con TIG
BY=EL.BENCH_Y if hasattr(EL,"BENCH_Y") else FLOOR-195; X0=2160
def maquina(c,x,b):
    rrect(c,x-120,b-300,x+120,b-40,20,P((214,112,24))); rrect(c,x-120,b-300,x+120,b-40,20,P(INK_,.5,stroke=4)); rrect(c,x-96,b-276,x+96,b-150,12,P((22,27,44))); rrect(c,x-84,b-262,x+20,b-196,8,P((8,24,18))); text(c,"70 A",x-32,b-214,font("black",38),(110,255,170),1,align="c"); c.drawCircle(x+58,b-228,28,P((60,66,84))); c.drawLine(x+58,b-228,x+72,b-246,P(ORANGE,1,stroke=6)); [c.drawCircle(x+q,b-96,20,P((14,18,30))) for q in(-60,60)]; [c.drawCircle(x+q,b-14,20,P((26,28,36))) for q in(-86,86)]; rrect(c,x-130,b-44,x+130,b-28,6,P((60,64,78)))
def banco(c,t,T,cam,prog,on=True,rod=True,xb=None,mask=0,anim="respirar",lines=0,look=None):
    def world(c):
        EL.set_banco(c,T); EL.gas_bottle(c,X0-900,FLOOR,430,60); maquina(c,X0-700,FLOOR); x0,x1=X0-140,X0+40; xp=X0+230; xe=lerp(x0,x1,prog); tip=(xe,BY-26); px=EL.body_for((x0+40,BY-86),lean=6,reach=112)
        h=(tip[0]-58,tip[1]-62); st=DL.state(anim,t,x=px); st.update(mask=mask,lean=6)
        if anim=="respirar": st.update(handF=("w",h),handB=("w",(px+88,BY-34)))
        if mask and talk(t)>.05: st["mouth"]="o"; st["mopen"]=.3+.7*talk(t)
        if anim!="respirar": h=(X0+120,BY-30)
        p=skia.Path(); p.moveTo(X0-640,FLOOR-96); p.cubicTo(X0-560,FLOOR+20,px-120,FLOOR+10,px-30,FLOOR-120); p.quadTo(px+20,FLOOR-250,h[0]-6,h[1]-10); c.drawPath(p,P((22,24,32),1,stroke=13)); q=skia.Path(); q.moveTo(X0-760,FLOOR-96); q.cubicTo(X0-700,FLOOR+40,X0+200,FLOOR+30,X0+330,BY+30); c.drawPath(q,P((30,32,42),1,stroke=11))
        actor(c,st,"dani"); EL.bench(c,X0-260,X0+420,BY,(110,82,56)); rrect(c,x0-30,BY-20,xp+40,BY+2,3,P((168,176,192))); rrect(c,x0-30,BY-20,xp+40,BY-14,2,P((214,220,232))); rrect(c,X0+316,BY-44,X0+350,BY+34,6,P((60,66,84)))
        if prog>0: LL.bead(c,x0,xe,BY-22,1.,hot=on)
        if anim=="respirar": PT.tig_torch(c,tip,-35,.3)
        else: PT.tig_torch(c,(X0+190,BY-28),-78,.3)
        if rod: c.drawLine(tip[0]+150,tip[1]-62,tip[0]+16+10*max(0,math.sin(t*4.4)),tip[1]+2,P((214,190,130),1,stroke=5))
        if on: LL.arc_glow(c,tip[0]+3,tip[1]+6,T,(180,210,255),1.,.55)
    with_cam(c,cam,t,world)
# ================================================================== planos
def s_hook(c,t,T,d):
    f=FR["hook"]; t2=f[1]-.2
    if t<t2: full(c,"t_aporte",.15+.40*t,1.10+.012*t,.42,.55); return
    x=t-t2; it=[("QUÉ NECESITAS",wt("necesitas"),YEL),("CÓMO AJUSTAR LA MÁQUINA",wt("ajustar"),BLU),("TU PRIMER CORDÓN",wt("primer"),GRN_C)]
    def draw(c):
        chalk_text(c,"TIG DESDE CERO",2750,510,84,G(t,t2+.5,1.1),CHALK,align="c")
        for i,(s,ti,rgb) in enumerate(it): y=650+130*i; chalk_text(c,str(i+1),2220,y,70,G(t,ti-.25,.2),ORANGE); chalk_text(c,s,2330,y,60,G(t,ti-.1,.8),rgb)
    aula(c,t,T,d,draw,[(ti,(2280,630+130*i)) for i,(s,ti,_) in enumerate(it)],Cam([(t2,1700,770,.66),(t2+2.6,2420,730,.86),(d,2520,730,.90)],shake=3),free=[(t2,t2+1.8,"saludar")])
def s_como(c,t,T,d):
    a,b,v=wt("tungsteno"),wt("argón"),wt("varilla")
    if t<v-.5:
        ct=.2+.24*t; z=1.12; full(c,"t_corte",ct,z,.5,.55); L_=land("t_corte"); I=L_.J[int(clamp(ct*30,0,119))]["arcs"]; A=list(I.values())[0]; q=lambda dx,dz:L_.punto(ct,(A[0]+dx,A[1],A[2]+dz),z,.5,.55); p=q(-.10,.75); guia(c,"TUNGSTENO",400,300,*p,t,a,YEL); p=q(.75,.65); guia(c,"ARGÓN",1520,420,*p,t,b,BLU)
    else: x=t-v+.5; ct=1.2+.34*x; full(c,"t_aporte",ct,1.12,.55,.55); guia(c,"VARILLA",1400,250,1490,488,t,v,YEL)
def cable(c,x,y): p=skia.Path(); p.moveTo(x-90,y); p.cubicTo(x-60,y-80,x+10,y-90,x+20,y-30); c.drawPath(p,P((26,28,36),1,stroke=12))
def careta(c,x,y,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s); p=skia.Path(); p.moveTo(-90,-120); p.quadTo(0,-170,90,-120); p.quadTo(110,20,60,110); p.quadTo(0,150,-60,110); p.quadTo(-110,20,-90,-120); p.close(); c.drawPath(p,P((44,50,68))); c.drawPath(p,P(INK_,.6,stroke=5)); rrect(c,-68,-86,68,-10,12,P((14,18,26))); rrect(c,-56,-74,56,-22,8,P((70,190,140))); rrect(c,-56,-74,56,-58,8,P(WHITE,.25)); c.restore()
def guante(c,x,y,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-52,-10,52,120,16,P((206,176,120))); [rrect(c,-52+27*i,-90+(10 if i in(0,3) else 0),-52+27*i+23,20,11,P((226,198,146))) for i in range(4)]; c.save(); c.rotate(38); rrect(c,28,-26,54,52,13,P((226,198,146))); c.restore(); rrect(c,-58,84,58,126,8,P((120,84,50))); c.restore()
def cepillo(c,x,y,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-170,-26,170,10,16,P((172,112,62))); [c.drawLine(-150+i*9,10,-152+i*9+(i%3)*2,52,P((206,212,224),1,stroke=3)) for i in range(22)]; c.restore()
def trapo(c,x,y,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s); p=skia.Path(); p.moveTo(-110,50); p.quadTo(-120,-30,-40,-46); p.quadTo(20,-90,80,-40); p.quadTo(140,-10,112,50); p.close(); c.drawPath(p,P((226,230,238))); [c.drawLine(-70+50*i,-30+10*(i%2),-86+56*i,44,P((170,180,200),.8,stroke=4)) for i in range(4)]; c.restore()
def s_equipo(c,t,T,d):
    f=FR["equipo"]; B=B0=EL.B_Y; tm,ta,tb,tv,tp=wt("máquina"),wt("antorcha"),wt("botella"),wt("varilla"),wt("pinza"); tc,tg,tl=wt("careta"),wt("guantes"),wt("ventilado"); tce,ttr=wt("cepillo"),wt("trapo")
    cam=Cam([(0,1500,860,.70),(f[0]+.6,1500,900,.92),(tp+1.2,1720,900,.92),(f[1]+.4,2560,890,1.0),(f[2]-.4,2640,890,1.0),(f[2]+1.6,3320,900,1.10),(d,3360,900,1.14)],shake=3,seed=4)
    def world(c):
        EL.set_banco(c,T); xs=lerp(1000,2130,eio(G(t,f[1]-.5,1.4))); xs=lerp(xs,3060,eio(G(t,f[2]-.5,1.4))); mv=(0<G(t,f[1]-.5,1.4)<1) or (0<G(t,f[2]-.5,1.4)<1)
        if mv: st=DL.state("caminar",t,x=0); st["x"]=xs; st["mask"]=1; actor(c,st,"dani")
        else:
            tg_=[(tm,(1260,B-160)),(ta,(1500,B-60)),(tv,(1960,B-90)),(tp,(2060,B-40)),(tc,(2400,B-120)),(tg,(2640,B-90)),(tce,(3280,B-40)),(ttr,(3580,B-40))]; q=(1260,B-160)
            for ti,p in tg_:
                if t>=ti-.35: q=p
            EL.actor_pointing(c,t,xs-60,q,anim="respirar",talk=talk(t),tap=LL.tap_k(t,[x for x,_ in tg_]))
        EL.bench(c,800,4100,B,(110,82,56))
        def it(x,ti,fn,s,y=-250):
            k=pop(t,ti-.1,.35)
            if k>0: c.save(); c.translate(x,B); c.scale(k,k); c.translate(-x,-B); fn(); c.restore(); EL.tag(c,s,x,B+y,clamp((t-ti)/.2),YEL,34)
        it(1260,tm,lambda:(c.save(),c.translate(0,B+38-FLOOR),maquina(c,1260,FLOOR),c.restore()),"MÁQUINA TIG",-330)
        it(1500,ta,lambda:PT.tig_torch(c,(1540,B-12),-62,.62),"ANTORCHA",-200); it(1740,tb,lambda:EL.gas_bottle(c,1740,B,330,56,lab="Ar"),"ARGÓN",-430)
        it(1950,tv,lambda:[c.drawLine(1900+10*i,B-6,1930+13*i,B-240,P((222,196,132),1,stroke=5)) for i in range(7)] and rrect(c,1886,B-110,1978,B,8,P((60,100,170))),"VARILLA",-280)
        it(2100,tp,lambda:(rrect(c,2050,B-60,2150,B-34,8,P((196,120,60))),rrect(c,2050,B-26,2150,B,8,P((196,120,60))),c.drawCircle(2130,B-30,18,P((90,60,40)))),"MASA",-110)
        it(2400,tc,lambda:careta(c,2400,B-125,.95),"CARETA",-300); it(2640,tg,lambda:guante(c,2640,B-118,.95),"GUANTES FINOS",-250)
        it(2900,tl,lambda:(rrect(c,2820,B-200,2980,B-30,14,P((90,100,124))),c.drawCircle(2900,B-115,68,P((34,40,58))),[c.drawLine(2900,B-115,2900+60*math.cos(T*14+a),B-115+60*math.sin(T*14+a),P((190,200,220),.8,stroke=20)) for a in(0,2.09,4.19)],rrect(c,2860,B-30,2940,B,6,P((70,78,98)))),"VENTILACIÓN",-240)
        it(3310,tce,lambda:cepillo(c,3310,B-54,1.),"SOLO PARA INOX",-130); it(3640,ttr,lambda:trapo(c,3640,B-52,1.),"TRAPO LIMPIO",-150)
    with_cam(c,cam,t,world)
def s_corriente(c,t,T,d):
    f=FR["corriente"]; tc,ta,ti,tn,tal,tt,te=wt("continua"),wt("acero"),wt("inoxidable"),wt("negativo"),wt("aluminio"),wt("alterna"),wt("empezando")
    def draw(c):
        p=skia.Path(); p.moveTo(2750,430); p.lineTo(2752,980); chalk_path(c,p,G(t,f[0],.8),CHALK,5)
        chalk_text(c,"CONTINUA",2370,500,66,G(t,tc,.5),YEL,align="c"); p=skia.Path(); p.moveTo(2160,590); p.lineTo(2580,592); chalk_path(c,p,G(t,tc+.3,.6),YEL,9)
        chalk_text(c,"acero",2220,720,60,G(t,ta,.4)); chalk_check(c,2480,704,G(t,ta+.3,.3)); chalk_text(c,"inoxidable",2220,810,60,G(t,ti,.5)); chalk_check(c,2610,794,G(t,ti+.4,.3))
        chalk_text(c,"antorcha al",2190,930,56,G(t,tn-1.0,.6),BLU); q=skia.Path(); q.addCircle(2600,912,40); chalk_path(c,q,G(t,tn,.4),BLU,8); p=skia.Path(); p.moveTo(2578,912); p.lineTo(2622,912); chalk_path(c,p,G(t,tn+.3,.2),BLU,10)
        chalk_text(c,"ALTERNA",3130,500,66,G(t,tt,.5),YEL,align="c"); p=skia.Path(); p.moveTo(2920,590)
        for i in range(1,61): p.lineTo(2920+7*i,590-36*math.sin(i/60*math.pi*6+T*2))
        chalk_path(c,p,G(t,tt+.3,.7),YEL,9); chalk_text(c,"aluminio",2990,720,60,G(t,tal,.4)); chalk_check(c,3330,704,G(t,tt+.6,.3)); chalk_text(c,"para más adelante",3130,880,52,G(t,wt("más"),.7),GRY,align="c")
    aula(c,t,T,d,draw,[(tc,(2370,520)),(ta,(2230,710)),(tn,(2590,900)),(tal,(3000,700)),(tt,(3000,570))],Cam([(0,1900,790,.62),(f[1]+.3,2240,740,.88),(tn+1.2,2280,770,.92),(f[2]+.6,2620,730,.84),(f[3]+.6,2350,760,.74),(d,2300,770,.72)],shake=3,seed=2),free=[(te,te+2.2,"explicar")])
def s_tungsteno(c,t,T,d):
    f=FR["tungsteno"]; t2,t3=f[1]-.3,f[2]-.3; taz,tu,tcc=wt("azul"),wt("uno"),wt("ciento")
    if t<t2:
        panel(c,"p_buena",.1+.42*t,G(t,0,.7) if t<.7 else 1,.50); X4.tung(c,480,330,640,(40,96,200),pop(t,taz-.2,.35)); rot(c,"AZUL",480,470,90,G(t,taz,.25),BLU); rot(c,"1,6 mm",480,650,96,G(t,tu,.25),YEL); rot(c,"hasta unos 150 A",480,770,70,G(t,tcc,.25))
    elif t<t3:
        x=t-t2; panel(c,"t_afilar",.35+.55*x,1,.52); 
        for i,(ok,s,y) in enumerate(((1,"A LO LARGO",330),(0,"ALREDEDOR",690))):
            k=pop(t,t2+.5+.9*i,.3)
            if k>0: c.save(); c.translate(450,y); c.scale(k,k); g=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-60),skia.Point(0,60)],[col((228,232,240)),col((112,118,134))])); p=skia.Path(); p.moveTo(-320,-58); p.lineTo(40,-58); p.lineTo(300,-3); p.lineTo(300,3); p.lineTo(40,58); p.lineTo(-320,58); p.close(); c.drawPath(p,g); c.clipPath(p,True); [(c.drawLine(40,-50+14*j,300,-3+j*.6,P((60,66,82),.8,stroke=3)) if ok else c.drawLine(50+22*j,-60,50+22*j,60,P((60,66,82),.8,stroke=4))) for j in range(9 if ok else 12)]; c.restore(); rot(c,s,410,y+150,58,k); HL.stamp(c,ok,800,y,.62*k)
    else:
        x=t-t3; c.drawRect(R(0,0,LW,LH),P((20,26,44))); glow(c,960,420,700,(70,100,170),.25); g=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(700,0),skia.Point(1220,0)],[col((236,150,118)),col((176,92,68))])); p=skia.Path(); p.moveTo(700,-20); p.lineTo(1220,-20); p.lineTo(1160,420); p.lineTo(760,420); p.close(); c.drawPath(p,g); L_=lerp(60,220,eo(G(t,t3+.3,1.))); p=skia.Path(); p.moveTo(925,300); p.lineTo(925,420+L_-110); p.lineTo(957,420+L_); p.lineTo(963,420+L_); p.lineTo(995,420+L_-110); p.lineTo(995,300); p.close(); c.drawPath(p,P((206,212,224))); c.drawRect(R(780,300,1140,420),g)
        k=G(t,wt("cinco")-.2,.4); [c.drawLine(1050,yy,1050+260*k,yy,P(YEL,1,stroke=5)) for yy in(422,420+L_)]; k>.9 and (c.drawLine(1290,430,1290,412+L_,P(YEL,1,stroke=6)),rot(c,"5 mm",1440,560,96,1,YEL)); rrect(c,300,820,1620,900,8,P((150,158,176))); rrect(c,300,820,1620,832,4,P((206,212,226)))
def tobera(c,x,y,n,w,k):
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); g=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(-w,0),skia.Point(w,0)],[col((240,158,124)),col((180,94,70))])); p=skia.Path(); p.moveTo(-130,-170); p.lineTo(130,-170); p.lineTo(130,-60); p.lineTo(w,150); p.lineTo(-w,150); p.lineTo(-130,-60); p.close(); c.drawPath(p,g); c.drawOval(R(-w,132,w,168),P((90,40,30))); text(c,str(n),0,10,font("black",130),WHITE,1,align="c",stroke=16); c.restore()
def s_gas(c,t,T,d):
    f=FR["gas"]; t3,t4=f[2]-.2,f[3]-.2; ts_,to=wt("seis"),wt("ocho")
    if t<t3:
        def draw(c):
            chalk_text(c,"LITROS = Nº DE TOBERA",2750,490,58,G(t,wt("mira"),1.2),YEL,align="c")
            for x,n,w,ti in((2380,6,72,ts_),(3080,8,100,to)): tobera(c,x,740,n,w,pop(t,wt("número")+(.3 if n==8 else 0),.35)); chalk_text(c,f"{n} L/min",x,985,64,G(t,ti+.35,.4),BLU,align="c"); 
        aula(c,t,T,d,draw,[(wt("número"),(2380,720)),(ts_,(2230,970)),(to,(2930,970))],Cam([(0,1950,790,.64),(f[0]+1,2400,730,.86),(t3,2500,740,.90)],shake=3,seed=6))
    elif t<t4:
        x=t-t3; q=G(t,wt("remolinos")-.5,.5); g=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,LH)],[col((28,36,58)),col((12,16,28))])); c.drawRect(R(0,0,LW,LH),g)
        for X,m,s,rgb,ti in((40,1,"BIEN",GRN_C,0.),(1000,2,"DEMASIADO",RED_C,.9)):
            a=G(t,t3+ti,.4)
            if a>0: c.save(); c.translate(X,-250); c.scale(.82,.82); c.saveLayerAlpha(None,int(255*a)); X4.chorro(c,x,m); c.restore(); c.restore(); rot(c,s,X+443,935,72,a,rgb)
    else:
        x=t-t4; tk=wt("segundo"); panel(c,"t_posgas",.2+.36*x,1,.55); rot(c,"NO LA LEVANTES",490,270,70,G(t,t4+.3,.3),YEL); a=G(t,tk-.3,.3)
        if a>0: rot(c,"70 A",490,500,110,a); rot(c,"≈",490,610,80,a,GRY); rot(c,"7 segundos",490,740,110,G(t,tk+.4,.3),BLU)
def s_amperios(c,t,T,d):
    f=FR["amperios"]; t2=f[1]-.2
    if t<t2:
        ct=.1+.45*t; full(c,"t_grosor",ct,1.04+.01*t,.5,.52); G_=land("t_grosor")
        for i,(e,s) in enumerate(((1,"1 mm · 40 A"),(2,"2 mm · 80 A"),(3,"3 mm · 120 A"))): p=G_.punto(ct,(-1.95+1.95*i,-2.,0),1.04+.01*t,.5,.52); nota(c,s,lerp(LW/2,p[0],1.22),p[1]+90,pop(t,wt("cuarenta")+.35*i,.3),WHITE,DARK,44)
        return
    t3=f[2]; u=wt("sube"); h=wt("hunde"); A=70+14*eo(G(t,u,.6))-26*eo(G(t,wt("baja"),.6))
    def draw(c):
        chalk_text(c,"PARA PRACTICAR",2300,500,54,G(t,t2+.3,.8),YEL); chalk_text(c,"chapa de 2 mm",2300,610,60,G(t,wt("dos"),.6)); chalk_text(c,"70 amperios",2300,710,60,G(t,wt("setenta")-.1,.6)); chalk_text(c,"tarda: sube",2300,860,56,G(t,u-.6,.6),BLU); chalk_text(c,"se hunde: baja",2300,960,56,G(t,h,.7),RED_C)
        k=pop(t,wt("setenta")-.2,.35)
        if k>0: X4.dial(c,3140,660,clamp((A-20)/110),t,k,195,""); text(c,f"{A:.0f} A",3140,965,font("black",76),WHITE,k,align="c",stroke=12)
    aula(c,t,T,d,draw,[(wt("dos"),(2320,600)),(wt("setenta"),(2320,700)),(u,(2320,850)),(h,(2320,950))],Cam([(t2,2300,740,.78),(d,2480,740,.88)],shake=3,seed=8))
def s_postura(c,t,T,d):
    f=FR["postura"]; t3=f[2]-.3
    if t<t3:
        ap=wt("apoya"); banco(c,t,T,Cam([(0,1750,920,.86),(ap,2010,960,1.25),(t3,2060,970,1.38)],shake=2,seed=3),0.,on=False,rod=True,mask=1)
        x,y=2068,BY-20; k=pop(t,ap+.3,.3)
        if k>0:
            cam=Cam([(0,1750,920,.86),(ap,2010,960,1.25),(t3,2060,970,1.38)],shake=2,seed=3).at(t); q=((x-cam[0])*cam[2]+960,(y-cam[1])*cam[2]+540); X4.anillo(c,q[0]-30,q[1]-30,95,k,t,YEL); nota(c,"APÓYATE",q[0]-330,q[1]-230,k,YEL,DARK,56)
        return
    ti,te,tv,tp=wt("quince"),wt("empuja"),wt("varilla"),wt("milímetros"); bx,by=2790,900
    def draw(c):
        p=skia.Path(); p.moveTo(2120,by); p.lineTo(3400,by+2); chalk_path(c,p,G(t,t3+.2,.8),CHALK,9); a=math.radians(15); k=G(t,t3+.5,.8)
        p=skia.Path(); p.moveTo(bx,by-300); p.lineTo(bx,by-20); chalk_path(c,p,G(t,ti-.6,.5),GRY,3); ux,uy=-math.sin(a),-math.cos(a); nx,ny=-uy,ux
        [(lambda q:(q.moveTo(bx+ux*l0+nx*u0,by-26+uy*l0+ny*u0),q.lineTo(bx+ux*l1+nx*u1,by-26+uy*l1+ny*u1),chalk_path(c,q,k,(255,170,130),8)))(skia.Path()) for l0,l1,u0,u1 in((60,330,40,60),(60,330,-40,-60),(60,60,-40,40),(330,330,-60,60))]
        p=skia.Path(); p.moveTo(bx+ux*70,by-26+uy*70); p.lineTo(bx,by-26); chalk_path(c,p,k,CHALK,11)
        p=skia.Path(); p.addArc(R(bx-250,by-276,bx+250,by+224),-105,15); chalk_path(c,p,G(t,ti-.2,.4),YEL,6); chalk_text(c,"15°",bx-250,by-300,64,G(t,ti,.3),YEL,align="c")
        chalk_arrow(c,(bx+60,by+70),(bx+380,by+70),G(t,te,.6),GRN_C,8); chalk_text(c,"empuja",bx+440,by+86,52,G(t,te+.2,.4),GRN_C)
        p=skia.Path(); p.moveTo(bx+560,by-150); p.lineTo(bx+52,by-14); chalk_path(c,p,G(t,tv-.1,.6),YEL,12); chalk_text(c,"varilla casi tumbada",bx+240,by-210,46,G(t,wt("tumbada")-.2,.6),YEL)
        chalk_text(c,"2–3 mm",bx-340,by-40,58,G(t,tp-.8,.5),BLU,align="c"); chalk_arrow(c,(bx-200,by-54),(bx-16,by-14),G(t,tp-.5,.5),BLU,6)
        glow(c,bx,by-12,46,(170,205,255),.7*G(t,t3+1.2,.4))
    aula(c,t,T,d,draw,[(ti,(bx-90,by-250)),(te,(bx+200,by+60)),(tv,(bx+420,by-120)),(tp,(bx-120,by-40))],Cam([(t3,2300,760,.80),(ti+1,2560,760,.94),(d,2640,790,1.0)],shake=3,seed=5))
def s_ejer1(c,t,T,d):
    f=FR["ejer1"]; t3,t4=f[2]-.3,f[3]-.3; tc,tm=wt("charquito"),wt("muévelo")
    if t<t3:
        ct=.1+.32*t; z=1.10; full(c,"t_sinvar",ct,z,.45,.55); nota(c,"EJERCICIO 1 · SIN VARILLA",480,110,pop(t,.3,.3),ORANGE,DARK,46); a=list(land("t_sinvar").J[int(clamp(ct*30,0,119))]["arcs"].values())[0]; p=land("t_sinvar").punto(ct,(a[0],a[1],.05),z,.45,.55); k=pop(t,tc-.1,.3)*(1-G(t,tm,.3))
        if k>0: X4.anillo(c,p[0],p[1],110,k,t,YEL); nota(c,"EL CHARCO",p[0]+400,p[1]+130,k,YEL,DARK,50)
    elif t<t4:
        tb=[(t3+.1,"SIEMPRE IGUAL",GRN_C,1,lambda u:1.),(wt("crece")-.2,"VAS LENTO",RED_C,0,lambda u:.7+1.1*u),(wt("desaparece")-.3,"VAS RÁPIDO",RED_C,0,lambda u:1.1-.95*u)]
        def draw(c):
            for i,(ti,s,rgb,ok,fn) in enumerate(tb):
                y=560+190*i; k=G(t,ti,1.5)
                if k<=0: continue
                for j in range(int(26*k)+1): u=j/26; r=34*fn(u); q=skia.Path(); q.addArc(R(2140+22*j-r*.8,y-r,2140+22*j+r*.8,y+r),-70,140); chalk_path(c,q,1,CHALK,5)
                u=k; r=34*fn(u); c.drawOval(R(2140+572*u-r*.9,y-r,2140+572*u+r*.9,y+r),P((255,190,100),.9)); chalk_text(c,s,2830,y+20,58,G(t,ti+.7,.5),rgb); chalk_check(c,3390,y,G(t,ti+1.1,.3),ok=bool(ok),s=1.)
        aula(c,t,T,d,draw,[(tb[0][0]+.3,(2200,560)),(tb[1][0],(2300,750)),(tb[2][0],(2300,940))],Cam([(t3,2400,760,.82),(t4,2520,760,.90)],shake=3,seed=9))
    else:
        n=clamp((t-t4)/2.4)*10; banco(c,t,T,Cam([(t4,2000,900,1.05),(d,2030,910,1.12)],shake=2,seed=7),(n%1) if n<10 else 1.,on=n<10,rod=False,mask=0 if n<10 else 1,anim="respirar" if n<10 else "asentir"); rot(c,f"{min(10,int(n)+(1 if n<10 else 0))} / 10",1560,300,150,1,YEL if n<10 else GRN_C)
def s_ejer2(c,t,T,d):
    f=FR["ejer2"]; t3,t4=f[2]-.25,f[3]-.25
    if t<t3: ct=(.1+.36*t); full(c,"t_aporte",ct,1.32,.55,.60); nota(c,"EJERCICIO 2 · CON VARILLA",490,110,pop(t,.3,.3),ORANGE,DARK,46); return
    if t<t4:
        W=[x for x in WORDS["ejer2"] if t3<=x[1]<t4+.2]; q=[x[1] for x in W if _nm(x[0]) in("charco","toque","avanza")]; n=sum(t>=x for x in q)-1; c.drawRect(R(0,0,LW,LH),P((20,26,44))); glow(c,960,500,800,(70,100,170),.22)
        for i,s in enumerate(("CHARCO","TOQUE","AVANZA")):
            x=400+560*i; on=n>=0 and n%3==i; k=1+.16*on*math.exp(-max(0,t-(q[n] if n>=0 else 0))*5); c.save(); c.translate(x,470); c.scale(k,k); c.drawCircle(0,0,190,P((255,190,100) if on else (44,54,84))); c.drawCircle(0,0,190,P(WHITE,.9 if on else .2,stroke=6)); e=DARK if on else (120,132,164)
            if i==0: c.drawOval(R(-100,-50,100,60),P(e)); c.drawOval(R(-70,-34,30,0),P(WHITE,.35))
            elif i==1: c.drawLine(120,-110,16,34,P(e,1,stroke=26)); c.drawOval(R(-90,30,50,84),P(e))
            else: c.drawLine(-100,0,70,0,P(e,1,stroke=30)); p=skia.Path(); p.moveTo(50,-70); p.lineTo(125,0); p.lineTo(50,70); p.close(); c.drawPath(p,P(e))
            c.restore(); rot(c,s,x,770,74,1,WHITE if on else (130,142,172))
        return
    tn=wt("saques")-.4; x=t-t4; full(c,"t_aporte",2.0+.30*x,1.55,.56,.62) if t<tn+.2 else None
    if t<tn+.2: guia(c,"AQUÍ",1330,860,960,640,t,t4+.5,GRN_C); return
    panel(c,"g_caudal",3.2,1,.5) if False else None; c.drawRect(R(0,0,LW,LH),P((20,26,44))); c.save(); c.translate(130,-300); c.scale(.92,.92); X4.chorro(c,t,1); c.restore(); y=lerp(0,1,eo(G(t,tn+.8,.7))); X=1010+330*y; Yy=700-150*y; c.drawLine(X+420,Yy-150,X-100 if y<.5 else X,Yy+32,P((222,196,132),1,stroke=20)); c.drawCircle(X-100 if y<.5 else X,Yy+32,16,P((255,150,60) if y<.6 else (96,70,60))); HL.stamp(c,y<.5,1560,860,.9*pop(t,tn+.3 if y<.5 else tn+1.,.3)); rot(c,"DENTRO DEL GAS" if y<.5 else "SE OXIDA",1500,300,72,1,GRN_C if y<.5 else RED_C)
def s_fallos(c,t,T,d):
    f=FR["fallos"]
    if t<f[1]-.25:
        def draw(c): chalk_text(c,"3 FALLOS NORMALES",2750,620,92,G(t,f[0],1.2),YEL,align="c"); [chalk_text(c,str(i+1),2450+300*i,840,130,G(t,wt("tres")+.25*i,.3),ORANGE,align="c") for i in range(3)]
        aula(c,t,T,d,draw,[(wt("tres"),(2700,800))],lento(f[1],(2250,770,.72),(2420,750,.80),3)); return
    i=sum(t>=x-.25 for x in f[1:4]); a=f[i]-.25; x=t-a; b=("para","revisa","baja")[i-1]; tb=wt(b)-.15; n,v0,v,cy=(("t_contam",.75,.42,.55),("t_sin_gas",.6,.42,.56),("e_agujero",2.95,.14,.56))[i-1]; TI=("TOCAS EL BAÑO","SALE GRIS O NEGRO","HACES UN AGUJERO")[i-1]
    if t<tb+.1 or i==3:
        panel(c,n,v0+v*x,G(x,0,.5),cy); c.drawCircle(480,330,120,P(ORANGE)); text(c,str(i),480,388,font("black",170),DARK,1,align="c"); rot(c,TI,480,600,78,G(x,.3,.25)); i==3 and t>tb and rot(c,"menos amperios",480,740,64,G(t,tb+.1,.3),GRN_C); i==3 and rot(c,"o más rápido",480,840,64,G(t,wt("avanza",0),.3),GRN_C); return
    IT={1:(("corta la punta","corta"),("afila otra vez","afílalo")),2:(("el gas","gas"),("corrientes de aire","corrientes"),("chapa limpia","limpia"))}[i]
    def draw(c):
        chalk_text(c,TI,2750,510,62,1,RED_C,align="c")
        for j,(s,w) in enumerate(IT): y=670+125*j; tj=[q for q in (z[1] for z in WORDS["fallos"] if _nm(z[0]).startswith(w)) if q>=tb-.1][0]; chalk_text(c,s,2350,y,66,G(t,tj,.6)); chalk_check(c,2270,y-16,G(t,tj+.1,.3))
    aula(c,t,T,d,draw,[(tb+.2,(2340,650)),(tb+1.6,(2340,780))],Cam([(tb,2300,760,.80),(f[i+1],2420,750,.86)],shake=3,seed=i),free=[(tb,tb+1.1,"facepalm" if i==1 else "pensar")])
def s_color(c,t,T,d):
    K=[("plata","PLATEADO","10",(30,150,80),wt("plateado")),("paja","PAJA","9",(60,160,80),wt("paja")),("dorado","DORADO","7",(200,140,20),wt("dorado")),("azul","AZUL","4",(220,100,30),wt("azul")),("gris","GRIS","0",(210,40,36),wt("gris"))]; i=max([0]+[j for j,k in enumerate(K) if t>=k[4]-.15]); a=K[i][4]-.15 if i else 0; panel(c,"i_"+K[i][0],.2+.42*(t-a) if t-a<8 else 3.6,G(t,0,.7) if t<.7 else 1,.50)
    rot(c,"EL COLOR DE TU INOX",490,150,56,G(t,.2,.4),YEL)
    for j,(q,s,n,co,ti) in enumerate(K):
        k=eo(G(t,ti-.15,.3)); y=230+142*j
        if k<=0: continue
        c.save(); c.translate(-900*(1-k),0); rrect(c,90,y,890,y+118,26,P((255,236,200) if j==i else (240,243,249))); j==i and rrect(c,90,y,890,y+118,26,P(ORANGE,1,stroke=7)); text(c,s,140,y+82,font("black",62),DARK,1); c.drawCircle(810,y+59,48,P(co)); text(c,n,810,y+80,font("black",56),WHITE,1,align="c"); c.restore()
def s_cierre(c,t,T,d):
    f=FR["cierre"]; it=[("chapa de 2 mm",wt("chapa")),("70 amperios",wt("setenta")),("antorcha al negativo",wt("antorcha")),("litros = nº de tobera",wt("litros"))]
    def draw(c):
        chalk_text(c,"TU PRIMER DÍA",2750,500,80,G(t,f[0],1.),YEL,align="c")
        for i,(s,ti) in enumerate(it): y=640+112*i; chalk_check(c,2300,y-18,G(t,ti,.3)); chalk_text(c,s,2380,y,62,G(t,ti+.1,.7))
    aula(c,t,T,d,draw,[(ti,(2320,620+112*i)) for i,(s,ti) in enumerate(it)],Cam([(0,2150,760,.72),(f[0]+1.5,2460,750,.86),(f[1]-.3,2480,760,.86),(f[1]+1.2,2280,780,.72),(d,2180,790,.68)],shake=3,seed=11),free=[(f[1],f[1]+2.6,"asentir"),(f[2],d+1,"saludar")])
    tc=wt("chuleta")-.2; k=G(t,tc,.4)
    if k>0:
        for j in(0,2,1): I=X4._CH[(j-1)%3]; s=330/I.width(); c.save(); c.translate(1520+(j-1)*150*k,440+20*abs(j-1)); c.rotate((j-1)*8*k+1.*math.sin(t*1.6+j)); c.scale(s*eo(k),s*eo(k)); c.translate(-I.width()/2,-I.height()/2); c.drawRect(R(10,20,I.width()+10,I.height()+26),P((0,0,0),.6,blur=18)); c.drawImage(I,0,0,SO); c.restore()
        nota(c,"GRATIS, EN LA DESCRIPCIÓN",1500,770,pop(t,wt("descripción")-.2,.3),ORANGE,DARK,46)
FN={k:globals()["s_"+k] for k in ORDER}; CAP=dict(como="Cómo funciona",equipo="Qué necesitas",corriente="La corriente",tungsteno="El tungsteno",gas="El gas",amperios="Los amperios",postura="La postura",ejer1="Primer ejercicio",ejer2="Segundo ejercicio",fallos="Tres fallos normales",color="El color del inoxidable")
SURF=skia.Surface(LW,LH); from series import make_grain
def frame(T,GR=None,fi=0):
    c=SURF.getCanvas(); c.clear(col((10,12,18))); k=max(i for i in range(len(SC)) if SC[i]["t0"]<=T+1e-9); s=SC[k]; t=T-s["t0"]; CUR["sid"]=s["id"]; c.save(); FN[s["id"]](c,t,T,s["dur"]); c.restore()
    if s["id"] in CAP:
        a=clamp((t-.25)/.4)*(1-clamp((t-3.0)/.5))
        if a>0 and s["id"] not in("ejer1","ejer2"): x=70-40*(1-eo(clamp((t-.25)/.5))); y=930; w=font("black",50).measureText(CAP[s["id"]]); rrect(c,x,y-66,x+w+90,y+30,20,P((10,14,26),.80*a)); c.drawRect(R(x,y-66,x+12,y+30),P(ORANGE,a)); text(c,CAP[s["id"]],x+44,y,font("black",50),WHITE,a)
    vg=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,930),skia.Point(0,LH)],[col((0,0,0),0),col((0,0,0),.7)])); c.drawRect(R(0,930,LW,LH),vg); t>=s["pre"]-.05 and LL.subs16(c,t,WORDS[s["id"]])
    f=0 if k==0 else 1-clamp(t/.45); e=clamp((s["dur"]-t)/.25) if k<len(SC)-1 else clamp((s["dur"]-t)/.8); f=max(f,1-e); f>0 and c.drawRect(R(0,0,LW,LH),P((8,10,18),f*(.92 if k<len(SC)-1 or t<1 else 1)))
    if GR: gp=skia.Paint(BlendMode=skia.BlendMode.kOverlay); gp.setAlphaf(.06); c.drawImageRect(GR[fi%len(GR)],R(0,0,1080,1920),R(0,0,LW,LH),skia.SamplingOptions(),gp)
    return SURF
def audio():
    N=int(TOTAL*48000); v,sr=sf.read(L+"voz.wav"); from scipy.signal import resample_poly; v=resample_poly(v,48000//8000,sr//8000); o=np.zeros(N+48000)
    for s in SC: a=v[int(s["v0"]*48000):int((s["v0"]+s["vd"])*48000)]; i=int((s["t0"]+s["pre"])*48000); o[i:i+len(a)]+=a
    sf.write(L+"a_voz.wav",o[:N].astype(np.float32),48000); T0={s["id"]:s["t0"] for s in SC}
    def w(i,p,k=0): CUR["sid"]=i; return T0[i]+wt(p,k)
    ev=[("clic_contador",w("equipo",p),.45) for p in("máquina","antorcha","botella","varilla","pinza","careta","guantes","ventilado","cepillo","trapo")]+[("clic_contador",w("amperios","cuarenta")+.35*i,.45) for i in range(3)]+[("clic_contador",w("color",p),.45) for p in("plateado","paja","dorado","azul","gris")]+[("arco_encendido_zap",.05,.35),("arco_encendido_zap",T0["ejer1"]+FR["ejer1"][1],.35),("golpe_metal_seco",T0["fallos"]+FR["fallos"][1]+.9,.35),("ding_acierto",w("cierre","chuleta"),.35),("ding_acierto",T0["ejer1"]+FR["ejer1"][3]+2.2,.4)]+[("clic_contador",x[1]+T0["ejer2"],.5) for x in WORDS["ejer2"] if _nm(x[0]) in("charco","toque","avanza") and FR["ejer2"][2]-.3<=x[1]<FR["ejer2"][3]]+[("whoosh_metal",s["t0"]-.1,.18) for s in SC[1:]]
    g=[("arco_soldadura_loop",0,FR["hook"][1]-.2,.22),("gas_siseo_loop",T0["como"],T0["equipo"],.12),("radial_corte",T0["tungsteno"]+FR["tungsteno"][1],T0["tungsteno"]+FR["tungsteno"][1]+3,.10),("gas_siseo_loop",T0["gas"]+FR["gas"][2],T0["amperios"],.14),("arco_soldadura_loop",T0["ejer1"],T0["ejer1"]+FR["ejer1"][2]-.3,.16),("arco_soldadura_loop",T0["ejer1"]+FR["ejer1"][3]-.3,T0["ejer1"]+FR["ejer1"][3]+2.1,.12),("arco_soldadura_loop",T0["ejer2"],T0["ejer2"]+FR["ejer2"][2]-.25,.16)]
    sf.write(L+"voz48.wav",o[:N].astype(np.float32),48000); import shutil; os.makedirs(L+"tmp",exist_ok=True); sf.write(L+"tmp/voz.wav",np.zeros(100),24000); HL.sonido(L+"tmp",ev,round(TOTAL*30),g); shutil.copy(L+"tmp/sfx.wav",L+"a_sfx.wav"); subprocess.run(["python3","/home/claude/video/v7/ambient.py",L+"a_mus.wav",str(TOTAL),"57"],check=True)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="times": [print(f"{s['t0']:7.2f} {s['dur']:6.2f} {s['id']}") for s in SC]; print("total",round(TOTAL,2))
    elif m=="hoja":
        n=int(sys.argv[2]); ids=sys.argv[3:] or ORDER; I=[]
        for s in SC:
            if s["id"] not in ids: continue
            for j in range(n): a=frame(s["t0"]+s["dur"]*(j+.55)/n).toarray(); I.append(cv2.resize(a[...,:3],(480,270),interpolation=cv2.INTER_AREA))
        cl=4; I+=[I[0]*0]*(-len(I)%cl); cv2.imwrite(L+"hoja.jpg",np.vstack([np.hstack(I[i:i+cl]) for i in range(0,len(I),cl)]),[1,86])
    elif m=="at": s=next(x for x in SC if x["id"]==sys.argv[2]); [cv2.imwrite(L+f"at_{sys.argv[2]}_{q}.jpg",frame(s["t0"]+float(q)).toarray()[...,:3]) for q in sys.argv[3:]]
    elif m=="render":
        GR=make_grain(3); a,b,tag=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{LW}x{LH}","-r","30","-i","-","-c:v","libx264","-crf","17","-maxrate","20M","-bufsize","30M","-preset","fast","-pix_fmt","yuv420p",tag],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f/30,GR,f).toarray().tobytes())
        p.stdin.close(); p.wait()
    elif m=="audio": audio()
    elif m=="tot": print(round(TOTAL*30))
