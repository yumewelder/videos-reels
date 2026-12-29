"""Segunda tanda de clips 3D (22/12/2026). bl/bin/python clips2.py <pct> <spp> <id[,id]|all> [frames a,b,c]"""
import sys
exec(open("/home/claude/video/b3d/clips.py").read().rsplit('if __name__=="__main__":',1)[0])
S.cycles.use_light_tree=False
X0=[-9.]
def field(p,xs,ys,head,seed=0):
    """como en amp.py, pero con inicio de cordón redondeado en X0"""
    X,Y=np.meshgrid(xs,ys,indexing="ij"); d=head-X; wob=1+p["wob"]*(np.sin(X*5.1+seed)+.7*np.sin(X*11.3+seed*2))*.6
    r=p["hw"]*1.05; cap=lambda e:np.sqrt(np.clip(1-np.clip((r-e)/r,0,1)**2,0,1))*(e>0); k=np.minimum(cap(d),cap(X-X0[0]))
    hw=p["hw"]*wob*np.maximum(k,1e-3); u=np.abs(Y)/hw; a,b=p["ex"]; prof=np.clip(1-u**a,0,1)**b
    if p["pen"]==.18: prof=.6*prof+.4*(np.cos(np.pi*np.clip(u,0,1))*.5+.5)
    Z=p["h"]*wob**.5*prof*np.sqrt(np.clip(k,0,1)); solid=np.clip((d-.75)/.5,0,1); ph=(d+(Y/p["hw"])**2*p["hw"]*(.75 if p["und"]==0 else 1.1))*p["rf"]*2.2; Z+=RIP[0]*p["ra"]*np.sin(ph)*solid*prof**.7
    if p["und"]: Z-=p["und"]*np.exp(-((u-1.08)/.085)**2)*np.clip(d/.4,0,1)*(1+.35*np.sin(X*13))
    return X,Y,Z,d,u,np.clip((1.02-u)/.06,0,1)*(k>.05)
def ga(me,n): a=np.zeros(len(me.vertices),np.float32); me.attributes[n].data.foreach_get("value",a); return a
def sa(me,n,a): me.attributes[n].data.foreach_set("value",a.astype(np.float32)); me.update()
def gco(me): a=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get("co",a); return a.reshape(-1,3)
def sco(me,c): me.vertices.foreach_set("co",c.astype(np.float32).ravel()); me.update()
def startfix(me):
    x=gco(me)[:,0]; k=np.where(x<X0[0]+.25,np.exp(-np.clip(X0[0]+.25-x,0,9)/.16),1.)
    for n in("haz","heat"): sa(me,n,ga(me,n)*k)
def attrmix(M,name,col,rough,metal=None,spec=None):
    """donde el atributo name vale 1 se ve otro color y rugosidad"""
    N_,L=_n(M); b=N_["Principled BSDF"]; at=N_.new("ShaderNodeAttribute"); at.attribute_name=name
    s=b.inputs["Base Color"].links[0].from_socket; m=N_.new("ShaderNodeMix"); m.data_type="RGBA"; L.new(at.outputs["Fac"],m.inputs["Factor"]); L.new(s,m.inputs[6]); m.inputs[7].default_value=(*col,1); L.new(m.outputs[2],b.inputs["Base Color"])
    for nm,v in(("Roughness",rough),("Metallic",metal),("Specular IOR Level",spec)):
        if v is None: continue
        i=b.inputs[nm]; m=N_.new("ShaderNodeMix"); L.new(at.outputs["Fac"],m.inputs["Factor"]); m.inputs[3].default_value=v
        if i.links: L.new(i.links[0].from_socket,m.inputs[2])
        else: m.inputs[2].default_value=i.default_value
        L.new(m.outputs[0],i)
    return M
def cyl(r,d,loc,M,rot=(0,0,0),par=None,bev=.03,v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=v); o=bpy.context.object; o.data.materials.append(M); o.parent=par
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=2; b.limit_method="ANGLE"
    for q in o.data.polygons: q.use_smooth=abs(q.normal.z)<.5
    return own(o)
def bx(*a,par=None): o=own(box(*a)); o.parent=par; return o
def show(*g):
    for o in g: o.hide_render=False
class Fine:
    """Pl con malla fina en el centro y atributo extra 'pore'"""
    def __init__(s,k,M,ny=120):
        global yn; s.ys=np.concatenate([np.linspace(-1.5,-.95,8),np.linspace(-.9,.9,ny),np.linspace(.95,1.5,8)]); o=yn; yn=s.ys; s.p=Pl(k,M,MP); yn=o; s.me=s.p.g.me; s.me.attributes.new("pore","FLOAT","POINT")
    def pose(s,*a,**k):
        global yn; o=yn; yn=s.ys; s.p.pose(*a,**k); yn=o; return gco(s.me)
P["G"]=dict(hw=.55,h=.24,pen=.2,und=0,ex=(2.4,.9),rf=13,ra=.022,wob=.02); P["R"]=dict(hw=.52,h=.30,pen=.2,und=0,ex=(2.4,.8),rf=13,ra=.03,wob=.05); P["O"]=dict(hw=.42,h=.13,pen=.15,und=0,ex=(2.2,.85),rf=9.5,ra=.034,wob=.012); P["D"]=dict(hw=.40,h=.20,pen=.2,und=0,ex=(2.3,.8),rf=13,ra=.024,wob=.02)
# ---------- e_cebar
def e_cebar(t,T):
    """rasca como una cerilla (0,5-1,15), sube y prende (1,3), arranca el cordón"""
    place(None); k=CX(t); sc=ss(t,.45,1.15); lift=ss(t,1.12,1.42)*(1-ss(t,1.5,2.0)); on=1. if t>1.30 else 0; w=max(0,t-1.75); hd=-.35+.24*w if t>1.45 else -9; X0[0]=-.78
    grow=ss(t,1.4,2.1); hd=lerp(-.70,-.35,grow)+.26*w if on else -9; P["B"]["h"]=.23*(.35+.65*grow)
    PL2.pose(hd,heat=.98); startfix(PL2.me); sa(PL2.me,"pore",np.zeros(len(PL2.me.vertices))); P["B"]["h"]=.23; X0[0]=-9.
    x=lerp(1.35,-.45,sc) if t<1.3 else lerp(-.45,hd-.28,ss(t,1.4,2.1)); z=.03+.55*(1-ss(t,.1,.42))+.42*lift+(.30*ss(t,1.35,2.0)); tilt=lerp(24,14,ss(t,1.1,2.))
    RD["B"].show(True); RD["B"].pose((x,0,z),tilt,5.0); rodred("B",2.8*ss(t,1.2,1.9),0)
    if on: arcset("B",1. if t>1.7 or nz(T*11,4)>.3 else .35,(x-.03,0,z-.12-.08*lift),T,.26+.5*lift); INFO["rate"]=22 if t>1.6 else 60
    elif sc>.02: sp=.9 if nz(T*13,2)>.34 else .2; arcset("B",sp*.75,(x,-.05,.05),T,.13,.6); INFO["rate"]=95
    camset((lerp(2.9,2.1,k),lerp(-8.6,-7.9,k),lerp(2.2,2.5,k)),(lerp(.85,-.02,ss(t,.5,2.0)),0,.82),lerp(58,64,k),3.4,(x,-.2,.3)); key.data.energy=1500
P["B2"]=P["B"]; PL2=Fine("B",poremat())
# ---------- t_sin_gas
PO=Fine("O",attrmix(inoxmat(),"pore",(.010,.0095,.009),.97,.0,.03),110); _q=random.Random(4); PN=[(-.2+i*.13+_q.uniform(-.04,.04),_q.uniform(-.28,.28),_q.uniform(.03,.075)) for i in range(20)]
def t_sin_gas(t,T):
    """a 1,1 s se corta el argón: el cordón pasa de limpio a negro y áspero, y la punta se oscurece"""
    place(None); tiglight(); k=CX(t); tg=1.1; hd=.0+.42*t; xg=.0+.42*tg-.45; px=hd-.36; g=1-ss(t,tg-.2,tg+.25)
    c=PO.pose(hd,dep=.05,tint=1.,decay=.30); X,Y=c[:,0],c[:,1]; d=hd-X; r=np.abs(Y); bad=np.clip((X-xg)/.16,0,1)*np.clip((d-.40)/.35,0,1); inb=np.clip((.58-r-.03*np.sin(X*11)-.012*np.sin(X*31+Y*9))/.12,0,1)
    m=bad*inb; ro=np.sin(X*47+Y*31)*np.sin(Y*53-X*19); c[:,2]+=m*(r<.43)*(.012*ro+.016*np.sin(X*23+Y*11)+.010*np.sin(X*71-Y*37)-.02); pit=np.zeros(len(X))
    for x,y,rr in PN:
        if x>xg+.1 and hd-x>.5: q=np.hypot(X-x,Y-y)/rr; c[:,2]-=.10*np.exp(-q**4)
    sco(PO.me,c); hal=bad*.88*np.exp(-np.clip(r-.42,0,9)/.17); sa(PO.me,"pore",np.maximum(m*(.88+.12*np.sin(X*29+Y*17)),hal)); sa(PO.me,"haz",ga(PO.me,"haz")*(1-m))
    e=1-g; TG.pose((px,0,.42)); on=1. if e<.3 or nz(T*8,2)>.25 else .4; wx=.20*e*(nz(T*6,7)-.5)*2; tarc((px+wx*.2,0,.42),.05,T,on,wx,1+.35*e); INFO["rate"]=45*e; INFO["spread"]=.8
    INFO["gas"]=dict(o=[px,0,.42],tilt=-15,ri=.62,rc=.30,z1=.9,z0=.46,k=float(g),wind=0.,sec=0.)
    q=ss(t,1.3,3.9); camset((lerp(-1.8,-1.2,q),lerp(-8.2,-6.8,q),lerp(3.6,4.6,q)),(lerp(px*.6+.1,px-.35,q),0,lerp(.75,.42,q)),lerp(64,68,q),3.6,(px-.3*q,-.3,.2))
# ---------- m_hilo_largo
def m_hilo_largo(t,T):
    """la pistola se aleja (0,7-1,9 s): el hilo libre se alarga, se pone al rojo y salpica"""
    place(None); k=CX(t); a=ss(t,.7,1.9); ext=1.45*a; hd=-.30+.27*t; P["M"]["wob"]=.03+.10*a; PM.pose(hd,dep=.05,decay=.5,heat=1-.12*a); P["M"]["wob"]=.03
    px=migpose(hd,T,erratic=a*.9); b=MG.r.location.copy(); f=(2.1+ext)/2.1
    for o in MG.all: o.location=(0,0,0) if o is MG.w else (0,0,ext)
    MG.w.scale=(1,1,f); heatz(MG.w,lambda z:np.exp(-z/.22)+a*.55*np.clip(1-z*f/(1.55+ext),0,1)**.8); INFO["rate"]=35+95*a; INFO["spread"]=1+.35*a; key.data.energy=1500; fill.data.energy=420
    camset((lerp(3.4,2.6,k),lerp(-9.8,-10.8,a),lerp(2.6,2.9,k)),(px*.6+.02,0,lerp(1.1,1.75,a)),58,3.8,(px,-.3,.6))
# ---------- e_agujero: chapa fina que se perfora
HX=np.linspace(-2.6,2.6,340); HY=np.concatenate([np.linspace(-1.5,-1.0,7),np.linspace(-.97,.97,130),np.linspace(1.0,1.5,7)])
def holemat():
    M=hmat(); N_,L=_n(M); out=next(x for x in N_ if x.type=="OUTPUT_MATERIAL"); at=N_.new("ShaderNodeAttribute"); at.attribute_name="hole"; gt=N_.new("ShaderNodeMath"); gt.operation="GREATER_THAN"; gt.inputs[1].default_value=.5; tr=N_.new("ShaderNodeBsdfTransparent"); mx=N_.new("ShaderNodeMixShader")
    L.new(at.outputs["Fac"],gt.inputs[0]); L.new(gt.outputs[0],mx.inputs[0]); L.new(N_["Principled BSDF"].outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0]); return M
_hm=holemat(); GH=Grid("gh",340,144,_hm,("heat","bead","haz","hole")); GH2=Grid("gh2",340,144,_hm,("heat","bead","haz","hole")); own(GH.o); own(GH2.o); HE=[bx(0,y,-.07,5.2,.03,.14,MP,0) for y in(-1.5,1.5)]+[bx(x,0,-.28,.35,3.0,.28,MP,.02) for x in(-2.4,2.4)]
P["H"]=dict(hw=.46,h=.13,pen=.1,und=0,ex=(2.4,.8),rf=12,ra=.02,wob=.04)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=16); _d=own(bpy.context.object); _d.data.materials.append(WIR)
DP=[]
for i in range(4): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=16); o=own(bpy.context.object); o.data.materials.append(dropm); [setattr(q,"use_smooth",True) for q in o.data.polygons]; DP.append(o)
def e_agujero(t,T):
    """el baño crece y se hunde (0,8-1,8 s), se abre el agujero (1,85) y gotea; el electrodo se retira"""
    place(None); k=CX(t); th=.14; hd=-.15+.30*min(t,1.0)+.05*clamp(t-1,0,.9); cx=hd-.40; sag=ss(t,.7,1.85); op=ss(t,1.85,2.55); Rh=.56*op; on=1. if t<2.05 else 0; cool=math.exp(-max(0,t-2.2)/1.5)
    P["H"]["hw"]=.40+.0*sag; X,Y,Z,d,u,bead=field(P["H"],HX,HY,hd,5); ph=np.arctan2(Y,X-cx); r=np.hypot((X-cx)*.92,Y); wr=1+.07*np.sin(ph*3+1)+.05*np.sin(ph*5+2)+.02*np.sin(ph*9); r=r/wr; rp=.42+.22*sag
    pool=np.clip((rp-r)/.06,0,1); bead=np.maximum(bead,pool*(sag>.02)); H=np.where(d<.5,1.,np.exp(-(d-.5)/.55))*(d>-.02)*bead; H=np.maximum(H,pool*sag); H=np.maximum(H,.6*np.exp(-np.clip(r-max(rp,Rh),0,9)/.16)*(.4+.6*sag)); Z=Z*(1-.7*sag*np.exp(-(r/.5)**2))-.30*sag*np.exp(-(r/(.40))**2)*(1-op)
    hole=np.zeros_like(X); lip=np.zeros_like(X)
    if op>0: e=np.clip((r-Rh)/.20,0,1); lip=np.exp(-((r-Rh-.20)/.10)**2); Z=Z*e-(th+.03)*(1-e)**2.2*op+.055*lip*op; hole=np.clip(.5+(Rh-r)/.05,0,1); bead=np.maximum(bead,np.clip((.24-(r-Rh))/.14,0,1)); H=np.maximum(H,np.exp(-np.clip(r-Rh,0,9)/.16))
    H=np.clip(H*cool,0,1); hz=np.exp(-np.clip(np.minimum(np.abs(Y)-P["H"]["hw"],9),0,9)/.25)*(1-bead)*np.clip(d/.5,0,1); hz=np.maximum(hz,(1-bead)*np.exp(-np.clip(r-rp,0,9)/.3)*sag)
    show(GH.o,GH2.o,*HE); GH.set(X,Y,Z,heat=H,bead=bead,haz=np.clip(hz,0,1),hole=hole); GH2.set(X,Y,np.full_like(X,-th)-.34*sag*np.exp(-(r/.40)**2)*(1-op),heat=H*.9,bead=bead*0,haz=hz,hole=hole)
    up=ss(t,2.0,2.9); tz=.36+3.4*up-.12*sag*(1-up); RD["A"].show(True); RD["A"].pose((cx+.05-.3*up,0,tz),12,4.6); rodred("A",4*cool+.05,0); arcset("A",on,(cx+.02,0,tz-.14),T,.32,1.1); INFO["rate"]=40*(1 if t<1.7 else 2.4)*on
    for i,o in enumerate(DP):
        y=t-(1.85+.22*i); o.hide_render=not(0<y<.9); o.scale=[.075-.012*i]*3; o.location=(cx+.10*math.sin(i*2.4),.10*math.cos(i*2.4)-.1,max(-.79,-.25-6*y*y))
    q=ss(t,1.7,3.7); camset((lerp(-2.2,-1.0,q),lerp(-8.2,-5.6,q),lerp(3.2,4.7,q)),(cx+.1*(1-q),0,lerp(.75,.02,q)),lerp(62,66,q),4.2,(cx,-.2,.05)); key.data.energy=lerp(1500,1250,q)
# ---------- d_grieta
GR_=Fine("G",attrmix(hmat(),"pore",(.003,.003,.003),1.,0.,0.),260)
def crk(x): return .05*np.sin(x*3.1+.5)+.035*np.sin(x*8.3+1)+.022*np.sin(x*21)+.012*np.sin(x*47)
def d_grieta(t,T):
    """cordón que se enfría y se raja a tirones por el centro desde el cráter (1,0 / 1,6 / 2,3 s)"""
    place(None); k=eo(t/D)*.6+.4*k01(t); hd=1.35; c=GR_.pose(hd,dep=.13,cool=lambda X:(.80*math.exp(-t/.55)*np.exp(-np.abs(X-1.0)/1.4))); X,Y=c[:,0],c[:,1]
    L=.75*ss(t,.95,1.08)+.85*ss(t,1.6,1.72)+1.0*ss(t,2.3,2.45); tipx=1.12-L; w=.050*np.clip((X-tipx)/.6,0,1)**.6*(.55+.45*ss(t,1,3))*(X<1.14); y=Y-crk(X); g=np.where(w>1e-4,np.exp(-(y/np.maximum(w,1e-4))**4),0); c[:,2]+=-.29*g; sco(GR_.me,c); sa(GR_.me,"pore",np.where(w>1e-4,np.clip(2*np.exp(-(y/np.maximum(w*1.42,1e-4))**8),0,1),0)); sa(GR_.me,"heat",ga(GR_.me,"heat")*(1-g)*np.where(ga(GR_.me,"bead")>.3,1,np.clip((hd-.5-X)/.5,0,1)))
    sh=sum(math.exp(-(t-h)*16)*.03 for h in(.97,1.62,2.32) if t>=h); camset((lerp(2.6,-1.5,k),lerp(-4.8,-4.4,k),lerp(4.4,4.1,k)),(lerp(.75,-.35,k)+sh*nz(T*30,1),0,.05+sh*.6),60,4.2,(lerp(.75,-.35,k),-.05,.2)); aim(key,(lerp(4,-5,k),3.2,5),(0,0,0)); key.data.energy=800; rim.data.energy=420; rim.data.color=(1,.80,.62); fill.data.energy=430
k01=lambda t:t/D
# ---------- d_deforma: la chapa se levanta al enfriar
DR_=[emp("dl"),emp("dr")]; DB=[bx(0,sg*.75,.12,5.2,1.5,.24,mat("dpl",(.20,.215,.24),.7,.40,bump=.12,scale=6,stretch=(1,8,8),var=.12),.012,par=e) for sg,e in zip((-1,1),DR_)]
DT=bx(0,0,-.10,5.6,3.5,.18,mat("dtb",(.42,.44,.47),.6,.38,bump=.08,scale=8,stretch=(1,10,1),var=.08),.02)
PD=Fine("D",poremat(),110); _ix=np.where(np.abs(PD.ys)<=.43)[0]; DF=own(mesh("dfz",[(0,0,0)]*(len(_ix)+1),[(i,i+1,len(_ix)) for i in range(len(_ix)-1)],mat("dfz",(.40,.41,.43),.5,.40,bump=.12,scale=30,var=.12),False))
def d_deforma(t,T):
    """chapa recién soldada, al rojo: al enfriar tira y los lados se levantan (0,7-3,3 s)"""
    place(None); k=CX(t); q=ss(t,.6,3.3); th=R(12)*q; lift=-.42; c=PD.pose(9,cool=lambda X:.95*np.exp(-np.maximum(0,t-.15*(X+2.6)*.6)/.95)); PD.p.b.hide_render=True; show(*DB,DT); sa(PD.me,"pore",np.zeros(len(c))); Y=c[:,1].copy(); Z=np.maximum(c[:,2],-.02)+.242; sg=np.sign(Y); a=np.abs(Y); c[:,1]=sg*np.maximum(0,a*math.cos(th)-Z*math.sin(th)); c[:,2]=a*math.sin(th)+Z*math.cos(th); sco(PD.me,c)
    row=c.reshape(len(XS),-1,3)[-3][_ix]; sco(DF.data,np.vstack([np.column_stack([np.full(len(_ix),2.607),row[:,1],row[:,2]]),[2.607,0,.03]])); DF.location=(0,0,lift); show(DF)
    for e,g_ in zip(DR_,(-1,1)): e.rotation_euler=(g_*th,0,0); e.location=(0,0,lift)
    PD.p.g.o.location=(0,0,lift); DT.location=(0,0,lift-.10); camset((lerp(10.2,9.4,k),lerp(-2.0,-.7,k),lerp(2.6,1.35,k)),(1.6,0,lift+.34),lerp(72,78,k),7,(2.5,0,lift+.1)); aim(key,(8,-5,6),(1,0,0)); key.data.energy=1700; fill.data.energy=700; aim(rim,(-3,5,4),(0,0,0)); rim.data.energy=700
# ---------- p_pasadas: bisel en V que se llena pasada a pasada
ZB,ZT=-1.35,0.; TA=math.tan(R(31)); GAP=.10; wv=lambda z:GAP+(z-ZB)*TA
def vplate(sg):
    pr=[(wv(ZB),ZB),(wv(ZT),ZT),(1.55,ZT),(1.55,ZB)]; V=[(x,sg*y,z) for x in(-2.6,2.6) for y,z in pr]; n=4; F=[tuple(range(4)),tuple(range(7,3,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    o=mesh("vp",V,[f if sg<0 else f[::-1] for f in F],mat("vp%d"%sg,(.17,.185,.21),.55,.42,bump=.12,scale=6,stretch=(1,8,8),var=.12),False); return own(o)
VP=[vplate(-1),vplate(1)]; LV=[ZB-.10,-1.02,-.66,-.30,.0]; PAS=[]
def passmk(i):
    m=26; y=np.linspace(-1,1,m); z0=LV[i]; z1=LV[i+1] if i<4 else .20
    if i==0: up=[(v*wv(z1)*1.04,z1-.05*(1-v*v)) for v in y]; lo=[(v*(wv(ZB)+.05),ZB-.13*(1-v*v)**.6) for v in y[::-1]]
    elif i<4: up=[(v*(wv(z1)+.03),z1-.06*(1-v*v)) for v in y]; lo=[(v*(wv(z0)+.03),z0-.13*(1-v*v)) for v in y[::-1]]
    else: up=[(v*(wv(0)+.14),.0+.17*(1-abs(v)**2.4)**.8) for v in y]; lo=[(v*(wv(z0)+.05+.10*(1-abs(v))),z0-.13*(1-v*v)) for v in y[::-1]]
    pr=np.array(up+lo); n=len(pr); nx=130; F=[(a*n+b,a*n+(b+1)%n,(a+1)*n+(b+1)%n,(a+1)*n+b) for a in range(nx-1) for b in range(n)]; M=heatmat("ps%d"%i,[(.56,.57,.60),(.40,.42,.46),(.60,.61,.63),(.42,.44,.48),(.62,.63,.66)][i],.85,.36,1.0,.12,24)
    o=mesh("ps",[(0,0,0)]*(nx*n),F,M,False,[0]*(nx*n)); [setattr(q,"use_smooth",True) for q in o.data.polygons]; own(o); cp=mesh("pc",[(0,0,0)]*n,[tuple(range(n))],mat("pc%d"%i,[(.30,.31,.33),(.215,.225,.245),(.31,.32,.34),(.22,.23,.25),(.33,.34,.36)][i],.45,.40,bump=.12,scale=34,stretch=(1,1,2.6),var=.16),False); own(cp); return o,cp,pr,n,nx
PAS=[passmk(i) for i in range(5)]
def p_pasadas(t,T):
    """cinco pasadas: raíz, rellenos y peinado; cada una avanza hacia la cámara y enseña su sección"""
    place(None); k=CX(t); per=.72; show(*VP); act=None; oz=1.0
    for o in VP: o.location=(0,0,oz)
    for i,(o,cp,pr,n,nx) in enumerate(PAS):
        y=(t-.10-i*per)/(per-.10)
        if y<=0: continue
        hd=lerp(-2.6,2.62,clamp(y)); show(o); xs=np.linspace(-2.6,min(hd,2.615),nx); d=hd-xs; kk=np.sqrt(np.clip(1-np.clip((.35-d)/.35,0,1)**2,0,1)) if y<1 else np.ones(nx); cy,cz=0,pr[n//2:,1].min()+.04
        rp=.012*np.sin(xs*26)*(pr[:n//2,1].max()>-9); V=np.zeros((nx,n,3)); V[...,0]=xs[:,None]; V[...,1]=cy+(pr[:,0]-cy)*(.55+.45*kk[:,None]); V[...,2]=cz+(pr[:,1]-cz)*(.12+.88*kk[:,None]); arc_=np.abs(pr[:,0])/np.abs(pr[:,0]).max(); V[:,:n//2,2]+=.014*np.sin((d[:,None]+arc_[:n//2]**2*.35)*24)*(1-arc_[:n//2]**4)
        age=max(0,t-.10-i*per-(per-.10)); h=np.exp(-d/.9)*math.exp(-age/.45); sco(o.data,V.reshape(-1,3)); o.location=(0,0,oz); sa(o.data,"heat",np.repeat(np.clip(h,0,1)[:,None],n,1).ravel())
        if y>=1: show(cp); sco(cp.data,np.stack([np.full(n,2.617+.0015*i),pr[:,0],pr[:,1]],-1)); cp.location=(0,0,oz)
        else: act=(hd-.15,-.05,oz+pr[:n//2,1].mean()+.16)
    if act: arcset("A",1.,act,T,.26,.8); INFO["rate"]=45; INFO["spread"]=.8
    camset((lerp(9.6,8.8,k),lerp(-1.7,-1.0,k),lerp(4.9,3.5,k)),(1.7,-.02,oz-.50),lerp(76,82,k),6,(2.5,0,oz-.4)); aim(key,(8,-6,6),(1,0,0)); key.data.energy=1100; fill.data.energy=480; rim.data.energy=600
# ---------- r_radial
RG=Fine("R",attrmix(hmat(),"pore",(.74,.75,.78),.34,.62),110); GD=emp("gd"); GA=emp("ga"); GA.parent=GD; DSK=cyl(1.15,.075,(0,0,0),mat("dsk",(.16,.085,.06),0,.95,bump=.8,scale=26,var=.35),par=GA,bev=.012,v=96)
_gm=mat("dsl",(.75,.72,.66),0,.6); cyl(.46,.02,(0,0,.045),_gm,par=GA,bev=0); cyl(.20,.12,(0,0,.08),COP,par=GA); cyl(.13,.12,(0,0,.14),MT["core"],par=GA,v=6)
_gd=lathe("grd",[(1.18,.10),(1.30,.10),(1.32,.12),(1.32,.34),(1.30,.36),(.40,.36),(.40,.33),(1.18,.33)],CHR,GD,R(-20),R(200)); cyl(.42,.62,(0,0,.62),mat("ghead",(.30,.31,.33),.9,.42,bump=.1,scale=20),par=GD,bev=.10); cyl(.40,1.1,(.85,.42,.82),BLK,(0,R(90),R(26)),GD,.08); cyl(.50,3.6,(2.9,1.42,.82),MT["orange"],(0,R(90),R(26)),GD,.10)
GPS=[o for o in EX if o.parent in(GD,GA)]
def r_radial(t,T):
    """la radial avanza y deja el cordón a ras y brillante; chorro de chispas hacia atrás"""
    place(None); k=CX(t); xg=lerp(-1.75,1.05,t/D)+.03*math.sin(T*2.3); a=R(17); c=RG.pose(9,heat=0); X,Y=c[:,0],c[:,1]; ed=xg+.02+.10*(np.abs(Y)/.5)**2*-1; m=np.clip((ed-X)/.05,0,1); tgt=.012+.004*np.sin(X*60+Y*8); c[:,2]=np.where(c[:,2]>tgt,c[:,2]*(1-m)+tgt*m,c[:,2]); sco(RG.me,c)
    sc=.85+.15*np.sin(X*9+Y*70)*np.sin(Y*133); sa(RG.me,"pore",m*np.clip((.78-np.abs(Y)+.02*np.sin(X*9))/.10,0,1)*sc); hh=.45*np.exp(-np.clip(np.hypot(X-xg,Y),0,9)/.12); sa(RG.me,"heat",hh)
    show(*GPS); b=.05+.012*nz(T*25,3); GD.location=(xg+.02,1.15*math.cos(a)-.10,b+1.15*math.sin(a)); GD.rotation_euler=(a,0,0); GA.rotation_euler=(0,0,t*47)
    INFO.setdefault("arcs",{})["S"]=[xg-.05,-.08,.10,1.]; INFO["rate"]=430; INFO["dir"]=[-7.5,-.9,1.5,.9]; INFO["spread"]=1.; INFO["sl"]=.8
    camset((lerp(-3.4,-2.4,k),lerp(-7.6,-7.0,k),lerp(3.6,3.2,k)),(xg*.55-.05,.15,.42),lerp(56,60,k),4.5,(xg,-.1,.2)); key.data.energy=1300; fill.data.energy=330; rim.data.energy=1000
# ---------- t_afilar
WH=emp("wh"); WR=2.6; WZ=1.9; cyl(WR,.95,(0,0,0),mat("whl",(.27,.29,.31),0,.95,bump=.30,scale=44,var=.10),par=WH,bev=.03,v=160); cyl(1.0,1.0,(0,0,0),mat("whs",(.55,.12,.05),0,.6),par=WH); cyl(.5,1.12,(0,0,0),MT["core"],par=WH); cyl(.26,1.3,(0,0,0),MT["core"],par=WH,v=6); WHS=[o for o in EX if o.parent is WH]
TW=emp("tw"); nzz=70; TWO=lathe("two",[(.002,0)]+[(.16,.01+4.5*(i/nzz)**1.8) for i in range(1,nzz)]+[(.002,4.52)],heatmat("two",(.36,.36,.39),1,.36,1.1,.25,9),TW); BAND=lathe("bnd",ring(.150,.163,2.35,2.75,.004),mat("bnd",(.55,.42,.05),0,.5),TW); _tc=gco(TWO.data).copy(); _tr0=np.hypot(_tc[:,0],_tc[:,1]); TLEN=.85
def t_afilar(t,T):
    """la punta con bola se vuelve cono afilado; las rayas quedan a lo largo"""
    place(None); k=CX(t); q=ss(t,.35,3.2); out=ss(t,3.35,3.9); zt=WZ+WR; show(TWO,BAND,*WHS); c=_tc.copy(); z=c[:,2]; con=np.minimum(.16,.006+z*.154/TLEN); bl=np.where(z<.42,.235*np.sqrt(np.clip(1-((z-.21)/.225)**2,0,1)),.16); bl=np.maximum(bl,np.minimum(.16,z*.9)*(z>.25)); shf=(1-q)*1.35; rr=np.where(_tr0>.01,np.minimum(bl,.004+(z+shf)*.154/TLEN),0.) if q<.999 else con; an=np.arctan2(c[:,1],c[:,0]); rr=rr*(1+.03*q*np.sin(an*23)*(z<TLEN)); f=np.where(_tr0>.01,rr,0); c[:,0]=f*np.cos(an); c[:,1]=f*np.sin(an); sco(TWO.data,c); heatz(TWO,lambda z:.34*(1-out)*np.exp(-z/.35)*(t>.3))
    el=math.atan(.154/TLEN)+R(1.5); s=2.0; lift=.45*(1-ss(t,.05,.32))+.75*out; TW.scale=(s,s,s); u=Vector((-math.cos(el),0,math.sin(el))); TW.rotation_mode="QUATERNION"; TW.rotation_quaternion=u.to_track_quat("Z","Y")@__import__("mathutils").Quaternion((0,0,1),t*4.2); r0=min(.215,shf*.154/TLEN)*s; TW.location=(.62-.25*out,-.05,zt+r0+lift+.012); WH.location=(0,0,WZ); WH.rotation_euler=(R(90),t*31,0)
    on=1. if .30<t<3.36 else 0; INFO.setdefault("arcs",{})["S"]=[.25,-.12,zt+.01,on]; INFO["rate"]=300*on; INFO["dir"]=[5.6,-.35,1.0,.7]; INFO["sl"]=.8; INFO["gz"]=-3.
    camset((lerp(1.8,1.3,k),lerp(-7.4,-6.6,k),zt+lerp(2.4,2.0,k)),(.08,0,zt+.05),lerp(66,74,k),4.5,(.35,-.2,zt+.1)); aim(key,(-4,-6,zt+5),(0,0,zt)); key.data.energy=900; aim(rim,(4,6,zt+4),(0,0,zt)); rim.data.energy=700; fill.location=(6,-7,zt+1); fill.data.energy=300
# ---------- g_caudal: caudalímetro
def glassmat():
    M=mat("gls",(1,1,1),0,.05); N_,L=_n(M); out=next(x for x in N_ if x.type=="OUTPUT_MATERIAL"); lw=N_.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.35; tr=N_.new("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value=(.90,.96,1,1); g=N_.new("ShaderNodeBsdfGlossy"); g.inputs[1].default_value=.06; mx=N_.new("ShaderNodeMixShader"); ma=N_.new("ShaderNodeMath"); ma.operation="MULTIPLY_ADD"; ma.inputs[1].default_value=.75; ma.inputs[2].default_value=.05
    L.new(lw.outputs["Facing"],ma.inputs[0]); L.new(ma.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(g.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0]); return M
_n0=len(EX); BRS=mat("brs",(.80,.56,.22),1,.28,bump=.05,scale=20,var=.08); WHT=mat("wht",(.85,.86,.86),0,.5); INK=mat("ink",(.02,.02,.025),0,.6); RED_=mat("rdn",(.85,.05,.02),0,.4); TX=.62
cyl(.52,.55,(TX,0,1.02),BRS,bev=.06,v=6); cyl(.42,.35,(TX,0,4.60),BRS,bev=.06,v=6); cyl(.16,.5,(TX,0,4.9),BRS); lathe("gl",[(.36,1.28),(.40,1.28),(.40,4.45),(.36,4.45)],glassmat(),None).location=(TX,0,0); cyl(.30,.12,(TX,0,1.32),BLK); cyl(.30,.12,(TX,0,4.40),BLK)
bx(TX,.30,2.87,.42,.03,3.0,WHT,.01)
for i in range(16): bx(TX+(-.06 if i%5==0 else -.11),.275,1.62+i*.165,.30 if i%5==0 else .17,.012,.032 if i%5==0 else .018,INK,0)
bx(-.10,0,.98,1.9,.62,.52,BRS,.09); cyl(.20,2.4,(-1.9,0,.98),BRS,(0,R(90),0)); cyl(.40,.5,(-1.25,0,.98),BRS,(0,R(90),0),None,.05,6); cyl(.13,2.4,(TX,-.02,-.3),BLK)
GX,GZ=-.72,2.15; cyl(.14,.8,(GX,0,1.45),BRS); cyl(.74,.36,(GX,-.05,GZ),CHR,(R(90),0,0),None,.05); cyl(.64,.02,(GX,-.24,GZ),WHT,(R(90),0,0),None,0)
for i in range(21): a=R(225-i*13.5); r_=.55 if i%5 else .52; o=bx(GX+r_*math.cos(a),-.256,GZ+r_*math.sin(a),.07 if i%5 else .13,.012,.014 if i%5 else .026,INK,0); o.rotation_euler=(0,-a,0)
NE=emp("ne"); NE.location=(GX,-.275,GZ); bx(.20,0,0,.52,.014,.030,RED_,0,par=NE); cyl(.06,.05,(GX,-.28,GZ),INK,(R(90),0,0),None,.01)
KNB=emp("knb"); KNB.location=(TX,-.62,1.02); cyl(.36,.34,(0,0,0),mat("knb",(.05,.16,.55),0,.4,coat=.3),(R(90),0,0),KNB,.05,10); bx(0,-.18,.22,.05,.02,.18,WHT,.005,par=KNB); cyl(.12,.35,(TX,-.40,1.02),BRS,(R(90),0,0))
bpy.ops.mesh.primitive_uv_sphere_add(radius=.235,segments=40,ring_count=24); BAL=own(bpy.context.object); BAL.data.materials.append(mat("bal",(.9,.10,.03),0,.25,coat=.5)); [setattr(q,"use_smooth",True) for q in BAL.data.polygons]
GSET=EX[_n0:]
def g_caudal(t,T):
    """se abre la llave (0,5-1,8 s) y la bola sube, se pasa un poco y se queda flotando"""
    place(None); k=CX(t); show(*GSET); x=max(0,t-.62); op=ss(t,.45,1.8); lv=op*(1-.0)+(.16*math.exp(-max(0,t-1.55)*1.9)*math.sin((t-1.55)*6.5) if t>1.55 else 0); BAL.location=(TX,0,1.62+1.62*lv+.022*(nz(T*5,1)-.5)*op*2); BAL.rotation_euler=(T*3*op,0,T*7*op); KNB.rotation_euler=(0,R(-250)*op,0); NE.rotation_euler=(0,-R(225-190)+R(4)*(nz(T*3,2)-.5)*op-R(3)*op,0)
    camset((lerp(-1.9,1.1,ss(t,0,4)),lerp(-11.4,-9.6,k),lerp(3.6,3.1,k)),(lerp(-.02,.22,k),0,lerp(2.62,2.70,k)),lerp(62,62,k),7,(TX-.3,-.3,2.5)); aim(key,(-5,-8,8),(0,0,2.5)); key.data.energy=1000; aim(rim,(5,6,7),(0,0,2.5)); rim.data.energy=800; fill.location=(6,-7,4); fill.data.energy=300
# ---------- regulador de dos relojes (29/12/2026)
_n1=len(EX); FNT_=bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")
def txt(s,x,y,z,sz,par=None,M=None):
    c=bpy.data.curves.new("tx","FONT"); c.body=s; c.size=sz; c.align_x="CENTER"; c.align_y="CENTER"; c.extrude=.004; c.font=FNT_ if FNT_ else c.font; o=own(bpy.data.objects.new("tx",c)); S.collection.objects.link(o); c.materials.append(M or INK); o.location=(x,y,z); o.rotation_euler=(R(90),0,0); o.parent=par; return o
def reloj(x,z,r,mx,paso,lab,uni):
    """manómetro con números; devuelve la aguja (0 a mx)"""
    cyl(r*1.13,.44,(x,.02,z),CHR,(R(90),0,0),None,.05); cyl(r,.02,(x,-.21,z),WHT,(R(90),0,0),None,0); n=int(mx/paso)
    for i in range(n*5+1):
        a=R(225-270*i/(n*5)); b=i%5==0; o=bx(x+r*.88*math.cos(a),-.226,z+r*.88*math.sin(a),r*(.15 if b else .08),.012,r*(.035 if b else .018),INK,0); o.rotation_euler=(0,-a,0)
        if b: txt(str(int(i/5*paso)),x+r*.66*math.cos(a),-.228,z+r*.64*math.sin(a),r*.225)
    txt(uni,x,-.228,z-r*.42,r*.25,None,RED_); e=emp("ag"); e.location=(x,-.25,z); bx(r*.24,0,0,r*.80,.016,r*.050,RED_,0,par=e); cyl(r*.10,.06,(x,-.26,z),INK,(R(90),0,0),None,.01)
    q=lathe("cr",[(r*1.0,0),(.002,0)],glassmat(),None); q.rotation_euler=(R(90),0,0); q.location=(x,-.30,z); return lambda v:setattr(e,"rotation_euler",(0,-R(225-270*v/mx),0))
A1=reloj(-1.18,2.55,1.02,300,100,"","bar"); A2=reloj(1.18,2.55,1.02,30,10,"","L/min")
bx(0,.15,.85,2.9,.72,.72,BRS,.12); cyl(.17,.9,(-1.18,.10,1.35),BRS); cyl(.17,.9,(1.18,.10,1.35),BRS); cyl(.42,.55,(-1.72,.15,.85),BRS,(0,R(90),0),None,.05,6); cyl(.22,1.4,(-2.4,.15,.85),BRS,(0,R(90),0)); cyl(.62,.55,(0,-.45,.85),mat("vol23",(.05,.16,.55),0,.4,coat=.3),(R(90),0,0),None,.06,12); cyl(.16,.6,(.0,.15,.35),BRS); cyl(.13,3.,(1.0,.15,-.9),BLK); cyl(.20,.5,(1.0,.15,.40),BRS,(0,0,0),None,.03,6)
RSET=EX[_n1:]
def _reg(k,a=1.):
    place(None); show(*RSET); aim(key,(-4,-9,7),(0,0,2.2)); key.data.energy=1250; aim(rim,(5,6,7),(0,0,2.5)); rim.data.energy=900; fill.location=(6,-8,3); fill.data.energy=380; INFO["rate"]=0
def g_bares(t,T):
    """regulador de dos relojes: el de la izquierda marca 20 bar y el de litros está a cero; la cámara entra al primero"""
    k=ss(t,.1,3.2); _reg(k); A1(20+1.5*(nz(T*2,3)-.5)); A2(0.); camset((lerp(.4,-1.3,k),lerp(-12.4,-7.4,k),lerp(3.0,2.8,k)),(lerp(0,-1.12,k),0,lerp(2.05,2.45,k)),lerp(52,58,k),10,(-.6,-.2,2.5))
def g_vacia(t,T):
    """la aguja de la botella baja de 200 bar a 20 (0,5-3,6 s)"""
    k=CX(t); _reg(k); A1(lerp(200,20,ss(t,.5,3.6))); A2(0.); camset((lerp(-1.9,-1.0,k),lerp(-8.2,-7.6,k),lerp(3.1,2.8,k)),(-1.12,0,2.4),lerp(56,60,k),10,(-1.1,-.2,2.5))
def g_gatillo(t,T):
    """reloj de litros: a cero hasta que se abre el gas (1,5 s) y sube a 8 L/min"""
    k=CX(t); _reg(k); v=8*ss(t,1.45,1.75)+(1.6*math.exp(-(t-1.75)*4)*math.sin((t-1.75)*16) if t>1.75 else 0)+(.25*(nz(T*4,2)-.5) if t>1.8 else 0); A1(120); A2(v); camset((lerp(1.8,1.1,k),lerp(-8.2,-7.6,k),lerp(3.1,2.8,k)),(1.12,0,2.4),lerp(56,60,k),10,(1.1,-.2,2.5))
def g_dos(t,T):
    """los dos relojes de frente: 120 bar y 8 L/min"""
    k=CX(t); _reg(k); A1(120); A2(8+.25*(nz(T*4,2)-.5)); camset((lerp(-.7,.7,k),-13.6,2.6),(0,0,1.75),lerp(48,50,k),11,(0,-.2,2.5))
_n2=len(EX); lathe("tu23",[(.40,0),(.45,0),(.45,4.3),(.40,4.3)],glassmat(),None).location=(0,0,1.55); cyl(.74,.62,(0,0,1.42),BLK,bev=.08); cyl(.52,.20,(0,0,1.80),BLK); cyl(.50,.16,(0,0,5.85),BLK); bx(0,.36,3.7,.50,.03,3.7,WHT,.01)
for i in range(11): bx(-.10 if i%5 else -.06,.335,2.15+i*.31,.18 if i%5 else .30,.012,.022 if i%5 else .036,INK,0); (i%5==0) and txt(str(i),.16,.33,2.15+i*.31,.27)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.26,segments=40,ring_count=24); BA2=own(bpy.context.object); BA2.data.materials.append(mat("ba2",(.9,.10,.03),0,.25,coat=.5)); [setattr(q,"use_smooth",True) for q in BA2.data.polygons]; MSET=EX[_n2:]
def g_medidor(t,T):
    """medidor de bola puesto en la boquilla de la antorcha TIG: el gas llega (0,5-1,3 s) y la bola se queda en 5"""
    place(None); show(*MSET); k=CX(t); INFO["rate"]=0; v=5*ss(t,.5,1.3)+(.9*math.exp(-(t-1.3)*2.4)*math.sin((t-1.3)*8) if t>1.3 else 0)+.12*(nz(T*4,5)-.5); BA2.location=(0,0,2.15+.31*v); BA2.rotation_euler=(T*3,0,T*7); TG.pose((0,0,1.86),0,0.); TG.r.rotation_mode="XYZ"; TG.r.rotation_euler=(R(180),0,0); TG.r.scale=(.62,.62,.62)
    aim(key,(-5,-8,8),(0,0,3)); key.data.energy=1200; aim(rim,(5,6,7),(0,0,3)); rim.data.energy=900; fill.location=(6,-7,4); fill.data.energy=380; camset((lerp(-2.4,.4,k),lerp(-12.4,-11.0,k),lerp(4.4,4.0,k)),(0,0,2.75),lerp(52,56,k),10,(0,-.3,3.2))
C=dict(g_bares=g_bares,g_vacia=g_vacia,g_gatillo=g_gatillo,g_dos=g_dos,g_medidor=g_medidor)
FAST=dict(g_gatillo=[(1.4,2.2)])
def render(c,f,p):
    t=f/30+1e-4; hideall(); fill.location=(6,-7,3)
    for o in MG.all: o.location=(0,0,0)
    MG.w.scale=(1,1,1); RD["B"].show(False); C[c](t,t+{"e":3,"t":11,"m":23}.get(c[0],7)); bpy.context.view_layer.update(); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=t,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=INFO.get("spread",1),gas=INFO.get("gas"),dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02)),open(p[:-4]+".json","w")); S.render.filepath=p+".tmp.png"; bpy.ops.render.render(write_still=True); os.replace(p+".tmp.png",p)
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
