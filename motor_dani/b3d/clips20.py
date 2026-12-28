"""Vigésima tanda (28/12/2026): reparar una culata de aluminio. bl/bin/python clips20.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips19.py").read().split("C={k:v for k,v in globals()")[0])
# ---------- culata
MIL=mat("mil20",(.50,.51,.53),1,.30,bump=.05,scale=7,stretch=(14,1,14),var=.10); CAS=mat("cas20",(.30,.305,.32),.75,.62,bump=.55,scale=34,var=.18); ACE=mat("ace20",(.60,.60,.62),1,.20,bump=.03,scale=20); NEGR=mat("neg20",(.012,.012,.013),.2,.85)
_N,_L=_n(MIL); _b=_N["Principled BSDF"]; _g=_N.new("ShaderNodeNewGeometry"); _sx=_N.new("ShaderNodeSeparateXYZ"); _L.new(_g.outputs["Position"],_sx.inputs[0]); _lt=_N.new("ShaderNodeMath"); _lt.operation="GREATER_THAN"; _L.new(_sx.outputs[0],_lt.inputs[0]); _lt.inputs[1].default_value=99.; _m=_N.new("ShaderNodeMix"); _m.data_type="RGBA"; _L.new(_lt.outputs[0],_m.inputs["Factor"]); _L.new(_b.inputs["Base Color"].links[0].from_socket,_m.inputs[6]); _m.inputs[7].default_value=(.10,.092,.082,1); _L.new(_m.outputs[2],_b.inputs["Base Color"]); _r=_N.new("ShaderNodeMix"); _L.new(_lt.outputs[0],_r.inputs["Factor"]); _r.inputs[2].default_value=.24; _r.inputs[3].default_value=.62; _L.new(_r.outputs[0],_b.inputs["Roughness"])
def _cil(r1,r2,z0,z1,x,y,mi=1,v=64):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=z1-z0,location=(x,y,(z0+z1)/2)); o=bpy.context.object; [o.data.materials.append(m) for m in(MIL,CAS,NEGR)]; o.data.polygons.foreach_set("material_index",[mi]*len(o.data.polygons)); return o
FLO=-.42; VX=((-1.15,.80),(1.13,.68)); CUL=bx(0,0,-1.1,16,6.8,2.2,MIL,0); [CUL.data.materials.append(m) for m in(CAS,NEGR)]
for q in CUL.data.polygons: q.material_index=0 if q.normal.z>.9 else 1
_cut=[]
for cx in(-5.0,0,5.0):
    _cut.append(_cil(2.02,2.22,FLO,.05,cx,0,1,96)); _cut+=[_cil(r,r,-1.9,FLO+.1,cx+x,.15,1,72) for x,r in VX]; _cut.append(_cil(.20,.20,-1.6,FLO+.1,cx+.12,1.32,2,32))
    for sx in(-1,1):
        for sy in(-1,1): _cut.append(_cil(.27,.27,-2.0,.1,cx+sx*2.5,sy*2.55,2,40)) if sx>0 or cx<-4 else None; _cut.append(_cil(.21,.21,-1.6,.1,cx+sx*.95,sy*2.72,2,32))
for c in _cut:
    m=CUL.modifiers.new("b","BOOLEAN"); m.object=c; m.operation="DIFFERENCE"; m.solver="EXACT"; bpy.context.view_layer.objects.active=CUL; bpy.ops.object.modifier_apply(modifier=m.name); bpy.data.objects.remove(c)
RAN=_cil(.20,.20,-.55,.55,.05,.15,0,40); RAN.rotation_euler=(0,R(90),0); RAN.location=(.05,.15,FLO+.03); RAN.hide_render=True; RAN.hide_viewport=False; RAN.display_type="WIRE"
GM=CUL.modifiers.new("g","BOOLEAN"); GM.object=RAN; GM.solver="EXACT"; _e=CUL.modifiers.new("e","EDGE_SPLIT"); _e.split_angle=R(30); [setattr(q,"use_smooth",True) for q in CUL.data.polygons]
def ran(g):
    """ranura abierta de izquierda a derecha, g 0-1"""
    GM.show_render=GM.show_viewport=g>.02; RAN.scale=(1,1,max(.03,g)); RAN.location.x=.05-.55*(1-g)
ASI=[lathe("asi",ring(r-.13,r+.005,-.30,.035,.03),ACE,None,n=80) for x,r in VX for _ in(0,)]
for o,(x,r) in zip(ASI,VX): o.location=(x,.15,FLO)
ASO=[]
for cx in(-5.,5.):
    for x,r in VX: o=lathe("aso",ring(r-.13,r+.005,-.30,.035,.03),ACE,None,n=60); o.location=(cx+x,.15,FLO); ASO.append(o)
_zg=[(-.36,.0),(-.30,.035),(-.25,.01),(-.19,-.03),(-.13,-.005),(-.08,.04),(-.02,.055),(.04,.02),(.09,-.02),(.15,-.035),(.20,.005),(.26,.03),(.31,.01),(.37,-.025),(.46,-.01)]
GR2=own(mesh("gr20",[(x,.15+y+s*(.017+.012*math.sin(i*2.3)),FLO+.004) for i,(x,y) in enumerate(_zg) for s in(-1,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(_zg)-1)],NEG))
HO=heatmat("ho20",(.70,.71,.73),1,.22,1.05,.04,24); CO2=_cordon(HO,1.02,.25,.17); CO2.data.attributes.new("heat","FLOAT","POINT"); CO2.rotation_euler=(0,0,R(-90)); CO2.location=(.05,.15,FLO-.03); _c2=gco(CO2.data).copy()
def bead2(g,hot=1.):
    c=_c2.copy(); y1=-.51+1.02*g; d=y1-c[:,1]; c[:,1]=np.minimum(c[:,1],y1); r=np.clip((d+.02)/.12,0,1)**.5; c[:,0]*=r; c[:,2]*=r; sco(CO2.data,c); sa(CO2.data,"heat",hot*np.clip(np.exp(-np.clip(d-.10,0,9)/.20),0,1)*.95); show(CO2)
def _cul(asi=True,grie=False,otros=True,g=0.):
    place(None); sala(); BANCO.location=(0,0,-2.45); BANCO.scale=(2,1.6,1); show(CUL); ran(g); [show(o) for o in(ASO if otros else [])]; [show(o) for o in(ASI if asi else [])]; show(GR2) if grie else None; _lt.inputs[1].default_value=99.; INFO["rate"]=0
def r_culata(t,T):
    """culata de aluminio boca arriba: la cámara entra hasta la grieta entre los dos asientos de válvula"""
    k=ss(t,0,3.6); _cul(True,True); luz(1.5,1.4,1.8); camset((lerp(-1.6,-.5,k),lerp(-8.6,-4.3,k),lerp(9.6,5.6,k)),(lerp(.0,.05,k),lerp(-.1,.12,k),FLO),lerp(50,60,k),9,(0.05,.12,FLO))
FRE2=emp("fre20"); FR2G=[lathe("bur",[(.002,0)]+[(.17*math.sin(a),.17*(1-math.cos(a))) for a in np.linspace(.2,1.57,10)]+[(.17,.52),(.10,.60),(.06,.64),(.06,3.4),(.002,3.4)],mat("bur20",(.42,.42,.44),1,.28),FRE2,n=40)]
for i in range(12): o=bx(.165*math.cos(i*R(30)),.165*math.sin(i*R(30)),.34,.030,.030,.42,ACE,.0,par=FRE2); o.rotation_euler=(R(18),0,i*R(30)); FR2G.append(o)
FR2G.append(lathe("man",[(.002,2.2),(.30,2.2),(.36,2.4),(.36,6.),(.002,6.)],BLK,FRE2)); VIR=[bx(0,0,0,.07,.028,.010,HO,0) for i in range(34)]; _v=random.Random(20); VID=[(_v.uniform(0,1),_v.uniform(-1.,1.),_v.uniform(-1.9,-.3),_v.uniform(1.0,2.6),_v.uniform(-20,20)) for _ in VIR]
def r_abre(t,T):
    """la fresa de carburo abre la grieta de izquierda a derecha (0,2-3,2 s), con los asientos ya fuera"""
    u=clamp((t-.2)/3.0); _cul(False,u<.98,True,u); luz(1.5,1.4,1.7); k=CX(t); x=lerp(-.48,.60,u); show(*FR2G); FRE2.location=(x,.15+.02*math.sin(T*9),FLO-.15+(.6*ss(t,3.3,3.9))); FRE2.rotation_euler=(R(-14),R(20),T*41)
    FRE2.rotation_mode="XYZ"; q=qdir(Vector((.36,-.30,1)).normalized()); FRE2.rotation_mode="QUATERNION"; from mathutils import Quaternion as Qt; FRE2.rotation_quaternion=q@Qt((0,0,1),T*41)
    for o,(p,vx,vy,vz,w) in zip(VIR,VID):
        a=(t*1.7+p)%1; o.hide_render=not(.25<t<3.25); d=a*.75; o.location=(x+vx*d,.15+vy*d,FLO+.05+vz*d-3.2*d*d); o.rotation_euler=(w*d,w*d*1.3,w)
    c=[(gx,gy) for gx,gy in _zg]; camset((lerp(-2.6,-1.6,k),lerp(-4.6,-4.1,k),lerp(4.6,4.1,k)),(.10,.12,FLO+.15),lerp(56,62,k),7,(x,.05,FLO))
ACEI=mat("oil20",(.045,.018,.004),0,.06,coat=1.); OIL=[]
for i in range(34):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12); o=own(bpy.context.object); o.data.materials.append(ACEI); [setattr(q,"use_smooth",True) for q in o.data.polygons]; z=FLO+.004
    while 1:
        x,y=_v.uniform(-.75,.85),_v.uniform(-1.25,.98)
        if all(math.hypot(x-vx,y-.15)>r+.06 for vx,r in VX) and math.hypot(x-.12,y-1.32)>.28 and abs(y-.15)>.24: break
    o["d"]=(x,y,z,_v.uniform(.035,.085),_v.uniform(.2,2.4)); OIL.append(o)
def r_aceite(t,T):
    """al calentar, el aluminio fundido suda aceite por los poros: gotas marrones que crecen (0,2-3,4 s) junto a la ranura"""
    _cul(False,False,True,1.); luz(1.5,1.4,1.7); k=CX(t)
    for o in OIL: x,y,z,r,t0=o["d"]; q=clamp((t-t0)/1.2); o.hide_render=q<=0; e=r*eo(q); o.location=(x,y,z); o.scale=(e*1.1,e,e*.55)
    camset((lerp(-1.2,.6,k),lerp(-4.6,-4.0,k),lerp(4.6,4.0,k)),(.06,.10,FLO),lerp(56,63,k),8,(0,0,FLO))
RES=mat("res20",(.1,.02,.0),0,.6,emit=(1,.20,.03),es=3.2); LAD=mat("lad20",(.30,.19,.13),0,.92,bump=.5,scale=9,var=.25); HOR=[cyl(.13,20,(0,5.6,z),RES,(0,R(90),0)) for z in(.6,2.0,3.4)]+[bx(0,6.6,2,24,.5,12,LAD,0),bx(0,1,5.6,24,13,.4,LAD,0),bx(-9.2,1,2,.4,13,12,LAD,0),bx(9.2,1,2,.4,13,12,LAD,0),bx(0,0,-2.6,24,13,.3,LAD,0)]
def r_horno(t,T):
    """la culata entera se precalienta en un horno con resistencias al rojo"""
    _cul(False,False,False,1.); BANCO.hide_render=True; FONDO.hide_render=True; show(*HOR); k=CX(t); p=.93+.07*math.sin(T*3); aim(key,(-4,-7,5),(0,0,0)); key.data.color=(1,.50,.22); key.data.energy=1300*p; aim(fill,(6,-8,4),(0,0,0)); fill.data.color=(1,.60,.35); fill.data.energy=500; aim(rim,(0,5.0,3.2),(0,0,0)); rim.data.color=(1,.33,.08); rim.data.energy=2600*p
    camset((lerp(-4.0,-2.4,k),lerp(-14.0,-12.6,k),lerp(6.4,5.6,k)),(0,.6,.3),lerp(46,49,k),9,(0,-1.5,0))
def r_tigalu(t,T):
    """tig en alterna: el arco rellena la ranura de izquierda a derecha con varilla a toques (0,1-3,5 s) y queda el cordón"""
    u=clamp((t-.1)/3.4); _cul(False,False,True,1.); k=CX(t); bead2(max(.05,u)); on=t<3.55; x=-.46+1.02*u; up=2.2*ss(t,3.55,4.0)
    TG.pose((x+.02,.13,FLO+.30+up),0,1. if on else .3); TG.r.scale=(.40,)*3; TG.r.rotation_mode="QUATERNION"; TG.r.rotation_quaternion=qdir(Vector((-.30,-.16,1)).normalized())
    if on:
        o=ARC["T"]; o.hide_render=False; o.rotation_mode="QUATERNION"; o.rotation_quaternion=qdir(Vector((-.2,-.1,1)).normalized()); o.location=(x+.02,.13,FLO+.22); o.scale=(.42,.42,.20); LP["T"].location=(x+.05,-.10,FLO+.42); LP["T"].data.energy=62*(.92+.12*nz(T*17,5)); INFO["arcs"]={"T":[x+.02,.13,FLO+.22,.55]}
        ph=(T/.55)%1; b=.5-.5*math.cos(2*math.pi*ph); FR.location=(x+.17+.13*(1-b),.12,FLO+.15+.04*(1-b)); FR.scale=(.55,.55,1); FR.rotation_mode="QUATERNION"; FR.rotation_quaternion=qdir(Vector((.90,-.30,.42)).normalized()); FR.hide_render=False; heatz(FR,lambda z:np.exp(-z/.12)*(.3+.4*b))
    luz(.75,.8,1.2); camset((lerp(-1.5,-.5,k),lerp(-5.0,-4.5,k),lerp(4.2,3.8,k)),(.08,.10,FLO+.22),lerp(58,63,k),6,(x,.0,FLO))
REG=emp("reg20"); REGG=[bx(0,0,.62,15.0,.30,1.24,mat('reg20',(.42,.43,.45),.55,.42,bump=.05,scale=12,stretch=(1,14,14),var=.08),.03,par=REG)]+[bx(-7+.25*i,-.155,1.24-(.16 if i%4 else .28)/1,.030,.012,.30 if i%4 else .52,INK,0,par=REG) for i in range(57)]; LUM=bx(0,4.6,.1,40,.1,1.6,mat("lum20",(0,0,0),0,1,emit=(1,.93,.78),es=7.),0)
def r_regla(t,T):
    """regla de acero sobre la cara de la culata: cojea y deja ver la luz por debajo, primero por un lado y luego por el otro"""
    _cul(True,False,True,0.); bead2(1.,0.); show(*REGG,LUM); k=CX(t); a=math.sin((t-.3)*2*math.pi/2.2); a=max(-1,min(1,a*1.7)); REG.location=(0,-2.0,.004+3.3*abs(math.sin(R(1.9*a)))); REG.rotation_euler=(0,R(1.9*a),0); luz(.9,.9,1.2); camset((lerp(-.8,.8,k),lerp(-15.0,-14.2,k),lerp(.03,.02,k)),(0,0,.30),lerp(56,59,k),9,(0,-2,.2))
PLA=emp("pla20"); PLAG=[lathe("pla",[(.002,.10),(3.1,.10),(3.55,.35),(3.60,1.0),(3.2,1.35),(1.5,1.6),(1.3,3.4),(.002,3.4)],mat("pl20",(.10,.11,.13),.6,.38,coat=.3),PLA,n=90)]
for i in range(9): o=bx(3.42*math.cos(i*R(40)),3.42*math.sin(i*R(40)),.24,.30,.42,.46,mat("ins20",(.85,.60,.16),1,.25) if not i else PLAG[1].data.materials[0],.03,par=PLA); o.rotation_euler=(0,0,i*R(40)); PLAG.append(o)
def r_fresa(t,T):
    """el plato de fresar pasa por la cara (0-3,4 s) y la deja plana y brillante"""
    _cul(True,False,True,0.); bead2(1.,0.); k=CX(t); x=lerp(-7.6,8.6,clamp(t/3.5)); _lt.inputs[1].default_value=x+.6; show(*PLAG); PLA.location=(x,0,0); PLA.rotation_euler=(0,0,T*17); luz(1.5,1.3,2.0)
    for o,(p,vx,vy,vz,w) in zip(VIR,VID): a=(t*1.9+p)%1; o.hide_render=t>3.4; d=a*.9; an=p*6.28; o.scale=(2.2,2.2,2.2); o.location=(x+3.5*math.cos(an)+vx*2.2*d,3.5*math.sin(an)*.9-abs(vy)*2*d,.1+vz*1.4*d-3.4*d*d); o.rotation_euler=(w*d,w*d*1.3,w)
    camset((lerp(-6.0,-3.6,k),lerp(-13.4,-12.4,k),lerp(8.6,8.2,k)),(0,-.1,0),lerp(44,47,k),9,(0,-2,0))
AGU=mat("agu20",(.02,.10,.12),0,1); AGU=bx(0,0,5.0,60,60,.02,AGU,0); BUR=[]
for i in range(46):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12); o=own(bpy.context.object); o.data.materials.append(GOT[0].data.materials[0]); [setattr(q,"use_smooth",True) for q in o.data.polygons]; o["d"]=(_v.uniform(0,1),_v.uniform(.045,.12),_v.uniform(0,6.28),_v.uniform(-.40,.45)); BUR.append(o)
TEA=bx(0,16,0,80,.2,60,mat("tea20",(0,0,0),0,1,emit=(.02,.20,.26),es=1.1),0)
def r_burb(t,T):
    """prueba de presión bajo el agua: sale un hilo de burbujas por donde sigue la grieta"""
    _cul(True,True,True,0.); show(TEA); BANCO.hide_render=True; FONDO.hide_render=True; k=CX(t); aim(key,(-3,-5,10),(0,0,0)); key.data.energy=2600; key.data.color=(.55,.90,1); aim(fill,(7,-8,3),(0,0,0)); fill.data.energy=900; fill.data.color=(.25,.75,.85); aim(rim,(5,7,6),(0,0,0)); rim.data.energy=2000; rim.data.color=(.5,.95,1)
    for o,(p,r,a,x) in zip(BUR,[tuple(o["d"]) for o in BUR]): q=((t/1.5+p)%1); z=q**1.15*5.2; o.hide_render=False; e=r*(.45+.8*q); o.scale=(e*1.12,e*1.12,e*.88); o.location=(.05+x*(1-.4*q)+.22*q*math.sin(a+T*5),.15+.22*q*math.cos(a*1.7+T*4),FLO+.05+z)
    camset((lerp(-1.6,-.6,k),lerp(-8.6,-8.0,k),lerp(4.6,4.2,k)),(0,.1,.75),lerp(50,54,k),8,(0,0,.2))
def r_lista(t,T):
    """culata terminada: cara fresada, asientos nuevos y el cordón rebajado a ras; la cámara gira despacio"""
    _cul(True,False,True,0.); k=CX(t); luz(1.6,1.5,2.2); camset((lerp(-3.4,2.0,k),lerp(-8.6,-8.0,k),lerp(7.6,7.2,k)),(0,-.05,-.2),lerp(50,53,k),9,(0,-.2,FLO))
C={k:v for k,v in globals().items() if k in('r_culata', 'r_abre', 'r_aceite', 'r_horno', 'r_tigalu', 'r_regla', 'r_fresa', 'r_burb', 'r_lista')}; FAST={}
_rh20=hideall
def hideall(): _rh20(); TG.r.scale=(1,1,1); FR.scale=(1,1,1); AGU.hide_render=True; INFO.pop("humo",None); INFO.pop("arcs",None)
def need(c): return [f for f in range(N) if f%2==0 or f==N-1 or c in("r_burb","r_fresa","r_abre","r_tigalu")]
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
