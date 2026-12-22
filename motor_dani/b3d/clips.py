"""Biblioteca de clips 3D sin texto (electrodo, TIG, MIG). bl/bin/python clips.py <pct> <spp> <id[,id]|all> [frames a,b,c]"""
import sys,os,json,time
_a=sys.argv[:]; sys.argv=["amp.py",_a[1],_a[2],"x","x"]
exec(open("/home/claude/video/b3d/amp.py").read().split('if __name__=="__main__":')[0]); sys.argv=_a
D=4.0; N=120
EX=[]
def own(o): EX.append(o); return o
def lathe(name,pr,M,par,a0=0.,a1=2*math.pi,n=56,smooth=True):
    full=abs(a1-a0-2*math.pi)<1e-6; m=n if full else n+1; q=len(pr); V=[(r*math.cos(a0+(a1-a0)*i/n),r*math.sin(a0+(a1-a0)*i/n),z) for i in range(m) for r,z in pr]
    F=[(i*q+j,((i+1)%m)*q+j,((i+1)%m)*q+(j+1)%q,i*q+(j+1)%q) for i in range(n) for j in range(q)]
    if not full: F+=[tuple(range(q-1,-1,-1)),tuple(n*q+j for j in range(q))]
    o=mesh(name,V,F,M,False); o.parent=par
    if smooth:
        for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
        bpy.context.view_layer.objects.active=o
        e=o.modifiers.new("e","EDGE_SPLIT"); e.split_angle=R(32)
    return own(o)
def ring(ri,ro,z0,z1,c=.03): return [(ri,z0+c),(ri+c,z0),(ro-c,z0),(ro,z0+c),(ro,z1-c),(ro-c,z1),(ri+c,z1),(ri,z1-c)]
def sm(p,k=7):
    """perfil suavizado (Catmull-Rom) de una lista de puntos r,z"""
    q=[p[0]]+list(p)+[p[-1]]; o=[]
    for i in range(1,len(q)-2):
        for j in range(k):
            t=j/k; o.append(tuple(.5*(2*q[i][a]+(q[i+1][a]-q[i-1][a])*t+(2*q[i-1][a]-5*q[i][a]+4*q[i+1][a]-q[i+2][a])*t*t+(3*q[i][a]-q[i-1][a]-3*q[i+1][a]+q[i+2][a])*t**3) for a in(0,1)))
    return o+[p[-1]]
CUPP=[(.70,.73),(.74,.70),(.84,.70)]+sm([(.87,.73),(.90,.95),(.96,1.3),(1.0,1.7),(1.02,2.1),(1.02,2.5)])+[(.80,2.5),(.80,1.6)]
def emp(n): o=bpy.data.objects.new(n,None); S.collection.objects.link(o); return o
# ---------- materiales
def inoxmat():
    M=heatmat("inox",(.5,.5,.5),1,.27,1.0,.05,30); N_,L=_n(M); b=N_["Principled BSDF"]
    A=lambda nm:(lambda q:(setattr(q,"attribute_name",nm),q)[1])(N_.new("ShaderNodeAttribute")); bd=A("bead"); tn=A("haz")
    tc=N_.new("ShaderNodeTexCoord"); mp=N_.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(.6,26,1); n=N_.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=3; n.inputs["Detail"].default_value=7; L.new(tc.outputs["Object"],mp.inputs[0]); L.new(mp.outputs[0],n.inputs["Vector"])
    c0=N_.new("ShaderNodeValToRGB"); c0.color_ramp.elements[0].color=(.30,.31,.33,1); c0.color_ramp.elements[1].color=(.50,.51,.53,1); c0.color_ramp.elements[0].position=.3; c0.color_ramp.elements[1].position=.7; L.new(n.outputs[0],c0.inputs[0])
    m=N_.new("ShaderNodeMix"); m.data_type="RGBA"; L.new(bd.outputs["Fac"],m.inputs["Factor"]); L.new(c0.outputs[0],m.inputs[6]); m.inputs[7].default_value=(.70,.68,.64,1)
    cr=N_.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.62,.55,.38,1); e[1].position=1; e[1].color=(.05,.12,.30,1)
    for p,c in((.22,(.70,.50,.17,1)),(.42,(.66,.30,.07,1)),(.60,(.38,.08,.24,1)),(.78,(.07,.10,.46,1))): x=e.new(p); x.color=c
    L.new(tn.outputs["Fac"],cr.inputs[0]); fc=N_.new("ShaderNodeMath"); fc.operation="MULTIPLY"; fc.inputs[1].default_value=7; fc.use_clamp=True; L.new(tn.outputs["Fac"],fc.inputs[0])
    m2=N_.new("ShaderNodeMix"); m2.data_type="RGBA"; L.new(fc.outputs[0],m2.inputs["Factor"]); L.new(m.outputs[2],m2.inputs[6]); L.new(cr.outputs[0],m2.inputs[7]); hotdark(N_,L,b,m2.outputs[2],(.10,.04,.02,1),1.7); return M
MI=inoxmat(); PI=mat("pinox",(.42,.43,.45),1,.33,bump=.06,scale=4,stretch=(1,14,14),var=.12)
CER=mat("cer",(.62,.26,.19),0,.42,bump=.06,scale=30,coat=.35); CERC=mat("cerc",(.66,.27,.19),0,.75,bump=.2,scale=50,var=.1); BLK=mat("blk",(.022,.025,.032),0,.45,bump=.08,scale=30,coat=.2); COP=mat("cop",(.80,.40,.20),1,.26); COPC=mat("copc",(.70,.32,.15),.7,.45,bump=.1,scale=50)
CHR=mat("chr",(.74,.72,.70),.85,.36,bump=.05,scale=14,var=.10); TUN=heatmat("tun",(.36,.36,.39),1,.34,1.15,.10,30); ROD=heatmat("rod",(.62,.63,.66),1,.24,1.0,.04,20); WIR=heatmat("wir",(.80,.46,.26),1,.28,1.0,.03,20); BLOB=heatmat("blob",(.20,.19,.19),.8,.5,1.0,.6,9)
SOOT=mat("soot",(.05,.05,.055),.4,.7,bump=.4,scale=20)
# ---------- pieza sin escoria
P["T"]=dict(hw=.42,h=.13,pen=.15,und=0,ex=(2.2,.85),rf=9.5,ra=.034,wob=.012); P["M"]=dict(hw=.55,h=.24,pen=.2,und=0,ex=(2.4,.9),rf=11,ra=.020,wob=.03); P["L"]=dict(hw=.62,h=.13,pen=.05,und=.03,ex=(2.2,.7),rf=8,ra=.035,wob=.22); 
class Pl:
    def __init__(s,k,MG,MB): s.k=k; s.g=Grid("p"+k,len(XS),len(yn),MG); s.b=box(0,0,-TH/2-.05,5.2,3.0,TH-.1,MB,0); own(s.g.o); own(s.b)
    def pose(s,head,heat=1.,dep=0.,decay=.42,tint=0.,cool=None,pore=None,tw=.40):
        p=P[s.k]; X,Y,Z,d,u,bead=field(p,XS,yn,head,ord(s.k)); r=np.abs(Y)
        H=np.where(d<.52,1.,np.exp(-(d-.52)/decay))*(d>-.02)*np.clip(1.25-u*.55,0,1)*bead+.5*np.exp(-np.clip(r-p["hw"],0,9)/.10)*np.exp(-np.abs(d-.3)/.3)*(1-bead)
        if cool is not None: H=np.clip(cool(X),0,1)*(bead*np.clip(1.2-u*.4,0,1)+(1-bead)*np.exp(-np.clip(r-p["hw"],0,9)/.16)*.8)*(d>0)
        else: H=H*heat
        Z=Z-dep*np.exp(-((d-.36)/.24)**2)*np.clip(1-u*u*.8,0,1)*(d>0)
        if tint:
            q=np.clip(1-(r-p["hw"])/(tw*(1+.10*np.sin(X*3.1)+.05*np.sin(X*9))),0,1); tn=np.where(bead>.5,.23+.13*np.sin((d+(Y/p["hw"])**2*p["hw"]*.75)*p["rf"]*2.2+1)-.10*u,q*.98); tn=tn*tint*np.clip((d-.6)/1.0,0,1)*np.clip(1-H*1.6,0,1)
        else: tn=np.exp(-(np.clip(r-p["hw"],0,9)/.22)**2)*(1-bead)*np.clip(d/.5,0,1)
        pk_=np.zeros_like(X)
        if pore:
            for x,y,rr in pore:
                if head-x<.42: continue
                q=np.sqrt((X-x)**2+(Y-y)**2)/rr; a=min(1,(head-x-.42)/.15); Z=Z+a*(-.19*np.exp(-q**4)+.030*np.exp(-((q-1.35)/.3)**2)); bead=np.where(q<1.05,bead*(1-a),bead); pk_=np.maximum(pk_,a*np.clip((1.02-q)/.22,0,1)); H=np.where(q<.95,H*(1-.75*a),H); tn=np.where(q<1.05,1.,tn)
        Z=Z.copy(); Z[:,0]=Z[:,-1]=-.14; Z[0,:]=Z[-1,:]=-.14; s.g.set(X,Y,Z,heat=np.clip(H,0,1),bead=bead,haz=np.clip(tn,0,1),**({"pore":pk_} if s.k=="M" else {})); s.g.o.hide_render=s.b.hide_render=False
def poremat():
    M=hmat(); N_,L=_n(M); b=N_["Principled BSDF"]; at=N_.new("ShaderNodeAttribute"); at.attribute_name="pore"
    for nm,dst in(("Base Color",(.004,.004,.005,1)),("Roughness",None)):
        src=b.inputs[nm].links[0].from_socket; m=N_.new("ShaderNodeMix"); L.new(at.outputs["Fac"],m.inputs["Factor"])
        if dst: m.data_type="RGBA"; L.new(src,m.inputs[6]); m.inputs[7].default_value=dst; L.new(m.outputs[2],b.inputs[nm])
        else: L.new(src,m.inputs[2]); m.inputs[3].default_value=1.; L.new(m.outputs[0],b.inputs[nm])
    return M
PT=Pl("T",MI,PI); PM=Pl("M",poremat(),MP); PM.g.me.attributes.new("pore","FLOAT","POINT"); PL_=Station("L",(0,0,0),MW,MS,MP); [own(o) for o in(PL_.g.o,PL_.g2.o,PL_.sl.o,PL_.sl2.o,PL_.face,*PL_.b)]
# ---------- antorcha TIG (punta del tungsteno en el origen, eje +z)
def heatz(o,f):
    me=o.data; a=me.attributes.get("heat") or me.attributes.new("heat","FLOAT","POINT"); z=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get("co",z); a.data.foreach_set("value",np.clip(f(z.reshape(-1,3)[:,2]),0,1).astype(np.float32)); me.update()
class Tig:
    def __init__(s,sec=False):
        a1=math.pi if sec else 2*math.pi; s.r=emp("tig"); r0=len(EX); r=s.r
        s.w=lathe("tun",[(.002,0)]+[(.012+.148*i/8,.02+.42*i/8) for i in range(9)]+[(.16,.44+i*.2) for i in range(1,30)]+[(.002,6.3)],TUN,r)
        if sec:
            lathe("cup",CUPP,CERC,r,0,a1); lathe("col",ring(.165,.40,1.75,4.2),COPC,r,0,a1); lathe("dif",ring(.40,.62,2.15,4.2),mat("brc",(.62,.42,.16),.7,.45),r,0,a1); lathe("bod",[(.80,2.45),(1.12,2.5),(1.14,3.2),(1.0,4.2),(.62,4.2),(.80,3.0)],BLK,r,0,a1)
        else:
            lathe("cup",CUPP,CER,r); lathe("bod",ring(.3,1.13,2.48,2.95,.06),BLK,r); lathe("bo2",ring(.3,.88,2.95,5.4,.1),BLK,r); lathe("cb",ring(.17,.55,1.7,2.4),COP,r)
        s.all=EX[r0:]
    def pose(s,tip,tilt=-15.,hot=1.):
        for o in s.all: o.hide_render=False
        s.r.location=tip; s.r.rotation_euler=(0,R(tilt),0); heatz(s.w,lambda z:hot*(.95*np.exp(-z/.30)+.05*np.exp(-z/1.)))
TG=Tig(); TS=Tig(True)
def rodmk(rad,L,M):
    V,F=tube(0,rad,0,L,n=20,nz=60); o=mesh("fr",V,F,M,False); own(o)
    for q in o.data.polygons: q.use_smooth=abs(q.normal.z)<.5
    return o
FR=rodmk(.115,8,ROD)
def filler(tip,el=17.,az=-10.,hot=1.):
    v=Vector((math.cos(R(el))*math.cos(R(az)),math.cos(R(el))*math.sin(R(az)),math.sin(R(el)))); FR.location=tip; FR.rotation_mode="QUATERNION"; FR.rotation_quaternion=v.to_track_quat("Z","Y"); FR.hide_render=False; heatz(FR,lambda z:hot*np.exp(-z/.22))
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=36,ring_count=24); BB=own(bpy.context.object); BB.data.materials.append(BLOB)
for v in BB.data.vertices: v.co*=1+.07*math.sin(v.co.x*3+v.co.z*2+1)+.03*math.sin(v.co.y*7)
for q in BB.data.polygons: q.use_smooth=True
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=16); FD=own(bpy.context.object); FD.data.materials.append(dropm); 
for q in FD.data.polygons: q.use_smooth=True
arct=mat("arct",(1,1,1),emit=(.62,.80,1),es=9); _q,_l=_n(arct); _lw=_q.new("ShaderNodeLayerWeight"); _lw.inputs[0].default_value=.5; _tr=_q.new("ShaderNodeBsdfTransparent"); _em=_q.new("ShaderNodeEmission"); _em.inputs[0].default_value=(.62,.80,1,1); _em.inputs[1].default_value=2.6; _mx=_q.new("ShaderNodeMixShader"); _pw=_q.new("ShaderNodeMath"); _pw.operation="POWER"; _pw.inputs[1].default_value=.42
_l.new(_lw.outputs["Facing"],_pw.inputs[0]); _l.new(_pw.outputs[0],_mx.inputs[0]); _l.new(_em.outputs[0],_mx.inputs[1]); _l.new(_tr.outputs[0],_mx.inputs[2]); _l.new(_mx.outputs[0],next(x for x in _q if x.type=="OUTPUT_MATERIAL").inputs[0])
o=lathe("arct",[(.002,-.5)]+[(.045+.215*(1-i/14)**2.1,-.5+i/14) for i in range(15)]+[(.002,.5)],arct,None); ARC["T"]=o; LP["T"]=point((0,0,0),0,(.70,.84,1),.12)
bpy.ops.mesh.primitive_ico_sphere_add(radius=.12,subdivisions=3); o=own(bpy.context.object); o.data.materials.append(arcm); ARC["M"]=o; LP["M"]=point((0,0,0),0,(.72,.84,1),.12)
def tarc(tip,surf,T,on=1.,wx=0.,wide=1.):
    o=ARC["T"]; LP["T"].data.energy=0; mid=((tip[0]*.5+(tip[0]+wx)*.5),tip[1],(tip[2]+surf)/2)
    if on>.02:
        o.hide_render=False; h=max(.05,tip[2]-surf+.05); o.location=mid; o.scale=(wide*(.95+.06*nz(T*19,3)),wide*.95,h); o.rotation_euler=(0,math.atan2(-wx,h),0); LP["T"].location=(tip[0]+.05,tip[1]-.30,mid[2]+.02); LP["T"].data.energy=120*on*(.94+.1*nz(T*17,5))
    INFO.setdefault("arcs",{})["T"]=[tip[0]+wx*.5,tip[1],mid[2],on]
# ---------- pistola MIG (punta del hilo en el origen)
class Mig:
    def __init__(s):
        s.r=emp("mig"); r0=len(EX); r=s.r; s.w=lathe("wire",[(.002,0),(.05,.0),(.07,.03)]+[(.07,.06+i*.1) for i in range(20)]+[(.002,2.1)],WIR,r)
        lathe("tipc",[(.075,1.55),(.20,1.55),(.27,1.68),(.27,2.4),(.42,2.45),(.42,3),(.075,3)],COP,r); lathe("noz",[(.80,1.20),(.84,1.17),(.96,1.17)]+sm([(.99,1.2),(1.03,1.4),(1.09,1.75),(1.13,2.2),(1.15,2.8),(1.15,3.6)])+[(.95,3.6),(.93,2.1)],CHR,r); lathe("ins",ring(.3,1.02,3.58,3.95,.05),BLK,r); lathe("nec",ring(.3,.62,3.9,8,.05),COP,r); lathe("sot",ring(.70,.83,1.24,1.5),SOOT,r); s.all=EX[r0:]
    def pose(s,tip,tilt=-14.):
        for o in s.all: o.hide_render=False
        s.r.location=tip; s.r.rotation_euler=(0,R(tilt),0); heatz(s.w,lambda z:np.exp(-z/.22))
MG=Mig()
LAMPS=[o for o in S.objects if o.type=="MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith("lamp")]
_h=hideall
def hideall():
    _h(); rim.data.color=(1,.52,.22); key.data.color=(1,.93,.86); fill.data.color=(.5,.68,1)
    for o in EX: o.hide_render=True
    for k in "TM": LP[k].data.energy=0
    for o in LAMPS: o.hide_render=True
CX=lambda t:t/D
# ---------- clips
def e_corto(t,T):
    place("B"); weld("B",-.15+.26*t,T,L=5.0); rodred("B",3,0); k=CX(t); INFO["rate"]=22
    for i,o in enumerate(DR[:2]):
        ph=(T*5.5+i*.5)%1; a=INFO["arcs"]["B"]; o.hide_render=False; o.scale=(1,1,1); o.location=(a[0]+.02,a[1]-.06,a[2]+.12-.26*ph**1.6)
    camset((lerp(4.6,3.2,k),lerp(-7.6,-8.2,k),lerp(1.55,2.2,k)),(lerp(.0,.45,k),0,.72),66,3.2,(lerp(-.3,.7,k),-.3,.25)); key.data.energy=1500
def e_largo(t,T):
    place(None); k=CX(t); hd=-.35+.20*t; lf=.62*ss(t,.5,1.5)*(1+.10*math.sin(T*7)); wob=.10*(nz(T*5,3)-.5)*2*ss(t,.6,1.4); on=1 if nz(T*9,4)>.16 or t<.8 else .25
    PL_.pose(hd,heat=.95); px=hd-.34; tz=.36+lf; RD["A"].show(True); RD["A"].pose((px+wob,0,tz),12+4*wob,5.2); rodred("A",4,.05); arcset("A",on,(px+wob*.3,-.05,tz-.13-lf*.42),T,.30+lf*.95,1.25)
    ARC["A"].scale=((.42+.25*nz(T*21,8)),.42,(.30+lf*.9)/.24); INFO["rate"]=18+115*ss(t,.6,1.5); INFO["spread"]=1.35; INFO["arcs"]["A"][2]=tz-.2-lf*.5
    for i,o in enumerate(DR[:3]):
        ph=(T*2.6+i/3)%1; o.hide_render=lf<.2; o.scale=(1.15,1.15,1.3); o.location=(px+wob*(1-ph)+.16*(h1(int(T*2.6+i/3)*7+i)-.5)*ph,-.10,tz-.02-(tz-.12)*ph**1.7)
    camset((lerp(-3.4,-2.4,k),lerp(-9.0,-8.4,k),lerp(2.0,1.6,k)),(.12,0,1.02),lerp(60,64,k),3.4,(px,-.2,.4)); key.data.energy=1300
def e_pegado(t,T):
    place("A"); x=t+1.95; on=stutter(T) if x<2.95 else 0; head=.10+.20*min(x,2.95); dn=-.26*ss(x,2.9,3.05); cool=math.exp(-max(0,x-3.05)/.6) if x>3.05 else 1; pull=0
    for a in(3.55,4.25,4.95):
        if x>a: y=x-a; pull=max(pull,(math.sin(clamp(y/.34)*math.pi)**.8 if y<.34 else abs(math.sin((y-.34)*16))*.10*math.exp(-(y-.34)*9)))
    s=ST["A"]; ang=R(15)*pull; piv=-2.6; s.root.rotation_euler=(0,-ang,0); s.root.location=(piv+2.6*math.cos(ang),0,2.6*math.sin(ang)); b=s.root.location
    s.pose(head,heat=cool*.95,lag=lerp(.62,.06,ss(x,2.98,3.45))); px=head-P["A"]["hw"]*.55; tz=.30+P["A"]["h"]*.35+dn; pt=Matrix.Rotation(-ang,3,"Y")@Vector((px,0,tz))
    RD["A"].show(True); RD["A"].pose((b[0]+pt[0],0,b[2]+pt[2]),14-math.degrees(ang)*.4,4.3,.6*pull); rodred("A",3*cool+.05,.0); arcset("A",on,(b[0]+pt[0]-.04,0,b[2]+pt[2]-.13),T); INFO["rate"]=16
    k=CX(t); sh=.03*pull; camset((lerp(4.8,3.9,k),lerp(-10.6,-9.8,k),lerp(3.2,2.5,k)),(.55+sh*nz(T*20,1),0,1.75+.25*pull),50,4,(px,-.2,.3)); key.data.energy=1500 if x<3 else 1250
def e_escoria(t,T):
    hit=[.75,1.30,1.85]; s=ST["B"]; place("B"); s.pose(9,heat=0,slag=t<=hit[2]); lim=[-.75,.35]
    for h,q in zip(hit,lim):
        if t>h: qx=q; slagcut(s,qx) if t<=hit[2] else None
    for i,(o,cx,cy,vx,vy,vz,w1,w2) in enumerate(CH):
        th=hit[0] if cx<-.75 else hit[1] if cx<.35 else hit[2]; y=t-th; o.hide_render=y<0
        if y>=0:
            z=.24+vz*.85*y-9.8*.8*y*y; yy=cy*1.2+vy*.9*y; fl=z<.03 and abs(yy)<1.5; o.location=(cx+vx*.4*y*(1 if i%2 else -1),yy,.03 if fl else z); o.rotation_euler=(w1*min(y,.75),w2*min(y,.75),i)
    X_=(-1.15,-.15,.85)
    for h,px in zip(hit,X_):
        if t<h+.27: Xp=px; y=t-h; sw=ss(-y,0,.28) if y<0 else ss(y,0,.27)*.75; break
    else: Xp=.85; sw=.75+ss(t,2.12,2.6)*3.4
    for c in pk.children: c.hide_render=t>2.65
    pk.location=(Xp,-.05,.26+sw*1.1); pk.rotation_euler=(R(8),R(-6-34*sw),R(24)); shk=sum(math.exp(-(t-h)*18)*.07 for h in hit if t>=h)
    k=eo(t/D); camset((lerp(3.9,.4,k),lerp(-7.2,-5.6,k),lerp(3.4,2.6,k)),(shk*nz(T*30,1)+lerp(-.35,0,k),0,.10+shk),lerp(52,58,k),3.8,(0,-.2,.2)); key.data.energy=1150; rim.data.energy=700; rim.data.color=(1,.78,.58); aim(rim,(lerp(5,-6,ss(t,1.9,4)),7,6),(0,0,0))
def tiglight(): rim.data.color=(.35,.60,1); rim.data.energy=750; key.data.energy=900; fill.data.energy=260
def t_aporte(t,T):
    place(None); tiglight(); per=.80; c=(t/per)%1; n=int(t/per); hd=.10+.30*per*(n+ss(c,.45,1.))-.1; dab=ss(c,.08,.28)*(1-ss(c,.42,.62)); k=CX(t)
    PT.pose(hd,dep=.055*(1-dab*.6),tint=1.,decay=.30); px=hd-.36; TG.pose((px,0,.42)); tarc((px,0,.42),.05,T); filler((px+lerp(.98,.31,dab),-.05,lerp(.30,.10,dab)),hot=.35+.65*dab)
    g=clamp((c-.24)/.10); FD.hide_render=True; FD.scale=[.085*(1-g*.7)]*3; FD.location=(px+.38-.10*g,-.05,.11-.05*g)
    camset((lerp(-1.8,-.9,k),-8.0,lerp(4.5,3.9,k)),(px*.55+.12,0,.80),lerp(64,72,k),3.4,(px,-.3,.2)); INFO["rate"]=0
def t_contam(t,T):
    place(None); tiglight(); k=CX(t); hd=.25+.14*min(t,2.6); px=hd-.36; dip=ss(t,1.05,1.22)*(1-ss(t,1.40,1.75)); up=ss(t,2.65,3.25); bad=t>1.4; tz=.42-.44*dip+1.0*up; on=1. if t<1.18 else 0 if t<1.42 else (0 if t>2.65 else (.95 if nz(T*8,2)>.28 else .25)); cool=math.exp(-max(0,t-2.65)/.45); wx=(.30*(nz(T*6,7)-.5)*2) if bad else 0
    PT.pose(hd,dep=.05*(t<1.0),tint=.9,decay=.30,heat=cool); TG.pose((px,0,tz),hot=cool); tarc((px+wx*.2,0,tz-(.12 if bad else 0)),.06,T,on,wx,1.45 if bad else 1.)
    if bad: BB.hide_render=False; BB.scale=(.19,.18,.23); BB.location=(px-.015,0,tz+.10); heatz(BB,lambda z:cool*(.62-.16*z)); INFO["rate"]=26 if on>.3 else 0
    else: INFO["rate"]=0
    if 1.16<t<1.45: INFO["rate"]=60; INFO["arcs"]["T"][3]=max(on,.05)
    camset((lerp(-1.6,-.6,k),lerp(-8.2,-6.6,up),lerp(2.4,1.75,k)),(px*.8,0,.92+.32*up),lerp(66,72,k),3.2,(px,-.15,.3+.9*up)); key.data.energy=lerp(900,1700,up)
def t_colores(t,T):
    place(None); k=eo(t/D)*.6+.4*t/D; c=lambda X:.92*np.exp(-np.maximum(0,t*1.55-(X+2.6)*.42)/.42); P["T"]["ra"]=.042; PT.pose(9,tint=1.,cool=c,tw=.62); P["T"]["ra"]=.034
    camset((lerp(-4.6,2.9,k),lerp(-4.0,-3.6,k),lerp(4.6,3.9,k)),(lerp(-1.0,.75,k),0,.02),58,3.6,(lerp(-1.0,.7,k),-.1,.1)); aim(key,(lerp(-6,6,k),2.5,7),(0,0,0)); key.data.energy=1000; key.data.color=(1,.97,.93); rim.data.color=(1,.9,.8); rim.data.energy=600; aim(rim,(lerp(5,-5,k),6,4),(0,0,0)); fill.data.color=(.8,.88,1); fill.data.energy=420
def t_corte(t,T):
    place(None); tiglight(); k=CX(t); hd=.05+.12*t; px=hd-.36; PT.pose(hd,dep=.05,tint=1.,decay=.30); TS.pose((px,0,.42),-10); tarc((px,0,.42),.05,T); key.data.energy=620; fill.data.energy=150; aim(key,(-5,-8,7),(0,0,1.5))
    camset((lerp(1.6,.4,k),lerp(-10.4,-9.0,k),lerp(2.6,2.1,k)),(px-.12,0,lerp(1.75,1.40,k)),lerp(62,68,k),4.5,(px,-.05,1.0)); INFO["rate"]=0; INFO["gas"]=dict(o=[px,0,.42],tilt=-10,ri=.66,rc=.42,z1=2.1,z0=.72,k=1.,wind=0.,sec=1.)
def migpose(hd,T,on=1.,erratic=0.):
    c=(T*(7.5 if erratic==0 else 5+3*nz(T*3,1)))%1; short=c>.82; px=hd-.33; gap=.24*(1-ss(c,.55,.85)); o_=0. if short else (1.-.25*c)*on
    if erratic and nz(T*7,6)<.30: o_*=.25
    wb=.06*erratic*(nz(T*6,2)-.5); MG.pose((px+wb,0,.20+gap*.75)); arcset("M",o_,(px+wb,-.03,.14+gap*.35),T,.22+gap*.4,1.15); LP["M"].location=(px+wb,-.32,.35); FD.hide_render=False; FD.scale=(.06+.045*c,)*3; FD.location=(px+wb,-.0,.22+gap*.75); INFO["short"]=float(short); return px
def m_arco(t,T):
    place(None); k=CX(t); hd=-.25+.32*t; PM.pose(hd,dep=.07,decay=.5); px=migpose(hd,T); INFO["rate"]=40; key.data.energy=1500
    fill.data.energy=420; camset((lerp(3.6,2.2,k),lerp(-9.6,-9.0,k),lerp(2.6,3.3,k)),(px*.6+.02,0,1.18),lerp(56,60,k),3.6,(px,-.3,.3))
_r=random.Random(11); X0G=.10; PORES=[(X0G+i*.105+_r.uniform(-.03,.03),(-1 if i%2 else 1)*_r.uniform(.02,.33),_r.uniform(.042,.088)) for i in range(17)]
def m_poros(t,T):
    """se va el gas: arco irregular, proyecciones y poros; al final la pistola se aparta"""
    place(None); k=CX(t); te=2.75; hd=.05+.75*min(t,te); hd=min(hd,2.05); g=1-ss(t,.30,.6); on=1. if t<te else 0; up=ss(t,te+.05,te+.75); cool=math.exp(-max(0,t-te)/.45); P["M"]["ra"]=.012; PM.pose(hd,dep=.06*on,decay=.34,pore=PORES,heat=cool); P["M"]["ra"]=.020
    px=migpose(hd,T,on=on,erratic=1-g); INFO["rate"]=(30+80*(1-g))*on; INFO["spread"]=1+.3*(1-g); key.data.energy=1500; FD.hide_render=not on
    if not on: MG.pose((px-.2*up,0,.30+3.8*up)); ARC["M"].hide_render=True; LP["M"].data.energy=0; heatz(MG.w,lambda z:cool*np.exp(-z/.22)); INFO["arcs"]["M"][3]=0
    INFO["gas"]=dict(o=[px,0,.3],tilt=-14,ri=.90,rc=.45,z1=1.5,z0=1.2,k=float(1-ss(t,.7,1.1)),wind=float(ss(t,.15,.55)),sec=0.)
    q=ss(t,1.6,3.9); camset((lerp(-3.0,-1.1,q),lerp(-8.8,-5.6,q),lerp(3.6,4.7,q)),(lerp(.25,.95,q),0,lerp(.95,.12,q)),lerp(58,62,q),3.8,(lerp(px,.95,q),-.2,.2))
C=dict(e_corto=e_corto,e_largo=e_largo,e_pegado=e_pegado,e_escoria=e_escoria,t_aporte=t_aporte,t_contam=t_contam,t_colores=t_colores,t_corte=t_corte,m_arco=m_arco,m_poros=m_poros)
FAST=dict(e_pegado=[(.85,1.4),(1.55,4.)],e_escoria=[(.5,2.75)],t_contam=[(1.0,1.8)],t_aporte=[(.8*i+.04,.8*i+.52) for i in range(5)],m_poros=[(2.7,3.6)])
def need(c): return [f for f in range(N) if f%2==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
def render(c,f,p):
    t=f/30+1e-4; hideall(); C[c](t,t+ {"e":3,"t":11,"m":23}[c[0]]); bpy.context.view_layer.update(); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=t,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=INFO.get("spread",1),gas=INFO.get("gas")),open(p[:-4]+".json","w")); S.render.filepath=p+".tmp.png"; bpy.ops.render.render(write_still=True); os.replace(p+".tmp.png",p)
if __name__=="__main__":
    B="/home/claude/video/b3d/bib"; ids=list(C) if _a[3]=="all" else _a[3].split(","); fr=[int(x) for x in _a[4].split(",")] if len(_a)>4 else None
    for c in ids:
        out=f"{B}/{'t_' if fr else ''}{c}"; os.makedirs(out,exist_ok=True)
        for f in fr or need(c):
            p=f"{out}/{f:05d}.png"
            if os.path.exists(p) and not fr: continue
            t0=time.time(); render(c,f,p); print("OK",c,f,round(time.time()-t0,1),flush=True)
