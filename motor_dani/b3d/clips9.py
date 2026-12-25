"""Novena tanda (25/12/2026): chapa soldada que se rompe lejos o al borde del cordón, y tres montones de monedas. bl/bin/python clips9.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips8.py").read().rsplit('if __name__=="__main__":',1)[0])
# ---------- probeta: tira de chapa con el cordón atravesado; se tira de las dos puntas (eje X)
QHY,QHZ,QL=1.02,.17,3.35; QN=420
_ty=np.linspace(-1,1,72); _by=np.linspace(1,-1,18); _r=.045
_pt=[(y*(QHY-_r),QHZ) for y in _ty]+[(QHY-_r+_r*math.sin(a),QHZ-_r+_r*math.cos(a)) for a in(.5,1.1)]+[(QHY,0.)]+[(QHY-_r+_r*math.sin(a),-QHZ+_r-_r*math.cos(a)) for a in(1.1,.5)]+[(y*(QHY-_r),-QHZ) for y in _by]+[(-QHY+_r-_r*math.sin(a),-QHZ+_r-_r*math.cos(a)) for a in(.5,1.1)]+[(-QHY,0.)]+[(-QHY+_r-_r*math.sin(a),QHZ-_r+_r*math.cos(a)) for a in(1.1,.5)]
QCY=np.array([p[0] for p in _pt]); QCZ=np.array([p[1] for p in _pt]); QM=len(_pt)
def tira_(n):
    F=[(i*QM+j,(i+1)*QM+j,(i+1)*QM+(j+1)%QM,i*QM+(j+1)%QM) for i in range(QN-1) for j in range(QM)]; caps=[tuple(range(QM)),tuple((QN-1)*QM+j for j in range(QM-1,-1,-1))]
    M=attrmix(attrmix(hmat(),"pore",(.17,.17,.175),.95,.55,.25),"osc",(.035,.032,.03),.8,.2,.2); o=own(mesh(n,[(0,0,0)]*(QN*QM),F,M,True,[0]*(QN*QM)))
    for a in("heat","bead","haz","pore","osc"):
        if a not in o.data.attributes: o.data.attributes.new(a,"FLOAT","POINT")
    # cara de rotura: rejilla irregular
    nu,nv=70,16; Fc=[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]; f=own(mesh(n+"f",[(0,0,0)]*(nu*nv),Fc,mat("frac",(.30,.30,.31),.75,.62,bump=.8,scale=26,var=.35),False)); return o,f
QT=[tira_("tiA"),tira_("tiB")]
QGR=[bx(0,0,0,1.5,2.75,.62,mat("morA",(.60,.17,.02),0,.45,coat=.4,bump=.05,scale=12),.10) for _ in range(2)]+[bx(0,0,0,.5,2.30,.30,mat("morB",(.06,.065,.08),.5,.4),.04) for _ in range(2)]
def probeta(xb,q,gap,neck,borde):
    """q: estirón 0-1; gap: separación; xb: x de rotura"""
    est=.16*q
    for s,(o,f) in zip((-1,1),QT):
        u=np.linspace(0,1,QN); u=1-(1-u)**1.15; yb=QCY[None]; jag=.030*np.sin(yb*9+1)+.022*np.sin(yb*23)+.012*np.sin(yb*51)+(QCZ[None]/QHZ)*(.02 if borde else .10)
        xe=xb+jag; x0=s*QL*np.ones((1,QM)); X=x0+(xe-x0)*u[:,None]; g=np.exp(-((X-xb)/.50)**2)*neck; Y=QCY[None]*(1-.20*g); Z=QCZ[None]*(1-.52*g)
        top=np.clip(QCZ[None]/QHZ,0,1); hw=.46+.018*np.sin(Y*3.1); r=np.abs(X)/hw; dome=np.sqrt(np.clip(1-r*r,0,1)); lim=np.clip((QHY-.02-np.abs(Y))/.10,0,1)**.5
        _ph=(Y+.75*X*X)*4.6; rip=(.050*np.abs(np.sin(_ph*np.pi))**.6-.030)*np.clip(dome*1.6,0,1); Z=Z+(top>.6)*(dome*.20*lim+rip*lim)-(top<.4)*(QCZ[None]<0)*dome*.05*lim
        be=((r<.985)&(top>.6)).astype(float)*np.clip(lim*2,0,1); hz=np.clip(1-(np.abs(X)-hw)/.40,0,1)*(1-be)
        X=X+s*(est*np.abs(X-xb)/QL+gap/2); 
        sco(o.data,np.stack([X,np.broadcast_to(Y,X.shape),Z],-1).reshape(-1,3)); show(o); sa(o.data,"bead",be.ravel()); sa(o.data,"haz",hz.ravel()); sa(o.data,"heat",0*be.ravel()); sa(o.data,"pore",0*be.ravel()); sa(o.data,"osc",(np.clip(1-np.abs(np.abs(X-s*gap/2)-.56)/.10,0,1)*(1-be)*.55*borde).ravel())
        if gap>.004:
            nu,nv=70,16; a=np.linspace(-1,1,nu)[:,None]; b=np.linspace(-1,1,nv)[None]; y=a*QHY*(1-.20*neck); z=b*QHZ*(1-.52*neck)*1.0*np.ones_like(a); 
            if borde: z=np.where(b>0,z,z)
            xf=xb+.030*np.sin(y*9+1)+.022*np.sin(y*23)+.012*np.sin(y*51)+b*(.02 if borde else .10)+.035*np.random.RandomState(4).rand(nu,nv)*(1-np.abs(b)**6)*(-s); V=np.stack([xf+s*gap/2+s*.004,y*np.ones_like(b),z],-1).reshape(-1,3); sco(f.data,V); show(f)
        [setattr(q_,"location",(s*(QL+est+gap/2+d),0,0)) or show(q_) for q_,d in((QGR[0 if s<0 else 1],.45),(QGR[2 if s<0 else 3],-.38))]
def escq(t,xb,cam_):
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(FL,FONDO); FL.location.z=-4.6; INFO["rate"]=0; k=CX(t)
    aim(key,(lerp(-6,-2,k),-5,9),(0,0,0)); key.data.energy=2500; key.data.color=(1,.97,.93); aim(fill,(7,-8,3),(0,0,0)); fill.data.energy=800; fill.data.color=(.78,.87,1); aim(rim,(4,7,5),(0,0,0)); rim.data.energy=1300; rim.data.color=(1,.80,.62); camset(*cam_(k))
def q_lejos(t,T):
    """la chapa se estira, se estrecha y se parte lejos del cordón; el cordón queda entero"""
    q=ss(t,.2,1.95); g=0 if t<2.0 else .55*eo((t-2.0)/.35); xb=1.62; sh=.02*nz(T*22,1)*(1.4<t<2.0); probeta(xb,q,g,.78*ss(t,.7,2.0),0.)
    escq(t,xb,lambda k:((lerp(7.6,6.2,k)+sh,lerp(-7.0,-7.8,k),lerp(8.6,8.0,k)),(lerp(.25,.80,k),0,-.1),lerp(48,54,k),9,(1.,-.4,.1)))
def q_borde(t,T):
    """tiran y la chapa salta de golpe justo al lado del cordón, casi sin estirarse"""
    q=.25*ss(t,.2,1.3); g=0 if t<1.35 else .62*eo((t-1.35)/.16); xb=.545; sh=.03*nz(T*26,1)*(.8<t<1.35)+.05*math.exp(-max(0,t-1.35)*7)*nz(T*30,2)*(t>1.35); probeta(xb,q,g,.03,1.)
    escq(t,xb,lambda k:((lerp(6.4,7.4,k)+sh,lerp(-7.6,-6.6,k),lerp(8.0,7.6,k)),(lerp(.15,.45,k),0,-.05),lerp(52,58,k),8,(.5,-.4,.1)))
# ---------- monedas
_mo=mat("mon1",(.80,.52,.16),1,.28,bump=.10,scale=18,var=.10); _mp=mat("mon2",(.68,.69,.71),1,.27,bump=.10,scale=18,var=.10); _mc2=mat("mon3",(.62,.27,.12),1,.34,bump=.12,scale=18,var=.16)
def moneda(M1,M2,r,h):
    e=emp("mo"); a=cyl(r,h,(0,0,0),M1,(0,0,0),e,.025,72); b=cyl(r*.66,h*1.03,(0,0,0),M2,(0,0,0),e,.012,72); c=lathe("bor",[(r*.90,h*.50),(r*.93,h*.62),(r*.985,h*.62),(r,h*.45)],M1,e); return e,(a,b,c)
MOX=(-1.95,0.,1.95); MONS=[(0,0,.0,moneda(_mc2,_mc2,.46,.13),.13)]+[(1,i,0,moneda(_mo,_mp,.70,.20),.20) for i in range(2)]+[(2,i,0,moneda(_mo,_mp,.70,.20),.20) for i in range(15)]
def n_monedas(t,T,todo=False):
    """luz, electrodos y tiempo: 1 moneda pequeña, 2 monedas y una torre de 15"""
    place(None); sala(); [setattr(o,"hide_render",True) for o in BEN]; BANCO.location=(0,.4,-.35); INFO["rate"]=0; k=CX(t); rs=np.random.RandomState(8); n2=0; hz_=-.10
    for j,(g,i,_,(e,ps),h) in enumerate(MONS):
        ti=(.10,.45+.18*i,1.05+.13*i)[g]; dx,dy,ro=rs.rand(3); x=MOX[g]+(dx-.5)*.10; y=(dy-.5)*.10-.2; z=hz_+h*(i+.5); a=t-ti
        if todo: a=9
        if a<-.22: continue
        show(*ps); up=0 if a>=0 else 22*a*a+.0; e.location=(x,y,z+up*1.3); e.rotation_euler=(R(9)*min(0,a)*4,0,ro*6)
    q=ss(t,1.0,3.2); aim(key,(lerp(-6,0,k),-8,9),(0,0,1)); key.data.energy=2700; key.data.color=(1,.97,.92); aim(fill,(8,-9,3),(0,0,1)); fill.data.energy=950; fill.data.color=(.8,.88,1); aim(rim,(5,7,6),(0,0,1)); rim.data.energy=2300; rim.data.color=(1,.72,.45)
    camset((lerp(-2.0,.9,k),lerp(-13.4,-14.4,q),lerp(5.4,7.2,q)),(0,0,lerp(.70,1.10,q)),lerp(43,45,k),10,(0,-.5,.6))
C=dict(q_lejos=q_lejos,q_borde=q_borde,n_monedas=n_monedas); FAST=dict(q_lejos=[(1.95,2.4)],q_borde=[(1.3,1.65)],n_monedas=[(0,3.2)])
def need(c): p=2; return [f for f in range(N) if f%p==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh9=hideall
def hideall():
    _rh9(); 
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
