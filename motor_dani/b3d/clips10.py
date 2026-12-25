"""Décima tanda (25/12/2026): tungstenos por colores y por qué se toca el baño. bl/bin/python clips10.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips9.py").read().rsplit('if __name__=="__main__":',1)[0])
# ---------- cinco tungstenos con su color arriba
TK=("verde","gris","rojo","morado","azul"); TC=((.015,.30,.05),(.20,.205,.22),(.52,.010,.012),(.17,.025,.36),(.010,.085,.52)); TL=3.55; TR=[]
_tw=mat("twm",(.46,.465,.48),1,.27,bump=.10,scale=16,stretch=(14,14,.5),var=.12)
for k,cx in zip(TK,TC):
    e=emp("tk_"+k); a=cyl(.27,TL,(0,0,TL/2),_tw,(0,0,0),e,.02,72); b=cyl(.2755,.78,(0,0,TL-.385),mat("tc_"+k,cx,0,.34,bump=.05,scale=22,var=.07,coat=.55),(0,0,0),e,.022,72); TR.append((e,(a,b)))
TPE=[p for _,q in TR for p in q]
def ttodos(t,T,sube=None,k=None):
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(FL,FONDO,BANCO,*TAC,*TPE); BANCO.location=(0,.4,-.37); INFO["rate"]=0; k=CX(t) if k is None else k
    for i,((e,_),x) in enumerate(zip(TR,PX)): e.location=(x,0,.12); e.rotation_euler=(0,0,.7*i)
    aim(key,(lerp(-7,2,k),-7,9),(0,0,2)); key.data.energy=2300; key.data.color=(1,.98,.95); aim(fill,(7,-8,3),(0,0,2)); fill.data.energy=850; fill.data.color=(.8,.88,1); aim(rim,(4,6,6),(0,0,2)); rim.data.energy=1700; rim.data.color=(1,.80,.60)
def tt_todos(t,T):
    """los cinco colores en el taco; barrido de cámara"""
    ttodos(t,T); k=CX(t); camset((lerp(-3.2,2.6,k),-14.2,lerp(6.2,5.4,k)),(0,0,lerp(2.0,2.1,k)),lerp(41,44,k),11,(0,-.2,3.2))
def tt(i):
    def f(t,T):
        """el tungsteno del color sube del taco y gira; los demás quedan detrás"""
        ttodos(t,T); k=CX(t); u=eo((t-.05)/1.0); e=TR[i][0]; x=PX[i]; e.location=(x*(1-.25*u),-1.9*u,.12+1.15*u); e.rotation_euler=(R(-9)*u,R(10)*u*math.sin(t*1.1+.4),.7*i+1.2*t); c=(x*(1-.25*u),-1.9*u,3.35+.55*u)
        s=1 if i%2 else -1; camset((c[0]+s*lerp(2.0,-1.2,k),-12.4,c[2]+lerp(1.5,.9,k)),(c[0]*.9,-.8*u,lerp(2.6,3.35,u)),lerp(50,62,u),3.6,c); aim(key,(c[0]+lerp(-6,-2,k),-8,8),c); key.data.energy=1900
    return f
# ---------- por qué se toca el baño
def _tig(t,hd,tip,tilt=-15.,extra=0.,arc=True,T=0.):
    PT.pose(hd,dep=.05,tint=1.,decay=.30); TG.pose(tip,tilt); [setattr(o,"location",(0,0,extra)) for o in TG.all if o is not TG.w]; 
    if arc: tarc(tip,.05,T)
def t_asoma(t,T):
    """el tungsteno asoma demasiado y la tobera baja (0,9-2,1 s) hasta dejarlo corto"""
    place(None); tiglight(); k=CX(t); hd=.05+.10*t; px=hd-.36; q=ss(t,.9,2.1); _tig(t,hd,(px,0,.42),-13.,lerp(1.75,-.12,q),True,T); INFO["rate"]=0
    camset((lerp(2.6,1.5,k),lerp(-9.6,-9.0,k),lerp(2.9,2.5,k)),(px-.15,0,lerp(1.60,1.35,k)),lerp(60,64,k),4.5,(px,-.1,.9)); key.data.energy=1250; fill.data.energy=420
def t_tiembla(t,T):
    """la antorcha tiembla en el aire: el arco se alarga, se acorta y a los 2,2 s roza el baño"""
    place(None); tiglight(); k=CX(t); a=.5+.5*ss(t,.2,1.4); wz=a*(.26*(nz(T*5.2,1)-.5)*2+.10*math.sin(T*17)); wx=a*(.30*(nz(T*4.1,5)-.5)*2+.05*math.sin(T*21)); d=ss(t,2.05,2.22)*(1-ss(t,2.34,2.6)); hd=.05+.16*t; px=hd-.36; z=max(.10,.52+wz*(1-d)-.45*d); _tig(t,hd,(px+wx*(1-d),0,z),-15+5*a*(nz(T*4.4,8)-.5)*2,0,False); on=.15 if d>.7 else .9
    tarc((px+wx*(1-d),0,z),.05,T,on,-wx*.5,1.0+.35*a); INFO["rate"]=0 if d<.6 else 70; camset((lerp(-2.0,-1.1,k),lerp(-9.0,-8.4,k),lerp(3.4,2.9,k)),(px*.7,0,1.05),lerp(62,67,k),3.6,(px,-.3,.4))
def t_choca(t,T):
    """la varilla entra muy de pie y choca con la punta (1,15 s): chispazo y pegote"""
    place(None); tiglight(); k=CX(t); hd=.20+.10*min(t,1.5); px=hd-.36; dn=ss(t,.35,1.15); bk=ss(t,1.45,2.1); hit=1.12<t<1.42; el=58.; dist=lerp(1.35,.0,dn)+1.5*bk; v=(math.cos(R(el))*.985,-.17*math.cos(R(el)),math.sin(R(el))); tip0=(px+.13,-.05,.62); tp=tuple(a+b*dist for a,b in zip(tip0,v))
    j=.05*math.exp(-max(0,t-1.15)*9)*math.sin(t*70)*(t>1.15); _tig(t,hd,(px+j,0,.42),-15.,0,False); on=1. if t<1.12 else .2 if hit else (.95 if nz(T*8,2)>.3 else .25); tarc((px,0,.42),.05,T,on,(.3*(nz(T*6,7)-.5)*2 if t>1.42 else 0),1. if t<1.12 else 1.4)
    filler(tp,el,-10.,.35+.65*dn*(1-bk)); INFO["rate"]=95 if hit else 0
    if t>1.15: BB.hide_render=False; BB.scale=(.17,.16,.20); BB.location=(px+.03+j,0,.50); heatz(BB,lambda z:.75-.16*z)
    camset((lerp(-1.6,-.8,k),lerp(-8.6,-7.8,k),lerp(3.3,2.7,k)),(px*.6+.35,0,1.02),lerp(64,70,k),3.6,(px,-.2,.6)); key.data.energy=1150
C=dict(tt_todos=tt_todos,**{"tt_"+n:tt(i) for i,n in enumerate(TK)},t_asoma=t_asoma,t_tiembla=t_tiembla,t_choca=t_choca); FAST=dict(t_tiembla=[(0,4)],t_choca=[(1.05,1.6)])
def need(c): return [f for f in range(N) if f%(4 if c=="tt_todos" or (c[:3]=="tt_" and f>36) else 2)==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh10=hideall
def hideall():
    _rh10(); [setattr(o,'location',(0,0,0)) for o in TG.all]; 
    for v in PIX: v.p.g.o.location=(0,0,0); v.p.b.location=(0,0,-TH/2-.05)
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
