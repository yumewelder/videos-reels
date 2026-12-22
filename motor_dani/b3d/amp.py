"""Escena 3D «Mismo electrodo, tres amperajes». python amp.py <pct> <spp> <dir> f a,b,c | need"""
import sys,json,time,os; sys.path.insert(0,"/home/claude/video/b3d")
import numpy as np
from kit import *
from kit import _n
from mathutils import Matrix,Euler
TL={x["id"]:x for x in json.load(open("/home/claude/video/b3d/tl.json"))}; ORDER=["hook","a45","c120","b80","ficha"]
FPS=30
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def ss(t,a,b): x=clamp((t-a)/(b-a)) if b>a else float(t>=a); return x*x*(3-2*x)
def eo(x): x=clamp(x); return 1-(1-x)**3
def lerp(a,b,k): return a+(b-a)*k
def h1(n): n=int(n)&0xffffffff; n=(n^61)^(n>>16); n=(n*9)&0xffffffff; n^=n>>4; n=(n*0x27d4eb2d)&0xffffffff; n^=n>>15; return n/4294967296
def nz(t,s=0): i=math.floor(t); f=t-i; f=f*f*(3-2*f); return h1(i*7919+s*104729)*(1-f)+h1((i+1)*7919+s*104729)*f
P=dict(A=dict(hw=.36,h=.31,pen=.06,und=0,ex=(2.7,.62),rf=17,ra=.03,wob=.10),
       B=dict(hw=.54,h=.23,pen=.18,und=0,ex=(2.5,1.0),rf=15,ra=.022,wob=.0),
       C=dict(hw=.78,h=.14,pen=.28,und=.075,ex=(2,.6),rf=9,ra=.03,wob=.03))
TH=.82; RIP=[1.]
XS=np.linspace(-2.6,2.6,300); yn=np.concatenate([np.linspace(-1.5,-1.0,6),np.linspace(-.97,.97,64),np.linspace(1.0,1.5,6)])
def field(p,xs,ys,head,seed=0):
    X,Y=np.meshgrid(xs,ys,indexing="ij"); d=head-X
    wob=1+p["wob"]*(np.sin(X*5.1+seed)+.7*np.sin(X*11.3+seed*2))*.6
    r=p["hw"]*1.05; k=np.sqrt(np.clip(1-np.clip((r-d)/r,0,1)**2,0,1))*(d>0)
    hw=p["hw"]*wob*np.maximum(k,1e-3); u=np.abs(Y)/hw; a,b=p["ex"]
    prof=np.clip(1-u**a,0,1)**b
    if p["pen"]==.18: prof=.6*prof+.4*(np.cos(np.pi*np.clip(u,0,1))*.5+.5)
    Z=p["h"]*wob**.5*prof*np.sqrt(np.clip(k,0,1))
    solid=np.clip((d-.75)/.5,0,1); ph=(d+ (Y/p["hw"])**2*p["hw"]*(.75 if p["und"]==0 else 1.1))*p["rf"]*2.2
    Z+=RIP[0]*p["ra"]*np.sin(ph)*solid*prof**.7
    if p["und"]: Z-=p["und"]*np.exp(-((u-1.08)/.085)**2)*np.clip(d/.4,0,1)*(1+.35*np.sin(X*13))
    bead=np.clip((1.02-u)/.06,0,1)*(k>.05)
    return X,Y,Z,d,u,bead
def hotdark(N,L,b,src,dark,k):
    """el metal caliente deja de reflejar: solo manda su brillo"""
    hm=N.new("ShaderNodeMix"); hm.data_type="RGBA"; ha=N.new("ShaderNodeAttribute"); ha.attribute_name="heat"; hr=N.new("ShaderNodeMath"); hr.operation="MULTIPLY"; hr.use_clamp=True; hr.inputs[1].default_value=k
    L.new(ha.outputs["Fac"],hr.inputs[0]); L.new(hr.outputs[0],hm.inputs["Factor"]); L.new(src,hm.inputs[6]); hm.inputs[7].default_value=dark; L.new(hm.outputs[2],b.inputs["Base Color"])
def hmat():
    M=heatmat("weld",(.4,.4,.42),1,.35,1.0,.15,26); N,L=_n(M); b=N["Principled BSDF"]
    at=N.new("ShaderNodeAttribute"); at.attribute_name="bead"; hz=N.new("ShaderNodeAttribute"); hz.attribute_name="haz"
    tc=N.new("ShaderNodeTexCoord"); n=N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=5; n.inputs["Detail"].default_value=8; L.new(tc.outputs["Object"],n.inputs["Vector"])
    cr=N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(.10,.115,.145,1); cr.color_ramp.elements[1].color=(.24,.26,.30,1); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[1].position=.7; L.new(n.outputs[0],cr.inputs[0])
    m0=N.new("ShaderNodeMix"); m0.data_type="RGBA"; L.new(hz.outputs["Fac"],m0.inputs["Factor"]); L.new(cr.outputs[0],m0.inputs[6]); m0.inputs[7].default_value=(.16,.11,.085,1)
    m=N.new("ShaderNodeMix"); m.data_type="RGBA"; L.new(at.outputs["Fac"],m.inputs["Factor"]); L.new(m0.outputs[2],m.inputs[6]); m.inputs[7].default_value=(.62,.64,.68,1)
    hotdark(N,L,b,m.outputs[2],(.10,.04,.02,1),1.7)
    r=N.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value=.5; r.inputs["To Max"].default_value=.24; L.new(at.outputs["Fac"],r.inputs["Value"]); L.new(r.outputs[0],b.inputs["Roughness"])
    return M
class Grid:
    def __init__(s,name,nx,ny,M,attrs=("heat","bead","haz")):
        me=bpy.data.meshes.new(name); F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]
        me.from_pydata([(0,0,0)]*(nx*ny),[],F); me.polygons.foreach_set("use_smooth",[True]*len(F)); me.materials.append(M)
        for a in attrs: me.attributes.new(a,"FLOAT","POINT")
        s.me=me; s.o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(s.o)
    def set(s,X,Y,Z,**A):
        co=np.stack([X,Y,Z],-1).astype(np.float32).ravel(); s.me.vertices.foreach_set("co",co)
        for k,v in A.items(): s.me.attributes[k].data.foreach_set("value",v.astype(np.float32).ravel())
        s.me.update()
def secimg(p,name,W=1400,H=700):
    """macrografía: metal base, ZAT y zona fundida con granos"""
    rng=np.random.default_rng(3); y=np.linspace(-1.5,1.5,W); z=np.linspace(-TH,.5,H); Y,Z=np.meshgrid(y,z)
    from scipy.ndimage import gaussian_filter as g
    n1=g(rng.normal(size=(H,W)),1.2); n1/=n1.std(); n2=g(rng.normal(size=(H,W)),(14,14)); n2/=n2.std(); br=g(rng.normal(size=(H,W)),(0.6,26)); br/=br.std()
    base=.40+.016*n1+.02*n2+.022*br; C=np.stack([base*.96,base,base*1.07],-1)
    hw=p["hw"]*1.0; pen=p["pen"]; e=np.sqrt((Y/hw)**2+(np.minimum(Z,0)/pen)**2)
    f=np.where(Z>0,np.abs(Y)/hw<1.02,e<1)
    hz=.04+.22*hw; dz=np.sqrt((Y/(hw+hz))**2+(np.minimum(Z,0)/(pen+hz))**2); haz=np.clip((1.06-dz)/.10,0,1)*(Z<0)
    C*= (1-.36*haz[...,None]*(1-f[...,None])); C[...,2]*=1-.10*haz*(1-f)
    ang=np.arctan2(Z-.12-p["h"],Y); gr=np.sin(ang*30+2.6*n2)*.5+.5; fz=.64+.045*(gr-.5)+.022*n1+.02*n2; F=np.stack([fz*1.0,fz*.99,fz*.97],-1); C=np.where(f[...,None],F,C)
    ed=np.exp(-((e-1)/.035*min(1,pen/.12))**2)*(Z<=0.0)*(np.abs(Y)<hw*1.02); C*=(1-.55*ed[...,None]); C=np.clip(C,0,1)
    im=bpy.data.images.new(name,W,H,alpha=False,float_buffer=True); im.pixels.foreach_set(np.concatenate([C**1.6,np.ones((H,W,1))],-1).astype(np.float32).ravel()); im.pack(); return im
def secmat(im):
    M=mat("sec_"+im.name,(1,1,1),.25,.42); N,L=_n(M); t=N.new("ShaderNodeTexImage"); t.image=im; t.extension="EXTEND"; L.new(t.outputs[0],N["Principled BSDF"].inputs["Base Color"]); return M
class Station:
    def __init__(s,k,loc,MW,MS,MP):
        s.k=k; s.p=P[k]; s.root=bpy.data.objects.new("st"+k,None); bpy.context.scene.collection.objects.link(s.root); s.root.location=loc
        s.g=Grid("w"+k,len(XS),len(yn),MW); s.g2=Grid("v"+k,len(XS),len(yn),MW); s.sl=Grid("s"+k,len(XS),40,MS,("heat",)); s.sl2=Grid("q"+k,len(XS),40,MS,("heat",))
        s.b=[box(0,0,-TH/2-.05,1,3.0,TH-.1,MP,0) for _ in(0,1)]
        im=secimg(s.p,"im"+k); n=160; ys=np.linspace(-1.5,1.5,n); s.ys=ys; V=[(0,0,0)]*(2*n); F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]
        s.face=mesh("f"+k,V,F,secmat(im),False); s.uv=s.face.data.uv_layers.new(name="UV")
        for o in(s.g.o,s.g2.o,s.sl.o,s.sl2.o,s.face,*s.b): o.parent=s.root
    def pose(s,head,heat=1.,slag=True,cut=None,lag=.62):
        p=s.p; seed=ord(s.k)
        for j,(G,SL,B) in enumerate(((s.g,s.sl,s.b[0]),(s.g2,s.sl2,s.b[1]))):
            if j and cut is None: G.o.hide_render=SL.o.hide_render=B.hide_render=True; continue
            a,b=(-2.6,2.6 if cut is None else cut) if j==0 else (cut,2.6)
            xs=np.linspace(a,b,len(XS)); X,Y,Z,d,u,bead=field(p,xs,yn,head,seed)
            H=np.where(d<.5,1.,np.exp(-(d-.5)/.62))*(d>-.02)*np.clip(1.25-u*.55,0,1)*bead+ .55*np.exp(-np.clip(np.abs(Y)-p["hw"],0,9)/.10)*np.exp(-np.abs(d-.35)/.35)*(1-bead)
            haz=np.exp(-(np.clip(np.abs(Y)-p["hw"],0,9)/.22)**2)*(1-bead)*np.clip(d/.5,0,1)
            Z=Z.copy(); Z[:,0]=-.14; Z[:,-1]=-.14; Z[0 if j==0 else -1,:]=-.14
            G.o.hide_render=False; G.set(X,Y,Z,heat=np.clip(H*heat,0,1),bead=bead,haz=haz)
            B.hide_render=False; B.scale=((b-a),1,1); B.location=((a+b)/2,0,-TH/2-.05)
            SL.o.hide_render=not slag
            if slag:
                ysl=np.linspace(-1,1,40)*p["hw"]*(1.18 if s.k=="A" else 1.05); X,Y,Z,d,u,_=field(p,xs,ysl,head,seed); lg=lag*(1+.12*np.sin(Y*9+seed))
                on=np.clip((d-lg)/.12,0,1); tk=.045+.012*np.sin(X*7+Y*5)+.01*np.sin(X*19-Y*13)
                if s.k=="A": tk*=1.05+.35*np.sin(X*6.3)
                zz=Z+np.maximum(tk*np.clip(1.15-u**4,0,1),.006*(u<1.12))-(1-on)*.12; zz=np.where(d<lg,np.minimum(zz,Z-.05),zz)
                SL.set(X,Y,zz,heat=np.clip(np.exp(-np.clip(d-lg,0,9)/.42)*.62*heat,0,1))
        s.face.hide_render=cut is None
        if cut is not None:
            _,_,Z,_,_,_=field(p,np.array([cut]),s.ys,head,seed); Z=Z[0]; n=len(s.ys); co=np.zeros((2*n,3),np.float32); co[0::2]=np.stack([np.full(n,cut+.002),s.ys,Z],-1); co[1::2]=np.stack([np.full(n,cut+.002),s.ys,np.full(n,-TH)],-1)
            me=s.face.data; me.vertices.foreach_set("co",co.ravel()); me.update()
            U=[]
            for l in me.loops: c=co[l.vertex_index]; U+=[(c[1]+1.5)/3,(c[2]+TH)/(TH+.5)]
            s.uv.data.foreach_set("uv",U)
class Rod:
    def __init__(s,k,M,L=7.):
        s.k=k; s.L=L; s.n=36; s.root=bpy.data.objects.new("rod"+k,None); bpy.context.scene.collection.objects.link(s.root); s.parts=[]
        for ri,ro,z0,z1,m in((.17,.30,0,L-1.1,M["flux"+k]),(0,.17,.09,L,M["core"])):
            V,F=tube(ri,ro,z0,z1,n=36,nz=s.n,rag=.015 if ri else 0,seed=4); o=mesh("r",V,F,m,False); o.parent=s.root; s.parts.append((o,np.array(V,np.float32)))
            for q in o.data.polygons: q.use_smooth=abs(q.normal.z)<.5
        g=s.h=bpy.data.objects.new("h"+k,None); bpy.context.scene.collection.objects.link(g); g.parent=s.root
        def cyl(r,d,loc,rot,m,bev=.05):
            bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=40); o=bpy.context.object; o.data.materials.append(m); o.parent=g
            b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=3; b.limit_method="ANGLE"
            for q in o.data.polygons: q.use_smooth=True
            return o
        cyl(.42,.95,(0,0,0),(0,R(90),0),M["rubber"]); cyl(.30,.5,(.1,0,0),(0,R(90),0),M["brass"]); cyl(.36,3.2,(2.0,0,0),(0,R(90),0),M["orange"],.1); cyl(.44,.22,(.55,0,0),(0,R(90),0),M["rubber"])
        for i in range(4):
            bpy.ops.mesh.primitive_torus_add(major_radius=.50,minor_radius=.235,location=(1.25+.43*i,0,0),rotation=(0,R(90),R(6*(i-1.5))),major_segments=36,minor_segments=16); o=bpy.context.object; o.data.materials.append(M["glove"]); o.parent=g
            for q in o.data.polygons: q.use_smooth=True
        for loc,sc,rot in(((1.95,-.42,.36),(1.02,.42,.52),(R(28),0,0)),((1.95,.55,.10),(1.0,.42,.62),(0,0,0)),((1.0,-.10,.62),(.55,.24,.24),(0,R(12),R(14))),((2.95,1.05,.15),(.75,.62,.62),(0,0,R(38)))):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=loc,rotation=rot,segments=32,ring_count=18); o=bpy.context.object; o.scale=sc; o.data.materials.append(M["glove"]); o.parent=g
            for q in o.data.polygons: q.use_smooth=True
        cyl(.62,2.6,(4.3,2.1,.2),(0,R(90),R(38)),M["blue"],.05); cyl(.15,6,(6.4,0,-.25),(0,R(94),0),M["rubber"],.02)
    def pose(s,tip,tilt=14.,len_=None,bend=0.):
        L=len_ or s.L-1.3; s.root.location=tip; s.root.rotation_euler=(0,R(tilt),0)
        for o,V in s.parts:
            W=V.copy(); W[:,2]=np.minimum(W[:,2],L-.55 if V[:,0].max()>.25 else L+.30); z=W[:,2]; W[:,0]+=bend*(z/5)**2; o.data.vertices.foreach_set("co",W.ravel()); o.data.update()
        s.h.location=(bend*(L/5)**2,0,L); s.h.rotation_euler=(0,-R(tilt)+R(8)+bend*.35,0)
    def show(s,v):
        for o,_ in s.parts: o.hide_render=not v
        for c in s.h.children: c.hide_render=not v
S=reset(); PCT,SPP=int(sys.argv[1]),int(sys.argv[2]); setup(S,PCT,SPP); world((.035,.05,.085),.55); S.view_settings.exposure=.25
MT=dict(core=mat("core",(.55,.56,.6),1,.3),rubber=mat("rub",(.02,.022,.028),0,.55,bump=.15,scale=40),brass=mat("br",(.75,.52,.22),1,.3),orange=mat("or",(.95,.27,.03),0,.38,coat=.3),glove=mat("gl",(.42,.25,.12),0,.85,bump=.5,scale=9,var=.25),blue=mat("bl",(.03,.13,.42),0,.9,bump=.3,scale=30))
def fluxmat(k):
    m=mat("flux"+k,(.40,.34,.27),0,.86,bump=.55,scale=42); _nd=__import__("kit")._noem(m); N,L=_n(m); b=N["Principled BSDF"]
    M_=lambda op,v=None,cl=False:(lambda q:(setattr(q,"operation",op),setattr(q,"use_clamp",cl),(v is not None and setattr(q.inputs[1],"default_value",v)),q)[-1])(N.new("ShaderNodeMath"))
    tc=N.new("ShaderNodeTexCoord"); sp=N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"],sp.inputs[0])
    mr=N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=0; mr.inputs["From Max"].default_value=.8; mr.inputs["To Min"].default_value=1; mr.inputs["To Max"].default_value=0; L.new(sp.outputs["Z"],mr.inputs["Value"])
    pw=M_("POWER",3); L.new(mr.outputs[0],pw.inputs[0]); mu=M_("MULTIPLY",3); mu.name="TIP"; L.new(pw.outputs[0],mu.inputs[0]); ad=M_("ADD",0); ad.name="RED"; L.new(mu.outputs[0],ad.inputs[0])
    nv=N.new("ShaderNodeTexNoise"); nv.inputs["Scale"].default_value=2.6; L.new(tc.outputs["Object"],nv.inputs["Vector"]); nr=N.new("ShaderNodeMapRange"); nr.inputs["From Min"].default_value=.3; nr.inputs["From Max"].default_value=.7; nr.inputs["To Min"].default_value=.55; nr.inputs["To Max"].default_value=1.25; L.new(nv.outputs[0],nr.inputs["Value"])
    mm=M_("MULTIPLY"); L.new(ad.outputs[0],mm.inputs[0]); L.new(nr.outputs[0],mm.inputs[1]); L.new(mm.outputs[0],b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value=(1,.085,.0,1)
    mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.inputs[6].default_value=(.40,.34,.27,1); mx.inputs[7].default_value=(.045,.022,.014,1)
    a2=M_("ADD",0,True); a2.name="CHAR"; m9=M_("MULTIPLY",1.6,True); L.new(pw.outputs[0],m9.inputs[0]); L.new(m9.outputs[0],a2.inputs[0]); L.new(a2.outputs[0],mx.inputs["Factor"]); L.new(mx.outputs[2],b.inputs["Base Color"])
    return m
for k in "ABC": MT["flux"+k]=fluxmat(k)
MW=hmat(); MS=heatmat("slag",(.085,.088,.095),0,.66,.9,.75,18); MP=mat("plate",(.16,.175,.205),1,.42,bump=.2,scale=5,stretch=(1,8,8),var=.2)
bench=mat("bench",(.035,.042,.06),.6,.5,bump=.25,scale=7,var=.3); wall=mat("wall",(.018,.026,.045),0,.8)
ST={"A":Station("A",(0,0,0),MW,MS,MP),"B":Station("B",(0,3.7,1.75),MW,MS,MP),"C":Station("C",(0,7.4,3.5),MW,MS,MP)}
RD={k:Rod(k,MT) for k in "ABC"}
for i in range(3):
    box(0,i*3.7+.1,i*1.75-TH-.52,9,3.72,1.0,bench,.04); box(0,i*3.7-1.79,i*1.75-TH-.12,9,.05,.07,mat("ed%d"%i,(1,.2,.01),0,.4,emit=(1,.225,.0),es=.85),0)
box(0,8,-6,60,60,.2,wall,0); box(0,20,4,60,.3,40,wall,0)
for x,z,c,w,h in((-6.5,9,(1,.42,.10),.6,5),(6,11,(1,.42,.10),.5,4),(3,3.5,(.10,.35,1),4,.25),(-4,2,(.10,.35,1),3,.2),(7.5,5,(1,.5,.2),1.4,1.0),(-9,5,(1,.5,.2),1.1,.8)): box(x,18.5,z,w,.1,h,mat("lamp",c,emit=tuple(v**1.7 for v in c),es=1.1 if c[0]==1 else .55),0)
key=area((-5,-7,8),(0,0,0),900,4,(1,.93,.86)); rim=area((5,9,8),(0,2,0),1100,3,(1,.52,.22)); fill=area((6,-7,3),(0,0,0),220,5,(.5,.68,1))
arcm=mat("arc",(1,1,1),emit=(.80,.90,1),es=34); ARC={};LP={}
for k in "ABC":
    bpy.ops.mesh.primitive_ico_sphere_add(radius=.12,subdivisions=3); o=bpy.context.object; o.data.materials.append(arcm); ARC[k]=o; LP[k]=point((0,0,0),0,(.72,.84,1),.12)
dropm=mat("drop",(1,.6,.2),emit=(1,.55,.16),es=14); DR=[]
for i in range(3): bpy.ops.mesh.primitive_uv_sphere_add(radius=.05); o=bpy.context.object; o.data.materials.append(dropm); DR.append(o)
pk=bpy.data.objects.new("pk",None); S.collection.objects.link(pk)
bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.26,radius2=.05,depth=1.5,location=(0,0,.75),rotation=(R(180),0,R(45))); a=bpy.context.object; a.data.materials.append(MT["core"]); a.parent=pk
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,1.75)); a=bpy.context.object; a.scale=(.42,.42,.6); a.data.materials.append(MT["core"]); a.parent=pk
bpy.ops.mesh.primitive_cylinder_add(radius=.16,depth=6,location=(2.9,0,1.9),rotation=(0,R(86),0)); a=bpy.context.object; a.data.materials.append(MT["orange"]); a.parent=pk
CH=[]; rnd=random.Random(5)
for i in range(26):
    n=7; r=[rnd.uniform(.10,.22) for _ in range(n)]; V=[(r[j]*math.cos(j*2*math.pi/n)*1.3,r[j]*math.sin(j*2*math.pi/n),z) for z in(0,.05) for j in range(n)]
    F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]; CH.append((mesh("ch",V,F,MS,False,[0]*2*n),rnd.uniform(-1.9,1.7),rnd.uniform(-.4,.4),rnd.uniform(1.5,4),rnd.uniform(-3,3),rnd.uniform(3.5,6.5),rnd.uniform(-14,14),rnd.uniform(-12,12)))
cam=camera(50); cam.data.dof.use_dof=True
def rodred(k,tip,red):
    n=MT["flux"+k].node_tree.nodes; n["TIP"].inputs[1].default_value=tip*.5; n["RED"].inputs[1].default_value=red*.44; n["CHAR"].inputs[1].default_value=min(.93,red*.95)
def flick(T,s=0): return .82+.36*nz(T*23,s)
INFO={}
def arcset(k,on,pos,T,gap=.30,e=1.):
    o=ARC[k]; o.hide_render=on<=.02; LP[k].data.energy=0
    if on>.02:
        f=flick(T,ord(k))*on; o.location=pos; o.scale=(.62*(.8+.4*nz(T*31,3)),.6,gap/.24*.75); o.rotation_euler=(0,R(14),nz(T*9,5)*6)
        LP[k].location=(pos[0]+.05,pos[1]-.12,pos[2]+.05); LP[k].data.energy=150*f*e
    INFO.setdefault("arcs",{})[k]=[*pos,on]
def weld(k,head,T,on=1.,lift=0.,tilt=14.,L=5.2,**kw):
    s=ST[k]; b=s.root.location; ph=P[k]["h"]; tipz=.30+ph*.35+lift; s.pose(head,**kw); px=head-P[k]["hw"]*.55
    RD[k].show(True); RD[k].pose((b[0]+px+.02,b[1],b[2]+tipz),tilt,L); arcset(k,on,(b[0]+px-.02,b[1],b[2]+tipz-.13),T)
def hideall():
    RIP[0]=1.
    for k in "ABC":
        s=ST[k]; s.g2.o.location=s.sl2.o.location=(0,0,0)
        for o in(s.g.o,s.g2.o,s.sl.o,s.sl2.o,s.face,*s.b): o.hide_render=True
        RD[k].show(False); ARC[k].hide_render=True; LP[k].data.energy=0; s.root.rotation_euler=(0,0,0)
    for o in DR+[c[0] for c in CH]+list(pk.children)+LS.all: o.hide_render=True
    aim(key,(-5,-7,8),(0,0,0)); aim(rim,(5,9,8),(0,2,0)); rim.data.color=(1,.52,.22); fill.data.energy=220; INFO.clear()
def stutter(T): return 1. if nz(T*6.5,9)>.36 else .10+.25*nz(T*40,2)
def camset(loc,look,lens,fst,foc=None):
    aim(cam,loc,look); cam.data.lens=lens; cam.data.dof.focus_distance=(Vector(foc or look)-Vector(loc)).length; cam.data.dof.aperture_fstop=fst
Z0={k:ST[k].root.location.copy() for k in "ABC"}
def place(k):
    for q in "ABC": ST[q].root.location=Z0[q]
    if k: ST[k].root.location=(0,0,0)
def pose(shot,t,T):
    hideall(); dur=TL[shot]["dur"]; key.data.energy=1500; rim.data.energy=1100
    if shot=="hook":
        place(None); u=t/dur
        weld("A",-.9+.22*t,T,on=stutter(T),L=5.0,heat=.9); weld("B",-.55+.26*t,T,L=4.6); weld("C",-.7+.26*t,T,L=3.3)
        rodred("A",2,0); rodred("B",3,0); rodred("C",5,.35+.25*u)
        k=eo(u); camset((lerp(-1.5,-1.0,k),lerp(-13.6,-12.6,k),lerp(11.2,10.6,k)),(lerp(.05,.0,k),3.35,1.75),55,5.6,(0,3.3,1.6)); key.data.energy=2600; key.location=(-6,-6,13)
    elif shot=="a45":
        place("A"); tc=5.30
        if t<tc:
            on=stutter(T) if t<2.95 else 0; head=.10+.20*min(t,2.95); dn=-.26*ss(t,2.9,3.05); cool=math.exp(-max(0,t-3.05)/.55) if t>3.05 else 1
            pull=0
            for a in(3.72,4.42):
                if t>a: x=t-a; pull=max(pull,(math.sin(clamp(x/.34)*math.pi)**.8 if x<.34 else abs(math.sin((x-.34)*16))*.10*math.exp(-(x-.34)*9)))
            s=ST["A"]; ang=R(13)*pull; piv=-2.6; s.root.rotation_euler=(0,-ang,0); s.root.location=(piv+2.6*math.cos(ang),0,2.6*math.sin(ang))
            b=s.root.location; ph=P["A"]["h"]; s.pose(head,heat=max(cool,.0)*.95,lag=lerp(.62,.06,ss(t,2.98,3.45))); px=head-P["A"]["hw"]*.55; tz=.30+ph*.35+dn
            pt=Matrix.Rotation(-ang,3,"Y")@Vector((px,0,tz)); pre=ss(t,3.55,3.72)*.10
            RD["A"].show(True); RD["A"].pose((b[0]+pt[0],0,b[2]+pt[2]),14-math.degrees(ang)*.4+3*math.sin(t*30)*(3.55<t<5.1)*.25,5.2,.55*pull+pre*2)
            rodred("A",3*cool+.05,0); arcset("A",on,(b[0]+pt[0]-.04,0,b[2]+pt[2]-.13),T)
            k=t/tc; sh=.03*pull; camset((lerp(-2.2,-1.2,k),-9.2+.6*k,2.7-.2*k),(-.02+.1*k+sh*nz(T*20,1),0,.95+.25*pull),66,3.2,(.2,-.2,.3))
            if t>3.0: key.data.energy=1150
        else: section("A",t-tc,dur-tc,T)
    elif shot=="c120":
        place("C"); tc=4.30
        if t<tc:
            weld("C",.05+.26*t,T,L=3.6,lift=.05); rodred("C",7,.25+1.25*ss(t,.6,2.7)); LP["C"].data.energy*=1.35
            k=t/tc; camset((lerp(-2.2,-1.3,k),-9.2+.6*k,2.7-.1*k),(.02+.12*k,0,.92),66,3.2,(.3,-.3,.3))
        else: section("C",t-tc,dur-tc,T)
    elif shot=="b80":
        place("B")
        if t<2.35:
            weld("B",.05+.26*t,T,L=5.0); rodred("B",3,0)
            for i,o in enumerate(DR[:2]):
                ph=(T*5.5+i*.5)%1; a=INFO["arcs"]["B"]; o.hide_render=False; o.scale=(1,1,1); o.location=(a[0]+.02,a[1]-.06,a[2]+.12-.26*ph**1.6)
            k=t/2.35; camset((lerp(-2.2,-1.7,k),-9.2+.7*k,2.7-.1*k),(-.02+.1*k,0,.92),66,3.2,(.3,-.3,.3))
        elif t<3.90: longsec(t-2.35,1.55,T)
        else:
            x=t-3.90; hit=[.38,.86]; s=ST["B"]; s.pose(9,heat=0,slag=(x<=hit[1]))
            if hit[0]<x<=hit[1]: slagcut(s,-.15)
            for i,(o,cx,cy,vx,vy,vz,w1,w2) in enumerate(CH):
                th=hit[0] if cx<-.15 else hit[1]; y=x-th; o.hide_render=y<0
                if y>=0:
                    z=.24+vz*.8*y-9.8*.95*y*y; yy=cy*1.2+vy*.9*y; fl=z<.03 and abs(yy)<1.5; o.location=(cx+vx*.35*y*(1 if i%2 else -1),yy,.03 if fl else z); o.rotation_euler=(w1*min(y,.7),w2*min(y,.7),i)
            for c in pk.children: c.hide_render=x>1.35
            sw=0
            for h,px in zip(hit,(-.75,.55)):
                if x<h+.22: Xp=px; y=x-h; sw=ss(-y,0,.30) if y<0 else ss(y,0,.22)*.7; break
            else: Xp=.55; sw=.7+ss(x,1.08,1.35)*3
            pk.location=(Xp,-.05,.26+sw*1.1); pk.rotation_euler=(R(8),R(-6-34*sw),R(-24)); shk=sum(math.exp(-(x-h)*18)*.06 for h in hit if x>=h)
            k=eo(x/(dur-3.9)); camset((lerp(-3.4,1.6,k),lerp(-7.6,-7.2,k),lerp(5.2,4.6,k)),(shk*nz(T*30,1),0,.05+shk),62,3.5,(0,-.2,.2)); key.data.energy=1250; rim.data.energy=1700
def slagcut(s,x0):
    me=s.sl.me; n=len(me.vertices); co=np.zeros(n*3,np.float32); me.vertices.foreach_get("co",co); co=co.reshape(-1,3); m=co[:,0]<x0+.12*np.sin(co[:,1]*14); co[m,2]=-.3; me.vertices.foreach_set("co",co.ravel()); me.update()
def section(k,x,d,T):
    RIP[0]=.45; place(k); s=ST[k]; g=2.9*eo((x-.10)/.55) if x>.10 else 0; s.pose(9,heat=0,slag=False,cut=0.)
    s.g2.o.location=(g*.9,-g*1.5,-g*.35); s.b[1].location=(1.3+g*.9,-g*1.5,-TH/2-.05-g*.35)
    if g>2.6: s.g2.o.hide_render=s.b[1].hide_render=True
    q=eo(x/d); camset((lerp(7.2,6.6,q),lerp(-2.9,-1.5,q),lerp(2.5,1.7,q)),(0,.0,-.06),lerp(64 if k=="C" else 74,72 if k=="C" else 98,q),5.6,(0,0,0)); aim(key,(7,-5,5),(0,0,0)); key.data.energy=1900; fill.data.energy=650; aim(rim,(-7,1.5,4.5),(-.5,0,.1)); rim.data.energy=115; rim.data.color=(1,.84,.70)
def longsec(x,d,T):
    """corte longitudinal en vivo: alma, revestimiento, gota, baño y penetración"""
    head=.55+.26*x; hideall()
    for o in LS.all: o.hide_render=False
    LS.pose(head,T); q=x/d; camset((lerp(1.5,.9,q),-8.6,lerp(1.9,1.5,q)),(head-.35,0,.24),lerp(88,112,q),4.5,(head-.3,0,0))
    a=(head-.33,-.10,.34); arcset("B",1.,a,T,e=.22); key.data.energy=900; ARC["B"].location=(a[0],-.02,.36); ARC["B"].scale=(.55,.4,.9)
    for i,o in enumerate(DR[:2]):
        ph=(T*4.5+i*.5)%1; o.hide_render=False; o.location=(head-.30-.03*ph,-.06,.52-.30*ph**1.7); o.scale=(1.2,1.2,1.4)
class LongSec:
    def __init__(s):
        s.all=[]; s.xs=np.linspace(-2.6,2.6,320); s.ys=np.concatenate([np.linspace(0,.7,36),np.linspace(.75,1.5,8)])
        s.g=Grid("lg",320,44,MW); s.f=Grid("lf",320,90,s.fm(),("heat","bead")); s.sl=Grid("ls",320,26,MS,("heat",)); s.sf=Grid("lsf",320,2,MS,("heat",)); s.all+=[s.g.o,s.f.o,s.sl.o,s.sf.o]
        s.b=box(0,.77,-TH/2-.06,5.2,1.46,TH-.12,MP,0); s.all.append(s.b); s.r=bpy.data.objects.new("lr",None); S.collection.objects.link(s.r)
        fc=mat("fluxcut",(.50,.41,.31),0,.9,bump=.6,scale=70,var=.28); cc=mat("corecut",(.66,.67,.70),1,.26,bump=.06,scale=40)
        for ri,ro,z0,m in((0,.17,.10,cc),(.17,.30,0,fc)):
            V,F=tube(ri,ro,z0,6,0,math.pi,48,24,.012 if ri else 0,3); o=mesh("lr",V,F,m,False); o.parent=s.r; s.all.append(o)
    def fm(s):
        M=heatmat("cutface",(.30,.31,.34),.6,.40,1.0,.10,60); N,L=_n(M); b=N["Principled BSDF"]; at=N.new("ShaderNodeAttribute"); at.attribute_name="bead"; m=N.new("ShaderNodeMix"); m.data_type="RGBA"; L.new(at.outputs["Fac"],m.inputs["Factor"]); m.inputs[6].default_value=(.20,.21,.24,1); m.inputs[7].default_value=(.50,.51,.54,1)
        hotdark(N,L,b,m.outputs[2],(.05,.02,.01,1),2.2); return M
    def pose(s,head,T):
        p=P["B"]; X,Y,Z,d,u,bead=field(p,s.xs,s.ys,head,66); Z=Z-.085*np.exp(-((d-.27)/.17)**2)*np.clip(1-u*u*.8,0,1)*(d>0); H=np.where(d<.6,1.,np.exp(-(d-.6)/.6))*(d>-.02)*np.clip(1.25-u*.55,0,1)*bead
        Z2=Z.copy(); Z2[:,-1]=-.14; s.g.set(X,Y,Z2,heat=np.clip(H,0,1)*.95,bead=bead,haz=np.exp(-(np.clip(np.abs(Y)-p["hw"],0,9)/.2)**2)*(1-bead)*np.clip(d/.5,0,1))
        top=Z[:,0]; v=np.linspace(0,1,90)**1.4; XX=np.repeat(s.xs[:,None],90,1); ZZ=top[:,None]*(1-v)+(-TH)*v; dd=head-XX; r=p["hw"]*1.05
        dep=-p["pen"]*1.15*np.sqrt(np.clip(1-np.clip((r-dd)/r,0,1)**2,0,1))*(dd>0)*(1+.06*np.sin(XX*6)); ins=np.clip((ZZ-dep)/.02,0,1)*(dd>0)
        hot=np.where(dd<.30,1.,np.exp(-(dd-.30)/.75))*(dd>0); ht=hot*(ins+ (1-ins)*np.exp((ZZ-dep)/.07)*.55)
        front=np.exp(dd/.10)*(dd<=0)*np.exp(ZZ/.12)*.5; s.f.set(XX,np.zeros_like(XX)-.003,ZZ,heat=np.clip(ht+front,0,1),bead=ins)
        ysl=np.linspace(0,p["hw"]*1.04,26); X,Y,Z,d,u,_=field(p,s.xs,ysl,head,66); lg=.66; zz=Z*.96+(.05+.01*np.sin(X*7))*np.clip(1.15-u**4,0,1); zz=np.where(d<lg,Z-.05,zz); hh=np.exp(-np.clip(d-lg,0,9)/.45)*.6; s.sl.set(X,Y,zz,heat=hh)
        s.sf.set(np.repeat(s.xs[:,None],2,1),np.full((320,2),-.004),np.stack([zz[:,0],np.minimum(Z[:,0],zz[:,0])],1),heat=np.repeat(hh[:,:1],2,1)*1.0)
        s.r.location=(head-.28,0,.52); s.r.rotation_euler=(0,R(14),0)
LS=LongSec()
def frame2(f):
    T=f/FPS
    for k in ORDER:
        q=TL[k]
        if T<q["t0"]+q["dur"]-1e-6: return k,T-q["t0"],T
    return ORDER[-1],T-TL[ORDER[-1]]["t0"],T
def render(f,path):
    k,t,T=frame2(f); pose(k,t+1e-4,T); bpy.context.view_layer.update()
    m=cam.matrix_world.inverted(); json.dump(dict(shot=k,t=t,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{})),open(path[:-4]+".json","w"))
    S.render.filepath=path+".tmp.png"; bpy.ops.render.render(write_still=True); os.replace(path+".tmp.png",path)
if __name__=="__main__":
    out=os.path.abspath(sys.argv[3]); os.makedirs(out,exist_ok=True)
    fr=json.load(open("/home/claude/video/b3d/need.json")) if sys.argv[4]=="need" else [int(x) for x in sys.argv[5].split(",")]
    for f in fr:
        p=f"{out}/{f:05d}.png"
        if os.path.exists(p) and sys.argv[4]=="need": continue
        t0=time.time(); render(f,p); print("OK",f,frame2(f)[0],round(time.time()-t0,1),flush=True)
