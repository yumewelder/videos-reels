"""Duodécima tanda (26/12/2026): lantanos (negro, dorado, azul) y blanco de circonio. bl/bin/python clips12.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips11.py").read().rsplit('if __name__=="__main__":',1)[0])
LK=("negro","dorado","azul","blanco"); LC=dict(negro=((.012,.012,.014),0,.30),dorado=((1.,.60,.13),.55,.26),azul=((.010,.085,.52),0,.34),blanco=((.86,.86,.84),0,.38)); LN={}
def _rod(n,pre="ln_"):
    """tungsteno afilado tumbado en +x, con la banda de color detrás; origen en el centro"""
    e=emp(pre+n); cc,me,ro=LC[n]; L_=4.6; r=.21
    a=cyl(r,L_-.70,(-.35,0,0),_tw,(0,R(90),0),e,.012,72); tp=lathe(pre+"p"+n,[(r,0),(r*.98,.02),(.022,.72),(0.,.735)],_tw,e,n=72); tp.rotation_euler=(0,R(90),0); tp.location=(L_/2-.72,0,0)
    b=cyl(r+.006,.92,(-L_/2+.45,0,0),mat(pre+"c"+n,cc,me,ro,bump=.04,scale=22,var=.05,coat=.5),(0,R(90),0),e,.02,72); [own(o) for o in(a,tp,b)]; return e,(a,tp,b)
for n in LK: LN[n]=_rod(n)
# bandeja con ranuras
_esp=mat("espu",(.030,.034,.044),0,.92,bump=.5,scale=30,var=.2); BND=[own(bx(0,0,-.30,5.9,6.4,.30,_esp,.08))]+[own(bx(0,y,-.08,5.5,.18,.16,_esp,.05)) for y in(-2.55,-1.28,0,1.28,2.55)]+[own(o) for o in(bx(0,3.28,-.10,6.2,.16,.56,CAJ if "CAJ" in globals() else BLK,.05),bx(0,-3.28,-.10,6.2,.16,.56,BLK,.05),bx(3.02,0,-.10,.16,6.6,.56,BLK,.05),bx(-3.02,0,-.10,.16,6.6,.56,BLK,.05))]
YL=dict(negro=1.92,dorado=.64,azul=-.64,blanco=-1.92)
def _mesa(k=None):
    place(None); sala(); [setattr(o,"hide_render",True) for o in BEN]; BANCO.location=(0,.4,-.72); INFO["rate"]=0
def _luzl(a=1.):
    aim(key,(-5,-5,9),(0,0,0)); key.data.energy=2500*a; key.data.color=(1,.98,.95); aim(fill,(8,-7,4),(0,0,0)); fill.data.energy=900*a; fill.data.color=(.78,.87,1); aim(rim,(4,8,5),(0,0,0)); rim.data.energy=2000*a; rim.data.color=(1,.80,.58)
def u_cuatro(t,T):
    """caja con cuatro tungstenos (de arriba abajo: negro, dorado, azul, blanco); caen en su sitio (0-0,6 s) y el blanco salta (2,0 s)"""
    _mesa(); show(*BND); k=CX(t)
    for i,n in enumerate(LK):
        e,q=LN[n]; show(*q); u=clamp((t+.16-.10*i)/.34); z=1.5*(1-u)**2+.12*abs(math.sin(u*math.pi*1.0))*(u>.75)*(1-u); w=ss(t,1.9,2.05)*(1-ss(t,3.1,3.4)) if n=="blanco" else 0; e.location=(.05*math.sin(t*30)*w,YL[n]-.10*w,.13+z+w*(.30+.05*math.sin(t*23))); e.rotation_euler=(.9*(1-u)+.5*i+.10*math.sin(t*26)*w,0,R(2.5*(1-u)*(-1)**i+2.2*math.sin(t*28)*w))
    camset((lerp(-1.6,1.0,k),lerp(-8.2,-7.6,k),lerp(11.6,11.0,k)),(0,-.30,0),lerp(50,53,k),9,(0,-1.0,.2)); _luzl()
def u_dorado(t,T):
    """el dorado sale de la caja y gira cerca de cámara; los demás quedan detrás"""
    _mesa(); show(*BND); k=CX(t); u=eo((t-.05)/.9)
    for i,n in enumerate(LK): e,q=LN[n]; show(*q); e.location=(0,YL[n],.13); e.rotation_euler=(.5*i,0,0)
    e=LN["dorado"][0]; e.location=(-.05,lerp(.64,-.9,u),.13+1.9*u); e.rotation_euler=(1.3*t+.5,R(-7)*u,R(lerp(0,20,u)+5*math.sin(t*1.1)))
    camset((lerp(-1.2,1.2,k),lerp(-8.8,-8.2,k),lerp(9.2,8.6,k)),(0,-.55*u,1.4*u),lerp(48,44,u),4.5,(0,-.9,2.0)); _luzl(.9)
# probetas con el lantano que lleva cada uno
_vid=corneamat(); _pol=mat("pol",(.95,.78,.52),0,.85,bump=.7,scale=26,var=.25); PRO=[]
for i,(n,x) in enumerate(zip(("negro","dorado","azul"),(-1.75,0,1.75))):
    v=own(lathe("vd%d"%i,ring(.52,.58,0,3.0,.03),_vid,None,n=72)); f=own(cyl(.58,.07,(0,0,.035),_vid,v=72)); p=own(cyl(.50,1.,(0,0,.5),_pol,bev=.03,v=64)); PRO.append((x,n,v,f,p))
def u_probetas(t,T):
    """tres probetas que se llenan de polvo (0,2-1,9 s) hasta 1, 1,5 y 2; detrás, el tungsteno de cada una"""
    _mesa(); BANCO.location=(0,.4,-.37); show(FL,FONDO,BANCO); k=CX(t)
    for i,(x,n,v,f,p) in enumerate(PRO):
        show(v,f,p); h=(.62,1.0,1.38)[i]*1.85*eo((t-.2-.35*i)/1.0)+.02; v.location=(x,0,0); f.location=(x,0,.035); p.location=(x,0,.05+h/2); p.scale=(1,1,h); e,q=LN[n]; show(*q); e.location=(x,1.05,2.45); e.rotation_euler=(0,R(90),R(40))
        e.rotation_euler=(0,R(90),.4+.3*math.sin(t+i))
    camset((lerp(-2.2,1.8,k),-13.2,lerp(4.6,4.0,k)),(0,0,2.25),lerp(46,49,k),9,(0,0,1.5)); aim(key,(-6,-6,8),(0,0,1.5)); key.data.energy=2100; aim(fill,(7,-8,3),(0,0,1.5)); fill.data.energy=900; aim(rim,(4,6,6),(0,0,2)); rim.data.energy=1900
def t_falla(t,T):
    """el arco no engancha: chasquea, se apaga y baila sobre el acero"""
    place(None); tiglight(); k=CX(t); hd=.05; px=hd-.36; PT.pose(-7.,dep=.02,tint=.0,decay=.6); TG.pose((px,0,.44),-15.); q=(.18,.42,.50,.95,1.10,1.55,1.63,2.2,2.36,2.9,3.0,3.45); on=0.
    for a,b in zip(q[::2],q[1::2]): on=max(on,1. if a<=t<b else 0.)
    if on: tarc((px,0,.44),.05,T,on*(.45+.5*nz(T*22,3)),(.28*(nz(T*13,7)-.5)*2),1.35)
    ed=any(0<=t-a<.13 for a in q[::2]); INFO["rate"]=110 if ed else 0
    camset((lerp(-1.7,-.9,k),lerp(-8.8,-8.1,k),lerp(3.2,2.8,k)),(px*.7,0,1.05),lerp(63,68,k),4,(px,-.2,.5)); key.data.energy=1250
C=dict(u_cuatro=u_cuatro,u_dorado=u_dorado,u_probetas=u_probetas,t_falla=t_falla); FAST=dict(u_cuatro=[(0,.7),(1.85,3.4)],t_falla=[(0,4)])
_rh12=hideall
def hideall():
    _rh12(); [e.__setattr__("scale",(1,1,1)) for e,_ in LN.values()]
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
