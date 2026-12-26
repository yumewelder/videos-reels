"""Decimoquinta tanda (26/12/2026): historia de la soldadura. bl/bin/python clips15.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips14.py").read().rsplit('if __name__=="__main__":',1)[0])
R15=random.Random(15); MAD=mat("mad15",(.20,.095,.040),0,.62,bump=.45,scale=7,stretch=(1,1,9),var=.45); MADH=mat("mad15h",(.23,.115,.05),0,.65,bump=.4,scale=6,stretch=(9,1,1),var=.45); LAT=mat("lat15",(.66,.42,.14),1,.32,bump=.12,scale=16,var=.15); HIE=mat("hie15",(.085,.088,.10),.85,.55,bump=.5,scale=9,var=.35); NEGC=heatmat("carb15",(.009,.009,.011),.1,.6,1.,.55,26); CABT=mat("cab15",(.10,.065,.035),0,.95,bump=.9,scale=40)
def tubo(P_,r,M,n=14):
    """cable por una lista de puntos"""
    P_=np.array(P_,float); V=[];F=[]
    for i,p in enumerate(P_):
        d=Vector(P_[min(i+1,len(P_)-1)]-P_[max(i-1,0)]).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); V+=[tuple(Vector(p)+u*r*math.cos(2*math.pi*j/n)+w*r*math.sin(2*math.pi*j/n)) for j in range(n)]
    for i in range(len(P_)-1): F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    return own(mesh("tubo",V,F,M))
CAR=emp("car15")
def _car():
    global CBO
    CBO=lathe("cb",[(.002,0),(.05,.015),(.10,.10)]+[(.10+.13*i/8,.10+.75*i/8) for i in range(1,9)]+[(.235,.9+i*.25) for i in range(1,14)]+[(.002,4.16)],NEGC,CAR,n=48); lathe("cl",[(.24,2.75),(.37,2.80),(.40,2.95),(.40,3.55),(.34,3.65),(.24,3.65)],LAT,CAR,n=48); cyl(.10,.5,(.42,0,3.2),LAT,(0,R(90),0),CAR,.02); cyl(.17,.12,(.70,0,3.2),LAT,(0,R(90),0),CAR,.02)
    lathe("mg",[(.10,3.6),(.30,3.68),(.33,3.9),(.42,4.3),(.44,4.9),(.36,5.5),(.40,6.1),(.46,6.6),(.40,7.0),(.10,7.05)],MAD,CAR,n=48)
CARO=grupo(_car); VAI=emp("vai15"); VAO=grupo(lambda:lathe("vv",[(.002,0),(.07,.05)]+[(.085,.1+i*.2) for i in range(26)]+[(.002,5.2)],heatmat("vai",(.30,.29,.29),.9,.45,1.,.2,20),VAI,n=24))
def _epoca(): key.data.energy=1250; key.data.color=(1,.86,.68); fill.data.energy=360; fill.data.color=(1,.80,.60); rim.data.energy=800; rim.data.color=(1,.66,.38)
def _carbon(t,x0,v0,T,til=14,varilla=False):
    hd=x0+v0*t+.32; v,c,X,Y=pz("t",hd,-1,dep=.05,decay=.8); b=ga(v.me,"bead"); c[:,2]*=1+b*(.16*np.sin(X*8+Y*2)-.05); sco(v.me,c); tx_=x0+v0*t; tip=(tx_+.02*(nz(T*6,2)-.5),0,.56); show(*CARO); CAR.location=tip; CAR.rotation_euler=(0,R(til),0); heatz(CBO,lambda z:.98*np.exp(-z/.42)); arcset("B",1. if nz(T*8,4)>.12 else .5,(tip[0]-.02,0,.40),T,.36,1.2); INFO["rate"]=26
    if varilla: d=max(0,math.sin(t*4.4)); show(*VAO); VAI.location=(tx_+.42-.16*d,-.10,.20-.03*d); VAI.rotation_euler=(R(8),R(66),0); heatz(VAO[0],lambda z:.9*np.exp(-z/.20)*(.55+.45*d))
def h_carbon(t,T):
    """soldadura con electrodo de carbón: mango de madera, la barra no se gasta"""
    place(None); _epoca(); _carbon(t,-.95,.30,T); k=CX(t); camset((lerp(-3.0,-1.8,k),lerp(-8.4,-8.0,k),lerp(3.3,3.0,k)),(lerp(.0,.25,k),0,1.35),lerp(50,54,k),5,(-.3,-.2,.5))
def h_varilla(t,T):
    """carbón en una mano y varilla de aporte en la otra, a toques"""
    place(None); _epoca(); _carbon(t,-.75,.26,T,-16,True); k=CX(t); camset((lerp(1.4,.6,k),lerp(-8.6,-8.0,k),lerp(3.2,2.9,k)),(lerp(.30,.45,k),0,.95),lerp(56,60,k),5,(0,-.2,.4))
# ---------- fragua
def barra(name,x0,x1,w,h,M):
    n=60; pr=[(-w,-h+.05),(-w+.05,-h),(w-.05,-h),(w,-h+.05),(w,h-.05),(w-.05,h),(-w+.05,h),(-w,h-.05)]; q=len(pr); V=[(x0+(x1-x0)*i/n,y,z) for i in range(n+1) for y,z in pr]; F=[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(n) for j in range(q)]+[tuple(range(q-1,-1,-1)),tuple(n*q+j for j in range(q))]; o=own(mesh(name,V,F,M,False)); o.data.attributes.new("heat","FLOAT","POINT"); o["n"]=1; return o,np.array(V,float)
HB=heatmat("hierro15",(.10,.095,.095),.6,.6,1.15,.5,12); B1,B1V=barra("b1",-5.2,.55,.40,.15,HB); B2,B2V=barra("b2",-.55,5.2,.40,.15,HB)
def _yun():
    bx(0,0,-.35,3.7,1.5,.70,HIE,.06); lathe("cu",[(.002,0),(.18,.10),(.45,.8),(.66,1.7),(.70,1.9),(.002,1.9)],HIE,None,n=40).matrix_world=Matrix.Translation((-3.7,0,-.42))@Euler((0,R(90),0)).to_matrix().to_4x4(); bx(.1,0,-1.15,1.9,1.0,.95,HIE,.12); bx(0,0,-1.85,3.0,1.7,.50,HIE,.10); cyl(1.75,1.9,(0,0,-3.05),MAD,bev=.06,v=48); [lathe("ar",[(1.76,z),(1.82,z),(1.82,z+.22),(1.76,z+.22)],HIE,None,n=60) for z in(-3.0,-3.7)]
YUN=grupo(_yun); MAR=emp("mar15"); MARO=grupo(lambda:(bx(0,0,.62,.80,.78,1.24,HIE,.09,par=MAR),bx(0,0,1.42,.62,.60,.50,HIE,.14,par=MAR),cyl(.135,5.4,(0,2.6,.80),MADH,(R(90),0,0),MAR,.02)))
GOL=(.75,1.85,2.95)
def _calor(o,V,cen,amp,an=1.5): x=V[:,0]; h=np.clip(amp*np.exp(-((x-cen)/an)**4)*(.93+.07*np.sin(x*17+V[:,1]*9)),0,1); sa(o.data,"heat",h)
def h_fragua(t,T):
    """dos hierros al rojo sobre el yunque; el martillo pega a los 0,75, 1,85 y 2,95 s y los une"""
    place(None); sala(); BANCO.location=(0,0,-4.4); key.data.energy=1500; key.data.color=(1,.80,.58); fill.data.energy=260; fill.data.color=(.6,.72,1); rim.data.energy=1300; rim.data.color=(1,.55,.25)
    show(*YUN,*MARO,B1,B2); n=sum(t>=g for g in GOL); dz=(.30,.17,.07,.0)[n]; an=(0,.05,.10,.14)[n]; am=.86-.05*t; a=B1V.copy(); m=np.clip(1-np.abs(a[:,0])/.75,0,1); a[:,1]*=1+an*m*1.2; a[:,2]=a[:,2]*(1-.30*an/.14*m)+.15; sco(B1.data,a); _calor(B1,a,.1,am)
    b=B2V.copy(); m=np.clip(1-np.abs(b[:,0])/.75,0,1); b[:,1]*=1+an*m*1.2; b[:,2]=b[:,2]*(1-.30*an/.14*m)+.15+dz*(1-.0)*np.clip(1-(b[:,0]-.6)/2.,.0,1)+.02; sco(B2.data,b); _calor(B2,b,-.1,am)
    z0=.47+dz-.04; q=9.
    for g in GOL: 
        if t<g: q=(g-t); break
    pv=[t-g for g in GOL if t>=g]; p_=pv[-1] if pv else 9.; hz=2.5*(1-clamp(1-q/.20)**.5 if q<.20 else 1) if q<9 else 2.5; hz=min(hz,2.5*ss(p_,.06,.62)) if p_<.7 else hz; MAR.location=(.02,0,z0+hz); MAR.rotation_euler=(R(-15)*hz/2.5,0,R(3)); hit=math.exp(-p_*16); INFO["arcs"]={"S":[0,-.35,.38,clamp(hit*1.3)]}; INFO["rate"]=1500 if p_<.07 else 0; INFO["spread"]=2.2; INFO["sl"]=1.1; k=CX(t); s_=.06*math.exp(-p_*11)
    camset((lerp(-3.4,-2.2,k),lerp(-8.4,-7.8,k),lerp(3.7,3.3,k)+s_*math.sin(t*95)),(0,.1,.55+s_),lerp(48,52,k),5.6,(0,-.3,.3)); LP["B"].location=(0,-.4,.9); LP["B"].data.energy=45
# ---------- ascuas
ASC=[]; _am15=[heatmat("asc%d"%i,(.022,.020,.020),0,.95,1.25,1.2,5) for i in range(3)]
for i in range(210):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=1,subdivisions=3); o=own(bpy.context.object); o.data.materials.append(_am15[i%3]); V=gco(o.data).copy(); V*=(1+.20*np.sin(V[:,0]*3.1+i)*np.sin(V[:,1]*3.7+i*2)+.10*np.sin(V[:,2]*7+i))[:,None]; sco(o.data,V); o.data.attributes.new("heat","FLOAT","POINT"); a,r=R15.uniform(0,2*math.pi),3.6*math.sqrt(R15.random()); s_=R15.uniform(.26,.46); o.scale=(s_,s_*R15.uniform(.7,1),s_*R15.uniform(.6,.9)); o.rotation_euler=(R15.uniform(0,6),R15.uniform(0,6),0); o.location=(r*math.cos(a),r*.75*math.sin(a),-.35+.55*(1-r/3.6)+R15.uniform(-.12,.14)); ASC.append((o,V,r,R15.uniform(0,9)))
def h_ascuas(t,T):
    """dos hierros entre las ascuas de la fragua; el rojo late"""
    place(None); key.data.energy=420; key.data.color=(1,.70,.45); fill.data.energy=130; rim.data.energy=700; rim.data.color=(1,.45,.15); k=CX(t); INFO["rate"]=40; INFO["arcs"]={"S":[0,0,.5,.25]}; INFO["dir"]=[.2,.0,3.0,1.6]; INFO["gz"]=-.4
    for o,V,r,f in ASC: o.hide_render=False; sa(o.data,"heat",np.clip((.86-.19*r)*(.70+.30*math.sin(t*2.2+f))-.42*np.clip(V[:,2]*.6+.4*np.sin(V[:,0]*4+f),-.3,1),0,.86))
    show(B1,B2)
    for o,V,s_,y,rot in((B1,B1V,1,-.34,-10),(B2,B2V,-1,.42,9)): c=V.copy(); sco(o.data,c); _calor(o,c,.2*s_,.50+.24*ss(t,0,3.6),1.7)
    B1.location=(-.15,-.45,.60); B1.rotation_euler=(0,R(-7),R(12)); B2.location=(.15,.35,.58); B2.rotation_euler=(0,R(7),R(-168+180)); LP["B"].location=(0,0,1.2); LP["B"].data.energy=60; camset((lerp(-2.6,-1.4,k),lerp(-8.2,-7.4,k),lerp(5.0,4.4,k)),(0,.1,.25),lerp(48,53,k),5.6,(0,-.4,.4))
# ---------- baterías
def _pil():
    for i in range(3):
        for j in range(2):
            x,y=-1.9+1.9*i,-.75+1.5*j; lathe("jr",[(.70,-.85),(.72,-.80),(.72,.75),(.66,.75),(.66,-.75),(.002,-.75)],glassmat(),None,n=48).location=(x,y,.85); cyl(.655,1.05,(x,y,.63),mat("ac%d%d"%(i,j),(.16,.20,.17),0,.06),bev=0); [bx(x-.32+.16*q,y,1.0,.05,.92,1.35,HIE if q%2 else mat("plo",(.24,.13,.08),.2,.7),.01) for q in range(5)]; [cyl(.07,.42,(x+s*.32,y,1.82),LAT,bev=.015) for s in(-1,1)]
    for i in range(2):
        for j in range(2): bx(-.95+1.9*i,-.75+1.5*j,1.98,1.30,.13,.06,LAT,.01)
    bx(2.22,0,1.98,.13,1.6,.06,LAT,.01); [bx(0,y,-.02,6.4,.14,.62,MADH,.03) for y in(-1.62,1.62)]; [bx(x,0,-.02,.14,3.3,.62,MADH,.03) for x in(-3.13,3.13)]; bx(0,0,-.28,6.3,3.2,.10,MADH,.01)
    tubo([(-2.22-.0*i,-.75,1.98+.0) if i==0 else (-2.3-1.7*(i/20)**.8,-.75-2.6*(i/20)**1.4,1.98+.55*math.sin(math.pi*i/20)-2.4*(i/20)**2.2) for i in range(21)],.10,CABT)
PIL=grupo(_pil)
def h_baterias(t,T):
    """cajón de madera con acumuladores de vidrio unidos por pletinas de latón; salta una chispa a los 2 s"""
    place(None); sala(); BANCO.location=(0,0,-.62); show(*PIL); k=CX(t); key.data.energy=1700; key.data.color=(1,.84,.64); fill.data.energy=420; fill.data.color=(1,.80,.62); rim.data.energy=1500; rim.data.color=(1,.70,.42); on=1. if (2.0<t<2.18 or 2.5<t<2.62 or 3.1<t<3.4) else 0.; INFO["arcs"]={"S":[-2.22,-.78,2.10,on]}; INFO["rate"]=500*on; INFO["spread"]=1.6; LP["B"].location=(-2.2,-1.2,2.5); LP["B"].data.energy=180*on
    camset((lerp(-4.8,-3.4,k),lerp(-9.6,-8.6,k),lerp(5.4,4.6,k)),(lerp(.1,-.35,k),0,lerp(.75,.95,k)),lerp(44,50,k),6.3,(-1.2,-.8,1.3))
def h_desnudo(t,T):
    """varilla de hierro sin revestimiento: chisporrotea y deja poros"""
    v_poros(.05+t*.30,T); _epoca(); RD["B"].parts[0][0].hide_render=True; [setattr(o,"hide_render",True) for o in RD["B"].h.children]; a=INFO["arcs"]["B"]; RD["B"].pose((a[0]+.03,0,a[2]+.13),14,7.4); INFO["rate"]=130; INFO["spread"]=1.3
    for i,o in enumerate(DR[:2]): ph=(T*3.+i*.5)%1; o.hide_render=False; o.scale=(1.1,)*3; o.location=(a[0]+.02,-.06,a[2]+.10-.26*ph**1.6)
# ---------- pasta
PAS=mat("pas15",(.40,.37,.32),0,.42,bump=.25,scale=6,var=.10,coat=.5); PASS=mat("pas15s",(.46,.43,.37),0,.75,bump=.5,scale=16,var=.12)
def _cub(): lathe("cub",[(1.55,-1.6),(1.75,1.0),(1.88,1.0),(1.68,-1.75),(.002,-1.75),(.002,-1.6)],MAD,None,n=72); [lathe("arc",[(r,z),(r+.05,z),(r+.05+.02,z+.24),(r+.02,z+.24)],HIE,None,n=72) for r,z in((1.72,-1.15),(1.83,.35))]
CUB=grupo(_cub); SUP=Grid("sup15",70,120,PAS,("heat",)); own(SUP.o); SOP=emp("sop15"); XV=(-1.05,-.52,0,.52,1.05)
def _sop(): bx(0,0,4.5,3.4,.34,.26,MADH,.03,par=SOP); [lathe("vd",[(.002,.0),(.10,.02)]+[(.105,.1+i*.25) for i in range(18)]+[(.002,4.5)],HIE if False else mat("vd%d"%i,(.30,.30,.32),1,.36,bump=.12,scale=20),SOP,n=28).__setattr__("location",(x,0,0)) for i,x in enumerate(XV)]
SOPO=grupo(_sop); CPA=[]
for i,x in enumerate(XV): o=lathe("cp",[(.002,-.05),(.12,-.03),(.20,.08)]+[(.195+.012*math.sin(j*1.7+i),.15+j*.13) for j in range(18)]+[(.15,2.52),(.10,2.55)],PASS if False else PAS,SOP,n=36); o.location=(x,0,0); CPA.append(o)
GOT=[]; 
for i in range(5): bpy.ops.mesh.primitive_uv_sphere_add(radius=.085,segments=20,ring_count=14); o=own(bpy.context.object); o.data.materials.append(PAS); [setattr(q,"use_smooth",True) for q in o.data.polygons]; GOT.append(o)
def h_pasta(t,T):
    """varillas desnudas que bajan a un cubo de pasta (0-1,5 s) y salen revestidas (1,9-3,4 s)"""
    place(None); sala(); BANCO.location=(0,0,-2.08); show(*CUB,*SOPO); z=lerp(1.25,-1.75,ss(t,.05,1.45))+3.15*ss(t,1.85,3.35); SOP.location=(0,0,z+.0); u=np.linspace(.001,1.72,70); a=np.linspace(0,2*math.pi,120); A,B_=np.meshgrid(u,a,indexing="ij"); X,Y=A*np.cos(B_),A*np.sin(B_); inn=ss(t,.55,.8)*(1-ss(t,2.9,3.2)); Z=.62+.015*np.sin(X*4+t*2)*np.sin(Y*5)
    for x in XV: d=np.hypot(X-x,Y); Z=Z+inn*(.09*np.exp(-((d-.20)/.10)**2)+.02*np.sin(d*16-t*9)*np.exp(-d*2.2))
    SUP.o.hide_render=False; SUP.set(X,Y,Z,heat=np.zeros(X.shape))
    if t>1.6: show(*CPA)
    for i,(o,x) in enumerate(zip(GOT,XV)):
        q=(t-2.75-.13*i)
        if 0<q<.6: h=max(0,z-.05-4.*q*q-.0); o.hide_render=z-.05-4*q*q<.62; o.location=(x,0,z-.05-4*q*q); o.scale=(1,1,1.3)
    k=CX(t); INFO["rate"]=0; key.data.energy=1900; key.data.color=(1,.88,.70); fill.data.energy=560; fill.data.color=(1,.84,.68); rim.data.energy=1300; rim.data.color=(1,.72,.46); camset((lerp(-3.6,-2.4,k),lerp(-10.2,-9.4,k),lerp(4.4,3.5,k)),(0,0,lerp(1.15,1.55,k)),lerp(46,49,k),6.3,(0,-.4,1.2))
C=dict(h_carbon=h_carbon,h_varilla=h_varilla,h_fragua=h_fragua,h_ascuas=h_ascuas,h_baterias=h_baterias,h_desnudo=h_desnudo,h_pasta=h_pasta); FAST=dict(h_fragua=[(.55,1.0),(1.65,2.1),(2.75,3.2)],h_pasta=[(2.7,3.6)])
def need(c): return [f for f in range(N) if f%(3 if c in("h_ascuas","h_baterias") else 2)==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh15=hideall
def hideall():
    _rh15(); INFO.pop("gz",None)
    for o in(B1,B2): o.location=(0,0,0); o.rotation_euler=(0,0,0)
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
