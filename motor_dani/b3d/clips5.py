"""Quinta tanda (24/12/2026): cinco fallos de cordón de electrodo. bl/bin/python clips5.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips4.py").read().rsplit('if __name__=="__main__":',1)[0])
for k,h in(("1",.24),("2",.25),("3",.25),("4",.23),("5",.22)): P[k]=dict(hw=.54,h=h,pen=.2,und=0,ex=(2.4,.9),rf=12.5,ra=.024,wob=.025)
def mv(): return attrmix(attrmix(hmat(),"pore",(.004,.004,.004),1.,0.,0.),"esc",(.016,.0165,.018),.85,0.,.12)
V5={k:Fine(k,mv(),200) for k in "12345"}
for v in V5.values(): v.me.attributes.new("esc","FLOAT","POINT")
_rs=np.random.RandomState(7); PO5=[(x+.04*_rs.randn(),y*1.15,r*.80) for x,y,r in zip(np.linspace(-2.3,1.6,19),[-.20,.12,-.05,-.27,.05,-.16,.22,-.02,-.30,-.12,.10,-.24,.0,-.18,.16,-.08,-.28,.04,-.15],[.09,.07,.12,.08,.10,.13,.07,.09,.10,.12,.08,.09,.13,.08,.07,.11,.09,.12,.10])]
def quieto(k,hd=9.,cool=0.,**q):
    v=V5[k]; c=v.pose(hd,cool=(lambda X:cool*np.exp(-np.abs(X-hd+.3)/1.5)),**q) if cool>=0 else v.pose(hd,**q); show(v.p.b); sa(v.me,"esc",np.zeros(len(c))); sa(v.me,"pore",np.zeros(len(c))); 
    X,Y=c[:,0].copy(),c[:,1].copy()
    if cool>0: H=ga(v.me,"heat"); b=ga(v.me,"bead"); fr=(X>hd-.57)&(b<.5); rr_=np.hypot(np.maximum(0,X-hd+.57),Y); sa(v.me,"heat",np.where(fr,cool*.7*np.exp(-np.clip(rr_-.52,0,9)/.14),H))
    return v,c,X,Y
def f_poros(hd=9.,cool=0.,n=19):
    v,c,X,Y=quieto("1",hd,cool,pore=PO5[:n]); g=np.zeros(len(c))
    for x,y,r in PO5[:n]:
        if hd-x>.45: g=np.maximum(g,np.clip((1.12-np.hypot(X-x,Y-y)/r)/.16,0,1))
    sa(v.me,"pore",g); return v
def f_crater(hd=1.25,cool=0.,q=1.):
    v,c,X,Y=quieto("2",hd,cool,dep=.04); cx=hd-.44; r=np.hypot((X-cx)/1.12,Y); a=np.arctan2(Y,X-cx); c[:,2]-=q*(.37*np.exp(-(r/.29)**2)-.035*np.exp(-((r-.43)/.09)**2)); c[:,2]=np.maximum(c[:,2],-.085); sco(v.me,c)
    st=sum(np.exp(-((r*np.sin(a-b-.25*np.sin(r*16)))/.022)**2)*(np.cos(a-b)>0)*np.clip((.36-r)/.10,0,1) for b in(.3,2.2,4.1)); sa(v.me,"pore",np.clip(st*1.4*max(0,q*2-1),0,1)); return v
def f_lado(hd=9.,cool=0.):
    v,c,X,Y=quieto("3",hd,cool); b=ga(v.me,"bead"); hw=.54; c[:,2]*=1+.62*np.clip(Y/hw,-1,1)*b; m=np.clip((hd-X)/.5,0,1)*(1+.35*np.sin(X*9)+.2*np.sin(X*23)); e=-.55+.03*np.sin(X*7); gr=np.exp(-((Y-e)/.10)**2)*m; c[:,2]-=.21*gr; sco(v.me,c); sa(v.me,"pore",np.clip(1.25*np.exp(-((Y-e-.02)/.115)**4)*m,0,.97)); return v
def f_esc(hd=9.,cool=0.):
    v,c,X,Y=quieto("4",hd,cool); m=np.clip((hd-X-.5)/.3,0,1); s=np.sin; w=lambda y0,p:np.clip(2.2*(s(X*3.1+p)*.5+s(X*7.7+p*2)*.35+.28)-((Y-y0-.03*s(X*11+p))/.085)**2*1.5,0,1); g=np.clip(np.maximum.reduce([w(-.40,.4),w(.40,2.1),w(.02,4.4)*.95])*m,0,1); c[:,2]+=g*(.028+.018*s(X*31+Y*23))-.05*np.clip(g*(1-g)*4,0,1); sco(v.me,c); sa(v.me,"esc",g); return v
def f_grieta(hd=1.35,cool=0.,L=2.7):
    v,c,X,Y=quieto("5",hd,cool,dep=.13); tip=1.12-L; w=.050*np.clip((X-tip)/.6,0,1)**.6*(X<1.14); y=Y-crk(X); g=np.where(w>1e-4,np.exp(-(y/np.maximum(w,1e-4))**4),0); c[:,2]-=.29*g; sco(v.me,c); sa(v.me,"pore",np.where(w>1e-4,np.clip(2*np.exp(-(y/np.maximum(w*1.42,1e-4))**8),0,1),0)); return v
def pon(v,y=0.,z=0.): v.p.g.o.location=(0,y,z); v.p.b.location=(0,y,-TH/2-.05+z)
def vara(x,T,on=1.,up=0.,tilt=14,y=0.,z=0.): RD["B"].show(True); RD["B"].pose((x,y,.33+up+z),tilt,5.0); rodred("B",2.6,0); arcset("B",on,(x-.03,y,.20+up+z),T,.28); INFO["rate"]=34*on
def luz5(): key.data.energy=1250; key.data.color=(1,.97,.93); fill.data.energy=460; rim.data.energy=620; rim.data.color=(1,.78,.55)
def cam5(t,a,b,la,lb,l0=58,l1=62): k=CX(t); m=lambda p,q:tuple(lerp(u,v,k) for u,v in zip(p,q)); camset(m(a,b),m(la,lb),lerp(l0,l1,k),5,(m(la,lb)[0],-.05,.2))
def v_cinco(t,T):
    """cinco pletinas numerables de arriba abajo (1 al fondo): poros, cráter, ladeado, escoria, grieta; la cámara baja"""
    place(None); sala(); luz(1.25,1.1,.8); F_=[f_poros(),f_crater(1.9),f_lado(),f_esc(),f_grieta(1.9,0.,3.3)]
    for i,v in enumerate(F_): pon(v,6.2-3.1*i,-1.62)
    BANCO.scale=(1.3,2.2,1); k=CX(t); camset((lerp(-2.6,1.4,k),lerp(-15.5,-13.5,k),lerp(22.5,24.0,k)),(0,lerp(.35,.15,k),-1.6),lerp(46,48,k),14,(0,0,-1.5)); aim(key,(-9,-3,10),(0,0,-1)); key.data.energy=7000; aim(rim,(8,10,7),(0,0,-1)); rim.data.energy=4200; fill.data.energy=2600
def v_poros(t,T):
    """el electrodo pasa (0-1,9 s) y detrás se abren los poros"""
    place(None); luz5(); hd=-.7+1.75*t; f_poros(min(hd,9),-1); vara(hd-.3,T,1. if hd<3 else 0); cam5(t,(-2.3,-6.9,4.7),(-.8,-5.4,4.4),(-.45,0,.35),(-.25,0,.1))
def v_crater(t,T):
    """llega al final, se corta de golpe (1,1 s), el cráter se hunde y se abre en estrella (1,2-2,2 s)"""
    place(None); luz5(); hd=lerp(-.1,1.0,ss(t,-.6,1.1)); on=t<1.1; f_crater(hd,.95*math.exp(-max(0,t-1.1)/.55),ss(t,1.15,2.2)); vara(hd-.32,T,1. if on else 0,3.4*ss(t,1.1,1.6)); cam5(t,(2.7,-6.6,4.6),(1.9,-4.7,4.6),(.2,0,.4),(.45,0,.05))
def v_lado(t,T):
    """electrodo tumbado hacia un lado: el cordón se carga detrás y delante queda la zanja"""
    place(None); luz5(); hd=-.7+1.6*t; f_lado(min(hd,9),-1); vara(hd-.3,T,1. if hd<3 else 0,tilt=20,y=.10); cam5(t,(-2.6,-6.4,3.2),(-1.0,-5.2,3.3),(-.45,-.1,.3),(-.25,-.15,.05))
def v_esc(t,T):
    """cordón frío con escoria oscura atrapada en los bordes; barrido de cámara"""
    place(None); luz5(); f_esc(); cam5(t,(2.6,-6.2,4.7),(-1.3,-4.8,4.3),(.5,0,.1),(-.3,0,.05),58,62)
def v_grieta(t,T):
    """cordón que se enfría y se abre por el centro a tirones (0,5 / 1,1 / 1,7 s)"""
    place(None); luz5(); L=.75*ss(t,.45,.58)+.95*ss(t,1.1,1.22)+1.1*ss(t,1.7,1.85); f_grieta(1.35,.75*math.exp(-t/.5),L); sh=sum(math.exp(-(t-h)*16)*.03 for h in(.47,1.12,1.72) if t>=h); k=CX(t); camset((lerp(-3.2,1.2,k),lerp(-5.9,-4.8,k),lerp(4.9,4.5,k)),(lerp(.3,-.2,k)+sh*nz(T*30,1),0,.05+sh*.6),59,5,(0,-.05,.2))
C=dict(v_cinco=v_cinco,v_poros=v_poros,v_crater=v_crater,v_lado=v_lado,v_esc=v_esc,v_grieta=v_grieta); FAST={}
_rh5=hideall
def hideall(): 
    _rh5(); BANCO.scale=(1,1,1)
    for v in V5.values(): pon(v)
if __name__=="__main__":
    import traceback
    B="/home/claude/video/b3d/bib"; ids=list(C) if _a[3]=="all" else _a[3].split(","); fr=[int(x) for x in _a[4].split(",")] if len(_a)>4 else None
    for c in ids:
        out=f"{B}/{'t_' if fr else ''}{c}"; os.makedirs(out,exist_ok=True)
        for f in fr or need(c):
            p=f"{out}/{f:05d}.png"
            if os.path.exists(p) and not fr: continue
            t0=time.time()
            try: render(c,f,p); print("OK",c,f,round(time.time()-t0,1),flush=True)
            except Exception: traceback.print_exc(); break
