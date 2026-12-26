"""Decimocuarta tanda (26/12/2026): discos de amoladora. bl/bin/python clips14.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips13.py").read().rsplit('if __name__=="__main__":',1)[0])
from mathutils import Matrix,Euler
RD_=random.Random(14); RG=Fine("R",attrmix(hmat(),"pore",(.74,.75,.78),.34,.62),110)
CORTE=mat("d14c",(.050,.050,.056),0,.9,bump=.9,scale=34,var=.35); GRANO=mat("d14g",(.115,.085,.072),0,.95,bump=1.,scale=30,var=.4); LAMI=mat("d14l",(.40,.135,.045),0,.85,bump=.7,scale=40,var=.25); PAP=mat("d14p",(.80,.77,.68),0,.6); PAPV=mat("d14pv",(.50,.41,.26),0,.8,bump=.4,scale=12,var=.35); ROJO=mat("d14r",(.70,.035,.02),0,.5); ARO=mat("d14a",(.62,.62,.64),1,.30,bump=.08,scale=30); TIN=mat("d14t",(.012,.012,.016),0,.6); GUA=mat("d14gu",(.78,.27,.03),0,.38,bump=.05,scale=20,coat=.4)
def anillo(r0,r1,z,M,par,h=.006): return lathe("an",[(r0,z-h/2),(r1,z-h/2),(r1,z+h/2),(r0,z+h/2)],M,par,n=120,smooth=False)
def grupo(f): n=len(EX); f(); return EX[n:]
# discos montados en la amoladora (ejes locales de GA; la cara de abajo es -z)
def _c(): cyl(1.15,.024,(0,0,0),CORTE,par=GA,bev=0,v=120); [anillo(a,b,z,m,GA) for z in(-.016,.016) for a,b,m in((.34,.84,PAP),(.84,.89,ROJO))]; cyl(.24,.09,(0,0,-.05),ARO,par=GA,bev=.012); cyl(.12,.08,(0,0,-.12),MT["core"],par=GA,v=6)
def _g(): cyl(1.15,.115,(0,0,0),GRANO,par=GA,bev=.02,v=120); [anillo(.34,.74,z,PAP,GA) for z in(-.061,.061)]; cyl(.24,.09,(0,0,-.09),ARO,par=GA,bev=.012)
def _l():
    cyl(1.02,.05,(0,0,.03),CORTE,par=GA,bev=0,v=90); cyl(.24,.09,(0,0,-.02),ARO,par=GA,bev=.012)
    for i in range(44): a=2*math.pi*i/44; o=bx(.86*math.cos(a),.86*math.sin(a),-.035,.60,.27,.016,LAMI,0,par=GA); o.rotation_euler=Euler((R(17),0,a)); 
DC,DG,DL_=grupo(_c),grupo(_g),grupo(_l); _viejo=[o for o in GPS if o.parent is GA]; _gd0=_gd
GU=lathe("gu14",[(1.21,-.10),(1.32,-.10),(1.33,-.08),(1.33,.34),(1.30,.37),(.40,.37),(.40,.34),(1.21,.33)],GUA,GD,R(-14),R(194))
def monta(L):
    show(*GPS); [setattr(o,"hide_render",True) for o in _viejo]; _gd0.hide_render=True; [setattr(o,"hide_render",True) for o in DC+DG+DL_+[MUN]]; show(GU,*L)
# trozos del disco
def _troz():
    a=0.; out=[]
    while a<2*math.pi-.15:
        w=min(RD_.uniform(.42,.95),2*math.pi-a); n=8; r1=1.15; ri=[RD_.uniform(.38,.60) for _ in range(2)]; am=a+w/2; pts=[(r1*math.cos(a+w*i/n),r1*math.sin(a+w*i/n)) for i in range(n+1)]+[((ri[1]+.10)*math.cos(a+w*.97),(ri[1]+.10)*math.sin(a+w*.97)),(ri[0]*math.cos(a+w*.62),ri[0]*math.sin(a+w*.62)),((ri[1]+.16)*math.cos(a+w*.35),(ri[1]+.16)*math.sin(a+w*.35)),(ri[0]*math.cos(a+w*.03),ri[0]*math.sin(a+w*.03))]
        c=np.mean(pts,0); m=len(pts); V=[(x-c[0],y-c[1],z) for z in(-.013,.013) for x,y in pts]; F=[tuple(range(m-1,-1,-1)),tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]; o=own(mesh("tz",V,F,CORTE,False))
        q=[(x,y) for x,y in pts if math.hypot(x,y)<.99]; e=own(mesh("tzp",[(r*math.cos(a+w*f)-c[0],r*math.sin(a+w*f)-c[1],zz_) for zz_ in(-.016,.016) for f in(.08,.5,.90) for r in(.62,.86)],[(0,1,3,2),(2,3,5,4),(6,7,9,8),(8,9,11,10)],PAP,False)); e.parent=o; out.append((o,e,c,am)); a+=w
    return out
TZ=_troz(); CH14=[]
for i in range(46):
    s=RD_.uniform(.018,.055); V=[(RD_.uniform(-1,1)*s,RD_.uniform(-1,1)*s,z*.012) for z in(-1,1) for _ in range(3)]; CH14.append((own(mesh("ch",V,[(0,1,2),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],CORTE,False)),RD_.uniform(0,2*math.pi),RD_.uniform(.5,1.15),RD_.uniform(.6,1.7),RD_.uniform(-.3,.9)))
MUN=own(mesh("mun",[(0,0,0)]+[((.43+.09*h1(i*7))*math.cos(i*2*math.pi/26),(.43+.09*h1(i*7))*math.sin(i*2*math.pi/26),0) for i in range(26)],[(0,1+i,1+(i+1)%26) for i in range(26)],CORTE,False)); MUN.parent=GA
def estalla(M0,u,spin0,guard=True,cae=False):
    """coloca los trozos u segundos (de cámara lenta) después de romperse"""
    s=.80*(1-math.exp(-u*5.5))+.34*u; hit=0.
    for i,(o,e,c,am) in enumerate(TZ):
        a=am+spin0; c0=np.array([c[0]*math.cos(spin0)-c[1]*math.sin(spin0),c[0]*math.sin(spin0)+c[1]*math.cos(spin0)]); d=np.array([math.cos(a)*.75-math.sin(a)*.85,math.sin(a)*.75+math.cos(a)*.85]); k=1.+.5*h1(i*5); p=c0+d*s*k; z=(.25+.7*h1(i*3))*s*.55
        if guard and p[1]>.05 and math.hypot(*p)>.84: r=math.hypot(*p); over=r-.84; p=p/r*(.84-.18*min(over,1)); z=-.06-.55*min(over,1.6)-.25*u*u*(over>0) if not cae else -.10*min(over,1.5); hit=max(hit,math.exp(-over*9))
        o.hide_render=e.hide_render=False; G_=Matrix.Translation((0,-.25*u,-.42*u*u-.10*u)) if cae else Matrix.Identity(4); o.matrix_world=G_@M0@Matrix.Translation((p[0],p[1],z if not cae else -abs(z)*.8))@Euler((s*2.2*(h1(i)-.5)*2,s*2.6*(h1(i+9)-.5)*2,spin0+s*1.6)).to_matrix().to_4x4()
    for i,(o,a,r0,v,vz) in enumerate(CH14):
        a+=spin0; d=(math.cos(a)*.7-math.sin(a)*.8,math.sin(a)*.7+math.cos(a)*.8); x,y=r0*math.cos(a)+d[0]*s*v*1.5,r0*math.sin(a)+d[1]*s*v*1.5
        if guard and y>.05 and math.hypot(x,y)>1.12: rr=math.hypot(x,y); x,y=x/rr*1.1,y/rr*1.1; vz=-.8
        o.hide_render=False; o.matrix_world=M0@Matrix.Translation((x,y,vz*s))@Euler((s*9*h1(i),s*7*h1(i+3),s*5)).to_matrix().to_4x4()
    return hit
def mat0(): return Matrix.Translation(GD.location)@GD.rotation_euler.to_matrix().to_4x4()
def pega(a,b): GD.location=(GD.location[0],1.15*math.cos(a)-.10,b+1.15*math.sin(a)); GD.rotation_euler=(a,0,0)
TB=.80
def z_rompe(t,T):
    """disco de corte usado de lado sobre un cordón; revienta a los 0,8 s y los trozos salen a cámara lenta"""
    tt=min(t,TB); r_radial(1.15+tt*.55,T); xg=INFO["arcs"]["S"][0]+.05; monta(DC if t<TB else [MUN]); a=R(13); pega(a,.045+.02*nz(T*30,3)); s0=.4; k=CX(t)
    if t>=TB: GA.rotation_euler=(0,0,s0+(t-TB)*3); estalla(mat0(),(t-TB)*.62,s0); INFO["rate"]=0; INFO["arcs"]["S"][3]=max(0,1-(t-TB)*7)
    else: q=ss(t,.35,TB); GD.rotation_euler=(a+R(1.5)*math.sin(t*70)*q,R(1.2)*math.sin(t*61)*q,0)
    sh=.10*math.exp(-max(0,t-TB)*7)*(t>=TB); camset((lerp(-2.9,-2.2,k)+sh*math.sin(t*90),lerp(-8.6,-9.4,ss(t,TB,2.2)),lerp(4.3,4.7,k)+sh*math.cos(t*77)),(xg*.5,.05,.62),lerp(54,50,ss(t,TB,2.)),5.6,(xg*.5,-.6,.5)); key.data.energy=1500; fill.data.energy=430; rim.data.energy=1100
ACE=mat("ace14",(.34,.36,.39),1,.42,bump=.25,scale=14,var=.18); BRI=mat("bri14",(.80,.81,.84),1,.22,bump=.25,scale=60)
BA=[bx(0,1.56,.10,1.25,3.08,.80,ACE,.03),bx(0,1.60,-.52,1.8,.9,.42,BLK,.03)]; BO=emp("bo"); BF=[bx(0,0,0,1.25,2.2,.80,ACE,.03,par=BO),bx(0,1.101,0,1.24,.004,.79,BRI,0,par=BO)]; BS=bx(0,-1.75,-.52,1.8,.9,.42,BLK,.03)
def z_canto(t,T):
    """disco de corte trabajando de canto: baja recto y corta la barra; el trozo se separa (3,1 s)"""
    place(None); sala(); BANCO.location=(0,0,-1.05); k=CX(t); monta(DC); q=ss(t,.1,3.05); up=ss(t,3.3,3.95); dep=lerp(.02,.86,q)-1.0*up; z=.50-dep+1.15
    Mx=Matrix(((-1,0,0),(0,0,1),(0,1,0))).to_quaternion(); GD.rotation_mode="QUATERNION"; GD.rotation_quaternion=Mx; GD.location=(.05*math.sin(t*2.1),0,z+.006*nz(T*30,2)); GA.rotation_euler=(0,0,-t*47); f=ss(t,3.1,3.6); show(*BA,*BF,BS); BO.location=(0,-1.112-.16*f,.10-.05*f); BO.rotation_euler=(R(4)*f,0,R(-3)*f)
    INFO["arcs"]={"S":[-.30,-.06,.50-min(dep,.40),1. if .08<t<3.12 else 0.]}; INFO["rate"]=420 if .08<t<3.1 else 0; INFO["dir"]=[-6.5,-1.2,-1.6,.8]; INFO["sl"]=.8
    camset((lerp(-4.9,-4.0,k),lerp(-7.6,-7.2,k),lerp(4.0,3.6,k)),(-.05,-.15,lerp(.95,.85,k)),lerp(52,56,k),5,(0,-.1,.6)); aim(key,(-5,-6,8),(0,0,.6)); key.data.energy=1700; fill.data.energy=520; rim.data.energy=1300
def z_desb(t,T):
    """disco de desbaste a 30 grados comiendo el cordón; cámara a lo largo para ver el ángulo"""
    r_radial(t*.92,T); monta(DG); xg=INFO["arcs"]["S"][0]+.05; pega(R(30),.075+.012*nz(T*25,3)); INFO["rate"]=520; INFO["dir"]=[-6.2,-2.6,1.4,.9]; k=CX(t); camset((lerp(-7.6,-7.2,k),lerp(-3.6,-3.0,k),lerp(2.7,2.5,k)),(xg*.55+.15,.45,.62),lerp(58,62,k),5,(xg*.7,0,.3)); aim(key,(-5,-6,7),(0,0,.3)); key.data.energy=1700; fill.data.energy=460; rim.data.energy=1200
def z_lam(t,T):
    """disco de láminas casi plano repasando la zona del cordón; pocas chispas"""
    r_radial(D,T); sa(RG.me,"heat",np.zeros(len(gco(RG.me)))); monta(DL_); k=CX(t); xg=lerp(-1.5,1.2,t/D)+.05*math.sin(T*2.); GD.location=(xg+.02,0,0); pega(R(9),.085+.010*nz(T*25,3)); INFO["arcs"]["S"]=[xg-.05,-.16,.06,.45]; INFO["rate"]=110; c=gco(RG.me); X,Y=c[:,0].copy(),c[:,1].copy(); m=np.clip((xg-.05-X)/.10,0,1)*(np.abs(Y)<.8); c[:,2]=np.where(m>0,c[:,2]*(1-m)+.012*m,c[:,2]); sco(RG.me,c); p=ga(RG.me,"pore"); sa(RG.me,"pore",p*(1-m)+m*np.clip((.80-np.abs(Y))/.10,0,1)*1.)
    camset((lerp(-3.0,-2.0,k),lerp(-7.9,-7.2,k),lerp(4.2,3.8,k)),(xg*.55-.05,.25,.45),lerp(54,58,k),5,(xg,-.1,.2)); key.data.energy=1500; fill.data.energy=420
# ---------- etiqueta grande de frente
FNT=bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")
def texto(s,z,size,par,M=None,r=0.,arr=False,y=-.045,x=0.):
    """texto sobre el disco; con r, curvado (arriba, o abajo si arr)"""
    u=bpy.data.curves.new("tx","FONT"); u.body=s; u.font=FNT; u.size=size; u.align_x="CENTER"; u.align_y="CENTER"; u.extrude=.004; o=own(bpy.data.objects.new("tx",u)); S.collection.objects.link(o); u.materials.append(M or TIN); o.parent=par
    if not r: o.rotation_euler=(R(90),0,0); o.location=(x,y,z); return [o]
    bpy.data.objects.remove(o); EX.pop(); L=[]; ws=[.36 if c in"I./,1 " else .70 if c not in"MW" else .92 for c in s]; tot=sum(ws)*size; a=-tot/2/r
    for c,w in zip(s,ws):
        a+=w*size/2/r
        if c!=" ": v=bpy.data.curves.new("tx","FONT"); v.body=c; v.font=FNT; v.size=size; v.align_x="CENTER"; v.align_y="CENTER"; v.extrude=.004; q=own(bpy.data.objects.new("tx",v)); S.collection.objects.link(q); v.materials.append(M or TIN); q.parent=par; b=a if not arr else -a; q.location=(r*math.sin(a),y,(r*math.cos(a)) if not arr else -r*math.cos(a)); q.rotation_euler=(R(90),(a if not arr else -a),0); L.append(q)
        a+=w*size/2/r
    return L
LB=emp("lb"); LBR=emp("lbr"); LBR.parent=LB; LBR.rotation_euler=(R(90),0,0)
def _lab():
    cyl(2.05,.05,(0,0,0),CORTE,par=LBR,bev=0,v=160); anillo(.62,1.62,.028,PAP,LBR); anillo(1.62,1.70,.028,ROJO,LBR); lathe("aro14",[(.40,-.03),(.40,.040),(.43,.050),(.60,.050),(.63,.040),(.63,-.03)],ARO,LBR,n=110)
LBO=grupo(_lab); TXT=grupo(lambda:(texto("CORTE METAL",0,.27,LB,ROJO,1.38),texto("EN 12413",0,.17,LB,None,1.06),texto("MÁX. 12.200 RPM",0,.235,LB,None,1.34,True),texto("80 m/s",0,.17,LB,None,1.02,True),texto("125 x 1,0",.0,.13,LB,None,x=-1.12),texto("INOX",.0,.17,LB,ROJO,x=1.12))); FEC=grupo(lambda:texto("V 03/2023",0,.135,LB,None,.515,y=-.062))
def _luzl(): aim(key,(-4,-8,7),(0,0,1.9)); key.data.energy=1300; aim(rim,(4,5,6),(0,0,2)); rim.data.energy=800; fill.location=(6,-8,3); fill.data.energy=420
def z_fecha(t,T):
    """de cerca: aro metálico del disco con la fecha V 03/2023"""
    place(None); show(*LBO,*TXT,*FEC); k=ss(t,0,2.4); LB.location=(0,0,1.9); LB.rotation_euler=(R(-4),R(-9)*(1-k)+R(2)*math.sin(t*1.3),R(lerp(20,6,k))); INFO["rate"]=0; camset((lerp(-.8,.12,k),lerp(-9.2,-7.2,k),lerp(2.2,2.25,k)),(0,0,lerp(1.95,2.22,k)),lerp(70,150,k),6,(0,-.05,2.3)); _luzl()
def z_rpm(t,T):
    """la etiqueta entera; la cámara baja hasta MÁX. 12.200 RPM"""
    place(None); show(*LBO,*TXT,*FEC); k=ss(t,.1,2.0); LB.location=(0,0,1.9); LB.rotation_euler=(R(3),R(7)*(1-k)-R(2)*math.sin(t*1.2),R(lerp(-24,-5,k))); INFO["rate"]=0; camset((lerp(.9,-.05,k),-8.6,lerp(1.9,1.5,k)),(0,0,lerp(1.95,1.05,k)),lerp(62,96,k),6,(0,-.05,1.2)); _luzl()
# ---------- cajón con discos viejos
CJ=emp("cj"); MADE=mat("mad14",(.055,.075,.115),.6,.5,bump=.2,scale=14,var=.2)
def _caj():
    bx(0,0,-.5,4.4,3.6,.08,MADE,.01,par=CJ); bx(0,-1.8,-.10,4.6,.12,1.05,MADE,.02,par=CJ); [bx(s*2.2,0,-.15,.08,3.6,.75,MADE,.01,par=CJ) for s in(-1,1)]; bx(0,1.8,-.15,4.4,.08,.75,MADE,.01,par=CJ); cyl(.07,1.3,(0,-1.98,-.05),ARO,(0,R(90),0),CJ,.01)
    for i,(x,y,z,a,b,g) in enumerate(((-.75,.35,-.34,4,-6,20),(.62,.10,-.24,-6,9,70),(-.15,-.30,-.10,9,5,140))):
        e=emp("dv%d"%i); e.parent=CJ; e.location=(x,y,z); e.rotation_euler=(R(a),R(b),R(g)); cyl(1.15,.03,(0,0,0),CORTE,par=e,bev=0,v=90); anillo(.36,.86,.019,PAPV,e); anillo(.86,.91,.019,ROJO,e); lathe("arv",[(.22,-.01),(.22,.028),(.35,.028),(.35,-.01)],mat("oxi14",(.24,.11,.05),.5,.75,bump=.6,scale=30),e,n=60)
    for i in range(26): x,y=RD_.uniform(-2,2),RD_.uniform(-1.6,1.6); cyl(RD_.uniform(.03,.05),RD_.uniform(.2,.45),(x,y,-.43),ARO,(R(90),0,RD_.uniform(0,6)),CJ,.004,6)
CJO=grupo(_caj); MUE=grupo(lambda:(bx(0,2.95,.10,5.2,2.2,1.5,MADE,.03),bx(0,2.95,-1.3,5.2,2.2,1.2,MADE,.03)))
def z_cajon(t,T):
    """un cajón se abre (0-1,3 s) y dentro hay discos de corte viejos"""
    place(None); k=CX(t); show(*CJO,*MUE); CJ.location=(0,lerp(2.9,-.35,eo(clamp((t-.05)/1.25))),0); INFO["rate"]=0; camset((lerp(-1.4,-.5,k),lerp(-6.6,-5.6,k),lerp(6.9,6.3,k)),(0,lerp(.25,-.15,k),-.1),lerp(50,56,k),6,(0,-.2,-.2)); aim(key,(-4,-5,8),(0,0,0)); key.data.energy=1500; fill.location=(5,-6,5); fill.data.energy=420; aim(rim,(3,6,6),(0,0,0)); rim.data.energy=900
def z_guarda(t,T):
    """cortando de canto, el disco revienta (0,7 s): los trozos de arriba chocan con la protección y caen"""
    tb=.70; z_canto(.55+min(t,tb)*.8,T); monta(DC if t<tb else [MUN]); k=CX(t); GD.location=Vector((0,0,GD.location[2]))
    if t>=tb:
        GA.rotation_euler=(0,0,.9+(t-tb)*2); q=GD.rotation_quaternion.to_matrix().to_4x4(); h=estalla(Matrix.Translation(GD.location)@q,(t-tb)*.62,.9,True,True); INFO["rate"]=0; INFO["arcs"]["S"][3]=max(0,1-(t-tb)*7); GD.location=GD.location+Vector((.02*h*math.sin(t*90),0,.04*h))
    camset((lerp(-3.4,-2.6,k),lerp(-9.6,-9.0,k),lerp(3.0,2.8,k)),(-.05,-.1,1.05),lerp(56,60,k),5.6,(0,-.1,1.2)); key.data.energy=1900; fill.data.energy=620
C=dict(z_rompe=z_rompe,z_canto=z_canto,z_desb=z_desb,z_lam=z_lam,z_cajon=z_cajon,z_fecha=z_fecha,z_rpm=z_rpm,z_guarda=z_guarda); FAST=dict(z_rompe=[(0,1.6)],z_guarda=[(.6,1.4)],z_cajon=[(0,1.2)])
def need(c): return [f for f in range(N) if f%(3 if c in("z_fecha","z_rpm") else 2)==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh14=hideall
def hideall():
    _rh14(); GD.rotation_mode="XYZ"
    for q in CH14: q[0].hide_render=True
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
