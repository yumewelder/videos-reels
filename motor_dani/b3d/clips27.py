"""Enero 2027 (2): empalme, hueco grande y 7018 tapado. bl/bin/python clips27.py <pct> <spp> <ids> [frames]"""
_s27=open("/home/claude/video/b3d/clips26.py").read(); exec(_s27.split("C=dict(t_abierto=",1)[0])
# ---------- empalme con electrodo
def _bead(hd,frio=False,bulto=0.,xb=.0,crater=0.,hc=None):
    v=W3[0]; px=_mov(v,hd,0,.42,.24,.085,frio=True); c=gco(v.me); X,Y=c[:,0].copy(),c[:,1].copy(); b=ga(v.me,"bead"); g=np.exp(-((X-xb)/.34)**4); a=np.abs(Y)
    if bulto>0:
        w=1+.38*bulto*g; u=np.clip(a/.42,0,1); c[:,2]+=bulto*g*b*(.34+.035*np.sin(X*9+Y*5)+.02*np.sin(X*17-Y*11))*np.sqrt(1-u**2.4); c[:,1]=np.where(a<.9,np.sign(Y)*np.where(a<.42,a*w,.42*w+(a-.42)*(.9-.42*w)/(.9-.42)),Y)
    if crater>0: q=hc-.24; c[:,2]-=crater*.30*b*np.exp(-((X-q)/.17)**2-(Y/.22)**2)
    sco(v.me,c); return v,X,Y,b
def _cemp(t,px,a=0.,b=0.): k=CX(t); camset((lerp(-3.0,-2.2,k),lerp(-6.2,-5.9,k),lerp(5.0,4.5,k)),(lerp(a,b,k),0,.34),lerp(58,62,k),3.8,(px,-.1,.2)); key.data.energy=1400
def _cfin(t): k=ss(t,0,4); _frio(); INFO["rate"]=0; camset((lerp(-3.4,2.0,k),lerp(-5.6,-5.9,k),lerp(4.4,4.2,k)),(lerp(-.45,.45,k),0,.05),lerp(56,54,k),3.8,(0,-.1,.1)); aim(key,(lerp(-6,6,k),2.5,7),(0,0,0)); key.data.energy=1250; rim.data.energy=700; aim(rim,(lerp(5,-5,k),6,4),(0,0,0)); fill.data.energy=420
def e_bulto(t,T):
    """cordón terminado con un bulto en el empalme"""
    place(None); _bead(9,bulto=1.); _cfin(t)
def e_unido(t,T):
    """cordón terminado, el empalme no se nota"""
    place(None); _bead(9); _cfin(t)
def e_encima(t,T):
    """reenciende encima del final y se queda: el metal se amontona (0,2-2,2 s) y luego sigue"""
    place(None); hd=.30+.34*max(0,t-2.1); bu=ss(t,.15,2.2); v,X,Y,b=_bead(hd,bulto=bu,xb=.0); px=hd-.24; d=hd-X; r=np.hypot(X-px,Y); cal=np.exp(-max(0,t-2.1)/1.1); H=b*np.clip(np.exp(-np.maximum(0,r-.28)/.20)+cal*.75*bu*np.exp(-((X-.0)/.45)**4),0,1); sa(v.me,"heat",H)
    _elec(px+.03,0,T); RD["B"].pose((px+.03,0,.38+.42*bu*math.exp(-max(0,t-2.1)*2.2)),13,5.0); z=.25+.42*bu*math.exp(-max(0,t-2.1)*2.2); arcset("B",1. if t>.25 or nz(T*11,2)>.35 else .3,(px,0,z),T,.27); _cemp(t,px,-.05,.20)
def e_reinicio(t,T):
    """enciende 1 cm por delante (0-0,5), vuelve al cráter (0,5-1,5), lo rodea (1,5-2,3) y sigue por encima"""
    place(None); h0=-.50; go=max(0,t-2.25); hd=h0+.66*go; v,X,Y,b=_bead(hd,crater=1-ss(t,1.5,2.3),hc=h0); xa=.42; back=ss(t,.50,1.50); xc=h0-.24
    if t<1.5: x,y=lerp(xa,xc+.12,back),0.
    elif t<2.25: f=(t-1.5)/.75; an=2*math.pi*f; x,y=xc+.12*math.cos(an)+.02*f,.15*math.sin(an)
    else: x,y=lerp(xc+.14,hd-.24,ss(t,2.25,2.6)),0.
    r=np.hypot(X-x,Y-y); near=np.exp(-(r/.27)**2); d=hd-X; H=near*(b*.45+.55)+ss(t,1.3,2.0)*b*np.exp(-np.maximum(0,np.abs(X-(h0-.2))-.15)/.18)*(1-ss(t,2.6,4.2))*.8
    if go>0: H=np.maximum(H,b*np.clip(np.exp(-np.maximum(0,np.hypot(X-hd+.24,Y)-.26)/.20)+.6*np.exp(-np.maximum(0,d-.25)/.42)*(d>0),0,1)*ss(t,2.25,2.6))
    sa(v.me,"heat",np.clip(H,0,1)); _elec(x+.03,y,T); arcset("B",1. if t>.35 or nz(T*12,4)>.45 else .25,(x,y,.25),T,.27); INFO["rate"]=60 if t<.35 else 22; _cemp(t,x,-.12,.02)
# ---------- hueco grande
GY=np.concatenate([np.linspace(-1.9,-1.02,8),np.linspace(-1.,1.,300),np.linspace(1.02,1.9,8)]); GX=np.linspace(-2.7,2.7,330); HGM=attrmix(attrmix(hmat(),"pore",(.006,.006,.008),.9),"fina",(.50,.53,.58),.34); HG=Grid("hgg",330,316,HGM,("heat","bead","haz","pore","fina")); own(HG.o); G0=.62
def _gap(cor,hot=None,tira=False):
    """cor=[(y,r,alto,hd,calor)] cordones; hot=(x,y) arco"""
    X,Y=np.meshgrid(GX,GY,indexing="ij"); a=np.abs(Y); Z=-1.15/(1+np.exp(np.clip((a-G0)/.007,-50,50))); pit=(a<G0).astype(float); fi=np.zeros_like(X)
    if tira: s=a<.50; Z=np.where(s,-.01,Z); pit=np.where(s,0,pit); fi=np.where(s,1.,0)
    B=np.zeros_like(X); H=np.zeros_like(X); hz=np.zeros_like(X)
    for i,(y0,r,al,hd,cal) in enumerate(cor):
        d=hd-X; cap=np.sqrt(np.clip(1-np.clip((r-d)/r,0,1)**2,0,1))*(d>0); u=np.abs(Y-y0-.012*np.sin(X*7+i*2)-.008*np.sin(X*19+i))/(r*np.maximum(cap,1e-3)); on=(u<1)&(cap>.04); ix=(X+np.clip(u,0,1)**2*r*.6)/.085; zz=-.05+(al+.05)*np.sqrt(np.clip(1-u**2.2,0,1))*cap+.016*((1-ix%1)**.9-.45)*np.clip((d-.3)/.3,0,1); m=on&(zz>Z); Z=np.where(m,zz,Z); B=np.where(m,1.,B); pit=np.where(m,0,pit); fi=np.where(m,0,fi)
        if cal>0: H=np.where(m,np.maximum(np.exp(-np.maximum(0,d-.30)/.50)*cal,0),H)
        hz=np.maximum(hz,np.exp(-np.maximum(0,np.abs(Y-y0)-r)/.14)*np.clip(d/.4,0,1)*(1-B))
    Z[:,0]=Z[:,-1]=-1.15; Z[0,:]=Z[-1,:]=-1.15; HG.set(X,Y,Z,heat=np.clip(H,0,1),bead=B,haz=np.clip(hz,0,1)*(pit<.5),pore=pit,fina=fi); show(HG.o)
BORD=[(.52,.20,.15),(-.52,.20,.15),(.36,.20,.17),(-.36,.20,.17)]
def _cgap(t,x=0): k=CX(t); camset((lerp(-3.2,-2.4,k),lerp(-7.0,-6.6,k),lerp(6.6,6.1,k)),(lerp(-.15,.05,k),0,.20),lerp(58,61,k),4.5,(x,-.1,.1)); key.data.energy=1500
def h_unta(t,T):
    """acelerado: cuatro cordones, uno por borde, y el hueco se estrecha (uno por segundo)"""
    place(None); n=min(3,int(t)); f=ss(t-n,.02,.96) if n<4 else 1; hd=lerp(-2.5,2.9,t-n); cor=[(*BORD[i],9 if i<n else hd,math.exp(-(t-i-1)*2.5) if i<n else 1.) for i in range(n+1)]; _gap(cor); y=BORD[n][0]; x=hd-.16; on=-2.4<x<2.5; s=1 if y>0 else -1
    _elec(x+.03,y-.05*s,T,45); RD["B"].pose((x+.03,y-.05*s,.34),13,5.0); arcset("B",1 if on else 0,(x,y-.05*s,.20),T,.26); _cgap(t,0)
def h_une(t,T):
    """los bordes ya están engordados; el último cordón cierra por el medio"""
    place(None); hd=-.35+.36*t; cor=[(*q,9,0) for q in BORD]+[(0,.33,.27,hd,1.)]; _gap(cor); x=hd-.20; y=.05*math.sin(T*9); _elec(x+.03,y,T); RD["B"].pose((x+.03,y,.42),13,5.0); arcset("B",1,(x,y,.28),T,.28); _cgap(t,x)
def h_tira(t,T):
    """hueco muy grande: una tira de chapa en medio, soldada por los dos lados"""
    place(None); _gap([(.56,.155,.13,9,0),(-.56,.155,.13,9,0)],tira=True); _cfin(t); k=ss(t,0,4); camset((lerp(-3.0,2.2,k),lerp(-6.6,-6.8,k),lerp(6.2,5.9,k)),(lerp(-.3,.3,k),0,.0),lerp(58,56,k),4.5,(0,-.1,.1))
# ---------- 7018
REV=mat("rev18",(.36,.34,.31),0,.92,bump=.35,scale=26,var=.18); ESC=mat("esc18",(.040,.038,.038),.0,.30,bump=.5,scale=7,coat=.6); COR=mat("cor18",(.72,.73,.76),1,.42,bump=.06,scale=30); MAS=mat("mas18",(.20,.15,.11),0,.95,bump=.3,scale=22)
def sector(r0,r1,z0,z1,a0,a1,M,par,n=40,rag=0.,seed=1):
    """tubo o trozo de tubo macizo, con tapas"""
    rr_=random.Random(seed); V=[];F=[]; full=abs(a1-a0)>6.28; m=n if full else n+1
    for i in range(m):
        a=a0+(a1-a0)*i/n; w=rag*(rr_.random()-.5); [V.append((r*math.cos(a),r*math.sin(a),z+(w if z==z0 else 0))) for r,z in((r0,z0),(r1,z0),(r1,z1),(r0,z1))]
    for i in range(n):
        p,q=4*i,4*((i+1)%m); F+=[(p+j,p+(j+1)%4,q+(j+1)%4,q+j) for j in range(4)]
    if not full: F+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)]
    o=own(mesh("sec",V,F,M,False)); o.parent=par; return o
def tapon(par,z=.03,r=.31,s=1.):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(0,0,z),segments=40,ring_count=20); o=bpy.context.object; o.scale=(r,r,.20*s); o.data.materials.append(ESC); [setattr(q,"use_smooth",True) for q in o.data.polygons]
    me=o.data; rr_=random.Random(3)
    for v in me.vertices: v.co*=1+.07*math.sin(v.co.x*6+v.co.y*4)+.05*math.sin(v.co.y*9+v.co.z*5)
    o.parent=par; return own(o)
def vari(n,tipo):
    r=emp(n); P_=[]
    if tipo=="roto": P_+=[sector(.17,.34,.95,7,0,2*math.pi,REV,r,48,.16,5),sector(.17,.34,.0,1.05,R(20),R(165),REV,r,24,.05,6)]
    else: P_+=[sector(.17,.34,0,7,0,2*math.pi,REV,r,48,.02)]
    P_+=[cyl(.168,7,(0,0,3.5+(.10 if tipo!="roto" else .02)),COR,(0,0,0),r,.02,48)]
    if tipo=="tapon": P_+=[tapon(r)]
    return r,P_
E1,P1=vari("e18","tapon"); TAP=P1[-1]; E2,P2_=vari("e18b","limpio"); E3,P3_=vari("e18c","roto")
CU=emp("cut18"); PCU=[sector(.17,.34,0,7,0,math.pi,REV,CU,40,.0),cyl(.168,7,(0,0,3.68),COR,(0,0,0),CU,.02,48)]; PCU+=[sector(.0,.335,-.17,-.004,0,math.pi,ESC,CU,40,.06,8),sector(.0,.166,-.004,.178,0,math.pi,ESC,CU,40,.0,8),bx(0,1.6,2.2,9,.1,9,mat('pan18',(.30,.35,.44),0,.8),.0)]
TRZ=[own(mesh("trz",*(lambda g:(g[0],g[1]))(( [( .09*math.cos(a)*(1+.3*math.sin(i+a)),.09*math.sin(a),z) for z in(-.03,.03) for a in(0,1.3,2.5,3.9,5.1)],[(4,3,2,1,0),(5,6,7,8,9)]+[(j,(j+1)%5,5+(j+1)%5,5+j) for j in range(5)])),ESC,False)) for i in range(9)]
def _vis(*g): [setattr(o,"hide_render",False) for q in g for o in q]
def _pose(E,loc,tilt,rx=0.,rz=0.): E.location=loc; E.rotation_euler=(rx,tilt,rz)
def n_toca(t,T):
    """la punta tapada toca la chapa tres veces (0,55 / 1,55 / 2,55 s) y no salta nada"""
    place(None); _bead(-9); _vis(P1); z=.62
    for h in(.55,1.55,2.55):
        y=t-h; z=min(z,.62*clamp(abs(y)/.34)**.8) if abs(y)<.34 else z
    hit=sum(math.exp(-(t-h)*16)*.03 for h in(.55,1.55,2.55) if t>=h); _pose(E1,(.30+.05*t,0,.20+z),R(13)); INFO["rate"]=0; k=CX(t); camset((lerp(-1.9,-1.2,k),lerp(-6.0,-5.5,k),lerp(2.5,2.2,k)),(.30+hit*nz(T*30,1),0,.78+hit),lerp(62,66,k),3.8,(.3,-.3,.3)); _frio(); key.data.energy=1300; fill.data.energy=520; rim.data.energy=800
def n_corte(t,T):
    """electrodo partido por la mitad: el alma metida hacia dentro y la escoria tapándola"""
    place(None); k=ss(t,0,4); _vis(PCU); _pose(CU,(0,0,.45),0,0,R(lerp(-22,18,k))); INFO["rate"]=0; _frio(); camset((lerp(-.9,.7,k),lerp(-5.6,-4.9,k),lerp(1.6,1.3,k)),(0,0,1.02),lerp(66,72,k),4.5,(0,-.1,.6)); key.data.energy=1500; aim(key,(-4,-6,5),(0,0,.6)); fill.data.energy=650; rim.data.energy=800
LIM=emp("lima"); PL_=[bx(0,0,0,5.6,1.15,.26,mat("lim18",(.30,.31,.34),1,.38,bump=.9,scale=30),.04,par=LIM)]+[bx(-2.65+.085*i,0,.135,.030,1.15*1.18,.022,mat("lim18b",(.36,.37,.40),1,.30),.0,par=LIM) for i in range(63)]
for o in PL_[1:]: o.rotation_euler=(0,0,R(24)); o.scale=(1,.80,1)
def n_golpe(t,T):
    """frota la punta en una lima: a la segunda pasada (1,25 s) salta el tapón; luego enseña el metal limpio"""
    place(None); show(*PL_); LIM.location=(0,0,.13); PO.p.g.o.hide_render=False if False else PO.p.g.o.hide_render; br=1.25; lim=t>br; _vis(P2_ if lim else P1); E=E2 if lim else E1
    u=ss(t,2.25,3.0); s=-.9+1.8*((t/.5)%1) if t<2.0 else .9; al=t/.5; i=int(al); f=al-i; x=lerp(-.85,.95,ss(f,0,.62)) if f<.62 else lerp(.95,-.85,ss(f,.62,1)); zz=0 if f<.62 else .34*math.sin((f-.62)/.38*math.pi)
    if t>2.0: x,zz=-.85,0
    x=lerp(x,.15,u); _pose(E,(x,lerp(0,-.35,u),lerp(.34+zz,1.25,u)),R(lerp(20,8,u)),R(lerp(0,-62,u))); INFO["rate"]=30 if (t<2 and f<.5) else 0; INFO["spread"]=.5; INFO["arcs"]={"B":[x,0,.3,0]}
    for j,o in enumerate(TRZ):
        y=t-br; o.hide_render=y<0
        if y>=0: vx,vy,vz=1.6+1.8*h1(j),(h1(j+9)-.6)*2.2,1.4+1.6*h1(j+20); X0_=.1; z=.38+vz*y-4.9*y*y; gr=(vz+math.sqrt(vz*vz+4*4.9*.1))/(9.8); yy=min(y,gr); o.location=(X0_+vx*yy*.6,vy*yy*.6,max(.30,z)); o.rotation_euler=(5*yy*(j%3),7*yy,j); o.scale=[.6+.9*h1(j+3)]*3
    k=CX(t); camset((lerp(-1.8,-1.0,k),lerp(-6.4,-5.9,k),lerp(3.6,3.0,k)),(lerp(.05,.15,u),0,lerp(.75,1.25,u)),lerp(60,66,k),4,(.1,-.3,lerp(.4,1.2,u))); _frio(); key.data.energy=1300; fill.data.energy=560; rim.data.energy=800
def n_tres(t,T):
    """tres puntas: tapada, limpia y con el revestimiento roto (de delante a atrás)"""
    place(None); _vis(P1,P2_,P3_); k=ss(t,0,4); INFO["rate"]=0
    for E,y,rz in((E1,-1.35,0),(E2,-.10,0),(E3,1.15,R(-60))): E.rotation_mode="XYZ"; E.location=(-.55,y,.36); E.rotation_euler=(0,R(90),0); 
    E3.rotation_mode="ZYX"; E3.rotation_euler=(0,R(90),R(0)); _frio(); camset((lerp(-5.4,-4.4,k),lerp(-5.6,-6.2,k),lerp(4.6,4.9,k)),(lerp(-.16,.02,k),-.10,.25),lerp(54,56,k),5,(-.5,-.3,.3)); aim(key,(-5,-4,7),(0,0,0)); key.data.energy=1700; fill.data.energy=600; rim.data.energy=800
C=dict(e_bulto=e_bulto,e_unido=e_unido,e_encima=e_encima,e_reinicio=e_reinicio,h_unta=h_unta,h_une=h_une,h_tira=h_tira,n_toca=n_toca,n_corte=n_corte,n_golpe=n_golpe,n_tres=n_tres)
FAST=dict(e_reinicio=[(.4,2.4)],h_unta=[(0,4)],n_toca=[(h-.36,h+.36) for h in(.55,1.55,2.55)],n_golpe=[(0,2.3)])
_r0=_q26.split("\n",2)[2].replace('RD["B"].show(False);','RD["B"].show(False); _rz();',1)
def _rz():
    for v in(PO2,PO3,*W3): _mueve(v,0)
    MG.w.location=(0,0,0)
exec(_r0)
