"""Sexta tanda (24/12/2026): MIG, posiciones, uniones y seguridad. bl/bin/python clips6.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips5.py").read().rsplit('if __name__=="__main__":',1)[0])
# ---------- GIRO: gira pieza, herramienta y arco juntos (posiciones)
GIRO=emp("giro")
def gmat(): return attrmix(hmat(),"pore",(.004,.004,.004),1.,0.,0.)
P["6"]=dict(hw=.60,h=.20,pen=.2,und=0,ex=(2.4,.9),rf=7.5,ra=.045,wob=.03); P["7"]=dict(hw=.50,h=.10,pen=.2,und=0,ex=(2.3,.8),rf=12,ra=.014,wob=.03); P["8"]=dict(hw=.50,h=.27,pen=.2,und=0,ex=(2.0,.9),rf=11,ra=.03,wob=.07)
P["9"]=dict(hw=.68,h=.13,pen=.2,und=0,ex=(2.4,.9),rf=11,ra=.016,wob=.02); P["0"]=dict(hw=.44,h=.30,pen=.2,und=0,ex=(2.4,.8),rf=13,ra=.022,wob=.02)
V6={k:Fine(k,gmat(),150) for k in "67890"}
SOP=bx(0,0,-1.5,.7,1.0,1.6,mat("sop",(.05,.06,.085),.6,.4),.06)
for o in [RD["A"].root,RD["B"].root,MG.r,FD,SOP]+[ARC[k] for k in "ABM"]+[LP[k] for k in "ABM"]+[q for v in V6.values() for q in(v.p.g.o,v.p.b)]: o.parent=GIRO
def gira(ry,loc=(0,0,0),gz=-5.3):
    GIRO.rotation_euler=(0,R(ry),0); GIRO.location=loc; M=Matrix.Translation(loc)@Matrix.Rotation(R(ry),4,"Y")
    for k,a in INFO.get("arcs",{}).items(): v=M@Vector(a[:3]); INFO["arcs"][k]=[*v,a[3]]
    INFO["rot"]=[list(r)[:3] for r in M.to_3x3()]; INFO["gz"]=gz
def nave(): 
    for o in BEN: o.hide_render=True
    show(FL,FONDO)
def placa(k,hd,**q): v=V6[k]; c=v.pose(hd,**q); show(v.p.b); sa(v.me,"pore",np.zeros(len(c))); return v,c
def migp(g,arc,x,y,T,tilt,on=1.,s=0,rx=0):
    c=(T*7.5+s)%1; gap=.24*(1-ss(c,.55,.85)); o_=0. if c>.82 else (1.-.25*c)*on
    for o in g.all: o.hide_render=False
    g.r.location=(x,y,.20+gap*.75); g.r.rotation_euler=(R(rx),R(tilt),0); heatz(g.w,lambda z:on*np.exp(-z/.22)); arcset(arc,o_,(x,y-.03,.14+gap*.35),T+s,.22+gap*.4,1.15); LP[arc].location=(x,y-.32,.35)
def lz(c,k=1.,f=1.,r=1.,kp=(-5,-8,7),rp=(5,7,6)): aim(key,kp,c); key.data.energy=1500*k; key.data.color=(1,.97,.93); aim(fill,(7,-8,2),c); fill.data.energy=520*f; aim(rim,rp,c); rim.data.energy=900*r; rim.data.color=(1,.72,.46)
def v_sube(t,T):
    """vertical ascendente: el electrodo sube balanceándose y el cordón queda como una escalera de escamas"""
    place(None); nave(); lz((0,0,0),1.1,1.1,1.,(-7,-6,5),(3,5,6)); k=CX(t); hd=-.9+.46*t; w=math.sin(T*5.2)*.24; placa("6",hd,dep=.04,decay=.6); RD["B"].show(True); RD["B"].pose((hd-.30,w,.36),-10,5.0); rodred("B",2.6,0); arcset("B",1.,(hd-.30,w,.22),T,.28); show(SOP); INFO["rate"]=34
    gira(-90); camset((lerp(-7.4,-6.4,k),lerp(-6.4,-5.9,k),lerp(-1.6,.6,k)),(lerp(-.45,-.35,k),0,lerp(-.15,.15,k)),lerp(56,60,k),5,(0,0,hd-.3))
def v_baja(t,T):
    """vertical descendente con MIG: baja rápido y deja un cordón fino y plano"""
    place(None); nave(); lz((0,0,0),1.1,1.1,1.,(7,-6,5),(-3,5,6)); k=CX(t); hd=-1.5+.86*t; placa("7",hd,dep=.03,decay=.5); migp(MG,"M",hd-.28,0,T,16); show(SOP); INFO["rate"]=48
    gira(90); camset((lerp(7.4,6.2,k),lerp(-6.8,-6.0,k),lerp(1.9,-.3,k)),(lerp(.65,.55,k),0,lerp(.35,-.25,k)),lerp(56,60,k),5,(0,0,-hd+.3))
def v_techo(t,T):
    """bajo techo: se ve desde abajo; el metal cuelga y caen gotas y chispas hacia la cámara"""
    place(None); nave(); lz((0,0,0),1.,1.3,1.,(-5,-7,-3),(5,4,-1)); k=CX(t); hd=-.8+.42*t; v,c=placa("8",hd,dep=0,decay=.6); X,Y=c[:,0],c[:,1]; b=ga(v.me,"bead"); c[:,2]+=b*.10*np.exp(-((hd-X-.55)/.28)**2)*np.exp(-(Y/.30)**2); sco(v.me,c)
    x=hd-.27; RD["B"].show(True); RD["B"].pose((x,0,.38),10,4.6); rodred("B",2.6,0); arcset("B",1.,(x-.03,0,.25),T,.28); INFO["rate"]=95; INFO["spread"]=.8; gira(180,(0,0,1.0),-5.3)
    for i,o in enumerate(DR[:3]):
        ph=((t+.35*i)/1.05)%1; o.hide_render=False; o.scale=(1.5-.3*i,)*2+((1.5-.3*i)*(1+.5*ph),); o.location=(-x+.12*(h1(i*7+int((t+.35*i)/1.05))-.5),-.06,.62-.25*ph-4.6*ph*ph)
    camset((lerp(3.4,2.0,k),lerp(-8.0,-7.4,k),lerp(-3.4,-3.0,k)),(lerp(-.1,-.25,k),0,-.05),lerp(56,60,k),5,(-x,0,.7))
# ---------- uniones: superficie en L o escalón con el cordón en el rincón
class Rincon:
    def __init__(s,k,L,H,top): 
        s.k,s.L,s.H=k,L,H; s.s=np.concatenate([np.linspace(0,1,26)[:-1],np.linspace(1,2,60),np.linspace(2,3,26)[1:]]); s.x=np.linspace(-2.6,2.6,320); s.g=Grid("rin"+k,320,len(s.s),hmat()); own(s.g.o); s.top=top
    def pose(s,hd,p,heat=1.,dec=.6):
        X,S_=np.meshgrid(s.x,s.s,indexing="ij"); L=s.L; d=hd-X; r=L*.95; kk=np.sqrt(np.clip(1-np.clip((r-d)/r,0,1)**2,0,1))*(d>0); kk=kk*(1+.03*np.sin(X*7)+.02*np.sin(X*17)); v=np.clip(S_-1,0,1); u=np.abs(2*v-1); H=L if s.k=="T" else s.H; mid=(S_>=1)&(S_<=2)
        fy=np.zeros_like(X); fz=v*H*(1 if s.k=="S" else 0); cy=-L*(1-v); cz=H*v; bul=(p["h"]*np.clip(1-u**2.2,0,1)**.9+p["ra"]*np.sin((d+u**2*L*.8)*p["rf"]*2.2)*np.clip((d-.5)/.4,0,1)*(1-u**4)); y=fy+(cy-fy)*kk-bul*.7071*np.minimum(kk,1); z=fz+(cz-fz)*kk+bul*.7071*np.minimum(kk,1)
        a=np.clip(S_,0,1); lo=S_<1; y=np.where(lo,-1.9+(1.9-L*kk)*a,y); z=np.where(lo,.004,z); b=np.clip(S_-2,0,1); hi=S_>2
        if s.k=="T": z=np.where(hi,L*kk+(2.3-L*kk)*b,z); y=np.where(hi,-.004,y); dist=np.where(lo,(1-a)*1.4,b*1.7)
        else: y=np.where(hi,1.55*b,y); z=np.where(hi,s.H+.004,z); dist=np.where(lo,(1-a)*1.4,b*1.5)
        bead=(mid&(kk>.05)).astype(float)*np.clip((1.02-u)/.06,0,1); hz=np.exp(-(dist/.24)**2)*(1-bead)*np.clip(d/.5,0,1); Hh=np.where(d<.52,1.,np.exp(-(d-.52)/dec))*(d>-.02)*np.clip(1.25-u*.55,0,1)*bead+.5*np.exp(-dist/.10)*np.exp(-np.abs(d-.3)/.3)*(1-bead)
        s.g.o.hide_render=False; s.g.set(X,y,z,heat=np.clip(Hh*heat,0,1),bead=bead,haz=np.clip(hz,0,1))
_mj=mat("mj",(.17,.185,.21),.6,.42,bump=.12,scale=6,stretch=(1,8,8),var=.12); RT=Rincon("T",.62,.62,0); RS=Rincon("S",.52,.46,0); TJ=[bx(0,-.35,-.215,5.2,3.1,.42,_mj,.01),bx(0,.21,1.145,5.2,.41,2.3,_mj,.01)]; SJ=[bx(0,-.20,-.215,5.2,3.4,.42,_mj,.01),bx(0,.78,.225,5.2,1.55,.46,_mj,.008)]
def rodj(px,L,T,off=.16,rx=43,H=None):
    h=(H or L)/2; pt=(px,-L*.5-off,h+off); RD["A"].show(True); RD["A"].pose(pt,12,4.6); RD["A"].root.rotation_euler=(R(rx),R(12),0); rodred("A",3,0); arcset("A",1.,(px-.03,pt[1]+.09,pt[2]-.09),T,.30); LP["A"].location=(px,pt[1]-.15,pt[2]+.12); INFO["rate"]=34
def j_esquina(t,T):
    """unión en T: el electrodo entra a 45 grados y llena el rincón"""
    place(None); lz((0,0,.4),1.15,1.2); k=CX(t); hd=-.9+.55*t; show(*TJ); RT.pose(hd,dict(h=.06,ra=.030,rf=11)); rodj(hd-.30,.62,T); camset((lerp(-4.2,-2.6,k),lerp(-8.2,-7.6,k),lerp(4.0,4.4,k)),(lerp(-.15,.1,k),-.2,.85),lerp(56,60,k),5,(hd-.3,-.4,.4))
def j_solape(t,T):
    """solape: una chapa encima de otra, cordón en el escalón"""
    place(None); lz((0,0,.2),1.15,1.2); k=CX(t); hd=-.9+.55*t; show(*SJ); RS.pose(hd,dict(h=.05,ra=.026,rf=12)); rodj(hd-.28,.52,T,.17,34,.46); camset((lerp(3.8,2.4,k),lerp(-8.4,-7.6,k),lerp(4.2,4.6,k)),(lerp(.05,.0,k),-.1,.72),lerp(56,60,k),5,(hd-.3,-.3,.3))
def j_hueco(t,T):
    """demasiada separación: el metal no hace puente, los bordes se comen y las gotas caen por el hueco"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(FL,FONDO,*HE); lz((0,0,0),1.1,1.1); k=CX(t); th=.14; hd=-.9+.45*t; X,Y=np.meshgrid(HX,HY,indexing="ij"); d=hd-X; g0=.20; me_=ss_(d/.45)*(.17+.07*np.sin(X*6.1)*np.where(Y>0,1,-1)+.05*np.sin(X*15+Y*3)); w=g0+me_; a=np.abs(Y); e=np.clip((a-w)/.13,0,1); q=np.clip(d/.35,0,1)
    lip=np.exp(-((a-w-.15)/.09)**2)*q; Z=-(th+.02)*(1-e)**2.2+.085*lip*(1+.4*np.sin(X*11)); hole=np.clip(.5+(w-a)/.04,0,1); bead=np.clip((.30-(a-w))/.07,0,1)*q; H=bead*np.where(d<.5,1.,np.exp(-(d-.5)/.55)); H=np.maximum(H,.55*np.exp(-np.clip(a-w-.28,0,9)/.12)*np.exp(-np.abs(d-.3)/.35)); hz=np.exp(-(np.clip(a-w-.28,0,9)/.24)**2)*(1-bead)*q
    show(GH.o,GH2.o); GH.set(X,Y,Z,heat=np.clip(H,0,1),bead=bead,haz=hz,hole=hole); GH2.set(X,Y,np.full_like(X,-th)-.05*lip,heat=np.clip(H*.9,0,1),bead=bead,haz=hz,hole=hole)
    x=hd-.22; sw=.20*math.sin(T*6); RD["A"].show(True); RD["A"].pose((x,sw,.34),12,4.6); rodred("A",3,0); arcset("A",1. if nz(T*8,3)>.2 else .35,(x-.03,sw,.18),T,.34,1.1); INFO["rate"]=70; INFO["gz"]=-5.3
    for i,o in enumerate(DP):
        ph=(t/.62+i/4)%1; o.hide_render=t<.25; _q=(.085-.010*i)*min(1,ph*6+.2); o.scale=(_q,_q,_q*(1+1.6*ph)); o.location=(x-.10+.12*(h1(i+4*int(t/.62+i/4))-.5),.06*math.sin(i*2),-.10-.10*ph-4.0*ph*ph)
    camset((lerp(-3.0,-1.7,k),lerp(-7.2,-6.4,k),lerp(4.6,5.2,k)),(lerp(-.35,.0,k),0,.25),lerp(58,62,k),5,(x,-.1,.05))
# ---------- MIG
MG2=Mig()
for g in(MG,MG2): g.all.append(lathe('nex',ring(.3,.62,7.9,17,.05),COP,g.r))
def m_empuje(t,T):
    """dos pistolas a la vez: delante arrastrando (cordón estrecho y alto), detrás empujando (ancho y plano)"""
    place(None); sala(); luz(1.2,1.1,.9); k=CX(t); hd=-1.15+.62*t
    for kk,y in(("0",-1.8),("9",1.8)): placa(kk,hd,dep=.03,decay=.5); V6[kk].p.g.o.location=(0,y,0); V6[kk].p.b.location=(0,y,-TH/2-.05)
    migp(MG,"M",hd-.26,-1.8,T,30,rx=-6); migp(MG2,"A",hd-.30,1.8,T,-30,s=.4,rx=-6); MG.r.scale=MG2.r.scale=(.66,)*3; BANCO.location=(0,0,-1.13); INFO["rate"]=36
    camset((lerp(-2.4,-1.4,k),lerp(-10.6,-9.8,k),lerp(12.6,13.4,k)),(lerp(-.20,-.05,k),.55,.3),lerp(50,54,k),9,(hd,-1.0,.2)); key.data.energy=3600; fill.data.energy=1200; rim.data.energy=2000
CB=Grid("cb",220,70,hmat()); CB2=Grid("cb2",220,70,mat("cbu",(.20,.19,.19),.4,.75,bump=.5,scale=16,var=.3)); own(CB.o); own(CB2.o); CBR=emp("cbr"); CB.o.parent=CB2.o.parent=CBR; P["F"]=dict(hw=.38,h=.36,pen=.05,und=0,ex=(2.7,.62),rf=13,ra=.022,wob=.06); PF=Fine("F",gmat(),110)
def m_frio(t,T):
    """cordón frío puesto encima sin fundir la chapa (0-1,6 s); un golpe (2,35 s) y se despega entero"""
    place(None); lz((0,0,.2),1.05,1.1); k=CX(t); te=1.55; hh=2.35; hd=-1.75+1.72*min(t,te); cool=math.exp(-max(0,t-te)/.30); X0[0]=-1.95; xs=np.linspace(-2.0,1.05,220); ys=np.linspace(-.44,.44,70); X,Y,Z,d,u,b=field(P["F"],xs,ys,hd,3); H=np.where(d<.4,1.,np.exp(-(d-.4)/.45))*(d>0)*cool*(b>.02)*np.clip(1.2-u*.4,0,1); inn=np.clip(Z,0,9); X0[0]=-9.
    c=PF.pose(-9); show(PF.p.b); x_,y_=c[:,0],c[:,1]; mk=np.exp(-(y_/.40)**6)*(x_>-1.95)*(x_<hd-.05)*.75; sa(PF.me,"pore",np.zeros(len(c))); sa(PF.me,"haz",mk)
    cx=(X-X)*0; kc=np.sqrt(np.clip(1-np.clip((.4-np.minimum(d,X+1.95))/.4,0,1)**2,0,1)); Yc=np.clip(Y,-P["F"]["hw"]*kc*1.02,P["F"]["hw"]*kc*1.02); CB.o.hide_render=CB2.o.hide_render=False; CB.set(X,Yc,inn+.006,heat=np.clip(H,0,1),bead=np.ones_like(X),haz=X*0); CB2.set(X,Yc,X*0+.003,heat=X*0,bead=X*0,haz=X*0)
    y=max(0,t-hh); f=clamp(y/.55); CBR.location=(.25*eo(f)+.12*min(y,1.6),-.72*eo(y/.8),max(0,3.1*y-4.6*y*y) if y<.674 else .02); zf=1-ss(y,.45,.75); CBR.location.z+=.02*(y>0); CBR.rotation_euler=(R(-62)*math.sin(min(1,y/.674)*math.pi)-R(0),R(-16)*math.sin(min(1,y/.674)*math.pi),R(9)*eo(y/.8))
    if y>=.674: CBR.location.z=.02+.10*abs(math.sin((y-.674)*13))*math.exp(-(y-.674)*7)
    if t<te+.55: up=ss(t,te,te+.5); migp(MG,"M",hd-.18-.3*up,0,T,-14,1. if t<te else 0.) if t<te else None
    if te<=t<te+.55: MG.pose((hd-.18-.4*up,0,.38+4.4*up)); heatz(MG.w,lambda z:cool*np.exp(-z/.22))
    INFO["rate"]=60 if t<te else 0; a=t-hh; 
    if t>te+.45:
        sw=1.2-1.2*ss(t,hh-.30,hh) if t<hh else .35*ss(a,.05,.3)+ss(a,.5,.9)*3.5
        for o in pk.children: o.hide_render=t>hh+1.0
        pk.location=(1.18,.05,.24+sw*1.0); pk.rotation_euler=(R(4),R(20-26*sw),R(12))
    sh=math.exp(-max(0,a)*14)*.06*(a>0); camset((lerp(-2.6,-1.2,k),lerp(-8.0,-7.0,k),lerp(4.4,4.7,k)),(lerp(-.35,-.15,k)+sh*nz(T*30,1),-.1,lerp(.55,.2,k)+sh),lerp(56,58,k),5,(-.4,-.3,.2))
BLS=[]; _rb=random.Random(9)
for i in range(120):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=16,ring_count=10); o=own(bpy.context.object); o.data.materials.append(heatmat("bls%d"%i,(.25,.24,.24),.75,.48,.75,.25,8) if i<8 else BLS[i%8][0].data.materials[0]); 
    for v in o.data.vertices: v.co*=1+.16*math.sin(v.co.x*4+i)*math.sin(v.co.z*3+i*2)
    [setattr(q,"use_smooth",True) for q in o.data.polygons]; o.data.attributes.new("heat","FLOAT","POINT"); o.parent=MG.r; an=_rb.uniform(0,2*math.pi); an=an if i%3 else R(_rb.uniform(195,300)); BLS.append((o,an,_rb.uniform(1.16,1.75),_rb.uniform(.07,.17)*(1.25 if i%5==0 else 1),0.15+3.3*(i/120)**.8))
def m_boquilla(t,T):
    """la boquilla vista de frente: las proyecciones llegan al rojo, se pegan y la van tapando"""
    place(None); nave(); lz((0,0,1.5),.75,1.0,1.0,(-4,-7,5),(4,3,5)); k=CX(t); [setattr(o,"hide_render",False) for o in MG.all]; MG.r.location=(0,0,1.6); MG.r.rotation_euler=(R(-66),R(0),R(-16)); heatz(MG.w,lambda z:z*0)
    for o,an,z,r,t0 in BLS:
        a=t-t0; o.hide_render=a<-.10
        if a<-.10: continue
        fl=clamp(-a/.10); rad=(.84 if z>1.24 else .90)-r*.45-(.26*h1(i*13) if i>45 and z>1.24 else 0); o.location=(rad*math.cos(an)*(1-.4*fl),rad*math.sin(an)*(1-.4*fl),z-1.6*fl); o.scale=(r*(1.15-.25*fl),)*2+(r*(.95),); sa(o.data,"heat",np.full(len(o.data.vertices),math.exp(-max(0,a)/.55)))
    camset((lerp(-.9,.35,k),lerp(-7.6,-6.4,k),lerp(-.1,.25,k)),(lerp(.12,.20,k),0,lerp(1.55,1.72,k)),lerp(60,68,k),5,(0,-1.1,1.1)); INFO["rate"]=0
# atasco: rodillos y nido de hilo
RL=[]; _rm=mat("rlm",(.46,.47,.50),1,.30,bump=.06,scale=30,var=.1); _rk=mat("rlk",(.05,.055,.07),0,.45,coat=.2)
for z in(2.62,.58):
    e=emp("rl"); e.location=(-1.55,0,z); e.rotation_euler=(R(90),0,0); RL.append(e); lathe("rlb",[(.18,-.30),(.94,-.30),(.97,-.27),(.97,-.10),(.945,0),(.97,.10),(.97,.27),(.94,.30),(.18,.30)],_rm,e); cyl(.34,.75,(0,0,0),_rk,par=e,v=6); [cyl(.10,.64,(.63*math.cos(a),.63*math.sin(a),0),_rk,par=e) for a in(0,2.094,4.189)]
RLS=[o for o in EX if o.parent in RL]; _gu=lathe("gui",[(.10,0),(.22,-.42),(.34,-.42),(.40,-.2),(.40,.9),(.10,.9)],COP,None); _gu.location=(1.15,0,1.6); _gu.rotation_euler=(0,R(90),0); _gb=bx(2.95,.05,1.6,1.9,1.5,1.7,BLK,.12); _gr=lathe("gir",ring(.12,.62,0,.35,.05),CHR,None); _gr.location=(1.72,0,1.6); _gr.rotation_euler=(0,R(90),0); _pn=bx(0,1.1,1.6,9.0,.3,9,mat("pnl",(.035,.06,.12),.3,.5,bump=.1,scale=8,var=.15),.05); _ps=[cyl(.10,.10,(x,.92,z),CHR,(R(90),0,0),None,.02) for x in(-3,2.9) for z in(-1.4,4.4)]; ATK=[_gu,_gb,_gr,_pn,*_ps,*RLS]
NW,NS=760,12; HIL=own(mesh("hil",[(0,0,0)]*(NW*NS),[(i*NS+j,i*NS+(j+1)%NS,(i+1)*NS+(j+1)%NS,(i+1)*NS+j) for i in range(NW-1) for j in range(NS)],mat("hlm",(.86,.46,.22),1,.24),True))
def hilo(P_,r):
    Tn=np.gradient(P_,axis=0); Tn/=np.linalg.norm(Tn,axis=1)[:,None]+1e-9; N_=np.zeros_like(P_); n=np.array([0,1.,0]); 
    for i in range(len(P_)): n=n-Tn[i]*n.dot(Tn[i]); n/=np.linalg.norm(n)+1e-9; N_[i]=n
    B_=np.cross(Tn,N_); a=np.linspace(0,2*np.pi,NS,endpoint=False); sco(HIL.data,(P_[:,None]+r*(N_[:,None]*np.cos(a)[None,:,None]+B_[:,None]*np.sin(a)[None,:,None])).reshape(-1,3)); show(HIL)
def m_atasco(t,T):
    """los rodillos empujan, el hilo se frena (0,9 s), se dobla y hace un nido entre los rodillos y la guía"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(*ATK); lz((0,0,1.6),1.0,1.1,1.,(-4,-9,7),(5,-3,7)); k=CX(t); g=ss(t,.9,3.7); n=8.5*g; u=np.linspace(0,1,NW-60); env=np.sin(np.pi*u)**.55; ph=2*np.pi*n*u; R_=g**.45*.78*env*(1+.30*np.sin(u*17+1)+.20*np.sin(u*29+2))*(.55+.45*np.sin(u*7+.6)**2); x=lerp(-1.45,1.0,u)*(1-.0)+.30*g*env*np.sin(u*11+1); y=-.30*g*env+.75*R_*np.sin(ph*.61+.9*np.sin(u*8)); z=1.6+R_*np.sin(ph)*1.0+.25*g*env; x=x+R_*(np.cos(ph)-1)*.62*env+.5*g*env*.6
    x[-1]=1.0; Q=np.stack([x,np.minimum(y,.75),z],1); A=np.stack([np.linspace(-6,-1.45,31)[:-1],np.zeros(30),np.full(30,1.6)],1); B_=np.stack([np.linspace(1.0,1.6,31)[1:],np.zeros(30),np.full(30,1.6)],1); W_=np.concatenate([A,Q,B_]); hilo(W_,.062); sp=t*3.2 if t<.9 else 2.88+(t-.9)*2.6; RL[0].rotation_euler=(R(90),0,sp); RL[1].rotation_euler=(R(90),0,-sp)
    for i,e in enumerate(RL): e.rotation_mode="XYZ"; e.rotation_euler=(R(90),(1 if i==0 else -1)*-sp,0)
    camset((lerp(-1.4,.7,k),lerp(-11.6,-10.0,k),lerp(3.0,2.6,k)),(lerp(-.55,-.35,k),0,lerp(1.62,1.68,k)),lerp(52,56,k),7,(0,-.4,1.6)); INFO["rate"]=0
# ---------- seguridad
def zincmat():
    M=attrmix(attrmix(hmat(),"zn",(.55,.58,.62),.36,1.,.5),"ox",(.80,.78,.62),.95,0.,.1); N_,L=_n(M); vo=N_.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value=4.5; tc=N_.new("ShaderNodeTexCoord"); L.new(tc.outputs["Object"],vo.inputs["Vector"]); bw=N_.new("ShaderNodeRGBToBW"); L.new(vo.outputs["Color"],bw.inputs[0]); cr=N_.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(.34,.37,.41,1); cr.color_ramp.elements[1].color=(.72,.75,.79,1); cr.color_ramp.elements[0].position=.25; cr.color_ramp.elements[1].position=.75; L.new(bw.outputs[0],cr.inputs[0])
    for m in N_:
        if m.type=="MIX" and m.data_type=="RGBA" and tuple(round(q,2) for q in m.inputs[7].default_value[:3])==(.55,.58,.62): L.new(cr.outputs[0],m.inputs[7])
    return M
P["Z"]=dict(hw=.48,h=.20,pen=.2,und=0,ex=(2.4,.9),rf=12,ra=.022,wob=.06); PZ=Fine("Z",zincmat(),150); [PZ.me.attributes.new(n,"FLOAT","POINT") for n in("zn","ox")]
def s_galva(t,T):
    """chapa galvanizada: el zinc se quema alrededor del cordón y sale un humo blanco y espeso"""
    place(None); lz((0,0,.6),1.05,1.1); k=CX(t); hd=-.55+.34*t; c=PZ.pose(hd,dep=.03,decay=.6); show(PZ.p.b); X,Y=c[:,0],c[:,1]; r=np.hypot(np.maximum(0,X-hd+.3),Y); n=.05*np.sin(X*7)+.03*np.sin(X*17+Y*5)+.02*np.sin(Y*31+X*23); b=ga(PZ.me,"bead"); e=r+n-.98; sa(PZ.me,"zn",np.clip(e/.10+.5,0,1)*(1-b)); sa(PZ.me,"ox",np.exp(-((e+.10)/.13)**2)*(.75+.25*np.sin(X*41+Y*37))*(1-b)); sa(PZ.me,"pore",np.zeros(len(c)))
    RD["B"].show(True); RD["B"].pose((hd-.27,0,.36),14,5.0); rodred("B",2.6,0); arcset("B",1. if nz(T*8,3)>.18 else .5,(hd-.30,0,.22),T,.28); INFO["rate"]=60; INFO["humo"]=[hd-.30,.05,.30,ss(t,-.6,.6)]
    camset((lerp(-3.2,-2.2,k),lerp(-9.0,-8.6,k),lerp(3.2,3.5,k)),(lerp(-.05,.15,k),0,1.35),lerp(54,57,k),5,(hd-.3,-.2,.3))
def ragmat():
    M=mat("rag",(.10,.20,.42),0,.95,bump=.6,scale=90,var=.18); N_,L=_n(M); b=N_["Principled BSDF"]; at=lambda n:(lambda q:(setattr(q,"attribute_name",n),q)[1])(N_.new("ShaderNodeAttribute")); tc=N_.new("ShaderNodeAttribute"); tc.attribute_name="raya"; s=b.inputs["Base Color"].links[0].from_socket
    for a,c in((tc,(.62,.60,.54,1)),(at("char"),(.006,.005,.005,1))): m=N_.new("ShaderNodeMix"); m.data_type="RGBA"; L.new(a.outputs["Fac"],m.inputs["Factor"]); L.new(s,m.inputs[6]); m.inputs[7].default_value=c; s=m.outputs[2]
    L.new(s,b.inputs["Base Color"]); h=at("heat"); b.inputs["Emission Color"].default_value=(1,.16,.01,1); mu=N_.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=7; L.new(h.outputs["Fac"],mu.inputs[0]); L.new(mu.outputs[0],b.inputs["Emission Strength"]); return M
RG=Grid("rg",230,230,ragmat(),("heat","char","raya")); own(RG.o); _gu1=np.linspace(-2.0,2.0,230); RX,RY=np.meshgrid(_gu1,_gu1*.95,indexing="ij"); _s=np.sin
RZ_=.16+.17*_s(RX*2.1+RY*1.1+.4)+.13*_s(RY*3.3-RX*1.4+1)+.075*_s(RX*5.3+RY*3.1)+.05*_s(RY*8.1-RX*3.7)+.03*_s(RX*13+RY*7); RZ_=np.maximum(RZ_*(1-.55*np.clip(np.maximum(np.abs(RX)-1.5,np.abs(RY)-1.4)/.5,0,1)),.02)+.015; RAY=np.clip(8*(np.abs((RX*1.6)%1-.5)-.42),0,1)+np.clip(8*(np.abs((RY*1.6)%1-.5)-.42),0,1)
SUE=bx(0,2,-.10,30,30,.2,mat("sue",(.085,.09,.10),0,.75,bump=.25,scale=2.2,var=.25),0); PATA=[bx(x,3.0,3.2,.55,.55,6.4,mat("pat%d"%(x>0),(.05,.10,.22),.3,.5),.04) for x in(-3.2,3.2)]; FLP=point((0,0,1),0,(1,.45,.12),.25)
def s_trapo(t,T):
    """las chispas caen sobre un trapo: puntos negros (0,6 s), se come con el borde en brasa y sale una llama (2,3 s)"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; show(SUE,*PATA); lz((0,0,0),.95,1.,1.,(-5,-6,7),(5,6,5)); k=CX(t); ch=np.zeros_like(RX); h=np.zeros_like(RX); nn=.10*_s(RX*6+RY*4)+.06*_s(RX*13-RY*9)+.035*_s(RX*29+RY*23)
    for x,y,t0,v,m in((.15,-.25,.55,.40,1.),(-.75,.35,.95,.16,.32),(.95,.40,1.3,.15,.26),(-.35,-1.0,1.6,.12,.18),(.75,-.95,.8,.12,.16)):
        a=t-t0
        if a<=0: continue
        rr=min(m,.05+v*a); q=np.hypot(RX-x,(RY-y)*1.1)*(1+nn*min(1,rr*3)); ch=np.maximum(ch,np.clip((rr-q)/.05+.5,0,1)); h=np.maximum(h,np.exp(-((q-rr)/.030)**2)*(.55+.45*_s(RX*37+RY*31+T*6))*min(1,a*4)*(1. if a<1.7 else math.exp(-(a-1.7)*(0 if m==1. else 1.5))))
    z=RZ_+.08-.05*ch*(1+.12*_s(RX*31+RY*7)*_s(RY*37-RX*11)); RG.o.hide_render=False; RG.set(RX,RY,z,heat=np.clip(h,0,1),char=ch,raya=np.clip(RAY,0,1)); f=ss(t,2.2,3.4); FLP.location=(.15,-.35,.75); FLP.data.energy=170*f*(.8+.4*nz(T*13,2))+10*ss(t,.6,1.5)
    INFO.setdefault("arcs",{})["S"]=[-4.4,.8,5.6,1.]; INFO["rate"]=230*(1-ss(t,2.0,2.8)); INFO["dir"]=[5.4,-1.3,.1,1.15]; INFO["sl"]=.9; INFO["gz"]=.22; INFO["dur"]=[.55,1.15]; INFO["humo"]=[.15,-.25,.25,.40*ss(t,.7,2.0)]; INFO["llama"]=[.15,-.10,.18,f]
    camset((lerp(-1.8,-.7,k),lerp(-7.6,-6.2,k),lerp(4.4,3.9,k)),(lerp(-.05,.08,k),0,lerp(.75,.70,k)),lerp(54,58,k),5,(.1,-.4,.2))
C=dict(m_atasco=m_atasco,m_boquilla=m_boquilla,m_empuje=m_empuje,m_frio=m_frio,v_sube=v_sube,v_baja=v_baja,v_techo=v_techo,j_esquina=j_esquina,j_solape=j_solape,j_hueco=j_hueco,s_galva=s_galva,s_trapo=s_trapo); FAST=dict(m_frio=[(2.3,3.3)],v_techo=[(0,4)],j_hueco=[(0,4)])
_rh6=hideall
def hideall():
    _rh6(); MG.r.scale=(1,1,1); GIRO.rotation_euler=(0,0,0); GIRO.location=(0,0,0); BANCO.location=(0,.4,-2.35); FLP.data.energy=0; CBR.location=(0,0,0); CBR.rotation_euler=(0,0,0); RD["A"].root.rotation_euler=(0,0,0)
    for v in V6.values(): v.p.g.o.location=(0,0,0); v.p.b.location=(0,0,-TH/2-.05)
def render(c,f,p):
    t=f/30+1e-4; hideall(); fill.location=(6,-7,3)
    for o in MG.all: o.location=(0,0,0)
    MG.w.scale=(1,1,1); RD["B"].show(False); C[c](t,t+{"e":3,"t":11,"m":23}.get(c[0],7)); bpy.context.view_layer.update(); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=t,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=INFO.get("spread",1),gas=INFO.get("gas"),dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot"),humo=INFO.get("humo"),llama=INFO.get("llama"),dur=INFO.get("dur")),open(p[:-4]+".json","w")); S.render.filepath=p+".tmp.png"; bpy.ops.render.render(write_still=True); os.replace(p+".tmp.png",p)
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
