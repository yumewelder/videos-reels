"""Culata realista (28/12/2026), con fotos de referencia. Sustituye a clips20. bl/bin/python clips21.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips19.py").read().split("C={k:v for k,v in globals()")[0])
# ---------- culata
from shapely.geometry import Point,Polygon,LineString,box as sbox
from shapely.ops import unary_union
from shapely import affinity
FLO=-.42; VX=((-1.20,.98),(1.12,.84)); CXS=(-5.,0.,5.,10.); _rn=random.Random(7)
MIL=mat("mil20",(.46,.47,.49),1,.32,bump=.06,scale=7,stretch=(14,1,14),var=.14); CAS=mat("cas20",(.27,.275,.285),.70,.64,bump=.70,scale=26,var=.25); CHA=mat("cha20",(.40,.40,.41),.72,.50,bump=.35,scale=30,var=.16); POR=mat("por20",(.075,.060,.048),.25,.75,bump=.5,scale=14,var=.45); ACE=mat("ace20",(.60,.60,.62),1,.20,bump=.03,scale=20); NEGR=mat("neg20",(.012,.012,.013),.2,.85); BRO=mat("bro20",(.46,.27,.11),1,.34); ESP=mat("esp20",(.20,.19,.18),.9,.42,bump=.5,scale=30,stretch=(.2,.2,3)); SLOT=(MIL,CAS,NEGR,CHA,POR)
SUC=[]
def _mth(N,L,op,*v):
    q=N.new("ShaderNodeMath"); q.operation=op
    for i,x in enumerate(v): (L.new(x,q.inputs[i]) if hasattr(x,"links") else setattr(q.inputs[i],"default_value",x))
    return q.outputs[0]
def _sucia(M,deck):
    """carbonilla y manchas según la posición; SUC regula cuánta"""
    N,L=_n(M); b=N["Principled BSDF"]; g=N.new("ShaderNodeNewGeometry"); sx=N.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Position"],sx.inputs[0]); X,Y=sx.outputs[0],sx.outputs[1]; m=lambda *a:_mth(N,L,*a)
    xm=m("SUBTRACT",m("FLOORED_MODULO",m("ADD",X,2.5),5.),2.5); rr=m("SQRT",m("ADD",m("MULTIPLY",xm,xm),m("MULTIPLY",Y,Y))); nz_=N.new("ShaderNodeTexNoise"); nz_.inputs["Scale"].default_value=1.5; nz_.inputs["Detail"].default_value=9; nz_.inputs["Roughness"].default_value=.68; L.new(g.outputs["Position"],nz_.inputs["Vector"]); n=nz_.outputs[0]; v=N.new("ShaderNodeValue"); v.outputs[0].default_value=0; SUC.append(v)
    if deck:
        ring_=m("SUBTRACT",1.,m("MINIMUM",1.,m("DIVIDE",m("ABSOLUTE",m("SUBTRACT",rr,2.32)),.11))); ins=m("LESS_THAN",rr,2.32); mk=m("ADD",m("MULTIPLY",ring_,.75),m("ADD",m("MULTIPLY",ins,.42),m("MULTIPLY",m("SUBTRACT",n,.50),1.9)))
    else:
        y1=m("SUBTRACT",Y,.15); cl=m("ADD",m("POWER",m("DIVIDE",m("ABSOLUTE",xm),.62),2.),m("POWER",m("DIVIDE",m("ABSOLUTE",y1),.42),2.)); lim=m("MINIMUM",1.,m("MULTIPLY",cl,.55)); mk=m("MULTIPLY",lim,m("ADD",.62,m("MULTIPLY",m("SUBTRACT",n,.45),2.2)))
    f=N.new("ShaderNodeMath"); f.operation="MULTIPLY"; f.use_clamp=True; L.new(mk,f.inputs[0]); L.new(v.outputs[0],f.inputs[1]); f=f.outputs[0]
    mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; L.new(f,mx.inputs["Factor"]); L.new(b.inputs["Base Color"].links[0].from_socket,mx.inputs[6]); mx.inputs[7].default_value=(.050,.036,.026,1) if not deck else (.13,.105,.080,1); L.new(mx.outputs[2],b.inputs["Base Color"])
    for nm,k in(("Metallic",.10 if not deck else .45),("Roughness",.86 if not deck else .60)): z=N.new("ShaderNodeMix"); L.new(f,z.inputs["Factor"]); z.inputs[2].default_value=b.inputs[nm].default_value; z.inputs[3].default_value=k; L.new(z.outputs[0],b.inputs[nm])
_sucia(MIL,True); _sucia(CHA,False)
_N,_L=_n(MIL); _b=_N["Principled BSDF"]; _g=_N.new("ShaderNodeNewGeometry"); _sx=_N.new("ShaderNodeSeparateXYZ"); _L.new(_g.outputs["Position"],_sx.inputs[0]); _lt=_N.new("ShaderNodeMath"); _lt.operation="GREATER_THAN"; _L.new(_sx.outputs[0],_lt.inputs[0]); _lt.inputs[1].default_value=99.; _m=_N.new("ShaderNodeMix"); _m.data_type="RGBA"; _L.new(_lt.outputs[0],_m.inputs["Factor"]); _L.new(_b.inputs["Base Color"].links[0].from_socket,_m.inputs[6]); _m.inputs[7].default_value=(.12,.108,.094,1); _L.new(_m.outputs[2],_b.inputs["Base Color"])
def _poly(P,z0,z1,mi,n=0):
    """prisma a partir de un polígono"""
    c=list(P.exterior.coords)[:-1]; c=c if P.exterior.is_ccw else c[::-1]; k=len(c); V=[(x,y,z) for z in(z0,z1) for x,y in c]; F=[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]; o=mesh("po",V,F,None,False); [o.data.materials.append(m) for m in SLOT]; o.data.polygons.foreach_set("material_index",[mi]*len(F)); return o
def _cil(r1,r2,z0,z1,x,y,mi=1,v=64):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=z1-z0,location=(x,y,(z0+z1)/2)); o=bpy.context.object; [o.data.materials.append(m) for m in SLOT]; o.data.polygons.foreach_set("material_index",[mi]*len(o.data.polygons)); return o
# contorno de la cámara: abraza las dos válvulas y la bujía
_K=unary_union([Point(x,.15).buffer(r_+.13,64) for x,r_ in VX]+[Point(.10,1.16).buffer(.36,48)]).buffer(.75,48).buffer(-.75,48)
def _aro(P,n=150):
    q=[]
    for i in range(n):
        a=2*math.pi*i/n; p=P.exterior.intersection(LineString([(0,.25),(6*math.cos(a),.25+6*math.sin(a))])); p=p if p.geom_type=="Point" else p.geoms[0]; q.append((p.x,p.y))
    return q
def _camara(cx):
    pr=[(.30,.06),(.27,0.),(.17,-.07),(.09,-.17),(.04,-.28),(.0,-.37),(-.05,FLO)]; R_=[_aro(_K.buffer(d,32)) for d,_ in pr]; n=150; V=[(cx+x,y,z) for (d,z),q in zip(pr,R_) for x,y in q]; F=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(len(pr)-1) for i in range(n)]+[tuple(range(n)),tuple((len(pr)-1)*n+i for i in range(n-1,-1,-1))]
    o=mesh("cam",V,F,None,False); [o.data.materials.append(m) for m in SLOT]; o.data.polygons.foreach_set("material_index",[3]*len(F)); return o
_PER=[(cx+2.5,s_*2.62) for cx in(-10.,)+CXS for s_ in(-1,1)]
_cont=unary_union([sbox(-7.9,-3.05,12.9,3.15)]+[Point(x,y).buffer(.80,24) for x,y in _PER]+[sbox(cx-1.35,-3.35,cx+1.35,0) for cx in CXS]).buffer(.25,8).buffer(-.45,8).buffer(.20,8)
CUL=_poly(_cont,-2.2,0,1); own(CUL)
for q in CUL.data.polygons: q.material_index=0 if q.normal.z>.9 else 1
_cut=[]; _sl=lambda x,y,l,w,a:affinity.translate(affinity.rotate(LineString([(-l/2,0),(l/2,0)]).buffer(w,10),a,origin=(0,0)),x,y); _tr=lambda x,y,s_,a:affinity.translate(affinity.rotate(Polygon([(-s_,-s_*.7),(s_,-s_*.6),(.1*s_,s_)]).buffer(.07,6),a,origin=(0,0)),x,y)
for cx in CXS:
    _cut.append(_camara(cx))
    for x,r_ in VX: _cut+=[_cil(r_,r_,-.86,FLO+.1,cx+x,.15,1,72),_cil(r_*.80,r_*.84,-2.05,-.80,cx+x,.15,4,56)]
    _cut.append(_cil(.19,.19,-1.6,FLO+.1,cx+.10,1.16,2,32))
    for P in(_sl(cx-1.25,2.62,.55,.11,14),_sl(cx+.05,2.78,.35,.12,0),_sl(cx+1.30,2.60,.50,.11,-16),_sl(cx-1.35,-2.52,.42,.12,-20),_sl(cx+.0,-2.72,.62,.10,0),_sl(cx+1.32,-2.52,.42,.12,20),_tr(cx+2.42,1.35,.23,8),_tr(cx+2.55,-1.25,.24,186)): _cut.append(_poly(P,-1.4,.08,2))
    for x,y,q_ in((2.02,2.05,.075),(-2.08,-1.98,.085),(2.50,.12,.10),(.72,-2.42,.055),(-.62,2.40,.06)): _cut.append(_cil(q_,q_,-1.2,.08,cx+x,y,2,24))
    e=_cil(.50,.50,-3.9,-2.5,0,0,4,48); e.rotation_euler=(R(90),0,0); e.scale=(1.35,.82,1); e.location=(cx,-3.0,-1.18); _cut.append(e)
for x,y in _PER: _cut.append(_cil(.26,.26,-2.4,.1,x,y,2,40)); _cut.append(_cil(.33,.26,-.07,.005,x,y,0,40)) if 0 else None
bpy.context.view_layer.update()
for c in _cut:
    m=CUL.modifiers.new("b","BOOLEAN"); m.object=c; m.operation="DIFFERENCE"; m.solver="EXACT"; bpy.context.view_layer.objects.active=CUL; bpy.ops.object.modifier_apply(modifier=m.name); bpy.data.objects.remove(c)
DET=[]
for cx in CXS:
    for x,r_ in VX: g_=lathe("gui",[(.085,-1.40),(.17,-1.40),(.19,-1.45),(.19,-2.05),(.085,-2.05)],BRO,None,n=32); g_.location=(cx+x,.15,0); DET.append(g_)
    for sx in(-1,1):
        DET.append(cyl(.115,1.05,(cx+sx*1.05,-3.75,-1.18),ESP,(R(90),0,0),None,.02,20)); DET.append(cyl(.21,.10,(cx+sx*1.05,-3.37,-1.18),CAS,(R(90),0,0),None,.02,28))
    DET.append(bx(cx+2.5,-3.12,-1.75,.16,.34,.85,CAS,.05)); DET.append(cyl(.24,.16,(cx+2.5,-3.12,-.95),ACE,(R(90),0,0),None,.03,30))
RAN=_cil(.17,.17,-.31,.31,.03,.15,3,40); RAN.rotation_euler=(0,R(90),0); RAN.location=(.03,.15,FLO+.03); RAN.hide_render=True; RAN.hide_viewport=False; RAN.display_type="WIRE"
GM=CUL.modifiers.new("g","BOOLEAN"); GM.object=RAN; GM.solver="EXACT"; _e=CUL.modifiers.new("e","EDGE_SPLIT"); _e.split_angle=R(30); [setattr(q,"use_smooth",True) for q in CUL.data.polygons]
def ran(g):
    """ranura abierta de izquierda a derecha, g 0-1"""
    GM.show_render=GM.show_viewport=g>.02; RAN.scale=(1,1,max(.03,g)); RAN.location.x=.03-.31*(1-g)
ASI=[lathe("asi",ring(r-.13,r+.005,-.30,.035,.03),ACE,None,n=80) for x,r in VX for _ in(0,)]
for o,(x,r) in zip(ASI,VX): o.location=(x,.15,FLO)
ASO=[]
for cx in(-5.,5.,10.):
    for x,r in VX: o=lathe("aso",ring(r-.13,r+.005,-.30,.035,.03),ACE,None,n=60); o.location=(cx+x,.15,FLO); ASO.append(o)
_zg=[(-.36,.0),(-.30,.035),(-.25,.01),(-.19,-.03),(-.13,-.005),(-.08,.04),(-.02,.055),(.04,.02),(.09,-.02),(.15,-.035),(.20,.005),(.26,.03),(.31,.01),(.37,-.025),(.46,-.01)]
_zg=[((x-.05)*.60+.03,y*.62) for x,y in _zg]
GR2=own(mesh("gr20",[(x,.15+y+s*(.0115+.0065*math.sin(i*2.3)),FLO+.004) for i,(x,y) in enumerate(_zg) for s in(-1,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(_zg)-1)],NEG))
HO=heatmat("ho20",(.70,.71,.73),1,.22,1.05,.04,24); CO2=_cordon(HO,.60,.22,.13); CO2.data.attributes.new("heat","FLOAT","POINT"); CO2.rotation_euler=(0,0,R(-90)); CO2.location=(.03,.15,FLO-.02); _c2=gco(CO2.data).copy()
def bead2(g,hot=1.):
    c=_c2.copy(); y1=-.30+.60*g; d=y1-c[:,1]; c[:,1]=np.minimum(c[:,1],y1); r=np.clip((d+.02)/.12,0,1)**.5; c[:,0]*=r; c[:,2]*=r; sco(CO2.data,c); sa(CO2.data,"heat",hot*np.clip(np.exp(-np.clip(d-.10,0,9)/.20),0,1)*.95); show(CO2)
def _cul(asi=True,grie=False,otros=True,g=0.,suc=0.):
    place(None); sala(); BANCO.location=(0,0,-2.45); BANCO.scale=(2,1.6,1); show(CUL,*DET); [setattr(v.outputs[0],'default_value',suc) for v in SUC]; ran(g); [show(o) for o in(ASO if otros else [])]; [show(o) for o in(ASI if asi else [])]; show(GR2) if grie else None; _lt.inputs[1].default_value=99.; INFO["rate"]=0
def rc_culata(t,T):
    """culata de aluminio boca arriba: la cámara entra hasta la grieta entre los dos asientos de válvula"""
    k=ss(t,0,3.6); _cul(True,True,suc=1.); luz(1.5,1.4,1.8); camset((lerp(-2.6,-.5,k),lerp(-10.4,-4.1,k),lerp(8.6,5.0,k)),(lerp(.0,.05,k),lerp(-.6,.10,k),FLO),lerp(48,62,k),9,(0.05,.12,FLO))
FRE2=emp("fre20"); FR2G=[lathe("bur",[(.002,0)]+[(.17*math.sin(a),.17*(1-math.cos(a))) for a in np.linspace(.2,1.57,10)]+[(.17,.52),(.10,.60),(.06,.64),(.06,3.4),(.002,3.4)],mat("bur20",(.42,.42,.44),1,.28),FRE2,n=40)]
for i in range(12): o=bx(.165*math.cos(i*R(30)),.165*math.sin(i*R(30)),.34,.030,.030,.42,ACE,.0,par=FRE2); o.rotation_euler=(R(18),0,i*R(30)); FR2G.append(o)
FR2G.append(lathe("man",[(.002,2.2),(.30,2.2),(.36,2.4),(.36,6.),(.002,6.)],BLK,FRE2)); VIR=[bx(0,0,0,.07,.028,.010,HO,0) for i in range(34)]; _v=random.Random(20); VID=[(_v.uniform(0,1),_v.uniform(-1.,1.),_v.uniform(-1.9,-.3),_v.uniform(1.0,2.6),_v.uniform(-20,20)) for _ in VIR]
def rc_abre(t,T):
    """la fresa de carburo abre la grieta de izquierda a derecha (0,2-3,2 s), con los asientos ya fuera"""
    u=clamp((t-.2)/3.0); _cul(False,u<.98,True,u,.35); luz(1.5,1.4,1.7); k=CX(t); x=lerp(-.28,.34,u); show(*FR2G); FRE2.location=(x,.15+.02*math.sin(T*9),FLO-.15+(.6*ss(t,3.3,3.9))); FRE2.rotation_euler=(R(-14),R(20),T*41)
    FRE2.rotation_mode="XYZ"; q=qdir(Vector((.36,-.30,1)).normalized()); FRE2.rotation_mode="QUATERNION"; from mathutils import Quaternion as Qt; FRE2.rotation_quaternion=q@Qt((0,0,1),T*41)
    for o,(p,vx,vy,vz,w) in zip(VIR,VID):
        a=(t*1.7+p)%1; o.hide_render=not(.25<t<3.25); d=a*.75; o.location=(x+vx*d,.15+vy*d,FLO+.05+vz*d-3.2*d*d); o.rotation_euler=(w*d,w*d*1.3,w)
    c=[(gx,gy) for gx,gy in _zg]; camset((lerp(-2.6,-1.6,k),lerp(-4.6,-4.1,k),lerp(4.6,4.1,k)),(.06,.12,FLO+.10),lerp(62,68,k),7,(x,.05,FLO))
ACEI=mat("oil20",(.045,.018,.004),0,.06,coat=1.); OIL=[]
for i in range(34):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12); o=own(bpy.context.object); o.data.materials.append(ACEI); [setattr(q,"use_smooth",True) for q in o.data.polygons]; z=FLO+.004
    while 1:
        x,y=_v.uniform(-.8,.85),_v.uniform(-1.1,1.4)
        if all(math.hypot(x-vx,y-.15)>r+.06 for vx,r in VX) and math.hypot(x-.10,y-1.16)>.26 and abs(y-.15)>.21 and _K.buffer(-.10).contains(Point(x,y)): break
    o["d"]=(x,y,z,_v.uniform(.035,.085),_v.uniform(.2,2.4)); OIL.append(o)
def rc_aceite(t,T):
    """al calentar, el aluminio fundido suda aceite por los poros: gotas marrones que crecen (0,2-3,4 s) junto a la ranura"""
    _cul(False,False,True,1.,.15); luz(1.5,1.4,1.7); k=CX(t)
    for o in OIL: x,y,z,r,t0=o["d"]; q=clamp((t-t0)/1.2); o.hide_render=q<=0; e=r*eo(q); o.location=(x,y,z); o.scale=(e*1.1,e,e*.55)
    camset((lerp(-1.2,.6,k),lerp(-4.6,-4.0,k),lerp(4.6,4.0,k)),(.06,.10,FLO),lerp(56,63,k),8,(0,0,FLO))
RES=mat("res20",(.1,.02,.0),0,.6,emit=(1,.10,.008),es=1.5); LAD=mat("lad20",(.30,.19,.13),0,.92,bump=.5,scale=9,var=.25); HOR=[cyl(.13,20,(0,5.6,z),RES,(0,R(90),0)) for z in(.6,2.0,3.4)]+[bx(0,6.6,2,24,.5,12,LAD,0),bx(0,1,5.6,24,13,.4,LAD,0),bx(-9.2,1,2,.4,13,12,LAD,0),bx(9.2,1,2,.4,13,12,LAD,0),bx(0,0,-2.6,24,13,.3,LAD,0)]
def rc_horno(t,T):
    """la culata entera se precalienta en un horno con resistencias al rojo"""
    _cul(False,False,False,1.); BANCO.hide_render=True; FONDO.hide_render=True; show(*HOR); k=CX(t); p=.93+.07*math.sin(T*3); aim(key,(-4,-7,5),(0,0,0)); key.data.color=(1,.50,.22); key.data.energy=1300*p; aim(fill,(6,-8,4),(0,0,0)); fill.data.color=(1,.60,.35); fill.data.energy=500; aim(rim,(0,5.0,3.2),(0,0,0)); rim.data.color=(1,.33,.08); rim.data.energy=2600*p
    camset((lerp(-4.0,-2.4,k),lerp(-14.0,-12.6,k),lerp(6.4,5.6,k)),(0,.6,.3),lerp(46,49,k),9,(0,-1.5,0))
def rc_tigalu(t,T):
    """tig en alterna: el arco rellena la ranura de izquierda a derecha con varilla a toques (0,1-3,5 s) y queda el cordón"""
    u=clamp((t-.1)/3.4); _cul(False,False,True,1.); k=CX(t); bead2(max(.05,u)); on=t<3.55; x=-.26+.56*u; up=2.2*ss(t,3.55,4.0)
    TG.pose((x+.02,.13,FLO+.30+up),0,1. if on else .3); TG.r.scale=(.40,)*3; TG.r.rotation_mode="QUATERNION"; TG.r.rotation_quaternion=qdir(Vector((-.30,-.16,1)).normalized())
    if on:
        o=ARC["T"]; o.hide_render=False; o.rotation_mode="QUATERNION"; o.rotation_quaternion=qdir(Vector((-.2,-.1,1)).normalized()); o.location=(x+.02,.13,FLO+.22); o.scale=(.42,.42,.20); LP["T"].location=(x+.05,-.10,FLO+.42); LP["T"].data.energy=62*(.92+.12*nz(T*17,5)); INFO["arcs"]={"T":[x+.02,.13,FLO+.22,.55]}
        ph=(T/.55)%1; b=.5-.5*math.cos(2*math.pi*ph); FR.location=(x+.17+.13*(1-b),.12,FLO+.15+.04*(1-b)); FR.scale=(.55,.55,1); FR.rotation_mode="QUATERNION"; FR.rotation_quaternion=qdir(Vector((.90,-.30,.42)).normalized()); FR.hide_render=False; heatz(FR,lambda z:np.exp(-z/.12)*(.3+.4*b))
    luz(.75,.8,1.2); camset((lerp(-1.5,-.5,k),lerp(-5.0,-4.5,k),lerp(4.2,3.8,k)),(.05,.10,FLO+.18),lerp(63,68,k),6,(x,.0,FLO))
REG=emp("reg20"); REGG=[bx(0,0,.62,15.0,.30,1.24,mat('reg20',(.42,.43,.45),.55,.42,bump=.05,scale=12,stretch=(1,14,14),var=.08),.03,par=REG)]+[bx(-7+.25*i,-.155,1.24-(.16 if i%4 else .28)/1,.030,.012,.30 if i%4 else .52,INK,0,par=REG) for i in range(57)]; LUM=bx(0,4.6,.1,40,.1,1.6,mat("lum20",(0,0,0),0,1,emit=(1,.93,.78),es=7.),0)
def rc_regla(t,T):
    """regla de acero sobre la cara de la culata: cojea y deja ver la luz por debajo, primero por un lado y luego por el otro"""
    _cul(True,False,True,0.); bead2(1.,0.); show(*REGG,LUM); k=CX(t); a=math.sin((t-.3)*2*math.pi/2.2); a=max(-1,min(1,a*1.7)); REG.location=(0,-2.0,.004+3.3*abs(math.sin(R(1.9*a)))); REG.rotation_euler=(0,R(1.9*a),0); luz(.9,.9,1.2); camset((lerp(-.8,.8,k),lerp(-15.0,-14.2,k),lerp(.03,.02,k)),(0,0,.30),lerp(56,59,k),9,(0,-2,.2))
PLA=emp("pla20"); PLAG=[lathe("pla",[(.002,.10),(3.1,.10),(3.55,.35),(3.60,1.0),(3.2,1.35),(1.5,1.6),(1.3,3.4),(.002,3.4)],mat("pl20",(.10,.11,.13),.6,.38,coat=.3),PLA,n=90)]
for i in range(9): o=bx(3.42*math.cos(i*R(40)),3.42*math.sin(i*R(40)),.24,.30,.42,.46,mat("ins20",(.85,.60,.16),1,.25) if not i else PLAG[1].data.materials[0],.03,par=PLA); o.rotation_euler=(0,0,i*R(40)); PLAG.append(o)
def rc_fresa(t,T):
    """el plato de fresar pasa por la cara (0-3,4 s) y la deja plana y brillante"""
    _cul(True,False,True,0.); bead2(1.,0.); k=CX(t); x=lerp(-7.6,8.6,clamp(t/3.5)); _lt.inputs[1].default_value=x+.6; show(*PLAG); PLA.location=(x,0,0); PLA.rotation_euler=(0,0,T*17); luz(1.5,1.3,2.0)
    for o,(p,vx,vy,vz,w) in zip(VIR,VID): a=(t*1.9+p)%1; o.hide_render=t>3.4; d=a*.9; an=p*6.28; o.scale=(2.2,2.2,2.2); o.location=(x+3.5*math.cos(an)+vx*2.2*d,3.5*math.sin(an)*.9-abs(vy)*2*d,.1+vz*1.4*d-3.4*d*d); o.rotation_euler=(w*d,w*d*1.3,w)
    camset((lerp(-6.0,-3.6,k),lerp(-13.4,-12.4,k),lerp(8.6,8.2,k)),(0,-.1,0),lerp(44,47,k),9,(0,-2,0))
AGU=mat("agu20",(.02,.10,.12),0,1); AGU=bx(0,0,5.0,60,60,.02,AGU,0); BUR=[]
for i in range(64):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12); o=own(bpy.context.object); o.data.materials.append(GOT[0].data.materials[0]); [setattr(q,"use_smooth",True) for q in o.data.polygons]; o["d"]=(_v.uniform(0,1),_v.uniform(.045,.12),_v.uniform(0,6.28),_v.uniform(-.22,.26)); BUR.append(o)
TEA=bx(0,16,0,80,.2,60,mat("tea20",(0,0,0),0,1,emit=(.02,.20,.26),es=1.1),0)
_pl=_cont.buffer(-.10); PLC=[]
_ph=[_K.buffer(.42,32)]; _pp=_poly(_pl,.0,.30,0); _pp.data.materials.clear(); _pp.data.materials.append(mat("plc20",(.36,.37,.39),1,.36,bump=.05,scale=8,var=.12)); _pp.data.polygons.foreach_set("material_index",[0]*len(_pp.data.polygons))
for cx in CXS:
    _c=_poly(affinity.translate(_K.buffer(.42,32).simplify(.004),cx,0),-.2,.6,0); _m2=_pp.modifiers.new("b","BOOLEAN"); _m2.object=_c; _m2.solver="EXACT"; bpy.context.view_layer.objects.active=_pp; bpy.ops.object.modifier_apply(modifier=_m2.name); bpy.data.objects.remove(_c)
own(_pp); _w=_pp.modifiers.new("v","BEVEL"); _w.width=.03; _w.segments=2; _w.limit_method="ANGLE"; PLC.append(_pp); PLC.append(cyl(.22,.12,(.10,1.16,FLO+.03),ESP,(0,0,0),None,.03,6)); GOMA=mat("goma20",(.35,.03,.02),0,.55)
for x,y in _PER: PLC+=[cyl(.40,.05,(x,y,.325),ACE,(0,0,0),None,.01,36),cyl(.29,.24,(x,y,.46),ESP,(0,0,0),None,.03,6)]
PLC+=[cyl(.24,.35,(-2.5,1.35,.46),BRO,(0,0,0),None,.03,6),cyl(.16,.5,(-2.5,1.35,.80),BRO,(0,0,0),None,.02,24)]; _cv=bpy.data.curves.new("mg","CURVE"); _cv.dimensions="3D"; _cv.bevel_depth=.17; _cv.bevel_resolution=8; _sp=_cv.splines.new("BEZIER"); _sp.bezier_points.add(2)
for _p,_co in zip(_sp.bezier_points,((-2.5,1.35,1.0),(-3.1,2.4,3.0),(-3.4,3.2,9.0))): _p.co=_co; _p.handle_left_type=_p.handle_right_type="AUTO"
_mg=own(bpy.data.objects.new("mg",_cv)); S.collection.objects.link(_mg); _cv.materials.append(GOMA); PLC.append(_mg)
def rc_burb(t,T):
    """prueba de presión bajo el agua: sale un hilo de burbujas por donde sigue la grieta"""
    _cul(True,True,True,0.); show(TEA,*PLC); BANCO.hide_render=True; FONDO.hide_render=True; k=CX(t); aim(key,(-3,-5,10),(0,0,0)); key.data.energy=2600; key.data.color=(.55,.90,1); aim(fill,(7,-8,3),(0,0,0)); fill.data.energy=900; fill.data.color=(.25,.75,.85); aim(rim,(5,7,6),(0,0,0)); rim.data.energy=2000; rim.data.color=(.5,.95,1)
    for o,(p,r,a,x) in zip(BUR,[tuple(o["d"]) for o in BUR]): q=((t/1.9+p)%1); z=q**2.3*5.4; o.hide_render=False; e=r*(.70+.6*q); o.scale=(e*1.12,e*1.12,e*.88); o.location=(.05+x*(1-.4*q)+.30*q*q*math.sin(a+T*4),.15+.30*q*q*math.cos(a*1.7+T*3),FLO+.05+z)
    camset((lerp(-1.8,-.8,k),lerp(-9.0,-8.4,k),lerp(6.0,5.6,k)),(-.1,.1,.75),lerp(50,54,k),8,(0,0,.2))
def rc_lista(t,T):
    """culata terminada: cara fresada, asientos nuevos y el cordón rebajado a ras; la cámara gira despacio"""
    _cul(True,False,True,0.); k=CX(t); luz(1.6,1.5,2.2); camset((lerp(-3.4,2.0,k),lerp(-8.6,-8.0,k),lerp(7.6,7.2,k)),(0,-.05,-.2),lerp(50,53,k),9,(0,-.2,FLO))
C={k:v for k,v in globals().items() if k in('rc_culata', 'rc_abre', 'rc_aceite', 'rc_horno', 'rc_tigalu', 'rc_regla', 'rc_fresa', 'rc_burb', 'rc_lista')}; FAST={}
_rh20=hideall
def hideall(): _rh20(); TG.r.scale=(1,1,1); FR.scale=(1,1,1); AGU.hide_render=True; INFO.pop("humo",None); INFO.pop("arcs",None)
def need(c): return [f for f in range(N) if f%2==0 or f==N-1 or c in("rc_burb","rc_fresa","rc_abre","rc_tigalu")]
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
