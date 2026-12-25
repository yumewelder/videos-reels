"""Undécima tanda (25/12/2026): electrodo pegado (giro, soltar, masa), empujar o arrastrar y ojo de arco. bl/bin/python clips11.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips10.py").read().rsplit('if __name__=="__main__":',1)[0])
# ---------- electrodo pegado
def _peg(t,T,red):
    place("A"); ST["A"].pose(.69,heat=.22,lag=.06); rodred("A",.9,red); RD["A"].show(True); INFO["rate"]=0; key.data.energy=1350; fill.data.energy=360; return .69-.36*.55,.15
def e_giro(t,T):
    """pegado: giro de muñeca a un lado y al otro (0,5-2,0 s) y salta (2,1 s)"""
    px,tz=_peg(t,T,.16+.10*t if t<2.1 else .36); k=CX(t); a=ss(t,.35,.6)*(1-ss(t,2.0,2.15)); w=math.sin((t-.45)*8.2)*a; q=eo((t-2.1)/.35) if t>2.1 else 0; bo=math.exp(-max(0,t-2.1)*6)*math.sin((t-2.1)*24)*(t>2.1)
    RD["A"].pose((px-.10*q,0,tz+1.05*q+.10*bo),14-8*q,4.3,0.); RD["A"].root.rotation_euler=(R(17*w),R(14-8*q+4*bo),R(42*w)); 
    if 2.08<t<2.30: arcset("A",.8,(px,-.05,.35),T,.2,.7); INFO["rate"]=130
    camset((lerp(-3.6,-2.6,k),lerp(-11.6,-10.8,k),lerp(3.6,3.2,k)),(.55,0,2.05),lerp(46,49,k),5,(px,-.2,1.2))
def e_suelta(t,T):
    """la pinza se abre y se aparta (1,0 s) con un chispazo; el electrodo se queda pegado y al rojo"""
    c=1-.75*ss(t,1.3,4.0); px,tz=_peg(t,T,(.55+.35*ss(t,0,1.0))*c); k=CX(t); q=eo((t-1.0)/.75) if t>1 else 0; RD["A"].pose((px,0,tz),14,4.3,.02*math.sin(t*30)*(t<1)); h=RD["A"].h; h.location=(3.0*q,-.5*q,4.3+1.5*q); h.rotation_euler=(0,-R(14)+R(8)-R(16)*q,0)
    if .98<t<1.24: s=R(14); arcset("A",.9,(px+4.3*math.sin(s),-.15,tz+4.3*math.cos(s)+.1),T,.22,1.); INFO["rate"]=150
    camset((lerp(-3.2,-2.2,k),lerp(-13.4,-12.8,k),lerp(4.6,4.2,k)),(1.05,0,2.65),lerp(44,46,k),6,(px+.4,-.2,2.0))
OXI=attrmix(mat("oxi",(.23,.085,.035),.15,.88,bump=.9,scale=7,var=.55),"pore",(.62,.63,.66),.30,1.); MA=Grid("masa",300,150,OXI,("pore",)); own(MA.o); MAB=bx(0,.75,-.24,9,5.0,.40,mat("oxb",(.16,.07,.035),.2,.85,bump=.7,scale=8,var=.4),.02)
PIN=emp("pin"); _acr=mat("acr",(.60,.61,.64),1,.30,bump=.06,scale=16); _ro=mat("pro",(.70,.05,.03),0,.42,coat=.4,bump=.05,scale=20)
def _mandi(sg):
    e=emp("mj"); e.parent=PIN; o=[bx(1.0,0,.20,2.5,.92,.20,_acr,.06,par=e),bx(-.10,0,.06,.52,.96,.34,_acr,.05,par=e),bx(-.10,0,-.05,.42,.80,.16,COP,.03,par=e),bx(2.9,0,.55,2.5,.74,.34,_ro,.14,par=e)]; o[3].rotation_euler=(0,R(-13),0)
    if sg<0: e.scale=(1,1,-1)
    return e,o
M1,M2=_mandi(1),_mandi(-1); MU=[cyl(.30,1.0,(1.75,0,0),_acr,(R(90),0,0),PIN,.04)]+[lathe("tor%d"%i,ring(.17,.27,-.03,.03,.02),COP,PIN) for i in range(1)]; CAB=[cyl(.17,.62,(3.7+.55*i,-.0,-.9-.10*i-.05*i*i),BLK,(0,R(98+7*i),0),PIN,.0,24) for i in range(6)]
def _masa(t,T,ok):
    place(None); sala(); [setattr(o,"hide_render",True) for o in BEN]; BANCO.location=(0,.4,-2.6); k=CX(t); luz(1.05,1.05,1.2); xs=np.linspace(-4.5,1.0,300); ys=np.linspace(-1.75,3.25,150); X,Y=np.meshgrid(xs,ys,indexing="ij"); n=_vnz(X,Y,3.1,0)*.5+_vnz(X,Y,9,1)*.3; r=np.hypot((X-.10)/1.35,(Y+.05)/1.05)+.10*n; m=np.clip((1-r)/.10,0,1)*ok; Z=-.035+(.030*n+.018*_vnz(X,Y,22,2))*(1-m)-.02*m; MA.set(X,Y,Z,pore=m*(.9+.1*np.sin(X*70+Y*9))); MA.o.hide_render=False; MAB.hide_render=False; MAB.location=(-3.5,.75,-.29)
    MAB.scale=(1,1,1); show(*M1[1],*M2[1],*MU[:1],*CAB); PIN.location=(.42,0,-.12); PIN.rotation_euler=(0,0,R(-4)); d=0 if ok else .02*nz(T*18,1); M1[0].location=(0,0,.22+d); M1[0].rotation_euler=(0,R(2),0); M2[0].location=(0,0,-.34); M2[0].rotation_euler=(0,R(-2),0); INFO["rate"]=0
    if not ok and t>.35:
        on=1. if nz(T*7,3)>.52 else 0
        if on: x=.02+.35*(h1(int(T*7))-.5); arcset("A",.55,(x,-.50,.02),T,.10,.45); INFO["rate"]=75; INFO["sl"]=.7
    camset((lerp(-3.0,-2.2,k),lerp(-10.2,-9.6,k),lerp(5.8,5.4,k)),(lerp(.55,.75,k),0,-.05),lerp(46,49,k),6,(.2,-.5,.1))
def e_masa(t,T):
    """pinza de masa mordiendo óxido: salta un chisporroteo en el contacto"""
    _masa(t,T,0)
def e_masa2(t,T):
    """la misma pinza sobre metal limpio y brillante"""
    _masa(t,T,1)
# ---------- empujar o arrastrar
def _uno(k_,arc,t,T,tilt):
    place(None); sala(); luz(1.1,1.05,1.); k=CX(t); hd=-1.0+.50*t; placa(k_,hd,dep=.03,decay=.5); BANCO.location=(0,0,-1.13); migp(MG,arc,hd-.28,0,T,tilt); MG.r.scale=(.80,)*3; INFO["rate"]=36
    camset((lerp(-.9,-.3,k),lerp(-12.0,-11.4,k),lerp(3.6,3.4,k)),(lerp(-.25,.15,k),0,1.35),lerp(48,50,k),6,(hd-.2,-.2,.4)); key.data.energy=2300
def m_emp(t,T):
    """empujando: la pistola mira hacia donde va"""
    _uno("9","M",t,T,-22)
def m_arr(t,T):
    """arrastrando: la pistola va por delante y mira al cordón"""
    _uno("0","M",t,T,22)
def m_dos(t,T):
    """los dos cordones terminados: delante el estrecho y alto, detrás el ancho y plano"""
    place(None); sala(); luz(1.2,1.1,.9); k=CX(t); INFO["rate"]=0
    for kk,y in(("0",-1.8),("9",1.8)): placa(kk,9,dep=0,heat=0.); V6[kk].p.g.o.location=(0,y,0); V6[kk].p.b.location=(0,y,-TH/2-.05)
    BANCO.location=(0,0,-1.13); camset((lerp(2.2,-1.6,k),lerp(-11.0,-10.6,k),lerp(10.4,10.8,k)),(lerp(.10,-.05,k),.10,.0),lerp(56,58,k),9,(0,-1.4,.2)); aim(key,(lerp(6,-6,k),1.5,8.5),(0,0,0)); key.data.energy=3300; fill.data.energy=950; rim.data.energy=1500
P["q"]=dict(hw=.44,h=.30,pen=.46,und=0,ex=(2.4,.8),rf=13,ra=.022,wob=.0); P["w"]=dict(hw=.68,h=.13,pen=.155,und=0,ex=(2.4,.9),rf=11,ra=.016,wob=.0)
SEC={k:Station(k,(0,0,0),MW,MS,MP) for k in "qw"}; [own(o) for s in SEC.values() for o in(s.g.o,s.g2.o,s.sl.o,s.sl2.o,s.face,*s.b)]
def _cor(kk,t):
    place(None); sala(); BANCO.location=(0,0,-1.13); s=SEC[kk]; s.root.location=(0,0,0); s.pose(9,heat=0,slag=False,cut=0.); s.g2.o.hide_render=s.b[1].hide_render=s.sl2.o.hide_render=True; k=CX(t); INFO["rate"]=0
    camset((lerp(7.4,7.0,k),lerp(-3.4,-1.4,k),lerp(2.6,2.2,k)),(0,0,-.14),lerp(86,90,k),6,(0,0,0)); aim(key,(7,-5,5),(0,0,0)); key.data.energy=1900; key.data.color=(1,.97,.93); fill.data.energy=650; aim(rim,(-7,1.5,4.5),(-.5,0,.1)); rim.data.energy=160; rim.data.color=(1,.84,.70)
def m_cor_arr(t,T):
    """corte del cordón arrastrado: estrecho, alto y hondo"""
    _cor("q",t)
def m_cor_emp(t,T):
    """corte del cordón empujado: ancho, plano y poco hondo"""
    _cor("w",t)
# ---------- ojo (maqueta sobre soporte)
RO=1.75; OJ=emp("ojo"); _nt,_np=150,200
def ojomat():
    M=mat("ojom",(.8,.8,.8),0,.24,coat=.8); N_,L=_n(M); b=N_["Principled BSDF"]; uv=N_.new("ShaderNodeUVMap"); uv.uv_map="UV"; I=[]
    for n in("sano","rojo"): q=N_.new("ShaderNodeTexImage"); q.image=bpy.data.images.load(f"/home/claude/video/b3d/ojo_{n}.png"); q.extension="REPEAT"; L.new(uv.outputs[0],q.inputs[0]); I.append(q)
    m=N_.new("ShaderNodeMix"); m.data_type="RGBA"; m.name="ROJO"; L.new(I[0].outputs[0],m.inputs[6]); L.new(I[1].outputs[0],m.inputs[7]); L.new(m.outputs[2],b.inputs["Base Color"]); return M
OM=ojomat(); _th=np.linspace(0,np.pi,_nt); _ph=np.linspace(0,2*np.pi,_np+1)
def _pt(a,p,r): return (r*math.sin(a)*math.cos(p),-r*math.cos(a),r*math.sin(a)*math.sin(p))
_V=[_pt(a,p,RO*(1-.045*math.exp(-(a/.40)**4))) for a in _th for p in _ph]; _m=_np+1; _F=[(i*_m+j,(i+1)*_m+j,(i+1)*_m+j+1,i*_m+j+1) for i in range(_nt-1) for j in range(_np)]; OB=own(mesh("ojob",_V,_F,OM)); OB.parent=OJ
_u=OB.data.uv_layers.new(name="UV"); _u.data.foreach_set("uv",[c for l in OB.data.loops for c in((l.vertex_index%_m)/_np,1-(l.vertex_index//_m)/(_nt-1))])
def corneamat():
    M=bpy.data.materials.new("corn"); M.use_nodes=True; N_,L=M.node_tree.nodes,M.node_tree.links; o=next(x for x in N_ if x.type=="OUTPUT_MATERIAL"); f=N_.new("ShaderNodeLayerWeight"); f.inputs[0].default_value=.35; t=N_.new("ShaderNodeBsdfTransparent"); g=N_.new("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value=.05; x=N_.new("ShaderNodeMixShader"); r=N_.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value=.05; r.inputs["To Max"].default_value=.55; L.new(f.outputs["Fresnel"],r.inputs["Value"]); L.new(r.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); return M
_ta=np.linspace(0,.56,40); _V=[_pt(a,p,RO*(1.004+.085*math.cos(min(1,a/.56)*math.pi/2)**1.3)) for a in _ta for p in _ph[::4]]; _m2=len(_ph[::4]); COR=own(mesh("corn",_V,[(i*_m2+j,(i+1)*_m2+j,(i+1)*_m2+j+1,i*_m2+j+1) for i in range(39) for j in range(_m2-1)],corneamat())); COR.parent=OJ
SOPO=[cyl(1.25,.30,(0,0,.15),BLK,bev=.08,v=96),lathe("aro",ring(.98,1.20,.28,.62,.06),mat("aron",(.95,.27,.03),0,.38,coat=.3),None,n=96)]
LAG=[]
_lm=corneamat(); [setattr(n.inputs["To Min"],"default_value",.16) or setattr(n.inputs["To Max"],"default_value",.95) for n in _lm.node_tree.nodes if n.type=="MAP_RANGE"]
for i in range(4): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=26); o=own(bpy.context.object); o.data.materials.append(_lm); [setattr(q,"use_smooth",True) for q in o.data.polygons]; o.parent=OJ; LAG.append(o)
ZO=2.02
def _ojo(t,rojo,yaw=0.,pit=0.):
    place(None); sala(); BANCO.location=(0,.4,-.25); show(OB,COR,*SOPO); OJ.location=(0,0,ZO); OJ.rotation_euler=(R(pit),0,R(yaw)); OM.node_tree.nodes["ROJO"].inputs[0].default_value=rojo; INFO["rate"]=0
def _luzo(k,f,r,c=(1,.95,.90)): aim(key,(-5,-8,7),(0,0,ZO)); key.data.energy=k; key.data.color=c; aim(fill,(7,-7,2),(0,0,ZO)); fill.data.energy=f; fill.data.color=(.6,.74,1); aim(rim,(4,6,6),(0,0,ZO)); rim.data.energy=r; rim.data.color=(1,.60,.30)
def o_arco(t,T):
    """el ojo mira un arco: fogonazos azules desde la izquierda (0,45-2,6 s) y luego calma"""
    k=CX(t); on=(1. if nz(T*12,4)>.26 else .15)*(.45<t<2.6); _ojo(t,0.,-26+3*on,-2); _luzo(520-240*on,150,620); show(MG.w); 
    if on: arcset("A",on,(-2.55,-1.7,.55),T,.5,9.); LP["A"].location=(-2.6,-2.3,1.0); INFO["rate"]=70
    camset((lerp(1.6,.7,k),lerp(-11.6,-10.6,k),lerp(2.9,2.6,k)),(lerp(-.45,-.35,k),0,1.72),lerp(50,54,k),6,(-.4,-1.6,2.0)); MG.w.hide_render=True
def o_rojo(t,T):
    """ojo irritado: venas rojas, tiembla y caen lágrimas; una luz fuerte lo deslumbra a ratos"""
    k=CX(t); j=ss(t,0,.9); g=.5+.5*math.sin(t*3.1); _ojo(t,.55+.45*j,6*(nz(T*3.3,1)-.5)*2+2*math.sin(t*21)*.3,3*(nz(T*2.7,6)-.5)*2); _luzo(900+900*g,320,900,(1,.93,.84))
    for i,o in enumerate(LAG):
        a0=(-1.15,-.35,.45,1.2)[i]; u=((t+(.0,.9,1.7,.5)[i])/2.3)%1; a=lerp(.60,1.36,u**1.4); p=-math.pi/2+a0*.42; s=.17*min(1,u*6)*(1-.5*max(0,u-.85)/.15); o.location=_pt(a,p,RO*1.012); o.scale=(s*.85,s*.75,s*(1.15+1.1*u)); o.hide_render=False
    camset((lerp(-1.5,.9,k),lerp(-10.2,-9.3,k),lerp(2.7,2.4,k)),(0,0,1.85),lerp(54,58,k),6,(0,-1.7,2.0))
# ---------- capa del ojo vista muy de cerca: células que se queman y se desprenden
RC=7.; _rs=np.random.RandomState(5); CE=[]; _g=.335
for i in range(-9,10):
    for j in range(-9,10):
        x=(i+.5*(j%2))*_g*1.0; y=j*_g*.866
        if x*x+y*y<2.75**2: CE.append((x+_rs.uniform(-.02,.02),y+_rs.uniform(-.02,.02),_rs.rand(),_rs.rand(),_rs.rand()))
CE=np.array(CE); NCE=len(CE); _hx=[(math.cos(R(60*q+30)),math.sin(R(60*q+30))) for q in range(6)]
_rg=[(0.,.105,0),*[(.55,.092,1)],*[(.90,.050,1)],*[(.975,-.03,1)]]; _cv=[(0,0,.105)]+[(r*a,r*b,z) for r,z in((.55,.092),(.88,.055),(.975,-.03)) for a,b in _hx]; _cv=np.array(_cv); _cf=[(0,1+q,1+(q+1)%6) for q in range(6)]+[(1+6*l+q,7+6*l+q,7+6*l+(q+1)%6,1+6*l+(q+1)%6) for l in range(2) for q in range(6)]; _nv=len(_cv)
def celm():
    M=mat("celm",(.62,.78,.92),0,.22,bump=.10,scale=9,coat=.7); M=attrmix(M,"ox",(.42,.12,.05),.65); b=M.node_tree.nodes["Principled BSDF"]
    try: b.inputs["Subsurface Weight"].default_value=.0
    except Exception: pass
    return M
CEL=own(mesh("cel",[(0,0,0)]*(NCE*_nv),[tuple(v+_nv*i for v in f) for i in range(NCE) for f in _cf],celm(),True)); CEL.data.attributes.new("ox","FLOAT","POINT")
_bx=np.linspace(-4.5,4.5,150); BAS=Grid("bas",150,150,attrmix(mat("basm",(.62,.13,.11),0,.38,bump=.35,scale=5,var=.25,coat=.5),"pore",(.95,.62,.16),.4),("pore",)); own(BAS.o)
NEM=mat("nem",(1,.62,.12),0,.4,emit=(1,.55,.08),es=1.); NER=[]
def _dz(x,y): return np.sqrt(np.maximum(0,RC*RC-x*x-y*y))-RC
for i in range(7):
    a=_rs.uniform(-.5,.5)+(0 if i%2 else math.pi); y0=-2.2+.73*i; n=60; q=np.linspace(-3.6,3.6,n); yy=y0+.28*np.sin(q*1.5+i*2)+.12*np.sin(q*3.7+i); V=[];F=[]
    for m_ in range(n):
        z=float(_dz(q[m_],yy[m_]))+.005
        for h in range(8): an=h*math.pi/4; V.append((q[m_],yy[m_]+.050*math.cos(an),z+.050*math.sin(an)))
    F=[(m_*8+h,(m_+1)*8+h,(m_+1)*8+(h+1)%8,m_*8+(h+1)%8) for m_ in range(n-1) for h in range(8)]; NER.append(own(mesh("ner%d"%i,V,F,NEM)))
def o_capa(t,T):
    """células de fuera del ojo: se queman (0,2-1,2 s), se sueltan (1,2-3,4 s) y dejan los nervios al aire"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(FONDO,CEL,*NER); k=CX(t); INFO["rate"]=0; X,Y=np.meshgrid(_bx,_bx,indexing="ij"); BAS.set(X,Y,_dz(X,Y)-.02+.02*np.sin(X*3+Y*2),pore=X*0); BAS.o.hide_render=False
    x,y,r1,r2,r3=CE.T; ox=np.clip((t-.2-.5*r1)/.6,0,1)*(.55+.45*r2); ti=1.2+1.9*np.clip(np.hypot(x-.1,y+.1)/2.6*.7+.45*r3,0,1.05); a=np.clip(t-ti,0,9); fall=(r2<.90); a=a*fall; cur=np.clip((t-ti+.35)/.35,0,1)*fall
    s=_g*.565; an1=a*2.4*(r1-.3)+.25*cur; an2=a*2.0*(r3-.5); sc=np.clip(1-(a-1.1)/.6,0,1); up=.55*a+.9*a*a*.5; dx=(x*.18+.35*(r1-.4))*a; dy=(y*.12-.30)*a
    v=_cv[None]*np.array([s,s,1.])[None,None]*sc[:,None,None]; vx,vy,vz=v[...,0],v[...,1],v[...,2]; c,s_=np.cos(an1)[:,None],np.sin(an1)[:,None]; vx,vz=vx*c+vz*s_,-vx*s_+vz*c; c,s_=np.cos(an2)[:,None],np.sin(an2)[:,None]; vy,vz=vy*c-vz*s_,vy*s_+vz*c
    co=np.stack([vx+(x+dx)[:,None],vy+(y+dy)[:,None],vz+(_dz(x,y)+.055+up)[:,None]],-1); sco(CEL.data,co.reshape(-1,3)); sa(CEL.data,"ox",np.repeat(ox,_nv)); pu=ss(t,1.8,3.2); NEM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.35+pu*(1.6+1.6*math.sin(t*9))
    camset((lerp(-1.4,.9,k),lerp(-5.6,-5.0,k),lerp(5.4,4.7,k)),(0,lerp(.10,.0,k),-.05),lerp(56,60,k),5,(0,-.4,.1)); aim(key,(-4,-3,7),(0,0,0)); key.data.energy=lerp(1100,900,k); key.data.color=(1,.97,.95); aim(fill,(5,-6,3),(0,0,0)); fill.data.energy=360; fill.data.color=(.55,.70,1); aim(rim,(3,6,4),(0,0,0)); rim.data.energy=900; rim.data.color=(.55,.45,1) if t<1.2 else (1,.55,.30)
C=dict(e_giro=e_giro,e_suelta=e_suelta,e_masa=e_masa,e_masa2=e_masa2,m_emp=m_emp,m_arr=m_arr,m_dos=m_dos,m_cor_arr=m_cor_arr,m_cor_emp=m_cor_emp,o_arco=o_arco,o_rojo=o_rojo,o_capa=o_capa); FAST=dict(e_giro=[(.3,2.8)],e_suelta=[(.95,1.8)],o_arco=[(.4,2.7)],o_capa=[(1.2,4)])
def need(c): return [f for f in range(N) if f%(4 if c in("e_masa2","m_dos","m_cor_arr","m_cor_emp") else 2)==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh11=hideall
def hideall():
    _rh11(); MG.r.scale=(1,1,1); RD["A"].root.rotation_euler=(0,0,0)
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
