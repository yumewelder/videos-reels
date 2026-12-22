"""Composición: frames 3D + arco, chispas, humo, bloom, rótulos anclados y subtítulos. post.py <dir3d> still f,f | salida.mp4 [a b]"""
import sys,json,math,os,subprocess; sys.path[:0]=["/home/claude/video/v7","/home/claude/video/v2"]
import numpy as np,cv2,skia,unicodedata
from make import font,P as PT
import dani_lib as DL
from frames import CUT,END,TL,need,seg
os.chdir("/home/claude/video/b3d"); cv2.setNumThreads(2); W,H,FPS=1080,1920,30; D3=sys.argv[1] if len(sys.argv)>1 and os.path.isdir(sys.argv[1]) else "hi"; TOT=round((TL["ficha"]["t0"]+TL["ficha"]["dur"])*30)
ORANGE=(255,138,30);RED=(255,60,50);GREEN=(64,214,120);WHITE=(250,250,250);YEL=(255,214,60)
clamp=lambda x,a=0.,b=1.:max(a,min(b,x)); eo=lambda x:1-(1-clamp(x))**3; ss=lambda t,a,b:(lambda x:x*x*(3-2*x))(clamp((t-a)/(b-a)))
def back(x): x=clamp(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def pop(t,t0,d=.28): return 0. if t<t0 else max(0.,back((t-t0)/d))
def nz(t,s=0):
    h=lambda n:(math.sin(n*127.1+s*311.7)*43758.5453)%1; i=math.floor(t); f=t-i; f=f*f*(3-2*f); return h(i)*(1-f)+h(i+1)*f
J={f:json.load(open(f"{D3}/{f:05d}.json")) for f in need if os.path.exists(f"{D3}/{f:05d}.png")}
def nb(f):
    if f in J: return f,f
    a=f
    while a>=0 and a not in J: a-=1
    b=f
    while b<END and b not in J: b+=1
    a=a if a in J else b; b=b if b in J else a; return a,b
def info(f):
    a,b=nb(min(f,END-1)); A,B=J[a],J[b]
    if a==b or A["shot"]!=B["shot"]: return A
    v=[[ (x+y)/2 for x,y in zip(r,q)] for r,q in zip(A["view"],B["view"])]; arcs={k:[(x+y)/2 for x,y in zip(A["arcs"][k],B["arcs"].get(k,A["arcs"][k]))] for k in A["arcs"]}
    return dict(shot=A["shot"],t=(A["t"]+B["t"])/2,view=v,lens=(A["lens"]+B["lens"])/2,arcs=arcs)
IN=[info(f) for f in range(END)]
def proj(I,p):
    v=I["view"]; x,y,z=[v[i][0]*p[0]+v[i][1]*p[1]+v[i][2]*p[2]+v[i][3] for i in range(3)]; k=H/2*I["lens"]/18/max(1e-3,-z); return W/2+x*k,H/2-y*k,k
_c={}
def rd(f):
    if f not in _c:
        if len(_c)>4: _c.pop(next(iter(_c)))
        _c[f]=cv2.imread(f"{D3}/{f:05d}.png")
    return _c[f]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def base(f):
    a,b=nb(min(f,END-1))
    if a==b: im=rd(a)
    else:
        A,B=rd(a),rd(b); ga,gb=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(A,B)]; F=dis.calc(ga,gb,None); G=dis.calc(gb,ga,None); h,w=ga.shape; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        im=cv2.addWeighted(cv2.remap(A,gx-F[...,0]*.5,gy-F[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),.5,cv2.remap(B,gx-G[...,0]*.5,gy-G[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),.5,0)
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); bl=cv2.GaussianBlur(im,(0,0),1.6); return cv2.addWeighted(im,1.45,bl,-.45,0)
RATE=dict(A=16,B=20,C=95); SPK=[]; rng=np.random.default_rng(7)
for f in range(END):
    I=IN[f]; close=I["shot"]!="hook"
    for k,a in I["arcs"].items():
        if a[3]<=.02: continue
        for _ in range(rng.poisson(RATE[k]*a[3]/FPS*(1.25 if close else .8))):
            th=rng.uniform(0,2*math.pi); hot=1.5 if k=="C" else 1.; v=rng.uniform(1.2,4.2)*hot; el=rng.uniform(.15,1.25)
            SPK.append((f/FPS+rng.uniform(0,1/FPS),seg(f),a[:3],(v*math.cos(th)*math.cos(el),v*math.sin(th)*math.cos(el)*.6-.4,v*math.sin(el)),rng.uniform(.25,.75)*(1.25 if k=="C" else 1),rng.uniform(.5,1.2)*(1.3 if k=="C" else 1),a[2]-.42))
def spos(s,x):
    p,v=s[2],s[3]; g=8.5; z=p[2]+v[2]*x-.5*g*x*x; gz=s[6]
    if z<gz:
        ti=(v[2]+math.sqrt(max(0,v[2]**2+2*g*(p[2]-gz))))/g; y=x-ti; z=gz+max(0,.32*g*ti*y-.5*g*y*y); return p[0]+v[0]*(ti+.55*y),p[1]+v[1]*(ti+.55*y),z
    return p[0]+v[0]*x,p[1]+v[1]*x,z
def sprite(r):
    y,x=np.mgrid[-r:r+1,-r:r+1]/r; d=np.sqrt(x*x+y*y); return np.clip(1-d,0,1)**2.2+.9*np.exp(-(d/.10)**2)
SP=sprite(256).astype(np.float32)
def addsp(L,x,y,r,col,k):
    r=int(max(3,r)); x=int(x);y=int(y); s=cv2.resize(SP,(2*r+1,2*r+1)); x0,y0=x-r,y-r; a0,b0=max(0,x0),max(0,y0); a1,b1=min(L.shape[1],x+r+1),min(L.shape[0],y+r+1)
    if a1<=a0 or b1<=b0: return
    q=s[b0-y0:b1-y0,a0-x0:a1-x0,None]*np.array(col[::-1],np.float32)*k; L[b0:b1,a0:a1]=np.clip(L[b0:b1,a0:a1]+q,0,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=np.clip(1.06-.42*(((xx-W/2)/(W*.78))**2+((yy-H*.48)/(H*.68))**2),.45,1)
VIG*= (1-.42*np.clip(1-yy/470,0,1)**1.2)*(1-.50*np.clip((yy-1380)/380,0,1)); VIGU=cv2.merge([(VIG*255).astype(np.uint8)]*3)
GR=[np.repeat(np.random.default_rng(i).normal(0,2.6,(H,W,1)).astype(np.int16),3,2) for i in range(4)]
KNEE=np.array([i if i<150 else 150+(i-150)*.72 for i in range(256)],np.uint8)
def fx(im,f):
    T=f/FPS; I=IN[f]; s=seg(f); q=4; small=np.zeros((H//q,W//q,3),np.float32); sp=np.zeros((H,W,3),np.uint8)
    for k,a in I["arcs"].items():
        if a[3]<=.02: continue
        x,y,sc=proj(I,a[:3]); fl=(.8+.4*nz(T*23,ord(k)))*a[3]
        for i in range(9):
            ag=(T*.55+i/9)%1; px,py,_=proj(I,(a[0]-.25*ag+.28*math.sin(i*2.1+T*1.1)*ag,a[1]+.2,a[2]+.25+2.6*ag)); addsp(small,px/q,py/q,(.28+.75*ag)*sc/q,(120,132,150),.13*(1-ag)*min(1,ag*5)*a[3])
        addsp(small,x/q,y/q,sc*1.5/q,(150,190,255),(.56 if k!="B" else .44)*fl); addsp(small,x/q,y/q,sc*.36/q,(230,240,255),.85*fl)
    for S in SPK:
        x=T-S[0]
        if x<0 or x>S[4] or S[1]!=s: continue
        a=proj(I,spos(S,x)); b=proj(I,spos(S,max(0,x-.034))); l=x/S[4]; br=(1-l)**.7
        c=(int((40+150*(1-l)**2)*br),int((130+110*(1-l))*br),int(255*br)); w=max(1,int(round(S[5]*a[2]*.0115)))
        if all(abs(v)<6000 for v in(*a[:2],*b[:2])): cv2.line(sp,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),c,w,cv2.LINE_AA,3)
    arcon=any(a[3]>.02 for a in I['arcs'].values()); im=cv2.add(im if arcon or s in(0,) else cv2.LUT(im,KNEE),sp); sm=cv2.resize(im,(W//q,H//q),interpolation=cv2.INTER_AREA).astype(np.float32); th=np.clip(sm-185,0,70)*2.4
    th*=1. if arcon else .25; glow=cv2.GaussianBlur(th,(0,0),5)*.36+cv2.GaussianBlur(th,(0,0),20)*.46+small+cv2.GaussianBlur(cv2.resize(sp,(W//q,H//q),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),4)*1.6
    g=cv2.resize(np.clip(glow,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR); return 255-cv2.multiply(255-im,255-g,scale=1/255.)
F=lambda s,k="black":font(k,s)
def tx(c,s,x,y,sz,col=WHITE,a=1.,al="c",st=None,k="black"):
    f=F(sz,k); w=f.measureText(s); x=x-w/2 if al=="c" else x-w if al=="r" else x
    c.drawString(s,x+0,y+5,f,PT((0,0,0),a*.55,stroke=(st or sz*.16),blur=6)); c.drawString(s,x,y,f,PT((6,9,18),a*.96,stroke=st or sz*.16)); c.drawString(s,x,y,f,PT(col,a)); return w
def rr(c,l,t,r,b,rad,col,a=1.,stroke=0): c.drawRoundRect(skia.Rect(l,t,r,b),rad,rad,PT(col,a,stroke=stroke) if stroke else PT(col,a))
def pill(c,s,x,y,sz,bg,fg=WHITE,k=1.,a=1.):
    if k<=.01: return
    w=F(sz).measureText(s)+sz*1.1; h=sz*1.62; c.save(); c.translate(x,y); c.scale(k,k); rr(c,-w/2+3,-h/2+8,w/2+3,h/2+8,h/2,(0,0,0),.4*a); rr(c,-w/2,-h/2,w/2,h/2,h/2,bg,a); c.drawString(s,-w/2+sz*.55,sz*.355,F(sz),PT(fg,a)); c.restore()
CAP=[("a45",[("El A, a 45.",0,1.8),("El arco va a tirones",1.92,2.9),("y la punta se pega",2.92,3.9),("con más facilidad.",3.94,5.2),("Por dentro, el cordón",5.36,6.5),("queda abombado",6.52,7.25),("y apenas entra en la chapa.",7.28,9.2)]),
 ("c120",[("El C, a 120.",0,1.55),("La varilla se pone al rojo,",1.68,3.05),("salpica,",3.08,3.62),("y el baño se come los bordes.",3.66,5.75),("Eso son mordeduras.",5.84,7.4)]),
 ("b80",[("El B, a 80.",0,1.1),("Arco corto y estable.",1.18,2.5),("Entra en la chapa,",2.58,3.7),("y al picar la escoria,",3.74,5.0),("sale un cordón parejo.",5.06,6.7)]),
 ("ficha",[("¿Cuál te sale a ti?",0,1.35)])]
def caption(c,shot,t):
    for sh,L in CAP:
        if sh!=shot: continue
        for s,a,b in L:
            if a-.04<=t<b:
                ws=s.split(); src=[w for w in TL[shot]["words"] if a-.15<=w[1]<b-.02]; tt=[src[i][1] if i<len(src) else a+(b-a)*i/len(ws) for i in range(len(ws))]; act=sum(t>=q for q in tt)-1
                sz=66; f=F(sz); sp=f.measureText(" ")*1.15; w=sum(f.measureText(x) for x in ws)+sp*(len(ws)-1); k=min(1,940/w); c.save(); c.translate(W/2,1545); q=(.92+.08*eo((t-a+.04)/.12))*k; c.scale(q,q); x=-w/2
                for i,z in enumerate(ws):
                    c.drawString(z,x,4,f,PT((0,0,0),.6,stroke=16,blur=7)); c.drawString(z,x,0,f,PT((6,9,18),.97,stroke=13)); c.drawString(z,x,0,f,PT(ORANGE if i==act else WHITE)); x+=f.measureText(z)+sp
                c.restore()
def plate_letter(c,I,s,org,col,a=1.,size=1.25):
    x0,y0,z0=org; q=[proj(I,(x0+dx,y0+dy,z0+.01))[:2] for dx,dy in((0,size*1.1),(size,size*1.1),(size,0),(0,0))]
    m=skia.Matrix(); m.setPolyToPoly([skia.Point(0,0),skia.Point(100,0),skia.Point(100,110),skia.Point(0,110)],[skia.Point(*p) for p in q]); c.save(); c.concat(m); f=F(118); w=f.measureText(s); c.drawString(s,50-w/2,97,f,PT((8,10,18),.75*a,stroke=9)); c.drawString(s,50-w/2,97,f,PT(col,a)); c.restore()
def stamp(c,ok,x,y,k):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,6,92,PT((0,0,0),.5,blur=10)); c.drawCircle(0,0,90,PT(WHITE)); c.drawCircle(0,0,78,PT(GREEN if ok else RED)); p=skia.Path()
    if ok: p.moveTo(-38,4); p.lineTo(-10,34); p.lineTo(42,-30)
    else: p.moveTo(-30,-30); p.lineTo(30,30); p.moveTo(30,-30); p.lineTo(-30,30)
    c.drawPath(p,PT(WHITE,stroke=22)); c.restore()
def meter(c,t,let,amps,frm,col=WHITE,mark=None,mt=0):
    k=eo(t/.27); v=round(frm+(amps-frm)*k); s=1+.10*math.exp(-t*9)*math.cos(t*30)
    c.save(); c.translate(W/2,300); c.scale(s,s); rr(c,-300,-104,330,112,34,(0,0,0),.45); rr(c,-300,-110,330,106,34,(16,20,34),.94); rr(c,-300,-110,330,106,34,ORANGE,.95,6)
    rr(c,-276,-86,-116,82,26,ORANGE); f=F(150); c.drawString(let,-196-f.measureText(let)/2,53,f,PT((16,20,34))); st=f"{v}"; w=f.measureText(st); c.drawString(st,205-w,53,f,PT(col)); c.drawString("AMP",214,53,F(38),PT((190,198,215))); c.restore()
    if mark is not None and t>mt: stamp(c,mark,W/2+338,204,pop(t,mt,.3)*.62)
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
SEC={}
for k in "ABC":
    if os.path.exists(f"st/sec_{k}.png"):
        im=cv2.imread(f"st/sec_{k}.png"); h=im.shape[0]; im=im[int(h*.19):int(h*.66)]; SEC[k]=skia.Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGBA))
def mini(c,k,x,y,w,h,ok,kk,a=1.):
    if kk<=.01 or k not in SEC: return
    c.save(); c.translate(x,y); c.scale(kk,kk); rr(c,-w/2-7,-h/2-7,w/2+7,h/2+7,30,(0,0,0),.5*a); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-w/2,-h/2,w/2,h/2),24,24),True); im=SEC[k]; s=max(w/im.width(),h/im.height()); c.drawImageRect(im,skia.Rect.MakeXYWH(-im.width()*s/2,-im.height()*s/2,im.width()*s,im.height()*s),skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
    rr(c,-w/2,-h/2,w/2,h/2,24,(GREEN if ok else RED) if ok is not None else WHITE,a,7); c.restore()
def ov(c,f):
    T=f/FPS; shot=next(k for k in["ficha","b80","c120","a45","hook"] if T>=TL[k]["t0"]-1e-3); t=T-TL[shot]["t0"]; I=IN[min(f,END-1)]
    if shot=="hook":
        for k,o in(("A",(.95,-1.15,0)),("B",(.95,3.7-1.15,1.75)),("C",(.95,7.4-1.15,3.5))): plate_letter(c,I,k,o,YEL if (t>2.2 and int((t-2.2)*5)%3=="ABC".index(k)) else WHITE,1,1.35)
        k=.86+.14*back((t+.10)/.25); c.save(); c.translate(W/2,250); c.scale(k,k); tx(c,"¿CUÁL ESTÁ BIEN?",0,46,102,YEL); tx(c,"MISMO ELECTRODO, 3 AMPERAJES",0,-62,56,WHITE); c.restore()
        pill(c,"6013 · 2,5 mm · CHAPA 6 mm",W/2,372,34,(16,20,34),(225,230,240),1)
    elif shot=="a45":
        cut=5.30; meter(c,t,"A",45,80,WHITE,False,7.45); slam(c,"PEGADO",t,3.72,640,RED,190,1.5)
        if 3.95<t<5.28: sticker(c,"sorpresa",t,165,1455+560*(1-min(pop(t,3.95,.3),1)),.92,mask=0)
        if t>cut:
            top=proj(I,(0,0,.31)); bt=proj(I,(0,0,-.06))
            if t>6.55: arrow(c,250,570,top[0]-10,top[1]+6,(t-6.6)/.3,WHITE); pill(c,"ABOMBADO",270,530,54,(16,20,34),WHITE,pop(t,6.55))
            if t>7.4: arrow(c,W/2+40,1290,bt[0],bt[1]+4,(t-7.45)/.3,RED); pill(c,"APENAS ENTRA",W/2+40,1325,60,RED,WHITE,pop(t,7.4))
    elif shot=="c120":
        cut=4.30; meter(c,t,"C",120,45,(255,96,60),False,6.7); slam(c,"AL ROJO",t,2.58,660,(255,110,50),130,1.55,X=300)
        if t>cut+.9:
            for sg in(-1,1):
                p=proj(I,(0,sg*.78*1.085,-.03)); r=62*(1+.06*math.sin(T*7)); k=eo((t-5.05-.1*(sg>0))/.3)
                if k>0:
                    for w,cl in((15,(6,9,18)),(8,RED)): c.drawArc(skia.Rect(p[0]-r,p[1]-r,p[0]+r,p[1]+r),-90,360*k,False,PT(cl,.95,stroke=w))
                    if t>5.84: arrow(c,W/2+sg*150,1270,p[0]-sg*r*.4,p[1]+r*.95,(t-5.9)/.25,RED)
            if t>5.84: pill(c,"MORDEDURAS",W/2,1315,74,RED,WHITE,pop(t,5.84))
    elif shot=="b80":
        meter(c,t,"B",80,120,(120,235,160),True,5.1)
        if .9<t<2.33:
            a=I["arcs"]["B"]; k=eo((t-1.1)/.3); p=proj(I,(a[0]+.45,a[1]-.3,a[2]+.17)); q=proj(I,(a[0]+.45,a[1]-.3,a[2]-.15))
            if k>0:
                for w,cl in((14,(6,9,18)),(7,GREEN)):
                    z=PT(cl,1,stroke=w); m=(p[1]+q[1])/2; y0,y1=m+(p[1]-m)*k,m+(q[1]-m)*k; c.drawLine(p[0],y0,p[0],y1,z); c.drawLine(p[0]-24,y0,p[0]+24,y0,z); c.drawLine(p[0]-24,y1,p[0]+24,y1,z)
                pill(c,"2–3 mm",min(p[0]+150,925),(p[1]+q[1])/2,50,GREEN,(10,30,18),pop(t,1.2))
        if 2.35<=t<3.88 and t>2.6:
            hd=.55+.26*(t-2.35); a=proj(I,(hd-.75,-.01,0)); b=proj(I,(hd-.75,-.01,-.205)); k=eo((t-2.62)/.25)
            for w,cl in((15,(6,9,18)),(8,GREEN)):
                z=PT(cl,1,stroke=w); c.drawLine(a[0]-70,a[1],a[0]+70,a[1],z); c.drawLine(b[0]-70,b[1],b[0]+70,b[1],z); c.drawLine(b[0],a[1],b[0],a[1]+(b[1]-a[1])*k,z)
            pill(c,"PENETRA",max(230,b[0]+30),b[1]+92,64,GREEN,(10,30,18),pop(t,2.7))
        if t>5.1: slam(c,"ESTE",t,5.1,680,GREEN,220,9)
    else: ficha(c,t,T)
    caption(c,shot,t)
    for q in CUT[1:-1]:
        x=f-q
        if 0<=x<4: c.drawRect(skia.Rect(0,0,W,H),PT((255,245,225),(.55,.30,.14,.05)[x]))
def ficha(c,t,T):
    m=eo((t-1.30)/.35); y=lambda a,b:a+(b-a)*m
    tx(c,"¿CUÁL TE SALE A TI?",W/2,y(560,-200),92,YEL,1,st=16)
    for i,(k,am,ok) in enumerate((("A","45 A",False),("B","80 A",True),("C","120 A",False))):
        x=210+330*i; kk=pop(t,.04+.09*i,.3); yy=y(860,470); w=y(300,290); h=y(330,250); mini(c,k,x,yy,w,h,ok if t>1.3 else None,kk)
        if kk>0: pill(c,k if t<1.3 else am,x,yy+h/2+8,y(58,46),(16,20,34),WHITE,kk)
        if t>1.35: stamp(c,ok,x+w/2-18,yy-h/2+14,pop(t,1.4+.07*i)*.46)
    if m<=0: return
    a=m; c.save(); c.translate(0,60*(1-m)); rr(c,70,735,1010,1330,40,(0,0,0),.5*a); rr(c,70,725,1010,1320,40,(246,247,250),a); rr(c,70,725,1010,845,40,ORANGE,a); c.drawRect(skia.Rect(70,800,1010,845),PT(ORANGE,a)); c.drawString("ELECTRODO 6013",112,812,F(66),PT((16,20,34),a))
    for i,(d,r) in enumerate((("2,0 mm","50 – 70 A"),("2,5 mm","70 – 90 A"),("3,2 mm","100 – 125 A"))):
        yy=945+128*i; k=eo((t-1.62-.12*i)/.25)
        if i%2==0: c.drawRect(skia.Rect(70,yy-84,1010,yy+44),PT((228,231,239),a))
        c.drawString("Ø "+d,112-40*(1-k),yy+8,F(68),PT((16,20,34),a*k)); w=F(80).measureText(r); c.drawString(r,968-w+40*(1-k),yy+12,F(80),PT((214,92,0),a*k))
    s="Orientativo: manda lo que ponga la caja"; f=F(35,"bold"); c.drawString(s,540-f.measureText(s)/2,1290,f,PT((70,76,92),a)); c.restore()
    pill(c,"GUÁRDALA",300,1410,64,YEL,(16,20,34),pop(t,2.3)*(1+.03*math.sin(t*6)*(t>2.7)))
    if t>3.9: pill(c,"MÁNDASELA AL QUE SIEMPRE LO PEGA",392,1520,31,(16,20,34),WHITE,pop(t,3.96))
    if t>5.9: pill(c,"Guía gratis en mi perfil",330,1610,36,ORANGE,(16,20,34),pop(t,5.9))
    if t>2: sticker(c,"explicar" if t<3.9 else "senalar",t,935,1790+560*(1-eo((t-2.0)/.4)),.80,face=-1)
def frame(f):
    if f<END: im=fx(base(f),f)
    else:
        im=base(END-1); k=1.10+.012*(f-END)/30; M=np.float32([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]]); im=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE); b=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4)),(0,0),9),(W,H)); u=eo((f-END)/9); im=cv2.addWeighted(im,1-u,b,u*.62,0)
    im=cv2.multiply(im,VIGU,scale=1/255.); im=np.clip(im.astype(np.int16)+GR[f%4],0,255).astype(np.uint8)
    a=np.ascontiguousarray(cv2.cvtColor(im,cv2.COLOR_BGR2BGRA)); s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),a); ov(s.getCanvas(),f); return a
if __name__=="__main__":
    if sys.argv[2]=="still":
        for f in map(int,sys.argv[3].split(",")): cv2.imwrite(f"t/post_{f:05d}.jpg",frame(f)[...,:3],[1,90])
    else:
        a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,TOT); o=sys.argv[2]
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait()
