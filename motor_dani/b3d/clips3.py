"""Tercera tanda: tubería de inox con TIG (23/12/2026). bl/bin/python clips3.py <pct> <spp> <id[,id]|all> [frames a,b,c]
Tubo con eje en X; ángulo th medido desde arriba, negativo hacia la cámara. Punto = (x, r·sin th, r·cos th)."""
import sys
exec(open("/home/claude/video/b3d/clips2.py").read().rsplit('if __name__=="__main__":',1)[0])
from mathutils import Quaternion
RO,WL,LD,G2,TB=3.6,.9,.14,.13,math.tan(R(37.5)); RI=RO-WL; BW=(WL-LD)*TB; TOP=G2+BW
BEN=[o for o in S.objects if o.type=="MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split(".")[0] in("bench","ed0","ed1","ed2")]
pol=lambda x,r,th:(x,r*math.sin(th),r*math.cos(th))
def tubemat(n,c,r=.30): return mat(n,c,1,r,bump=.05,scale=4,stretch=(16,1.2,1.2),var=.10)
TBM=tubemat("tbo",(.44,.45,.47),.32); TBI=tubemat("tbi",(.20,.205,.22),.50); FCE=mat("fce",(.66,.67,.70),1,.24,bump=.10,scale=30,stretch=(1,1,1),var=.06); FLR=mat("flr",(.030,.036,.052),.5,.45,bump=.2,scale=3,var=.3)
FL=bx(0,3,-5.5,40,26,.3,FLR,0); STD=[]
for x in(-3.6,3.6):
    for sg in(-1,1): o=bx(x,sg*2.35,-3.75,.7,.5,3.2,mat("std%d%d"%(x>0,sg),(.05,.06,.085),.6,.4),.06); o.rotation_euler=(sg*R(40),0,0); STD.append(o)
    STD.append(bx(x,0,-4.9,.9,4.6,.8,BLK,.08)); STD.append(bx(x,-2.33,-4.9,.92,.04,.10,mat("ste%d"%(x>0),(1,.2,.01),0,.4,emit=(1,.225,0),es=.7),0))
class Rev:
    """malla de revolución alrededor de X: n ángulos x m puntos"""
    def __init__(s,n,m,M,attrs=("heat","bead","haz","pore"),cl=False): s.n,s.m=n,m; s.g=Grid("rev",n,m,M,attrs); own(s.g.o); s.o=s.g.o; s.me=s.g.me
    def set(s,TH_,X,Rr,**A):
        s.o.hide_render=False; s.g.set(X,Rr*np.sin(TH_),Rr*np.cos(TH_),**A)
def lathx(name,pr,M,a0=0,a1=2*math.pi,n=160,par=None):
    """torno alrededor de X: pr=(x,r). a0..a1 en th"""
    full=abs(a1-a0-2*math.pi)<1e-6; m=n if full else n+1; q=len(pr); V=[pol(x,r,a0+(a1-a0)*i/n) for i in range(m) for x,r in pr]; F=[(i*q+j,i*q+(j+1)%q,((i+1)%m)*q+(j+1)%q,((i+1)%m)*q+j) for i in range(n) for j in range(q)]
    o=mesh(name,V,F,M,False); o.parent=par; [setattr(p,"use_smooth",True) for p in o.data.polygons]; bpy.context.view_layer.objects.active=o; e=o.modifiers.new("e","EDGE_SPLIT"); e.split_angle=R(25); return own(o)
LT=9.
def half(sg,a0=0,a1=2*math.pi,n=160):
    e=emp("h%d"%sg); p=lambda *q:[(sg*x,r) for x,r in q]; f=lambda L:L if sg>0 else L[::-1]
    o=[lathx("out",f(p((LT,RO),(TOP,RO),(TOP+.001,RO-.004),(LT,RO-.004))),TBM,a0,a1,n,e),lathx("inn",f(p((G2+.001,RI+.004),(LT,RI+.004),(LT,RI),(G2,RI))),TBI,a0,a1,n,e),lathx("bis",f(p((G2,RI),(G2,RI+LD),(TOP,RO),(TOP+.02,RO-.01),(G2+.03,RI+.01))),FCE,a0,a1,n,e)]; return e,o
HL,oL=half(-1); HR,oR=half(1); WHOLE=oL+oR
def qdir(d,roll=0.): return Vector(d).normalized().to_track_quat("Z","Y")@Quaternion((0,0,1),roll)
def tigp(th,rtip,rsurf,T,on=1.,x=0.,lean=11.,side=0.,wide=1.):
    u=Vector(pol(0,1,th)); e=Vector((0,math.cos(th),-math.sin(th))); ax=(u*math.cos(R(lean))-e*math.sin(R(lean))+Vector((side,0,0))).normalized(); tip=Vector(pol(x,rtip,th))
    TG.pose(tip,0); TG.r.rotation_mode="QUATERNION"; TG.r.rotation_quaternion=qdir(ax); mid=tip-ax*(rtip-rsurf)/2; o=ARC["T"]; LP["T"].data.energy=0
    if on>.02: o.hide_render=False; o.rotation_mode="QUATERNION"; o.rotation_quaternion=qdir(ax); o.location=mid; o.scale=(wide*(.95+.06*nz(T*19,3)),wide*.95,rtip-rsurf+.07); LP["T"].location=mid+u*.10-e*.10+Vector((-.12,0,0)); LP["T"].data.energy=130*on*(.94+.1*nz(T*17,5))
    INFO.setdefault("arcs",{})["T"]=[*mid,on]; return mid
def varilla(th,r,T,per=.62,x=0.,out=0.,az=.42):
    """varilla por delante del baño, entra a toques"""
    ph=(T/per)%1; b=.5-.5*math.cos(2*math.pi*ph); th1=th+(.30+.16*(1-b)+out)/RO; u=Vector(pol(0,1,th1)); e=Vector((0,math.cos(th1),-math.sin(th1))); d=(e*.86+u*.50+Vector((az,0,0))).normalized(); FR.location=Vector(pol(x,r+.03+.06*(1-b),th1)); FR.rotation_mode="QUATERNION"; FR.rotation_quaternion=qdir(d); FR.hide_render=False; heatz(FR,lambda z:np.exp(-z/.2)*(.55+.45*b)); return b
def tubeset(up=0.,gap=0.):
    for o in BEN: o.hide_render=True
    show(FL,*STD)
def luces(k=1.): aim(key,(-6,-9,9),(0,-1,2)); key.data.energy=1900*k; aim(rim,(6,7,9),(0,0,3)); rim.data.energy=1500*k; rim.data.color=(1,.62,.34); aim(fill,(8,-9,1),(0,-1,0)); fill.data.energy=520*k
import bmesh
_b=bmesh.new(); _b.from_mesh(_gd.data); bmesh.ops.delete(_b,geom=[f for f in _b.faces if len(f.verts)>4],context="FACES_ONLY"); _b.to_mesh(_gd.data); _b.free()   # tapas cóncavas del protector
# ---- cordones sobre el tubo
P["RZ"]=dict(hw=.33,h=.17,pen=.15,und=0,ex=(2.2,.75),rf=11,ra=.020,wob=.02); P["PN"]=dict(hw=.88,h=.17,pen=.18,und=0,ex=(2.6,.8),rf=8.5,ra=.030,wob=.012); P["IN"]=dict(hw=.27,h=.13,pen=.15,und=0,ex=(2.2,.85),rf=10,ra=.022,wob=.03)
def tint(p,X,Y,d,u,bead,H,tw=.75):
    r=np.abs(Y); q=np.clip(1-(r-p["hw"])/(tw*(1+.10*np.sin(X*3.1)+.05*np.sin(X*9))),0,1); tn=np.where(bead>.5,.23+.13*np.sin((d+(Y/p["hw"])**2*p["hw"]*.75)*p["rf"]*2.2+1)-.10*u,q*.98); return tn*np.clip((d-.6)/1.1,0,1)*np.clip(1-H*1.6,0,1)
def heatf(p,Y,d,u,bead,dec): r=np.abs(Y); return np.where(d<.52,1.,np.exp(-(d-.52)/dec))*(d>-.02)*np.clip(1.25-u*.55,0,1)*bead+.5*np.exp(-np.clip(r-p["hw"],0,9)/.10)*np.exp(-np.abs(d-.3)/.3)*(1-bead)
NT=420
ysR=np.linspace(-.42,.42,46); RZ=Rev(NT,46,MI); ysP=np.concatenate([np.linspace(-2.0,-1.0,26),np.linspace(-.97,.97,80),np.linspace(1.0,2.0,26)]); PNr=Rev(NT,132,MI); ysI=np.linspace(-.8,.8,70); INr=Rev(520,70,MI)
def cordon_raiz(th0,hd,heat=1.):
    s=np.linspace(th0,hd+.004,NT)*RO; X0[0]=th0*RO; X,Y,Z,d,u,b=field(P["RZ"],s,ysR,hd*RO,3); X0[0]=-9.; H=heatf(P["RZ"],Y,d,u,b,.5)*heat; Z-=.05*np.exp(-((d-.3)/.2)**2)*(d>0); Z=np.where(b>.02,Z,-.12); RZ.set(X/RO,Y,RI+LD+.10+Z,heat=np.clip(H,0,1),bead=np.ones_like(X),haz=.09*np.clip((d-.8)/1,0,1),pore=X*0)
def cordon_peine(th0,hd,heat=1.,full=False):
    s=np.linspace(-1.35*math.pi,.65*math.pi,NT)*RO if full else np.linspace(th0,max(hd+.16,th0+.3),NT)*RO; h=99 if full else hd*RO; X0[0]=-99. if full else th0*RO; X,Y,Z,d,u,b=field(P["PN"],s,ysP,h,3); X0[0]=-9.; H=heatf(P["PN"],Y,d,u,b,.42)*heat; Z-=.04*np.exp(-((d-.36)/.24)**2)*np.clip(1-u*u,0,1)*(d>0)
    tn=tint(P["PN"],X,Y,d,u,b,H); PNr.set(X/RO,Y,RO+Z+np.where(b>.02,0.,np.where((np.abs(Y)<TOP+.02)&(d<.2),-.30,.004)),heat=np.clip(H,0,1),bead=b,haz=np.clip(tn,0,1),pore=X*0)
# relleno previo bajo el peinado (superficie mate a RO-.16)
FILL=lathx("fil",[(-TOP+.10,RO-.16),(TOP-.10,RO-.16),(TOP-.14,RO-.3),(-TOP+.14,RO-.3)],mat("fil",(.40,.36,.28),1,.40,bump=.25,scale=12,stretch=(1,3,3),var=.25))
# ---------- u_bisel
BTH=np.linspace(-math.pi,math.pi,361)
def strip(M,k=2): r=Rev(361,k,M,("heat",)); return r
SO,SB,SF,SI=strip(TBM),strip(attrmix(heatmat("bsl",(.70,.71,.74),1,.26,.8,.18,40),"heat",(.3,.2,.1),.4) if 0 else heatmat("bsl",(.70,.71,.74),1,.26,.8,.18,40),4),strip(mat("cara",(.30,.31,.33),1,.42,bump=.15,scale=16,var=.15)),strip(TBI)
ss_=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
def u_bisel(t,T):
    """la radial hace el bisel en el borde del tubo mientras gira hacia la cámara"""
    place(None); tubeset(); luces(); k=CX(t); sp=.62; tc=R(-6); a0=tc-sp*t-R(18); rel=BTH
    m=np.clip((tc+.36-rel)/.07,0,1)*ss_((rel-a0)/.55); ed=.02*np.sin((rel+sp*t)*23)*m; b=BW*m+ed*.6; f=lambda *c:np.stack([np.broadcast_to(q,rel.shape) for q in c],1); A=np.repeat(rel[:,None],2,1); ex=.55
    SO.set(A,f(-LT+ex,ex-b),f(RO,RO)); lo=RO-(WL-LD)*m; A4=np.repeat(rel[:,None],4,1); v=np.array([0,.33,.66,1.]); hh=np.exp(-np.clip(tc-rel,0,9)/.10)*.45
    SB.set(A4,(ex-b)[:,None]+b[:,None]*v,RO+(lo-RO)[:,None]*v,heat=np.repeat(hh[:,None],4,1)); SF.set(A,f(ex,ex),np.stack([lo,np.full_like(lo,RI)],1)); SI.set(A,f(ex,-LT),f(RI,RI))
    show(*GPS); be=R(52.5); n=Vector((math.sin(be),0,math.cos(be))); tt=Vector((-math.cos(be),0,math.sin(be))); c0=Vector(pol(ex-BW*.5,RO-(WL-LD)*.5,tc)); jit=.012*nz(T*25,3); GD.rotation_mode="QUATERNION"; GD.location=c0+n*(.05+jit)+tt*.72+Vector((0,.10,0)); GD.rotation_quaternion=n.to_track_quat("Z","Y")@Quaternion((0,0,1),R(-62)); GA.rotation_euler=(0,0,t*47)
    p=c0; INFO.setdefault("arcs",{})["S"]=[p.x,p.y-.15,p.z,1.]; INFO["rate"]=430; INFO["dir"]=[1.4,-6.6,1.2,1.0]; INFO["sl"]=.85; INFO["gz"]=-5.3
    camset((lerp(7.6,6.6,k),lerp(-10.6,-9.8,k),lerp(5.2,4.7,k)),(.35,-.9,2.35),lerp(56,60,k),6,(ex,-1.4,3.2)); aim(key,(3.5,-13,3.0),(0,-1,2)); key.data.energy=1700; aim(fill,(9,-4,9),(0,0,3)); fill.data.energy=600
# ---------- u_montaje
TK=[R(4),R(-46),R(-96)]; TKR=[Rev(40,46,MI) for _ in TK]
def u_montaje(t,T):
    """el tubo derecho entra hasta dejar la separación (0,1-1,0 s) y se dan tres puntos (1,35 / 2,15 / 2,95 s)"""
    place(None); tubeset(); luces(); k=CX(t); show(*WHOLE); aim(key,(-7,-11,7),(0,-1,1.5)); key.data.energy=3600; fill.data.energy=1300; HR.location=(1.9*(1-eo((t-.1)/.9)),0,0); tm=(1.35,2.15,2.95); 
    for r,th,t0 in zip(TKR,TK,tm):
        if t<t0: continue
        g=ss(t,t0,t0+.28); s=np.linspace(-.42,.42,40)*g; y=ysR; X,Y=np.meshgrid(s,y,indexing="ij"); q=np.clip(1-(X/(.42*g+1e-3))**2,0,1)**.5; hw=.40*q+1e-3; pr=np.clip(1-(Y/hw)**2,0,1)**.6; r.set(th+X/RO,Y,RI+LD-.02+.15*pr**.8*q-.12*(pr<=0),heat=np.clip(pr*math.exp(-max(0,t-t0-.38)/.32)*1.0,0,1),bead=np.ones_like(X),haz=X*0+.10*min(1,max(0,t-t0-.7)),pore=X*0)
    i=0 if t<1.80 else 1 if t<2.60 else 2; tt=[t-tm[0],t-tm[1],t-tm[2]][i]; q0=lambda a,b,x:lerp(a,b,ss(x,0,1)); th=TK[0] if t<1.75 else lerp(TK[0],TK[1],ss(t,1.75,2.08)) if t<2.5 else lerp(TK[1],TK[2],ss(t,2.55,2.88)); up=3.2*(1-ss(t,.85,1.25))+.55*(ss(t,1.72,1.85)*(1-ss(t,1.98,2.1))+ss(t,2.52,2.65)*(1-ss(t,2.78,2.9)))+9*ss(t,3.36,3.85); on=1. if 0<=tt<.38 else 0
    tigp(th,RI+LD+.38+up,RI+LD+.12+up,T,on,lean=0,side=.0); camset((lerp(-6.0,-4.6,k),lerp(-14.5,-13.2,k),lerp(5.6,4.4,k)),(.1,-.6,lerp(1.5,1.3,k)),lerp(50,54,k),7,(0,-3,1.9))
# ---------- u_raiz
def u_raiz(t,T):
    """primera pasada: tobera apoyada en el bisel, varilla a toques, cordón de raíz detrás"""
    place(None); tubeset(); luces(.8); k=CX(t); show(*WHOLE); hd=R(-30)+R(6.2)*t; cordon_raiz(R(-125),hd); sw=.07*math.sin(T*5.2); th=hd-.34/RO; tigp(th,RI+LD+.42,RI+LD+.13,T,1.,sw,12,.10*math.sin(T*5.2),.9); varilla(hd,RI+LD+.10,T); INFO["rate"]=0
    camset((lerp(-4.6,-3.2,k),lerp(-11.4,-9.6,k),lerp(4.0,5.0,k)),(.05,lerp(-2.0,-1.7,k),lerp(3.1,3.3,k)),lerp(66,74,k),4,pol(0,RO,hd-.1))
# ---------- u_dentro
DAM=lathx("dam",[(5.2,RI-.01),(5.2,.02),(5.4,.02),(5.4,RI-.01)],mat("dam",(.60,.62,.66),1,.40,bump=.9,scale=3.2,var=.15)); HOSE=[cyl(.34,1.1,(4.9,0,-1.6),BRS,(0,R(90),0)),cyl(.22,.5,(4.3,0,-1.6),BRS,(0,R(90),0),None,.03,6)]
il=area((-7,0,1.2),(3,0,0),0,1.6,(.75,.86,1)); il2=area((3.6,.0,0),(-2,0,0),0,1.4,(1,.60,.30))
def u_dentro(t,T,k=None):
    """desde dentro del tubo: la raíz asoma y da la vuelta, con la luz del arco por la separación"""
    place(None); tubeset(); show(*WHOLE,DAM,*HOSE); k=CX(t) if k is None else k; key.data.energy=rim.data.energy=fill.data.energy=0; il.data.energy=300; il2.data.energy=105; h0=R(-175); hd=R(-118)+R(46)*t; s=np.linspace(h0,hd+.004,520)*RI; X0[0]=-99.; X,Y,Z,d,u,b=field(P["IN"],s,ysI,hd*RI,3); X0[0]=-9.; H=heatf(P["IN"],Y,d,u,b,.95); tn=tint(P["IN"],X,Y,d,u,b,H,.5)*.62; INr.set(X/RI,Y,RI-np.where(b>.02,Z,.003),heat=np.clip(H,0,1),bead=b,haz=np.clip(tn,0,1),pore=X*0)
    a=hd+.03; p=pol(0,RI+.10,a); o=ARC["M"]; o.hide_render=False; o.location=p; o.scale=(1.0,1.0,1.0); LP["M"].location=pol(-.02,RI-.10,a); LP["M"].data.energy=34*(.92+.14*nz(T*17,5)); INFO.setdefault("arcs",{})["T"]=[*p,.8]
    camset((lerp(-9.0,-7.4,k),lerp(-.5,.35,k),lerp(-.7,.1,k)),(0,.05,lerp(.0,.35,k)),lerp(31,32,k),8,(0,0,RI))
# ---------- u_corte: tubo abierto con las tres pasadas
A0,A1=R(0),R(262); CE=[]
CHL,cL=half(-1,A0,A1,120); CHR_,cR=half(1,A0,A1,120); CUT=cL+cR
def capx(pr,th,M): o=mesh("cap",[pol(x,r,th) for x,r in pr],[tuple(range(len(pr)))],M,False); return own(o)
_cm=mat("cutm",(.44,.45,.48),.5,.38,bump=.10,scale=24,stretch=(1,1,2.4),var=.12)
for sg in(-1,1): CUT.append(capx([(sg*x,r) for x,r in((G2,RI),(G2,RI+LD),(TOP,RO),(LT,RO),(LT,RI))],A0-.0008,_cm))
def passc(i):
    m=28; y=np.linspace(-1,1,m); w=lambda r:G2+max(0,(r-RI-LD))*TB; lv=[RI,RI+.40,RI+.72,RO]
    if i==0: up=[(v*(w(lv[1])+.02),lv[1]-.05*(1-v*v)) for v in y]; lo=[(v*(G2+.10),RI-.11*(1-v*v)**.6) for v in y[::-1]]
    elif i==1: up=[(v*(w(lv[2])+.03),lv[2]-.05*(1-v*v)) for v in y]; lo=[(v*(w(lv[1])+.03),lv[1]-.12*(1-v*v)) for v in y[::-1]]
    else: up=[(v*(TOP+.15),RO+.16*(1-abs(v)**2.4)**.8) for v in y]; lo=[(v*(w(lv[2])+.05+.10*(1-abs(v))),lv[2]-.13*(1-v*v)) for v in y[::-1]]
    pr=np.array(up+lo); n=len(pr); nx=150; F=[(a*n+b,(a+1)*n+b,(a+1)*n+(b+1)%n,a*n+(b+1)%n) for a in range(nx-1) for b in range(n)]; o=mesh("pc3",[(0,0,0)]*(nx*n),F,heatmat("pc3%d"%i,[(.62,.50,.28),(.56,.47,.33),(.66,.53,.30)][i],1,.32,1.,.12,24),True,[0]*(nx*n)); own(o); cp=own(mesh("cp3",[(0,0,0)]*n,[tuple(range(n))],mat("cp3%d"%i,[(.36,.34,.30),(.24,.245,.255),(.40,.38,.34)][i],.45,.40,bump=.14,scale=34,var=.16),False)); return o,cp,pr,n,nx
PCS=[passc(i) for i in range(3)]
def u_corte(t,T,full=None):
    """tubo cortado: bisel, talón y separación (0-1,1 s); luego raíz, relleno y peinado llegan hasta el corte (1,1 / 2,0 / 2,9 s)"""
    place(None); tubeset(); luces(); k=CX(t); show(*CUT); act=None
    for i,(o,cp,pr,n,nx) in enumerate(PCS):
        y=(t-1.1-.92*i)/.80
        if y<=0: continue
        hd=lerp(A0+R(165),A0,clamp(y)); s=np.linspace(A0+R(165),hd,nx); d=(s-hd)*RO; kk=np.sqrt(np.clip(1-np.clip((.4-d)/.4,0,1)**2,0,1)) if y<1 else np.ones(nx); cz=pr[n//2:,1].min()+.04; Xx=pr[:,0]*(.55+.45*kk[:,None]); Rr=cz+(pr[:,1]-cz)*(.12+.88*kk[:,None]); ar=np.abs(pr[:,0])/np.abs(pr[:,0]).max(); Rr[:,:n//2]+=.014*np.sin((d[:,None]+ar[:n//2]**2*.4)*20)*(1-ar[:n//2]**4)
        co=np.stack([Xx,Rr*np.sin(s)[:,None],Rr*np.cos(s)[:,None]],-1); show(o); sco(o.data,co.reshape(-1,3)); age=max(0,t-1.1-.92*i-.8); h=np.exp(-d/1.0)*math.exp(-age/.4); sa(o.data,"heat",np.repeat(np.clip(h,0,1)[:,None],n,1).ravel())
        if y>=1: show(cp); sco(cp.data,np.array([pol(x,r,A0-.0025-.0006*i) for x,r in pr])); 
        else: act=pol(0,pr[:n//2,1].mean()+.16,hd-.03)
    if act: arcset("A",1.,act,T,.26,.8); INFO["arcs"]={"T":[*act,float(1-ss(hd-A0,R(35),R(62)))]}; INFO["rate"]=0
    q=ss(t,.2,3.8); camset((lerp(-4.6,2.4,q),-13.0,lerp(6.4,5.0,q)),(0,0,lerp(2.75,3.0,q)),lerp(66,104,eo(t/1.0)*.55+.45*q),9,(0,0,3.2)); aim(key,(-4,-12,6),(0,0,3)); key.data.energy=1500; fill.data.energy=560; il2.location=(0,-1.5,-1.5); il2.data.energy=0
# ---------- u_peinado
def u_peinado(t,T):
    """última pasada: la antorcha camina de lado a lado y deja el cordón con los colores del inox"""
    place(None); tubeset(); luces(.8); k=CX(t); show(*WHOLE,FILL); hd=R(-24)+R(6.4)*t; cordon_peine(R(-150),hd); w=math.sin(T*6.4); th=hd-.40/RO; tigp(th,RO+.36,RO+.08,T,1.,.44*w,10,.26*w,1.1); varilla(hd,RO+.05,T,.49,.15*w); INFO["rate"]=0
    camset((lerp(4.8,3.0,k),lerp(-11.6,-10.4,k),lerp(4.0,4.9,k)),(.05,lerp(-1.9,-1.7,k),lerp(3.0,3.25,k)),lerp(62,70,k),4.5,pol(0,RO,hd-.15))
# ---------- u_final
def u_final(t,T):
    """tubo terminado: la cámara lo rodea y se acerca al cordón"""
    place(None); tubeset(); luces(1.05); k=ss(t,0,D); show(*WHOLE); cordon_peine(0,0,0.,True); camset((lerp(-7.6,3.4,k),lerp(-12.6,-9.4,k),lerp(5.8,3.4,k)),(0,-1.4,lerp(1.2,1.7,k)),lerp(50,52,k),6,(0,-3,2)); aim(key,(lerp(-9,6,k),-7,9),(0,-1,2)); key.data.energy=1900
# ---------- c_tramos: chapa fina soldada a saltos
CTM=hmat(); CTP=bx(0,0,0,9.4,4.6,.13,CTM,.012); TRC=[-3.4,-1.7,0.,1.7,3.4]; TRO=[0,2,4,1,3]; TRG=[Grid("tr%d"%i,130,70,CTM,("heat","bead","haz")) for i in range(5)]; [own(g.o) for g in TRG]; P["TR"]=dict(hw=.40,h=.17,pen=.1,und=0,ex=(2.4,.85),rf=13,ra=.022,wob=.03); CTL=[bx(x,0,-.45,.5,4.6,.75,BLK,.05) for x in(-4.3,4.3)]
def c_tramos(t,T):
    """tramos cortos y salteados: 1, 3, 5 y luego 2 y 4; cada uno se enfría mientras se hace otro"""
    place(None); k=CX(t); [setattr(o,'hide_render',True) for o in BEN]; show(CTP,*CTL,DT); DT.scale=(2.2,1.9,1); DT.location=(0,0,-.95); z0=.067; act=None
    for j,i in enumerate(TRO):
        t0=.12+.74*j; y=(t-t0)/.56
        if y<=0: continue
        L=1.36; a=TRC[i]-L/2; hd=a+L*clamp(y); X0[0]=a; xs=np.linspace(a-.34,a+L+.34,130); X,Y,Z,d,u,b=field(P["TR"],xs,np.linspace(-1.0,1.0,70),hd,i); X0[0]=-9.; age=max(0,t-t0-.56); H=heatf(P["TR"],Y,d,u,b,.7)*math.exp(-age/.55); hz=np.exp(-(np.clip(np.hypot(np.clip(np.abs(Y)-.40,0,9),np.clip(np.maximum(a-X,X-hd),0,9)),0,9)/.17)**2)*(1-b)*clamp(y*2)
        zz=z0+np.where(b>.02,Z,.004+.0025*j); zz[0]=zz[-1]=z0-.02; zz[:,0]=zz[:,-1]=z0-.02
        TRG[i].set(X,Y,zz,heat=np.clip(H,0,1),bead=b,haz=hz); show(TRG[i].o)
        if y<1: act=(hd,i)
    j=min(4,int((t-.12)/.74)) if t>.12 else 0; q=(t-.12-.74*j)/.56; xe=TRC[TRO[j]]-.68+1.36*clamp(q)-.25; up=0.
    if q>1 and j<4: r=ss(q,1,1.32); xe=lerp(xe,TRC[TRO[j+1]]-.93,r); up=.9*math.sin(math.pi*r)
    if j==4 and q>1: up=3*ss(q,1,1.5)
    RD["A"].show(True); RD["A"].pose((xe,0,z0+.36+up),14,4.6); rodred("A",3,0); arcset("A",1. if act else 0,(xe-.03,0,z0+.23+up),T,.30); INFO["rate"]=32 if act else 0
    camset((lerp(-10.6,-8.6,k),lerp(-9.4,-8.4,k),lerp(8.6,9.6,k)),(.15,0,.25),lerp(60,62,k),7,(0,0,0)); aim(key,(-6,4,10),(0,0,0)); key.data.energy=2300; fill.data.energy=900; rim.data.energy=1300
# ---------- c_cobre: pletina de cobre detras de la chapa fina
bpy.ops.mesh.primitive_cube_add(size=1); CU=own(bpy.context.object); CU.scale=(5.2,2.3,.62); bpy.ops.object.transform_apply(scale=True); _b=bmesh.new(); _b.from_mesh(CU.data); bmesh.ops.subdivide_edges(_b,edges=_b.edges[:],cuts=40,use_grid_fill=True); _b.to_mesh(CU.data); _b.free(); CU.data.materials.append(heatmat("cub",(.95,.46,.24),.75,.34,.9,.06,12)); CU.data.attributes.new("heat","FLOAT","POINT"); _cu=gco(CU.data); CS=bx(0,0,-.07,5.2,3.0,.13,MP,.008); CBT=bx(0,0,-1.02,6.4,4.2,.5,BLK,.05)
def c_cobre(t,T):
    """chapa fina con cobre debajo: el cordón avanza hacia la cámara y el calor baja al cobre"""
    place(None); k=CX(t); [setattr(o,'hide_render',True) for o in BEN]; show(CU,CS,CBT); oz=.35; hd=-1.3+.92*t; P["D"]["hw"]=.42; c=PD.pose(min(hd,2.45),decay=.5,dep=.03); PD.p.b.hide_render=True; sa(PD.me,"pore",np.zeros(len(c))); c[:,2]=np.maximum(c[:,2],-.03); sco(PD.me,c); PD.p.g.o.location=(0,0,oz)
    CU.location=(0,0,oz-.14-.31); CS.location=(0,0,oz-.075); CBT.location=(0,0,oz-1.02); r=np.sqrt((_cu[:,0]-hd+.4)**2*.35+_cu[:,1]**2*1.1+(_cu[:,2]-.31)**2*2.2); sa(CU.data,"heat",.52*np.exp(-(r/.62)**2)+.20*np.exp(-(r/1.3)**2))
    x=min(hd,2.45)-.28; RD["A"].show(True); RD["A"].pose((x,0,oz+.40),10,4.6); rodred("A",3,0); arcset("A",1.,(x-.02,0,oz+.27),T,.30); INFO["rate"]=26
    camset((lerp(9.6,8.8,k),lerp(-5.4,-3.6,k),lerp(4.2,3.3,k)),(1.1,-.05,oz+.35),lerp(58,64,k),6,(2.2,-.4,oz)); aim(key,(11,-6,4.5),(1,0,0)); key.data.energy=2600; aim(fill,(2,-9,1.5),(1,0,-.2)); fill.data.energy=900; aim(rim,(-5,3,7),(0,0,0)); rim.data.energy=1600
C=dict(c_tramos=c_tramos,c_cobre=c_cobre,u_bisel=u_bisel,u_montaje=u_montaje,u_raiz=u_raiz,u_dentro=u_dentro,u_corte=u_corte,u_peinado=u_peinado,u_final=u_final)
FAST=dict(u_montaje=[(1.3,1.45)],c_tramos=[(0,4)])
_rh=hideall
def hideall():
    _rh(); DT.scale=(1,1,1); il.data.energy=il2.data.energy=0; HR.location=(0,0,0)
    for o in BEN: o.hide_render=False
    for o in(TG.r,ARC["T"],GD): o.rotation_mode="XYZ"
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
