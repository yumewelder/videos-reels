"""Composición limpia (sin texto) de un clip: flujo óptico, chispas, humo, argón, bloom y viñeta. clipost.py <id> [still f,f]"""
import sys,json,math,os,subprocess
import numpy as np,cv2
cv2.setNumThreads(1); os.chdir("/home/claude/video/b3d/bib"); LAND=os.environ.get("LAND"); W,H=(1920,1080) if LAND else (1080,1920); FPS,END=30,120; ID=("L_" if LAND else "")+sys.argv[1]; ST=len(sys.argv)>2; D3=("t_" if ST else "")+ID
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def nz(t,s=0):
    h=lambda n:(math.sin(n*127.1+s*311.7)*43758.5453)%1; i=math.floor(t); f=t-i; f=f*f*(3-2*f); return h(i)*(1-f)+h(i+1)*f
J={int(x[:5]):json.load(open(f"{D3}/{x}")) for x in sorted(os.listdir(D3)) if x.endswith(".json") and os.path.exists(f"{D3}/{x[:5]}.png")}
def nb(f):
    if f in J: return f,f
    lo=[k for k in J if k<f]; hi=[k for k in J if k>f]; a=max(lo) if lo else min(hi); return a,(min(hi) if hi else a)
def info(f):
    a,b=nb(f); A,B=J[a],J[b]
    if a==b: return A
    k=(f-a)/(b-a); m=lambda x,y:x+(y-x)*k; o=dict(A); o["view"]=[[m(x,y) for x,y in zip(r,q)] for r,q in zip(A["view"],B["view"])]; o["lens"]=m(A["lens"],B["lens"]); o["rate"]=m(A["rate"],B["rate"]); o["arcs"]={q:[m(x,y) for x,y in zip(A["arcs"][q],B["arcs"].get(q,A["arcs"][q]))] for q in A["arcs"]}
    if A["gas"] and B["gas"]: o["gas"]={q:(m(A["gas"][q],B["gas"][q]) if q!="o" else [m(x,y) for x,y in zip(A["gas"]["o"],B["gas"]["o"])]) for q in A["gas"]}
    return o
if ID[0]=='x' and not ST: END=max(J)+1
IN=[info(f) for f in range(END)]
def proj(I,p):
    v=I["view"]; x,y,z=[v[i][0]*p[0]+v[i][1]*p[1]+v[i][2]*p[2]+v[i][3] for i in range(3)]; k=H/2*I["lens"]/18/max(1e-3,-z); return W/2+x*k,H/2-y*k,k
rd=lambda f:cv2.imread(f"{D3}/{f:05d}.png")
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def base(f):
    a,b=nb(f)
    if a==b: im=rd(a)
    else:
        A,B=rd(a),rd(b); ga,gb=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(A,B)]; F=dis.calc(ga,gb,None); G=dis.calc(gb,ga,None); h,w=ga.shape; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        q=(f-a)/(b-a); im=cv2.addWeighted(cv2.remap(A,gx-F[...,0]*q,gy-F[...,1]*q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),1-q,cv2.remap(B,gx-G[...,0]*(1-q),gy-G[...,1]*(1-q),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),q,0)
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); bl=cv2.GaussianBlur(im,(0,0),1.6); return cv2.addWeighted(im,1.45,bl,-.45,0)
SPK=[]; rng=np.random.default_rng(sum(map(ord,ID)))
for f in range(END):
    I=IN[f]
    for k,a in I["arcs"].items():
        if a[3]<=.02 or not I["rate"]: continue
        for _ in range(rng.poisson(I["rate"]*max(a[3],.5)/FPS*1.25)):
            hot=I.get("spread",1); D_=I.get("dir")
            if k=="S" and D_:
                e=D_[3]; q=rng.uniform(.45,1.15); SPK.append((f/FPS+rng.uniform(0,1/FPS),0,a[:3],(D_[0]*q+rng.normal(0,e*.5),D_[1]*q+rng.normal(0,e),D_[2]*q+rng.normal(0,e)),rng.uniform(*(I.get("dur") or (.15,.55))),rng.uniform(.35,.85)*I.get("sl",1),I.get("gz",.02))); continue
            th=rng.uniform(0,2*math.pi); v=rng.uniform(1.2,4.2)*hot; el=rng.uniform(.15,1.25); V_=(v*math.cos(th)*math.cos(el),v*math.sin(th)*math.cos(el)*.6-.4,v*math.sin(el)); M_=I.get("rot"); V_=tuple(sum(M_[i][j]*V_[j] for j in range(3)) for i in range(3)) if M_ else V_
            SPK.append((f/FPS+rng.uniform(0,1/FPS),0,a[:3],V_,rng.uniform(.25,.75)*hot*(1.5 if M_ else 1),rng.uniform(.5,1.2),I.get("gz",.02) if M_ or I.get("gz",.02)<0 else .02))
def spos(s,x):
    p,v=s[2],s[3]; g=8.5; z=p[2]+v[2]*x-.5*g*x*x; gz=s[6]
    if z<gz:
        ti=(v[2]+math.sqrt(max(0,v[2]**2+2*g*(p[2]-gz))))/g; y=x-ti; z=gz+max(0,.32*g*ti*y-.5*g*y*y); return p[0]+v[0]*(ti+.55*y),p[1]+v[1]*(ti+.55*y),z
    return p[0]+v[0]*x,p[1]+v[1]*x,z
def sprite(r):
    y,x=np.mgrid[-r:r+1,-r:r+1]/r; d=np.sqrt(x*x+y*y); return np.clip(1-d,0,1)**2.2+.9*np.exp(-(d/.10)**2)
SP=sprite(256).astype(np.float32)
def addsp(L,x,y,r,col,k,SP=SP):
    r=int(max(3,r)); x=int(x);y=int(y); s=cv2.resize(SP,(2*r+1,2*r+1)); x0,y0=x-r,y-r; a0,b0=max(0,x0),max(0,y0); a1,b1=min(L.shape[1],x+r+1),min(L.shape[0],y+r+1)
    if a1<=a0 or b1<=b0: return
    q=s[b0-y0:b1-y0,a0-x0:a1-x0,None]*np.array(col[::-1],np.float32)*k; L[b0:b1,a0:a1]=np.clip(L[b0:b1,a0:a1]+q,0,255)
def nube(i):
    n=cv2.GaussianBlur(np.random.default_rng(i).normal(0,1,(257,257)).astype(np.float32),(0,0),26); n=(n-n.min())/(n.max()-n.min()); m=cv2.GaussianBlur(np.random.default_rng(i+9).normal(0,1,(257,257)).astype(np.float32),(0,0),11); m=(m-m.min())/(m.max()-m.min()); y,x=np.mgrid[-1:1:257j,-1:1:257j]; d=np.sqrt(x*x+y*y); return (np.clip(1-d*d,0,1)**1.6*np.clip((.65*n+.35*m-.25)*1.9,0,1.2)).astype(np.float32)
NUB=[nube(i) for i in range(8)]; _y,_x=np.mgrid[-1:1:257j,-1:1:257j]; BOL=(np.clip(1-_x*_x-_y*_y,0,1)**2).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=np.clip(1.06-.42*(((xx-W/2)/(W*.78))**2+((yy-H*.48)/(H*.68))**2),.45,1); VIGU=cv2.merge([(VIG*255).astype(np.uint8)]*3)
GR=[np.repeat(np.random.default_rng(i).normal(0,2.2,(H,W,1)).astype(np.int16),3,2) for i in range(4)]
KN=np.array([i if i<150 else 150+(i-150)*.72 for i in range(256)],np.uint8)
def gasline(g,i,T):
    """partícula i del argón: baja por la tobera y se abre sobre la chapa; con viento se desvía"""
    s=-1 if i%2 else 1; h1=lambda n:(math.sin(n*127.1+5)*43758.5453)%1; fr=h1(i); u=(T*(.50+.22*h1(i+200))+h1(i+500))%1; P=[]
    c,sn=math.cos(math.radians(g["tilt"])),math.sin(math.radians(g["tilt"])); r=s*(g["rc"]+(g["ri"]-g["rc"])*fr); h=g["o"][2]
    for j in range(9):
        q=clamp(u-j*.020); z=g["z1"]-(g["z1"]+h*.80)*min(1,q/.60); x=r*(1 if z>g["z0"] else 1+.10*(g["z0"]-z)); 
        if q>.60: e=(q-.60)/.40; x+=s*1.35*e*(1.25-fr*.4); z+=(.05+.42*(1-fr))*e**1.4+.05*e*math.sin(e*4+i)
        X=g["o"][0]+x*c+z*sn; Z=max(.05,h+z*c-x*sn)
        if z<g["z0"]: w=g["wind"]*(g["z0"]-z); X-=w*w*2.4+w*.7; Z+=w*.22*(1+.6*math.sin(i*2.3+T*9))
        P.append((X,g["o"][1]-.05,Z,1. if g.get("sec") or z<g["z0"]-.02 else 0.))
    return P,math.sin(math.pi*clamp(u))**.6
def fx(im,f):
    T=f/FPS; I=IN[f]; q=4; small=np.zeros((H//q,W//q,3),np.float32); sp=np.zeros((H,W,3),np.uint8); g=I.get("gas"); arcon=any(a[3]>.02 for k,a in I["arcs"].items() if k!="S")
    for k,a in I["arcs"].items():
        if a[3]<=.02: continue
        x,y,sc=proj(I,a[:3]); tig=k=="T"; fl=(.94+.1*nz(T*17,5) if tig else .8+.4*nz(T*23,ord(k)))*a[3]
        if k=="S": addsp(small,x/q,y/q,sc*.55/q,(255,150,50),.55*fl); addsp(small,x/q,y/q,sc*.16/q,(255,225,160),.8*fl); continue
        if not tig:
            for i in range(9):
                ag=(T*.55+i/9)%1; px,py,_=proj(I,(a[0]-.25*ag+.28*math.sin(i*2.1+T*1.1)*ag,a[1]+.2,a[2]+.25+2.6*ag)); addsp(small,px/q,py/q,(.28+.75*ag)*sc/q,(120,132,150),.12*(1-ag)*min(1,ag*5)*a[3])
        addsp(small,x/q,y/q,sc*(1.45 if tig else 1.5)/q,(135,185,255) if tig else (150,190,255),(.46 if tig else .52)*fl); addsp(small,x/q,y/q,sc*.36/q,(225,238,255),(.55 if tig else .8)*fl)
    if I.get("humo") and I["humo"][3]>.01:
        hx,hy,hz,hk=I["humo"]; h_=lambda n:(math.sin(n*91.7+3)*43758.5453)%1; hum=np.zeros((H//q,W//q,3),np.float32); luz=np.zeros((H//q,W//q,3),np.float32)
        for i in range(150):
            ag=(T*.30*(.8+.4*h_(i))+h_(i+300))%1; sw=.62*ag+.07; px,py,sc=proj(I,(hx+sw*(1.7*(h_(i+77)-.5)+.8*math.sin(ag*4+T*1.1+h_(i)*2.2))+.25*ag,hy+.3*(h_(i+9)-.5),hz+4.6*ag**.9)); rr=(.20+1.15*ag)*sc/q
            k_=60*hk*(1-ag)**.7*min(1,ag*9)*(.5+h_(i+50)); addsp(hum,px/q,py/q,rr,(1,1,1),k_,NUB[i%8]); addsp(luz,px/q-rr*.18,py/q+rr*.22*(1-2*(ag>.35)),rr*.8,(1,1,1),k_,NUB[(i+3)%8])
        hum=cv2.GaussianBlur(hum,(0,0),1.5); luz=cv2.GaussianBlur(luz,(0,0),3); al=(.88*(1-np.exp(-hum[...,:1]/95))); tn=np.clip(170+62*luz[...,:1]/(hum[...,:1]+12),135,236); al=cv2.resize(cv2.GaussianBlur(al,(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC)[...,None]; tn=cv2.resize(cv2.GaussianBlur(tn.astype(np.float32),(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC)[...,None]
        im=np.clip(im*(1-al)+al*tn*np.array([1.02,1.,.97],np.float32),0,255).astype(np.uint8)
    if I.get("llama") and I["llama"][3]>.01:
        lx,ly,lz_,lk=I["llama"]; h_=lambda n:(math.sin(n*57.3+1)*43758.5453)%1
        for i in range(150):
            j=i%3; X0,s0=((0,1.),(-.62,.62),(.58,.72))[j]; ag=(T*1.45*(.75+.5*h_(i))+h_(i+40))%1; w=.80*s0*(1-ag)**1.1*(.35+.65*min(1,ag*5)); sway=.16*ag*math.sin(T*7+j*2+ag*5); px,py,sc=proj(I,(lx+X0*lk+w*(h_(i+9)-.5)+sway,ly+.2*(h_(i+5)-.5),lz_+2.3*s0*lk*ag*(.55+.6*h_(i+3))))
            addsp(small,px/q,py/q,(.36*(1-ag)**.8+.07)*s0*lk*sc/q,(255,int(150-95*ag),int(45*(1-ag)**2)),.23*(1-ag)**.5*min(1,ag*8+.3)*lk,BOL)
    for S in SPK:
        x=T-S[0]
        if x<0 or x>S[4]: continue
        a=proj(I,spos(S,x)); b=proj(I,spos(S,max(0,x-.034))); l=x/S[4]; br=(1-l)**.7; c=(int((40+150*(1-l)**2)*br),int((130+110*(1-l))*br),int(255*br)); w=max(1,int(round(S[5]*a[2]*.0115)))
        if all(abs(v)<6000 for v in(*a[:2],*b[:2])): cv2.line(sp,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),c,w,cv2.LINE_AA,3)
    if g and g["k"]>.02:
        gl=np.zeros((H//2,W//2,3),np.uint8)
        for i in range(150):
            P_,al=gasline(g,i,T); pts=[proj(I,p) for p in P_]; vi=[p[3] for p in P_]
            for j in range(len(pts)-1):
                m=al*g["k"]*(1-j/len(pts))*vi[j]*vi[j+1]; c=(int(200*m),int(160*m),int(70*m)); cv2.line(gl,(int(pts[j][0]*4),int(pts[j][1]*4)),(int(pts[j+1][0]*4),int(pts[j+1][1]*4)),c,3 if i%3 else 5,cv2.LINE_AA,3)
        gb=cv2.GaussianBlur(gl,(0,0),2.2); gw=cv2.GaussianBlur(gl,(0,0),9); im=cv2.add(im,cv2.resize(cv2.addWeighted(gb,.50,gw,.55,0),(W,H)))
    im=cv2.add(im if arcon else cv2.LUT(im,KN),sp); sm=cv2.resize(im,(W//q,H//q),interpolation=cv2.INTER_AREA).astype(np.float32); th=np.clip(sm-185,0,70)*2.4*(1 if arcon else .3)
    glow=cv2.GaussianBlur(th,(0,0),5)*.34+cv2.GaussianBlur(th,(0,0),20)*.42+small+cv2.GaussianBlur(cv2.resize(sp,(W//q,H//q),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),4)*1.6
    gg=cv2.resize(np.clip(glow,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR); im=255-cv2.multiply(255-im,255-gg,scale=1/255.)
    im=cv2.multiply(im,VIGU,scale=1/255.); return np.clip(im.astype(np.int16)+GR[f%4],0,255).astype(np.uint8)
if ST:
    for f in map(int,sys.argv[3].split(",")): cv2.imwrite(f"t_{ID}/p{f:03d}.jpg",fx(base(f),f))
else:
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","16","-maxrate","24M","-bufsize","36M","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",f"{ID}.mp4"],stdin=subprocess.PIPE)
    for f in range(END): p.stdin.write(fx(base(f),f).tobytes())
    p.stdin.close(); p.wait(); json.dump([dict(view=[[round(v,4) for v in r] for r in I["view"]],lens=round(I["lens"],3),arcs=I["arcs"]) for I in IN],open(f"{ID}.cam.json","w"))
