"""Séptima tanda (25/12/2026): puntas de tungsteno, carga colgada, acero y aluminio, inox con hierro, grosores y cornisa. bl/bin/python clips7.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips6.py").read().rsplit('if __name__=="__main__":',1)[0])
# ---------- puntas: cinco tungstenos de pie en un taco
R0=.27; ZP=3.3; NP=150; NA=72
def punta(k,M):
    z=ZP*(1-(np.linspace(0,1,NP))**1.5)[::-1]; o=lathe("pt_"+k,[(R0,q) for q in z],M,None,n=NA,smooth=False); [setattr(q,"use_smooth",len(q.vertices)==4) for q in o.data.polygons]
    c=gco(o.data); z=c[:,2].copy(); a=np.arctan2(c[:,1],c[:,0]); s=ZP-z; L=1.15; con=np.minimum(R0,.018+s*(R0-.018)/L); dx=dy=0
    ox=np.zeros_like(z); bl=np.zeros_like(z)
    if k=="bola": zc=.40; r=np.where(s<.80,.41*np.sqrt(np.clip(1-((s-zc)/.41)**2,0,1)),R0); r=np.maximum(r,np.where(s>.55,R0*np.clip((s-.35)/.35,0,1),0)); r*=1+.02*np.sin(a*3+1); ox=.35*np.clip(1-(s-.75)/.6,0,1)*(s>.72)
    elif k=="azul": r=con*(1+.004*np.sin(a*41)); ox=np.clip((.93-s-.05*np.sin(a*3+1))/.22,0,1); bl=np.clip(1-np.abs(s-1.15-.06*np.sin(a*2))/.62,0,1)
    elif k=="pegote":
        th=.62; r=np.maximum(con,np.where(s<th*1.5,.30*np.sqrt(np.clip(1-((s-.50)/.50)**2,0,1))*(1+.24*np.sin(a*1+s*4.1+.6)+.13*np.sin(a*3-s*7.3+1)*np.cos(s*5)+.07*np.sin(a*4+s*17)+.045*np.sin(a*7-s*13+2)),0)); dx=.09*np.exp(-((s-.5)/.4)**2); ox=np.clip(1.4*np.exp(-((s-.95)/.22)**2),0,1)*.8
    elif k=="rayas": r=con+np.where(s<L,.0088*np.sin(s*86+.25*np.sin(a))+.004*np.sin(s*171),0)*np.clip(s/.15,0,1)
    else: r=con*(1+np.where(s<L,.008*np.sin(a*31)+.005*np.sin(a*58+1),0))
    f=np.where(s<1e-4,.4,1.)*r; c[:,0]=f*np.cos(a)+dx; c[:,1]=f*np.sin(a)+dy; sco(o.data,c)
    for n,v in(("ox",ox),("bl",bl),("heat",z*0)):
        if n not in o.data.attributes: o.data.attributes.new(n,"FLOAT","POINT")
        sa(o.data,n,v)
    return o
def ptm(n,st,b): return attrmix(attrmix(mat("ptm"+n,(.43,.43,.46),1,.30,bump=b,scale=16,stretch=st,var=.16),"bl",(.05,.10,.42),.30),"ox",(.010,.011,.016),.80,.0,.06)
PK=("bola","azul","pegote","rayas","buena"); PX=[-2.5+1.25*i for i in range(5)]
PTS=[punta(k,ptm(k,(1,1,26) if k=="rayas" else (14,14,.6),.30 if k=="buena" else .12)) for k in PK]
_peg=mat("pegm",(.24,.23,.23),.8,.55,bump=.7,scale=9,var=.25); PTS[2].data.materials[0]=attrmix(attrmix(mat("ptmp",(.43,.43,.46),1,.30,bump=.15,scale=16,stretch=(14,14,.6),var=.16),"bl",(.20,.19,.185),.62,.85),"ox",(.012,.012,.015),.8,.0,.06); _s=ZP-gco(PTS[2].data)[:,2]; sa(PTS[2].data,"bl",np.clip((.98-_s)/.05,0,1))
TAC=[bx(0,0,.35,6.9,1.7,.95,mat("tac",(.60,.17,.02),0,.45,coat=.4,bump=.05,scale=12),.12)]+[cyl(.36,.05,(x,0,.84),BLK,bev=.015) for x in PX]
def escp():
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(FL,FONDO,BANCO,*TAC,*PTS); BANCO.location=(0,.4,-.37)
    for o,x in zip(PTS,PX): o.location=(x,0,.30)
def unap(i,t,dz=0.,x0=-1.5,x1=1.1,fv=(84,92)):
    escp(); k=CX(t); x=PX[i]; z=.30+ZP-.72+dz; INFO["rate"]=0
    aim(key,(x+lerp(-5.5,4.5,k),-5.5,z+3.4),(x,0,z)); key.data.energy=950; key.data.color=(1,.98,.95); aim(fill,(x+5,-7,z-.5),(x,0,z)); fill.data.energy=360; fill.data.color=(.8,.88,1); aim(rim,(x+lerp(4,-4,k),4.5,z+2.0),(x,0,z)); rim.data.energy=900; rim.data.color=(1,.80,.60)
    camset((x+lerp(x0,x1,k),-8.4,z+lerp(1.3,.7,k)),(x+.02,0,z),lerp(*fv,k),4,(x,-.2,z))
def p_bola(t,T): unap(0,t)
def p_azul(t,T): unap(1,t,-.12,1.4,-1.1)
def p_pegote(t,T): unap(2,t,0,-1.2,1.4)
def p_rayas(t,T): unap(3,t,.02,1.1,-.9,(92,104))
def p_buena(t,T): unap(4,t,0,-1.3,.9)
def p_todas(t,T):
    escp(); k=CX(t); INFO["rate"]=0; aim(key,(lerp(-7,2,k),-7,9),(0,0,2)); key.data.energy=2300; key.data.color=(1,.98,.95); aim(fill,(7,-8,3),(0,0,2)); fill.data.energy=800; fill.data.color=(.8,.88,1); aim(rim,(4,6,6),(0,0,2)); rim.data.energy=1700; rim.data.color=(1,.78,.55); camset((lerp(-3.0,2.4,k),-14.2,lerp(5.0,4.4,k)),(0,0,lerp(1.75,1.85,k)),lerp(41,43,k),11,(0,-.2,2.6))
# ---------- w_tonelada: un cordón corto y una pesa enorme
_vg=mat("vig",(.60,.13,.025),0,.45,bump=.06,scale=5,var=.10); _st=mat("acl",(.36,.38,.41),.8,.36,bump=.12,scale=7,var=.14); _ch=mat("cad",(.52,.53,.56),1,.30,bump=.12,scale=12,var=.12); _ps=mat("pes",(.055,.065,.09),.45,.42,bump=.30,scale=9,var=.22,coat=.25)
VIG=[bx(0,0,4.68,12,3.4,.36,_vg,.03),bx(0,0,6.4,12,.34,3.2,_vg,.03),bx(0,.0,8.0,12,3.4,.36,_vg,.03)]
LUG=bx(0,0,3.80,1.0,.34,1.42,_st,.05); LGH=cyl(.20,.40,(0,0,3.36),mat("luh",(.01,.01,.012),0,.9),(R(90),0,0),None,0)
def filete(sg,n=150,m=22,L=1.02,g=.27):
    xs=np.linspace(-L/2-.05,L/2+.05,n); V=[];
    for x in xs:
        e=math.sqrt(max(0,1-max(0,(abs(x)-L/2+.16)/.21)**2)); 
        for j in range(m): u=j/(m-1); a=u*math.pi/2; b=(1+.34*math.sin(math.pi*u))*.70+.0; rp=.020*math.sin((x+.10*math.cos(math.pi*(u-.5))*-1)*52)*math.sin(math.pi*u); d=(g*e)*(1/(math.cos(a)+math.sin(a))*(1+.32*math.sin(math.pi*u))+rp/g); V.append((x,sg*(.17+d*math.cos(a)),4.50-d*math.sin(a)))
    F=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(n-1) for j in range(m-1)]; o=mesh("fil",V,F if sg<0 else [f[::-1] for f in F],mat("film%d"%sg,(.66,.67,.70),1,.27,bump=.08,scale=30,var=.10),True); return own(o)
FIL=[filete(-1),filete(1)]; COL=emp("col"); COL.location=(0,0,3.36); LKS=[]
def esl(z,rot,R_=.30,r=.085,al=1.55):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r,major_segments=56,minor_segments=18); o=own(bpy.context.object); o.data.materials.append(_ch); [setattr(q,"use_smooth",True) for q in o.data.polygons]
    c=gco(o.data); c[:,1]+=np.sign(c[:,1])*R_*(al-1)*np.clip(np.abs(c[:,1])/.12,0,1); c=np.stack([c[:,0],c[:,2],c[:,1]],1); sco(o.data,c); o.rotation_euler=(0,0,R(rot)); o.location=(0,0,z); o.parent=COL; LKS.append(o)
for i in range(6): esl(-.33-.70*i,90 if i%2==0 else 0)
_zp=-.33-.70*6+.08
PES=[cyl(1.95,2.9,(0,0,_zp-2.05),_ps,(0,0,0),COL,.22,96),cyl(1.60,.30,(0,0,_zp-.52),_ps,(0,0,0),COL,.08,96),cyl(1.97,.16,(0,0,_zp-1.15),mat("pesb",(.75,.30,.03),0,.5,coat=.3),(0,0,0),COL,.02,96),cyl(1.97,.16,(0,0,_zp-2.95),mat("pesb2",(.75,.30,.03),0,.5,coat=.3),(0,0,0),COL,.02,96)]
bpy.ops.mesh.primitive_torus_add(major_radius=.40,minor_radius=.11,major_segments=56,minor_segments=18,rotation=(0,R(90),0),location=(0,0,_zp-.18)); _an=own(bpy.context.object); _an.data.materials.append(_ch); _an.parent=COL; [setattr(q,"use_smooth",True) for q in _an.data.polygons]
def w_tonelada(t,T,q=None):
    """empieza pegada al cordón y se aleja hasta ver la pesa que cuelga de él"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(FL,FONDO,*VIG,LUG,LGH,*FIL,*LKS,*PES,_an); FL.location.z=-6.2; COL.rotation_euler=(R(1.6)*math.sin(T*1.9),R(2.6)*math.sin(T*1.55+.6),0); INFO["rate"]=0
    q=ss(t,1.0,3.3) if q is None else q; k=CX(t); zc=lerp(4.12,-.55,q)
    aim(key,(-6,-9,6),(0,0,1)); key.data.energy=lerp(1500,3600,q); key.data.color=(1,.96,.9); aim(fill,(7,-9,0),(0,0,0)); fill.data.energy=lerp(420,1300,q); fill.data.color=(.75,.86,1); aim(rim,(5,6,3),(0,0,0)); rim.data.energy=2400; rim.data.color=(1,.66,.36)
    camset((lerp(-2.3,-1.0,k)-lerp(0,2.4,q),lerp(-6.4,-17.5,q),zc+lerp(-.75,1.0,q)),(.0,0,zc),lerp(92,44,q),lerp(5,14,q),(0,-.2,zc))
# ---------- x_sin_color: acero y aluminio con el mismo fuego
def barra(n,M,L=5.0,hy=.42,hz=.17,nx=230,m=28):
    a=np.linspace(0,2*np.pi,m,endpoint=False); sq=lambda v:np.sign(v)*np.abs(v)**.35; cy,cz=hy*sq(np.cos(a)),hz*sq(np.sin(a)); xs=np.linspace(-2.7,-2.7+L,nx); F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(nx-1) for j in range(m)]+[tuple(range(m)),tuple((nx-1)*m+j for j in range(m-1,-1,-1))]
    o=own(mesh(n,[(0,0,0)]*(nx*m),F,M,True,[0]*(nx*m))); return o,xs,cy,cz
_mal=mat("alub",(.80,.81,.83),1,.30,bump=.10,scale=5,stretch=(1,14,14),var=.05); BAC=barra("bac",heatmat("acb",(.24,.25,.27),.85,.40,1.5,.12,14)); BAL_=barra("bal",_mal)
XCF=.55
def ponb(B_,z0,heat=None,th=0.,neck=0.,sag=0.):
    o,xs,cy,cz=B_; w=ss_((xs-XCF+.55)/1.1); a=th*w; dx=xs[1]-xs[0]; px=xs[0]+np.concatenate([[0],np.cumsum(np.cos(a[1:])*dx)]); pz=z0-np.concatenate([[0],np.cumsum(np.sin(a[1:])*dx)]); g=np.exp(-((xs-XCF)/.42)**2); s=1-neck*g; sy=1-.45*neck*g; V=np.zeros((len(xs),len(cy),3)); lo=np.clip(-cz/.17,0,1); V[...,0]=px[:,None]+cz[None]*s[:,None]*np.sin(a)[:,None]; V[...,1]=cy[None]*sy[:,None]; V[...,2]=pz[:,None]+cz[None]*s[:,None]*np.cos(a)[:,None]-(sag*g)[:,None]*lo[None]
    sco(o.data,V.reshape(-1,3)); show(o); 
    if heat is not None: sa(o.data,"heat",np.repeat(np.clip(heat(xs),0,1)[:,None],len(cy),1).ravel())
_fl1=mat("flz",(1,1,1),emit=(.10,.32,1),es=3); 
def flama(M_,em,st,a):
    M=mat(M_,(1,1,1)); q_,l_=_n(M); lw=q_.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.35; tr=q_.new("ShaderNodeBsdfTransparent"); e_=q_.new("ShaderNodeEmission"); e_.inputs[0].default_value=(*em,1); e_.inputs[1].default_value=st; mx=q_.new("ShaderNodeMixShader"); pw=q_.new("ShaderNodeMath"); pw.operation="MULTIPLY_ADD"; pw.inputs[1].default_value=a; pw.inputs[2].default_value=1-a; l_.new(lw.outputs["Facing"],pw.inputs[0]); l_.new(pw.outputs[0],mx.inputs[0]); l_.new(e_.outputs[0],mx.inputs[1]); l_.new(tr.outputs[0],mx.inputs[2]); l_.new(mx.outputs[0],next(x for x in q_ if x.type=="OUTPUT_MATERIAL").inputs[0]); M.cycles.emission_sampling='NONE'; return M
_fA=flama("flA",(.10,.30,1),1.6,.45); _fB=flama("flB",(.35,.75,1),5.,.2); QEM=[]
for z0 in(3.15,-.35):
    e=emp("qm"); e.location=(XCF,0,z0-1.75); cyl(.24,1.0,(0,0,-.35),BRS,(0,0,0),e,.03); cyl(.33,.34,(0,0,.10),CHR,(0,0,0),e,.04); bx(-1.55,0,-.93,3.4,.26,.26,BLK,.05,par=e)
    A_=lathe("fla",[(.20,.26),(.27,.42),(.29,.62),(.25,.90),(.17,1.22),(.10,1.46),(.002,1.52)],_fA,e); B_=lathe("flb",[(.15,.26),(.15,.42),(.09,.70),(.002,.92)],_fB,e); QEM.append((e,A_,B_))
QEA=[o for o in EX if o.parent in [q[0] for q in QEM]]; PIL=[bx(-2.75,.0,1.0,.95,1.35,8.6,mat("pil",(.05,.10,.22),.3,.45,coat=.2),.08)]+[bx(-2.35,0,z0+s*.31,1.1,1.05,.26,mat("mdz%d%d"%(z0>0,s),(.60,.25,.03),0,.5,coat=.3),.05) for z0 in(3.15,-.35) for s in(-1,1)]; QLP=[point((XCF,-.5,z-.75),0,(.35,.6,1),.2) for z in(3.15,-.35)]
def x_sin_color(t,T):
    """mismo fuego: el acero (arriba) se pone rojo; el aluminio (abajo) no cambia de color y a los 2,3 s se dobla y gotea"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(FL,FONDO,*QEA,*PIL); FL.location.z=-5.2; k=CX(t); INFO["rate"]=0; h=ss(t,.1,2.6)*1.0
    ponb(BAC,3.15,lambda x:h*np.exp(-((x-XCF)/(.45+.35*k))**2)); y=ss(t,2.2,3.5); ponb(BAL_,-.35,None,R(74)*(y**1.4),.62*ss(t,2.1,3.0),.16*ss(t,1.7,2.5)*(1-.5*y))
    for (e,A_,B_),s in zip(QEM,(0,3)): j=.94+.10*nz(T*14,s); A_.scale=(1,1,j); B_.scale=(1,1,.95+.08*nz(T*19,s+1))
    for o in QLP: o.data.energy=70
    for i,o in enumerate(DR[:3]):
        a=t-(2.55+.28*i); o.hide_render=not(0<a<.85); o.data.materials[0]=_mal; o.scale=(1.7-.2*i,)*2+(2.0,); o.location=(XCF+.16+.10*i,-.1,-.85-5*a*a)
    aim(key,(-5,-8,7),(0,0,1.4)); key.data.energy=2300; key.data.color=(1,.97,.93); aim(fill,(7,-8,1),(0,0,1)); fill.data.energy=800; aim(rim,(5,6,6),(0,0,1)); rim.data.energy=1500; rim.data.color=(.75,.85,1)
    camset((lerp(2.6,1.2,k),lerp(-13.2,-12.4,k),lerp(3.6,2.9,k)),(.02,0,lerp(1.35,1.15,k)),lerp(50,53,k),8,(XCF,-.3,1.2))
# ---------- j_mixta: inox a un lado y hierro oxidado al otro, TIG
P["X"]=dict(hw=.44,h=.15,pen=.15,und=0,ex=(2.2,.85),rf=9.5,ra=.036,wob=.012); PMX=Fine("X",attrmix(attrmix(attrmix(inoxmat(),"hie",(.27,.105,.040),.88,.05,.3),"hi2",(.095,.042,.026),.92,.05,.2),"hi3",(.42,.19,.07),.9,.05,.2),170); [PMX.me.attributes.new(n,"FLOAT","POINT") for n in("hie","hi2","hi3")]; MXB=bx(0,.76,-TH/2-.045,5.22,1.52,TH-.08,mat("oxb",(.22,.085,.035),.1,.9,bump=.5,scale=9,var=.4),0)
_vn=[np.random.RandomState(i).rand(130,130)*2-1 for i in range(5)]
def _vnz(X,Y,f,i):
    u,v=(X+3)*f,(Y+3)*f; a,b=np.floor(u).astype(int),np.floor(v).astype(int); u,v=u-a,v-b; u,v=u*u*(3-2*u),v*v*(3-2*v); G=_vn[i]; g=lambda p,q:G[p%130,q%130]; return (g(a,b)*(1-u)+g(a+1,b)*u)*(1-v)+(g(a,b+1)*(1-u)+g(a+1,b+1)*u)*v
_nq=lambda X,Y,s:1.6*_vnz(X,Y,1.7*s,0)+1.0*_vnz(X,Y,4.1*s,1)+.7*_vnz(X,Y,9*s,2)+.5*_vnz(X,Y,19*s,3)
def j_mixta2(t,T,hd=None,torch=True):
    """inox (cerca) y hierro oxidado (lejos) unidos con TIG"""
    place(None); luz5(); k=CX(t); hd=-.35+.42*t if hd is None else hd; c=PMX.pose(hd,dep=.05 if torch else 0,tint=1. if torch else .78,decay=.30,heat=1. if torch else 0.); show(PMX.p.b,MXB); X,Y=c[:,0],c[:,1]; b=ga(PMX.me,"bead"); d=hd-X; lim=np.where((d>0)&(np.abs(Y)<.6),.36,0.); m=np.clip((Y-lim-.015*np.sin(X*13))/.03,0,1)*(1-b); n=_nq(X,Y,1.4); lz_=np.exp(-((np.abs(Y)-.44)/.22)**2)*np.clip((d-.2)/.4,0,1)
    sa(PMX.me,"hie",m); sa(PMX.me,"hi2",m*np.clip(np.clip(n*.8-.15,0,1)+lz_*1.1,0,1)); sa(PMX.me,"hi3",m*np.clip(-n*.8-.35,0,1)*(1-lz_)); sa(PMX.me,"haz",ga(PMX.me,"haz")*np.where(Y>.2,(b>.5)*.8,1)); c[:,2]+=m*(.020*_vnz(X,Y,22,4)+.008*n); 
    j=(np.abs(Y-.0)<.02)*(d<0); c[:,2]-=.10*np.exp(-(Y/.018)**2)*(d<0); sco(PMX.me,c); INFO["rate"]=0; px=hd-.36
    if torch: per=.80; q=(t/per)%1; dab=ss(q,.08,.28)*(1-ss(q,.42,.62)); TG.pose((px,0,.42)); tarc((px,0,.42),.05,T); filler((px+lerp(.98,.31,dab),-.05,lerp(.30,.10,dab)),hot=.35+.65*dab)
    camset((lerp(3.4,2.2,k),lerp(-5.6,-5.2,k),lerp(8.6,8.2,k)),(lerp(px*.4-.35,px*.6-.45,k),.12,.35),lerp(50,54,k),6,(px,-.1,.2)); key.data.energy=1500; fill.data.energy=560
def j_mixta(t,T):
    """la unión terminada: inox a un lado, hierro oxidado al otro; barrido de cámara"""
    j_mixta2(t,T,9.,False); sala(); BANCO.location=(0,.4,-1.13); k=CX(t); camset((lerp(2.9,-2.0,k),lerp(-5.4,-4.9,k),lerp(6.6,6.2,k)),(lerp(.45,-.35,k),.10,.0),lerp(54,57,k),6,(lerp(.4,-.3,k),0,.1)); aim(key,(lerp(-5,5,k),1.5,8),(0,0,0)); key.data.energy=1700; key.data.color=(1,.98,.95); aim(fill,(5,-7,5),(0,0,0)); fill.data.energy=700; aim(rim,(lerp(5,-5,k),6,4),(0,0,0)); rim.data.energy=700; rim.data.color=(1,.85,.7)
# ---------- t_grosor: tres chapas de 1, 2 y 3 mm con su varilla
_u=.34; GRS=[]; GRV=[]; _mg=mat("grs",(.20,.215,.24),.70,.42,bump=.12,scale=6,stretch=(8,1,8),var=.12); _mc=mat("grc",(.60,.61,.64),.9,.32,bump=.15,scale=30,var=.10)
for i,(e,v) in enumerate(((1,1.),(2,1.6),(3,2.4))):
    x=-1.95+1.95*i; GRS.append(bx(x,1.2,e*_u/2,1.62,6.4,e*_u,_mg,.03)); GRS.append(bx(x,-2.003,e*_u/2,1.56,.02,e*_u-.05,_mc,0)); GRV.append(cyl(v*_u/2,6.4,(x,.45,e*_u+v*_u/2+.004),mat("vrl%d"%i,(.74,.40,.20),1,.28,bump=.03,scale=20),(R(90),0,0),None,.012,48))
def t_grosor(t,T):
    place(None); sala(); [setattr(o,"hide_render",True) for o in BEN]; show(*GRS,*GRV); BANCO.location=(0,.4,-.25); k=CX(t); INFO["rate"]=0; aim(key,(lerp(-7,3,k),-8,8),(0,0,0)); key.data.energy=2600; key.data.color=(1,.98,.95); aim(fill,(8,-9,2),(0,0,0)); fill.data.energy=900; fill.data.color=(.8,.88,1); aim(rim,(5,8,5),(0,0,0)); rim.data.energy=2200; rim.data.color=(1,.75,.5)
    camset((lerp(-1.7,1.1,k),lerp(-14.0,-13.2,k),lerp(4.8,4.2,k)),(0,-1.2,.62),lerp(43,45,k),11,(0,-2.2,.5))
# ---------- v_cornisa: horizontal sobre una pared
P["C"]=dict(hw=.50,h=.24,pen=.2,und=0,ex=(2.2,.9),rf=11,ra=.032,wob=.04); VC=Fine("C",gmat(),150); [setattr(o,"parent",GIRO) for o in(VC.p.g.o,VC.p.b)]
def v_cornisa(t,T):
    """horizontal: la chapa está de pie y el cordón va de lado; el metal quiere descolgarse hacia abajo"""
    place(None); nave(); lz((0,0,0),1.15,1.15,1.,(-6,-7,5),(4,4,6)); k=CX(t); hd=-.8+.48*t; c=VC.pose(hd,dep=.03,decay=.6); show(VC.p.b); sa(VC.me,"pore",np.zeros(len(c))); X,Y=c[:,0],c[:,1]; b=ga(VC.me,"bead"); g=b*np.clip((hd-X)/.6,0,1); c[:,1]-=g*(.06+.05*np.sin(X*5)); c[:,2]*=1-.28*np.clip(Y/.5,-1,1)*b; sco(VC.me,c)
    RD["B"].show(True); RD["B"].pose((hd-.28,0,.36),14,5.0); rodred("B",2.6,0); arcset("B",1.,(hd-.30,0,.22),T,.28); show(SOP); INFO["rate"]=46
    ph=40; GIRO.rotation_euler=(R(90),0,R(ph)); M=Matrix.Rotation(R(ph),4,"Z")@Matrix.Rotation(R(90),4,"X")
    for q,a in INFO.get("arcs",{}).items(): v=M@Vector(a[:3]); INFO["arcs"][q]=[*v,a[3]]
    INFO["rot"]=[list(r)[:3] for r in M.to_3x3()]; INFO["gz"]=-5.3; p=M@Vector((hd-.3,0,0)); camset((lerp(-1.6,-.4,k),lerp(-9.6,-9.0,k),lerp(1.8,1.2,k)),(lerp(-.25,.0,k),0,lerp(-.05,.0,k)),lerp(56,60,k),5,tuple(p))
C=dict(p_todas=p_todas,p_bola=p_bola,p_azul=p_azul,p_pegote=p_pegote,p_rayas=p_rayas,p_buena=p_buena,w_tonelada=w_tonelada,x_sin_color=x_sin_color,j_mixta=j_mixta,j_mixta2=j_mixta2,t_grosor=t_grosor,v_cornisa=v_cornisa); FAST=dict(x_sin_color=[(2.4,3.6)])
PASO=dict(p_todas=4,p_bola=4,p_azul=4,p_pegote=4,p_rayas=4,p_buena=4,t_grosor=4,j_mixta=4)
def need(c): p=PASO.get(c,2); return [f for f in range(N) if f%p==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_dm=[o.data.materials[0] for o in DR[:3]]; _rh7=hideall
def hideall():
    _rh7(); FL.location.z=-5.5
    for o,m_ in zip(DR[:3],_dm): o.data.materials[0]=m_
    for o in QLP: o.data.energy=0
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
