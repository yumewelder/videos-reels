"""Octava tanda (25/12/2026): raíz sin purga, TIG sin varilla y cinco colores de inox. bl/bin/python clips8.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips7.py").read().rsplit('if __name__=="__main__":',1)[0])
# ---------- u_azucar: la raíz por dentro sin argón
INz=Rev(520,70,attrmix(inoxmat(),"pore",(.030,.027,.025),.95,.0,.08)); [own(o) for o in [INz.o if hasattr(INz,"o") else INz.g.o]]
def u_azucar(t,T):
    """desde dentro del tubo, sin purga: la raíz sale negra, granulada y con costra"""
    u_dentro(t,T); [setattr(o,"hide_render",True) for o in(DAM,*HOSE)]; (INr.o if hasattr(INr,"o") else INr.g.o).hide_render=True
    h0=R(-175); hd=R(-118)+R(46)*t; s=np.linspace(h0,hd+.004,520)*RI; X0[0]=-99.; X,Y,Z,d,u,b=field(P["IN"],s,ysI,hd*RI,3); X0[0]=-9.; H=heatf(P["IN"],Y,d,u,b,.95); hw=P["IN"]["hw"]; c=np.clip((d-.55)/.5,0,1)*np.clip((hw*1.45-np.abs(Y)-.05*_vnz(X,Y,5,0))/.08,0,1); g=.5+.5*_vnz(X,Y,14,1); f=_vnz(X,Y,34,2); Z=np.where(b>.02,Z,.003)+c*(.055*np.clip(g,0,1)**2*1.6+.030*np.abs(f)+.035*np.clip(_vnz(X,Y,6,3),0,1)); hz=np.exp(-(np.clip(np.abs(Y)-hw*1.3,0,9)/.20)**2)*np.clip((d-.5)/.6,0,1)*.95
    INz.set(X/RI,Y,RI-Z,heat=np.clip(H*(1-.4*c),0,1),bead=np.clip(b-c,0,1),haz=np.clip(hz*(1-c),0,1),pore=np.clip(c*(.80+.35*g),0,1)); (INz.o if hasattr(INz,"o") else INz.g.o).hide_render=False
# ---------- t_sinvar
P["V"]=dict(hw=.40,h=.055,pen=.15,und=0,ex=(2.2,.85),rf=9.5,ra=.022,wob=.012); PV=Fine("V",attrmix(inoxmat(),"pore",(.004,.004,.005),1.,0.,0.),170)
def t_sinvar(t,T):
    """TIG sin varilla: los dos bordes pegados se funden y queda un cordón casi plano"""
    place(None); tiglight(); k=CX(t); hd=-.55+.42*t; c=PV.pose(hd,dep=.06,tint=1.,decay=.30); show(PV.p.b); X,Y=c[:,0],c[:,1]; a=(hd-X<.05); g=np.exp(-(Y/.020)**2)*a; c[:,2]-=.10*g; sco(PV.me,c); sa(PV.me,"pore",np.clip(1.3*np.exp(-(Y/.026)**4)*a,0,1)); px=hd-.36; TG.pose((px,0,.42)); tarc((px,0,.42),.05,T); INFO["rate"]=0
    camset((lerp(2.6,1.6,k),lerp(-7.6,-7.2,k),lerp(4.6,4.2,k)),(px*.5+.30,0,.72),lerp(62,68,k),3.8,(px,-.2,.2)); key.data.energy=1050
# ---------- cinco colores
PIX=[Fine("O",attrmix(inoxmat(),"pore",(.034,.033,.033),.92,.10,.12),150) for _ in range(5)]; NIV=(0.,.10,.27,.76,1.)
def colorea(i,z0=0.,y0=0.):
    v=PIX[i]; L=NIV[i]; P["O"]["ra"]=.042; c=v.pose(9,tint=0.,heat=0.); P["O"]["ra"]=.034; X,Y=c[:,0].copy(),c[:,1].copy(); b=ga(v.me,"bead"); r=np.abs(Y); hw=P["O"]["hw"]; q=np.clip(1-(r-hw)/(.16+.62*min(L,.8)*(1+.10*np.sin(X*3.1))),0,1); rp=.5+.5*np.sin((X*-1+(Y/hw)**2*hw*.75)*P["O"]["rf"]*2.2)
    if i<4: hz=np.where(b>.5,L*(.86+.26*rp) if L else 0,(.10+min(L*1.2,.86))*q if L else .035*q); pk=X*0
    else:
        n=_vnz(X,Y,11,0); pk=np.where(b>.5,.86+.14*n,np.clip(np.clip(1.25-(r-hw)/.24+.25*n,0,1)*.9,0,1)); hz=np.where(b>.5,0,.9*np.clip(1-(r-hw)/.62,0,1)); c[:,2]+=(b*.030+.008*pk)*np.abs(_vnz(X,Y,26,1))+b*.030*n; sco(v.me,c)
    sa(v.me,"haz",np.clip(hz,0,1)); sa(v.me,"pore",np.clip(pk,0,1)); show(v.p.b); v.p.g.o.location=(0,y0,z0); v.p.b.location=(0,y0,-TH/2-.05+z0)
def i_todos(t,T):
    place(None); sala(); luz(1.25,1.1,.8); [colorea(i,-1.62,6.2-3.1*i) for i in range(5)]; BANCO.scale=(1.3,2.2,1); k=CX(t); INFO["rate"]=0; camset((lerp(2.8,-1.6,k),lerp(-14.5,-13.5,k),lerp(23.0,24.0,k)),(0,lerp(.30,.15,k),-1.6),lerp(55,58,k),14,(0,0,-1.5)); aim(key,(lerp(-9,3,k),-3,10),(0,0,-1)); key.data.energy=6500; key.data.color=(1,.98,.95); aim(rim,(8,10,7),(0,0,-1)); rim.data.energy=3600; fill.data.energy=2400
def icol(i,s):
    def f(t,T):
        place(None); sala(); BANCO.location=(0,.4,-1.13); colorea(i); k=CX(t); INFO["rate"]=0; aim(key,(lerp(-5,5,k)*s,1.5,8),(0,0,0)); key.data.energy=1500; key.data.color=(1,.99,.97); aim(fill,(5,-7,5),(0,0,0)); fill.data.energy=650; fill.data.color=(.85,.92,1); aim(rim,(-5*s,6,4),(0,0,0)); rim.data.energy=650; rim.data.color=(1,.92,.84); camset((lerp(-2.4,1.8,k)*s,lerp(-5.6,-5.0,k),lerp(6.2,5.8,k)),(lerp(-.4,.35,k)*s,0,.05),lerp(56,60,k),6,(lerp(-.4,.3,k)*s,-.1,.1))
    return f
def i_sinvar(t,T):
    """cordón sin varilla ya terminado: casi plano y liso, con un poco de color"""
    place(None); sala(); BANCO.location=(0,.4,-1.13); k=CX(t); INFO["rate"]=0; c=PV.pose(9,dep=.03,tint=.45,heat=0.); show(PV.p.b); sco(PV.me,c); sa(PV.me,"pore",c[:,0]*0); aim(key,(lerp(5,-5,k),1.5,8),(0,0,0)); key.data.energy=1500; key.data.color=(1,.99,.97); aim(fill,(5,-7,5),(0,0,0)); fill.data.energy=650; fill.data.color=(.85,.92,1); aim(rim,(-5,6,4),(0,0,0)); rim.data.energy=650; rim.data.color=(1,.92,.84); camset((lerp(2.4,-1.8,k),lerp(-5.6,-5.0,k),lerp(5.4,4.9,k)),(lerp(.4,-.35,k),0,.05),lerp(56,62,k),6,(lerp(.4,-.3,k),-.1,.1))
C=dict(i_sinvar=i_sinvar,u_azucar=u_azucar,t_sinvar=t_sinvar,i_todos=i_todos,**{f"i_{n}":icol(i,1 if i%2 else -1) for i,n in enumerate(("plata","paja","dorado","azul","gris"))}); FAST={}
def need(c): p=2; return [f for f in range(N) if f%p==0 or f==N-1]
_rh8=hideall
def hideall():
    _rh8(); 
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
