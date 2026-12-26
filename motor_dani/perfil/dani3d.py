"""Busto de Dani en 3D para la foto de perfil. python dani3d.py <salida.png> <a|b> [lado] [muestras]"""
import bpy,sys,math,random
from mathutils import Vector,Matrix
out,mode=sys.argv[1],sys.argv[2]; SZ=int(sys.argv[3]) if len(sys.argv)>3 else 400; SP=int(sys.argv[4]) if len(sys.argv)>4 else 24
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine="CYCLES"; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.device="CPU"; S.render.threads_mode="FIXED"; S.render.threads=2; S.render.resolution_x=S.render.resolution_y=SZ; S.render.film_transparent=True; S.view_settings.view_transform="Standard"; S.view_settings.look="None"
R=math.radians
def mat(n,c,r=.5,m=0,sss=0,coat=0,emit=None,es=0):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r; b.inputs["Metallic"].default_value=m; b.inputs["Coat Weight"].default_value=coat
    if sss: b.inputs["Subsurface Weight"].default_value=sss; b.inputs["Subsurface Radius"].default_value=(.35,.12,.06); b.inputs["Subsurface Scale"].default_value=.25
    if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=es
    return M
PIEL=mat("piel",(.86,.50,.32),.45,sss=.18); PELO=mat("pelo",(.028,.017,.014),.42,coat=.25); AZ=mat("azul",(.030,.13,.52),.65); AZO=mat("azulo",(.016,.070,.31),.65); NEG=mat("neg",(.018,.020,.026),.32,coat=.5); GRI=mat("gri",(.075,.085,.10),.38,coat=.35); BLA=mat("bla",(.92,.92,.92),.25,coat=.6); OJ=mat("ojo",(.010,.008,.010),.12,coat=1); BOC=mat("boca",(.28,.018,.022),.5); LEN=mat("len",(.80,.17,.17),.45); COL=mat("col",(.90,.28,.20),.55); NAR=mat("nar",(1.,.24,.015),.45); MET=mat("met",(.6,.6,.62),.3,1)
VID=mat("vid",(.004,.035,.022),.06,coat=1); LUZ=mat("luz",(.7,.9,1),.5,emit=(.55,.80,1),es=26)
def fin(o,M,sub=0,bev=0):
    o.data.materials.append(M); [setattr(p,"use_smooth",True) for p in o.data.polygons]
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=6
    if sub: s=o.modifiers.new("s","SUBSURF"); s.levels=s.render_levels=sub
    return o
def esf(loc,sc,M,rot=(0,0,0)): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=loc,rotation=rot,segments=64,ring_count=40); o=bpy.context.object; o.scale=sc; return fin(o,M)
def caja(loc,sz,M,rot=(0,0,0),bev=.08): bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,M,0,bev)
def cil(loc,r,d,M,rot=(0,0,0),bev=.02): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=64); return fin(bpy.context.object,M,0,bev)
def curva(P,w,M,taper=None):
    c=bpy.data.curves.new("c","CURVE"); c.dimensions="3D"; c.bevel_depth=w; c.bevel_resolution=8; c.use_fill_caps=True; s=c.splines.new("POLY"); s.points.add(len(P)-1)
    for i,(p,q) in enumerate(zip(s.points,P)): p.co=(*q,1); p.radius=taper(i/(len(P)-1)) if taper else 1
    o=bpy.data.objects.new("c",c); S.collection.objects.link(o); c.materials.append(M); return o
HX,HY,HZ=1.0,.94,1.06
def cara(x,z,e=0.): return (x,-HY*math.sqrt(max(0,1-(x/HX)**2-(z/HZ)**2))-e,z)
def parche(f,x0,z0,M,e,n=48,m=10,dome=0.):
    """pegatina con volumen sobre la cara: f(a)->(dx,dz) contorno"""
    V=[(*cara(x0,z0,e+dome),)]; F=[]
    for j in range(1,m+1):
        for i in range(n): dx,dz=f(2*math.pi*i/n); k=j/m; V.append(cara(x0+dx*k,z0+dz*k,e*(1-k**8)+dome*(1-k*k)))
    F+=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+(j-1)*n+i,1+j*n+i,1+j*n+(i+1)%n,1+(j-1)*n+(i+1)%n) for j in range(1,m) for i in range(n)]; me=bpy.data.meshes.new("p"); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new("p",me); S.collection.objects.link(o); return fin(o,M)
esf((0,0,0),(HX,HY,HZ),PIEL)
for s in(-1,1): esf((s*1.0,.05,-.08),(.17,.13,.24),PIEL,(0,s*R(8),0)); esf((s*1.045,-.045,-.08),(.085,.05,.14),COL)
# cuerpo
esf((0,.12,-2.20),(1.52,.95,1.18),AZ); cil((0,.06,-1.10),.44,.5,PIEL,bev=.05)
for s in(-1,1):
    esf((s*1.36,.12,-2.42),(.48,.52,1.0),AZ,(0,s*R(-10),0)); o=caja((s*.36,-.46,-1.33),(.62,.13,.36),AZO,(R(-24),s*R(-30),s*R(24)),.06)
curva([(0,-.86,-1.52),(0,-.93,-1.8),(0,-.95,-2.2),(0,-.93,-2.8)],.022,AZO); caja((.62,-.80,-1.98),(.42,.05,.26),NAR,(R(-8),0,R(24)),.03)
# cara
if mode!="b":
    parche(lambda a:(.135*math.cos(a),.195*math.sin(a)),-.36,.03,OJ,.012,dome=.03); esf(cara(-.31,.11,.040),(.052,.03,.062),BLA); esf(cara(-.41,-.045,.034),(.026,.018,.030),BLA)
    curva([cara(.36+.185*math.cos(a),-.03+.135*math.sin(a),.012) for a in [R(18+144*i/24) for i in range(25)]],.036,PELO,lambda k:.55+.45*math.sin(math.pi*k))
    for s,x,z,ti in((-1,-.37,.36,.05),(1,.38,.30,-.02)): curva([cara(x+s*-.0+.21*(2*k-1),z+.06*math.sin(math.pi*k)+ti*s*(2*k-1)*-1,.02) for k in [i/16 for i in range(17)]],.045,PELO,lambda k:.45+.55*math.sin(math.pi*k))
    esf(cara(0,-.13,.05),(.105,.095,.095),PIEL)
    bo=lambda a:(.34*math.cos(a),(.05*math.sin(a) if math.sin(a)>0 else .27*math.sin(a))+.05*math.cos(a)**2); parche(bo,.02,-.42,BOC,.010); parche(lambda a:(.285*math.cos(a),(.032*math.sin(a) if math.sin(a)>0 else .075*math.sin(a))+.042*math.cos(a)**2),.02,-.425,BLA,.022,dome=.012); parche(lambda a:(.16*math.cos(a),.075*math.sin(a)),.02,-.615,LEN,.018,dome=.015)
    curva([cara(.02+.40*math.cos(a),-.40+.30*math.sin(a)*.0+.055*math.cos(a)**2,.012) for a in [R(180-180*i/24) for i in range(25)]],.018,PELO)
    for s in(-1,1): parche(lambda a:(.15*math.cos(a),.095*math.sin(a)),s*.62,-.24,mat("mej%d"%s,(.95,.30,.20),.6),.006)
# pelo: casco + mechones
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=96,ring_count=64); o=bpy.context.object; me=o.data; import bmesh; bm=bmesh.new(); bm.from_mesh(me)
kill=[v for v in bm.verts if (v.co.y<.12 and v.co.z<.50+.16*abs(v.co.x)-1.05*max(0,abs(v.co.x)-.80)*2.2) or v.co.z<-.38 or (v.co.y<.02 and abs(v.co.x)>.9 and v.co.z<.02)]; bmesh.ops.delete(bm,geom=kill,context="VERTS"); bm.to_mesh(me); o.scale=(1.075,1.04,1.125); so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.07; so.offset=-1; fin(o,PELO)
def mechon(P,w): n=24; Q=[]; P=[Vector(p) for p in P]; [Q.append(((1-k)**2*P[0]+2*k*(1-k)*P[1]+k*k*P[2])[:]) for k in [i/n for i in range(n+1)]]; curva(Q,w,PELO,lambda k:max(.04,(1-k)**.6*(.55+.45*min(1,k*4))))
if mode!="b":
    for x0,x1,h,w in((-.60,-.98,.40,.20),(-.30,-.72,.50,.24),(.00,-.36,.56,.26),(.28,.02,.56,.25),(.52,.40,.52,.22),(.74,.80,.46,.17)): mechon(((x0+.10,-.42,.92),(x0+.02,-1.02,.86),(x1,-.90,h)),w)
for s in(-1,1): mechon(((s*.98,-.18,.42),(s*1.10,-.22,.10),(s*.97,-.22,-.14)),.13)
# careta
if mode!="b": esf((0,.22,.86),(.90,.72,.56),PELO)
E0=bpy.data.objects.new("careta",None); S.collection.objects.link(E0); n0=set(bpy.data.objects)
def casco():
    n=40; m=26; V=[];F=[]
    for j in range(m+1):
        v=j/m; z=.86-1.86*v; w=.98+.06*math.sin(math.pi*v)-.30*max(0,v-.55)**1.4*1.6; d=.62-.10*v; top=1-.22*(1-min(1,v*5))**2
        for i in range(n+1): a=math.pi*(i/n); e=.62; x=w*top*math.copysign(abs(math.cos(a))**e,math.cos(a)); y=-d*top*abs(math.sin(a))**.55-.32*top; V.append((x,y+.36,z))
    for j in range(m): F+=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for i in range(n)]
    k=len(V); V.append((0,.30,.88)); F+=[(k,i+1,i) for i in range(n)]
    me=bpy.data.meshes.new("cas"); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new("cas",me); S.collection.objects.link(o); fin(o,GRI,1); q=o.modifiers.new("so","SOLIDIFY"); q.thickness=.07; q.offset=1
casco(); caja((0,-.60,.16),(1.36,.16,.78),NEG,bev=.10); caja((0,-.70,.16),(1.12,.06,.54),VID,bev=.05)
for s in(-1,1): cil((s*1.02,.22,.12),.17,.14,NAR,(0,R(90),0),.04)
curva([(-.55,-.60,-.42),(0,-.66,-.47),(.55,-.60,-.42)],.022,NAR); curva([(-.42,-.585,-.58),(0,-.64,-.63),(.42,-.585,-.58)],.022,NAR)
if mode=="b":
    esf((-.16,-.735,.13),(.045,.012,.045),LUZ)
for o in list(bpy.data.objects):
    if o not in n0 and o is not E0: o.parent=E0
if mode=="b": E0.location=(0,-.52,.02); E0.scale=(1.13,)*3
else: E0.location=(.0,.06,1.24); E0.rotation_euler=(R(-60),R(0),R(0)); E0.scale=(.97,)*3
# luces y cámara
def area(loc,to,e,c,s): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.color=c; l.size=s; o=bpy.data.objects.new("a",l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
W=bpy.data.worlds.new("w"); S.world=W; W.use_nodes=True; W.node_tree.nodes["Background"].inputs[0].default_value=(.55,.60,.75,1); W.node_tree.nodes["Background"].inputs[1].default_value=.32
area((-4,-6,4.5),(0,0,0),520,(1,.94,.86),3.2); area((5,-4,1.5),(0,0,-.3),170,(.75,.86,1),3.5); area((3.4,4.2,3.6),(0,0,.3),620,(1,.62,.28),2.2); area((-4.2,3.8,2.2),(0,0,.2),380,(1,.72,.42),2.2)
c=bpy.data.cameras.new("c"); C=bpy.data.objects.new("c",c); S.collection.objects.link(C); S.camera=C; c.lens=85; lk=Vector((0,0,.30 if mode!="b" else -.22)); C.location=(-1.3,-10.6,.75); C.rotation_euler=(lk-C.location).to_track_quat("-Z","Y").to_euler(); c.sensor_width=36
c.lens=86 if mode!="b" else 97
S.render.filepath=out; bpy.ops.render.render(write_still=True)
if mode=="b":
    from bpy_extras.object_utils import world_to_camera_view as wv; import json
    bpy.context.view_layer.update(); q=wv(S,C,E0.matrix_world@Vector((-.16,-.735,.13))); json.dump([q.x*1080,(1-q.y)*1080],open("/home/claude/video/perfil/arco.json","w"))
