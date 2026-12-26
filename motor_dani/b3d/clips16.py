"""Decimosexta tanda (26/12/2026): varilla en el arco, esperar el charco, cortar la punta, guante mojado y charco. bl/bin/python clips16.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips15.py").read().rsplit('if __name__=="__main__":',1)[0])
R16=random.Random(16)
# ---------- la varilla en el arco: gotas que caen
SAL=[Grid("sal%d"%i,34,34,MI,("heat","bead","haz")) for i in range(5)]; [own(g.o) for g in SAL]
_su=np.linspace(0,1,34); _sa=np.linspace(0,2*math.pi,34); _A,_B=np.meshgrid(_su,_sa,indexing="ij")
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=22); G16=own(bpy.context.object); G16.data.materials.append(heatmat("gota16",(.42,.42,.44),1,.25,1.2,.05,20)); [setattr(q,"use_smooth",True) for q in G16.data.polygons]
_gv=gco(G16.data).copy(); TGO=(.95,2.0,3.05); XSA=(.28,-.62,.95); YSA=(-.52,-.70,-.30)
def t_gotas(t,T):
    """TIG con la varilla metida en el arco, lejos del baño: la punta se hace bola y cae a los 0,95, 2,0 y 3,05 s fuera de sitio"""
    place(None); tiglight(); k=CX(t); hd=-.05+.05*t; px=hd-.36; tz=.95; PT.pose(hd,dep=.02,tint=1.,decay=.30); TG.pose((px,0,tz)); j=nz(T*9,3)-.5; tarc((px,0,tz),.05,T,1.,.25*j,1.5); INFO["rate"]=26; INFO["spread"]=1.2
    pv=[g for g in TGO if t>=g]; nx=next((g for g in TGO if t<g),9.); t0=pv[-1] if pv else -.1; gr=clamp((t-t0)/(min(nx,t0+1.05)-t0)); vx,vz=px+.20+.03*j,.66; filler((vx+.10,-.03,vz+.06),24.,-10.,1.)
    r=.10+.15*gr**.7; G16.hide_render=False; G16.scale=(r,r,r*(1+.35*gr**4)); G16.location=(vx+.04,-.06,vz-.02-.10*gr**4); sco(G16.data,_gv); G16.data.attributes.get("heat") or G16.data.attributes.new("heat","FLOAT","POINT"); sa(G16.data,"heat",np.full(len(_gv),.92))
    if pv:
        q=t-t0; i=len(pv)-1; X_,Y_=XSA[i],YSA[i]; z=vz-.15-4.9*q*q; fr=clamp(q/.33)
        if z>.06: FD.hide_render=False; FD.scale=(.17,.17,.24); FD.location=(lerp(vx,X_,fr),lerp(-.06,Y_,fr),z)
    for i,g in enumerate(TGO):
        q=t-g-.33
        if q<=0: continue
        e=.27*eo(q/.10); G=SAL[i]; a=1+.10*np.sin(_B*3+i)+.05*np.sin(_B*7+2*i); G.o.hide_render=False; G.set(XSA[i]+_A*np.cos(_B)*e*a,YSA[i]+_A*np.sin(_B)*e*.9*a,.005+.17*np.sqrt(np.clip(1-_A**2.2,0,1)),heat=np.full(_A.shape,.95*math.exp(-q/.45)),bead=np.ones(_A.shape),haz=np.full(_A.shape,.25))
    camset((lerp(-1.6,-.6,k),lerp(-9.0,-8.4,k),lerp(4.2,3.7,k)),(.12,-.15,.72),lerp(58,63,k),3.8,(px,-.3,.4)); key.data.energy=1050; fill.data.energy=340
# ---------- esperar el charco
def _charco(r,heat,dep=.05,x0=0.,al=.0):
    X,Y=np.meshgrid(XS,yn,indexing="ij"); q=np.hypot((X-x0)*.92,Y); wb=1+.03*np.sin(np.arctan2(Y,X-x0)*5); e=np.clip((r*wb-q)/.05,0,1) if r>.02 else np.zeros_like(X); Z=e*(.035-dep*np.exp(-(q/(.45*r+.1))**2)); hz=np.exp(-np.clip(q-r,0,9)/(.14+.30*r))*(1-e); H=np.maximum(e,.60*np.exp(-np.clip(q-r,0,9)/.12)*(1 if r>.02 else 0))*heat; H=np.maximum(H,al*np.exp(-(q/.24)**2)); Z[:,0]=Z[:,-1]=-.14; Z[0,:]=Z[-1,:]=-.14
    PT.g.set(X,Y,Z,heat=np.clip(H,0,1),bead=e,haz=np.clip(hz*.85*(1-H),0,1)); PT.g.o.hide_render=PT.b.hide_render=False
def t_charco(t,T):
    """el arco quieto sobre la chapa: se pone roja (0,3-1 s), se funde y el charco crece hasta los 3,4 s"""
    place(None); tiglight(); k=CX(t); r=.56*ss(t,.75,3.4)**.8; _charco(r,.98,.06,0.,1.1*ss(t,.0,.7)); TG.pose((0,0,.42),-14); tarc((0,0,.42),.05,T); INFO["rate"]=0
    camset((lerp(-1.8,-1.0,k),lerp(-7.4,-6.9,k),lerp(4.4,4.2,k)),(.08,0,.38),lerp(78,86,k),3.6,(0,-.3,.1)); key.data.energy=950
def t_pegada(t,T):
    """sin charco: la varilla baja (0,3-0,9 s), toca la chapa sin fundir y se queda pegada; tiran de ella a los 1,6, 2,4 y 3,2 s"""
    place(None); tiglight(); k=CX(t); _charco(0,.0,0,0,.55); TG.pose((0,0,.42),-14); on=1. if t<1.0 or nz(T*8,2)>.3 else .5; tarc((0,0,.42),.05,T,on); dn=ss(t,.3,.9); pull=0
    for a in(1.6,2.4,3.2):
        if t>a: y=t-a; pull=max(pull,math.sin(clamp(y/.34)*math.pi) if y<.34 else 0)
    filler((lerp(1.3,.36,dn),-.05,lerp(.42,.04,dn)),20+13*pull,-10-9*pull,.55*dn); INFO["rate"]=0
    if t>.9: BB.hide_render=False; BB.scale=(.17,.16,.085); BB.location=(.36,-.05,.035); heatz(BB,lambda z:.40-.10*z)
    camset((lerp(-1.0,-.2,k),lerp(-7.8,-7.2,k),lerp(3.9,3.5,k)),(.42,0,.62),lerp(64,69,k),3.6,(.3,-.3,.1)); key.data.energy=1150; fill.data.energy=380
# ---------- la punta de la varilla: se oxida y se corta
VM=attrmix(heatmat("var16",(.60,.36,.16),1,.28,1.15,.10,26),"ox",(.030,.026,.026),.62,.2,.35); VAR6=emp("va16"); VCO=emp("vc16")
def _vr(par,z0,z1,cap=None,n=60):
    pr=[(.002,z0)]+[(.30,z0+(z1-z0)*i/n) for i in range(n+1)]+[(.002,z1)]
    if cap: pr=[(.002,z0-.24)]+[(.36*math.sin(a)**.9+.002,z0+.13-.37*math.cos(a)) for a in np.linspace(.2,2.25,18)]+[(.30,z0+.42+(z1-z0-.42)*i/n) for i in range(n+1)]+[(.002,z1)]
    o=lathe("vr",pr,VM,par,n=60); o.data.attributes.new("ox","FLOAT","POINT"); o.data.attributes.get("heat") or o.data.attributes.new("heat","FLOAT","POINT"); return o
VP16=_vr(VAR6,0,1.55,True); VL=_vr(VCO,1.55,9.5,None,120)
def _vox(ox,h):
    for o in(VP16,VL): v=gco(o.data); z=v[:,2]+.10*np.sin(np.arctan2(v[:,1],v[:,0])*3+1)+.06*np.sin(v[:,0]*17); sa(o.data,"ox",np.clip(ox*np.clip((1.40-z)/.35,0,1),0,1)); sa(o.data,"heat",np.clip(h*np.exp(-np.clip(v[:,2],0,9)/.75),0,1))
def _vesc(k): place(None); sala(); BANCO.location=(0,0,-2.7); [setattr(o,"location",(-1.75,0,.95)) for o in(VAR6,VCO)]; [setattr(o,"rotation_euler",(0,R(82),0)) for o in(VAR6,VCO)]; luz(1.15,1.6,3.2); INFO["rate"]=0; show(VP16,VL)
def v_oxida(t,T):
    """punta de varilla al rojo que sale del gas: se apaga y queda negra y con costra (0,4-2,6 s)"""
    k=CX(t); _vesc(k); _vox(ss(t,.5,2.5),.95*math.exp(-max(0,t-.15)/.75)); INFO["gas"]=None; camset((lerp(-3.0,-2.2,k),lerp(-8.4,-7.4,k),lerp(3.0,2.5,k)),(lerp(-.75,-1.0,k),0,.80),lerp(58,64,k),5,(-1.5,-.3,.95)); LP["B"].location=(-1.6,-.8,1.5); LP["B"].data.energy=30*math.exp(-t/.7)
ACA=mat("aca16",(.30,.31,.34),1,.30,bump=.10,scale=18,var=.1); MNR=mat("mnr16",(.62,.035,.03),0,.40,coat=.45,bump=.05,scale=20); ALI=emp("ali16")
def _quij(sg):
    e=emp("q16"); e.parent=ALI; pr=[(-.55,.0),(.62,.0),(.66,.10),(.50,.62),(.30,.95),(-.35,.95),(-.62,.55)]; q=len(pr); V=[(x,y*0+w,z) for w in(-.34,.34) for x,z in pr]; F=[tuple(range(q-1,-1,-1)),tuple(range(q,2*q))]+[(i,(i+1)%q,q+(i+1)%q,q+i) for i in range(q)]; o=own(mesh("qj",V,F,ACA,False)); o.parent=e; b=o.modifiers.new("b","BEVEL"); b.width=.05; b.segments=3; f=own(mesh("filo",[(-.55,-.30,.0),(.62,-.30,.0),(.62,.30,.0),(-.55,.30,.0),(-.50,-.02,-.10),(.58,-.02,-.10),(.58,.02,-.10),(-.50,.02,-.10)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],ACA,False)); f.parent=e
    m=bx(0,3.4,.62,.62,5.4,.62,MNR,.24,par=e); c=bx(0,.75,.55,.80,1.2,.72,ACA,.14,par=e); e.scale=(1,1,sg); return e,[o,f,m,c]
Q1,Q2=_quij(1),_quij(-1); EJE=cyl(.30,1.9,(0,1.0,0),ACA,(0,0,0),ALI,.05,40)
def v_corta(t,T):
    """los alicates cierran sobre la varilla (0,5-1,3 s), corte seco a 1,35 s y la punta negra cae"""
    k=CX(t); _vesc(k); _vox(1.,0.); c=ss(t,.35,1.30); hit=t>1.34; u=Vector((math.sin(R(82)),0,math.cos(R(82)))); ct=Vector((-1.75,0,.95))+u*1.55; ap=lerp(.55,.29,c) if not hit else lerp(.02,.42,ss(t,2.0,2.7)); show(*Q1[1],*Q2[1],EJE); ALI.location=ct+Vector((.79,.61,0))*(lerp(1.4,0,ss(t,0,.35))+2.6*ss(t,2.6,3.6)); ALI.rotation_euler=(0,R(-8),R(-52)); 
    for e,sg in((Q1[0],1),(Q2[0],-1)): e.location=(0,0,sg*(ap+.10)); e.rotation_euler=(R(-sg*4*(ap/.5)),0,0)
    s_=.05*math.exp(-max(0,t-1.34)*14)*(t>1.34)
    if hit: q=t-1.34; zz=.95-4.9*q*q; b=abs(math.sin(min(q*5,6))) ; fl=zz<-2.05; VAR6.location=(-1.75-.9*q if not fl else -2.35,-.05,max(zz,-2.12)); VAR6.rotation_euler=(0,R(82-150*min(q,.8)),R(20*min(q,.8)))
    camset((lerp(-2.6,-1.8,k),lerp(-10.6,-10.0,k),lerp(3.8,3.4,k)),(lerp(.05,.15,k)+s_*math.sin(t*90),0,.80+s_),lerp(54,57,k),6,(-.5,-.3,.95))
# ---------- guante
def remesh(name,sph,M,vox=.055,sm_=6,par=None):
    """bolas (x,y,z,r) o cajas fundidas en una sola malla lisa"""
    V=[];F=[]; bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=18,ring_count=12); b=bpy.context.object; bv=np.array([v.co[:] for v in b.data.vertices]); bf=[tuple(q.vertices) for q in b.data.polygons]; bpy.data.objects.remove(b)
    for s_ in sph: r=s_[3] if isinstance(s_[3],tuple) else (s_[3],)*3; n=len(V); V+=[tuple(v*np.array(r)+np.array(s_[:3])) for v in bv]; F+=[tuple(i+n for i in f) for f in bf]
    o=mesh(name,V,F,M); m=o.modifiers.new("r","REMESH"); m.mode="VOXEL"; m.voxel_size=vox; m.use_smooth_shade=True; q=o.modifiers.new("s","SMOOTH"); q.iterations=sm_; q.factor=.5; o.parent=par; return own(o)
def cap(a,b,ra,rb,n=9): return [tuple(np.array(a)+(np.array(b)-np.array(a))*i/n)+(ra+(rb-ra)*i/n,) for i in range(n+1)]
def cuero(n,col,ro,coat): return mat(n,col,0,ro,bump=.75,scale=9,var=.40,coat=coat)
CSE=cuero("cse",(.46,.255,.095),.82,0.); CMO=cuero("cmo",(.115,.058,.026),.30,.55); COS=mat("cos",(.72,.62,.42),0,.8); GUA6=emp("gua16"); HH=.40
def _guante():
    S_=[]
    for i,x in enumerate((-.93,-.31,.31,.93)):
        L=(1.0,1.06,1.03,.92)[i]; ra=.335 if i<3 else .30; an=np.linspace(R(205),R(-55),22); S_+=[(x*(1-.02*j/21)+.015*math.sin(j),(HH+ra*.78)*math.cos(a)*L*-1,(HH+ra*.78)*math.sin(a)*L,ra*(1-.10*j/21)) for j,a in enumerate(an)]
    S_+=[(x,.95,-.10+.02*x,(.42,.42,.80)) for x in np.linspace(-.95,.95,9)]+[(x,1.10,-.95,(.46,.42,.75)) for x in np.linspace(-.72,.72,7)]+cap((-.95,1.0,-.75),(-1.50,.15,-.10),.42,.36)+cap((-1.50,.15,-.10),(-1.05,-.62,.42),.36,.30)
    S_+=[(.95*math.cos(a)*.78,1.05+.55*math.sin(a),-1.75-.28*j,.30) for j in range(4) for a in np.linspace(0,2*math.pi,14)[:-1]]; return S_
_gs=_guante(); GMO=remesh("gmo",_gs,CMO,par=GUA6); GSE=remesh("gse",_gs,CSE,par=GUA6)
def _puno(M): 
    pr=[(1.10,-2.25),(1.13,-2.7),(1.22,-3.4),(1.42,-4.2),(1.60,-5.0),(1.68,-5.4),(1.60,-5.42),(1.35,-4.2),(1.0,-3.0),(.90,-2.3)]; o=lathe("pun",pr,M,GUA6,n=64); o.location=(0,1.05,0); o.scale=(1,.72,1); return o
PMO,PSE=_puno(CMO),_puno(CSE); RIB=[lathe("rib",[(r-.02,z-.05),(r+.05,z-.05),(r+.05,z+.05),(r-.02,z+.05)],COS,GUA6,n=64) for r,z in((1.115,-2.42),(1.66,-5.3))]; [(setattr(o,"location",(0,1.05,0)),setattr(o,"scale",(1,.72,1))) for o in RIB]
def _porta(): cyl(HH-.02,4.6,(.35,0,0),BLK,(0,R(90),0),GUA6,.06); [cyl(HH+.02,.09,(-1.75+.0-.18*i,0,0),mat("rj%d"%i,(.55,.10,.03),0,.5),(0,R(90),0),GUA6,.02) for i in range(2)]; cyl(.30,1.1,(-2.35,0,0),COP,(0,R(90),0),GUA6,.04); bx(-2.95,0,.26,1.2,.62,.26,ACA,.07,par=GUA6); bx(-2.95,0,-.26,1.2,.62,.26,ACA,.07,par=GUA6); cyl(.115,1.4,(-3.05,0,-.75),WIR,(0,0,0),GUA6,.01); cyl(.22,5.5,(-3.05,0,-3.9),mat("rev16",(.55,.50,.44),0,.85,bump=.3,scale=16),(0,0,0),GUA6,.02)
POR=grupo(_porta); _ag=mat("agua16",(.55,.70,.85),0,.04); _ab=_n(_ag)[0]["Principled BSDF"]; _ab.inputs["Transmission Weight"].default_value=.75; _ab.inputs["IOR"].default_value=1.33
GOA=[]
for i in range(26): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=16,ring_count=12); o=own(bpy.context.object); o.data.materials.append(_ag); [setattr(q,"use_smooth",True) for q in o.data.polygons]; GOA.append((o,R16.uniform(-.92,.92),R16.uniform(0,1),R16.uniform(.7,1.2)))
def _gesc(t,T,wet):
    place(None); sala(); BANCO.location=(0,0,-6.6); luz(1.35,1.2,1.5); k=CX(t); show(*POR,*RIB,*((GMO,PMO) if wet else (GSE,PSE))); GUA6.location=(0,0,.03*math.sin(T*1.7)); GUA6.rotation_euler=(R(-6),R(-9+1.2*math.sin(T*1.3)),R(10)); INFO["rate"]=0
    if wet:
        for i,(o,x,f,s_) in enumerate(GOA):
            if i<14: ph=(t*.62*s_+f)%1; hang=ph<.45; z0=-1.15 if i%2 else -.72; y0=-.55 if i%2 else -.95; o.hide_render=False; g=clamp(ph/.45); q=max(0,(ph-.45)/(.62*s_)); o.scale=(.075*(.4+.6*g),)*2+(.095*(.4+.7*g),); o.location=(x,y0+.1,z0+.42-.10*g-5.5*q*q)
            else: a=R(150-170*f); o.hide_render=False; o.scale=(.05*s_,.05*s_,.032*s_); o.location=(x*.95,-(.40+.52)*math.sin(R(20)+a*.6),(.92)*math.cos(R(20)+a*.6)*.98); 
    return k
def g_mojado(t,T):
    """guante de cuero empapado agarrando la pinza; gotea"""
    k=_gesc(t,T,1); camset((lerp(-4.4,-3.0,k),lerp(-12.2,-11.2,k),lerp(2.8,2.2,k)),(lerp(-.65,-.45,k),0,lerp(-.75,-.65,k)),lerp(46,50,k),6,(-.2,-.8,0))
def g_seco(t,T):
    """el mismo guante, seco"""
    k=_gesc(t,T,0); camset((lerp(2.4,1.0,k),lerp(-12.0,-11.4,k),lerp(2.9,2.5,k)),(lerp(-.35,-.5,k),0,-.75),lerp(46,49,k),6,(-.2,-.8,0))
# ---------- botas en el charco
BOM=mat("bom",(.085,.045,.022),0,.42,bump=.55,scale=8,var=.30,coat=.35); SUE6=mat("sue",(.012,.012,.014),0,.75,bump=.4,scale=12); HOR=mat("hor16",(.115,.115,.12),0,.80,bump=.45,scale=5,var=.35); VAQ=mat("vaq",(.025,.045,.10),0,.92,bump=.9,scale=34,var=.25); AGU=mat("agu16",(.010,.014,.020),0,.03); BOT=[]
def _bota(e):
    S_=[(0,y,.62+.10*ss(y,-1.2,.6),(.56,.52,.46)) for y in np.linspace(-1.55,.75,12)]+[(0,-1.75,.60,(.58,.50,.42))]+[(0,.62+.05*i*.4,1.0+.22*i,(.54,.60,.36)) for i in range(9)]+[(0,.72,.55,(.52,.50,.45))]
    o=remesh("bot",S_,BOM,.06,5,e); s=remesh("sue",[(0,y,.20,(.60+.04*math.sin(y*2),.45,.20)) for y in np.linspace(-1.75,.85,13)],SUE6,.05,2,e); c=[cyl(.045,.62,(0,-.28-.06*i*0+.0,1.18+.22*i),COS,(0,R(90),0),e,.01,16) for i in range(0)]
    j=lathe("per",[(.66,2.55),(.70,2.62),(.72,3.6),(.76,5.0),(.80,8.0),(.70,8.0),(.62,2.6)],VAQ,e,n=48); j.location=(0,.80,0); co=[cyl(.045,.50,(0,-.03+.045*i,1.42+.24*i-.02),COS,(0,R(90),R(18 if i%2 else -18)),e,.02,14) for i in range(5)]; return [o,s,j,*co]
B1E,B2E=emp("b1e"),emp("b2e"); BTO=_bota(B1E)+_bota(B2E); B1E.location=(-.95,.10,0); B1E.rotation_euler=(0,0,R(-12)); B2E.location=(.95,-.35,0); B2E.rotation_euler=(0,0,R(10)); SUH=bx(0,3,-.30,26,24,.5,HOR,0); CHA=Grid("cha16",150,150,AGU,("heat",)); own(CHA.o)
def g_charco(t,T):
    """botas dentro de un charco en el suelo del taller; ondas en el agua"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(SUH,FONDO,*BTO); u=np.linspace(0,1,150); a=np.linspace(0,2*math.pi,150); A,B_=np.meshgrid(u,a,indexing="ij"); rr=3.5*(1+.10*np.sin(B_*3+1)+.06*np.sin(B_*5)+.03*np.sin(B_*9+2)); X=A*rr*np.cos(B_); Y=A*rr*.80*np.sin(B_)-.25; Z=np.zeros_like(X)
    for cx,cy,f in((-.95,-1.2,0),(.95,-1.5,1.3)): d=np.hypot(X-cx,Y-cy); Z+=.022*np.sin(d*7-T*7+f)*np.exp(-d*.75)
    Z=(.025+Z)*np.clip((1-A)/.06,0,1)-.045*(A>.97); CHA.set(X,Y,Z,heat=np.zeros(X.shape)); CHA.o.hide_render=False; k=CX(t); INFO["rate"]=0; aim(key,(-6,-6,8),(0,0,0)); key.data.energy=2300; aim(fill,(7,-7,3),(0,0,1)); fill.data.energy=700; fill.data.color=(.7,.85,1); aim(rim,(4,7,5),(0,0,1)); rim.data.energy=2300; rim.data.color=(1,.66,.36)
    camset((lerp(-4.4,-2.8,k),lerp(-11.6,-10.8,k),lerp(6.0,5.2,k)),(0,-.45,.85),lerp(50,55,k),6,(0,-1.2,.8))
def t_dentro(t,T):
    """antorcha en sección con el argón; la varilla entra a toques sin salir nunca del gas"""
    t_corte(t,T); k=CX(t); px=.05+.12*t-.36; d=.5-.5*math.cos(t*2*math.pi/.95); filler((px+lerp(.50,.30,d),-.10,lerp(.26,.10,d)),19.,-10.,.55+.45*d); camset((lerp(1.6,.4,k),lerp(-10.4,-9.4,k),lerp(2.6,2.1,k)),(px-.02,0,lerp(.95,.78,k)),lerp(62,68,k),4.5,(px,-.05,.6))
C=dict(t_dentro=t_dentro,t_gotas=t_gotas,t_charco=t_charco,t_pegada=t_pegada,v_oxida=v_oxida,v_corta=v_corta,g_mojado=g_mojado,g_seco=g_seco,g_charco=g_charco); FAST=dict(t_gotas=[(g-.05,g+.45) for g in TGO],t_pegada=[(1.5,3.6)],v_corta=[(1.2,2.1)])
def need(c): return [f for f in range(N) if f%(3 if c in("g_seco",) else 2)==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh16=hideall
def hideall(): _rh16(); INFO.pop("gas",None)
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
