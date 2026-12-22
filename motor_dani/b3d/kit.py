"""Kit 3D (Blender/Cycles CPU) para Dani: materiales, tubos en sección, cajas, luces y cámara."""
import bpy, math, random
from mathutils import Vector
R=math.radians
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def setup(S,pct=67,spp=8):
    S.render.engine="CYCLES"; c=S.cycles
    S.render.resolution_x,S.render.resolution_y=1080,1920; S.render.resolution_percentage=pct
    c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"
    for k,v in(("denoising_quality","FAST"),("denoising_prefilter","FAST"),("denoising_input_passes","RGB_ALBEDO_NORMAL")):
        try: setattr(c,k,v)
        except Exception as e: print(k,e)
    c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=2; c.volume_bounces=0
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.sample_clamp_direct=20
    S.render.use_persistent_data=True; S.render.image_settings.file_format="PNG"; S.render.image_settings.compression=5
    S.view_settings.view_transform="Khronos PBR Neutral"
    S.render.fps=30
def _noem(M):
    try: M.cycles.emission_sampling="NONE"
    except Exception as e: print("em",e)
    return M
def _n(M): M.use_nodes=True; return M.node_tree.nodes,M.node_tree.links
def mat(name,col,metal=0.,rough=.5,bump=0.,scale=20.,emit=None,es=0.,stretch=(1,1,1),var=0.,coat=0.):
    M=bpy.data.materials.new(name); N,L=_n(M); b=N["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Metallic"].default_value=metal; b.inputs["Roughness"].default_value=rough
    if coat: b.inputs["Coat Weight"].default_value=coat; b.inputs["Coat Roughness"].default_value=.15
    if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=es; _noem(M)
    if bump or var:
        tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=stretch
        nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=scale; nz.inputs["Detail"].default_value=6
        L.new(tc.outputs["Object"],mp.inputs[0]); L.new(mp.outputs[0],nz.inputs["Vector"])
        if bump:
            bp=N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump; bp.inputs["Distance"].default_value=.02
            L.new(nz.outputs[0],bp.inputs["Height"]); L.new(bp.outputs[0],b.inputs["Normal"])
        if var:
            cr=N.new("ShaderNodeValToRGB"); d=tuple(max(0,c*(1-var)) for c in col); u=tuple(min(1,c*(1+var)) for c in col)
            cr.color_ramp.elements[0].color=(*d,1); cr.color_ramp.elements[1].color=(*u,1); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.7
            L.new(nz.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],b.inputs["Base Color"])
    return M
def heatmat(name,col,metal,rough,k=1.0,bump=.2,scale=14):
    """material que brilla según el atributo de vértice 'heat' 0-1 (rampa de cuerpo negro)"""
    M=mat(name,col,metal,rough,bump=bump,scale=scale); N,L=_n(M); b=N["Principled BSDF"]
    at=N.new("ShaderNodeAttribute"); at.attribute_name="heat"; cr=N.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements
    e[0].position=0; e[0].color=(0,0,0,1); e[1].position=1; e[1].color=(1,.80,.42,1)
    for p,c in((.25,(.30,.01,0,1)),(.5,(1,.09,.0,1)),(.78,(1,.30,.015,1))): x=e.new(p); x.color=c
    L.new(at.outputs["Fac"],cr.inputs[0]); L.new(cr.outputs[0],b.inputs["Emission Color"])
    mu=N.new("ShaderNodeMath"); mu.operation="POWER"; mu.inputs[1].default_value=2.2; L.new(at.outputs["Fac"],mu.inputs[0])
    m2=N.new("ShaderNodeMath"); m2.operation="MULTIPLY"; m2.inputs[1].default_value=2.8*k; L.new(mu.outputs[0],m2.inputs[0]); L.new(m2.outputs[0],b.inputs["Emission Strength"])
    return _noem(M)
def mesh(name,V,F,M=None,smooth=True,heat=None):
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.update()
    if heat is not None:
        a=me.attributes.new("heat","FLOAT","POINT"); a.data.foreach_set("value",heat)
    if smooth: me.polygons.foreach_set("use_smooth",[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if M: me.materials.append(M)
    return o
def tube(ri,ro,z0,z1,a0=0.,a1=2*math.pi,n=40,nz=1,rag=0.,seed=0):
    """tubo o sector de tubo (sección abierta con tapas planas)"""
    rnd=random.Random(seed); V=[];F=[]; full=abs(a1-a0-2*math.pi)<1e-6; m=n if full else n+1
    ed=[rnd.uniform(-rag,rag) for _ in range(m)]
    for k in range(nz+1):
        for i in range(m):
            a=a0+(a1-a0)*i/n; z=z0+(z1-z0)*k/nz+(ed[i] if k==0 else 0)
            V+= [(ro*math.cos(a),ro*math.sin(a),z),(ri*math.cos(a),ri*math.sin(a),z)]
    st=2*m; q=lambda k,i,s:k*st+2*(i%m)+s
    for k in range(nz):
        for i in range(n):
            F.append((q(k,i,0),q(k,i+1,0),q(k+1,i+1,0),q(k+1,i,0)))
            if ri>1e-5: F.append((q(k,i+1,1),q(k,i,1),q(k+1,i,1),q(k+1,i+1,1)))
        if not full:
            F.append((q(k,0,1),q(k,0,0),q(k+1,0,0),q(k+1,0,1))); F.append((q(k,n,0),q(k,n,1),q(k+1,n,1),q(k+1,n,0)))
    for i in range(n):
        F.append((q(0,i+1,0),q(0,i,0),q(0,i,1),q(0,i+1,1))); F.append((q(nz,i,0),q(nz,i+1,0),q(nz,i+1,1),q(nz,i,1)))
    return V,F
def box(cx,cy,cz,sx,sy,sz,M,bev=.02,name="box"):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(cx,cy,cz)); o=bpy.context.object; o.name=name; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True,location=False)
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=2
    o.data.materials.append(M); return o
def area(loc,look,energy,size,col=(1,1,1),sy=None):
    d=bpy.data.lights.new("A","AREA"); d.energy=energy; d.size=size; d.color=col
    if sy: d.shape="RECTANGLE"; d.size_y=sy
    o=bpy.data.objects.new("A",d); bpy.context.scene.collection.objects.link(o); aim(o,loc,look); return o
def point(loc,energy,col,r=.05):
    d=bpy.data.lights.new("P","POINT"); d.energy=energy; d.color=col; d.shadow_soft_size=r
    o=bpy.data.objects.new("P",d); bpy.context.scene.collection.objects.link(o); o.location=loc; return o
def aim(o,loc,look,roll=0.):
    o.location=loc; q=(Vector(look)-Vector(loc)).to_track_quat("-Z","Y"); o.rotation_mode="QUATERNION"; o.rotation_quaternion=q
def camera(lens=50):
    d=bpy.data.cameras.new("C"); d.lens=lens; d.sensor_fit="VERTICAL"; d.sensor_height=36; o=bpy.data.objects.new("C",d); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; return o
def world(col=(.02,.03,.05),k=1.):
    W=bpy.data.worlds.new("W"); bpy.context.scene.world=W; W.use_nodes=True; b=W.node_tree.nodes["Background"]; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=k
