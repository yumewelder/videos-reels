"""Decimonovena tanda (28/12/2026): inox oxidado, parejas de varilla, imán, gota de molibdeno; caja de electrodos, marcas, reja, óxido y fundición. bl/bin/python clips19.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips18.py").read().split("_rh18=hideall")[0])
def _rust(g,wx=.0):
    """óxido sobre el cordón de PMX, g de 0 a 1"""
    c=PMX.pose(9.,dep=0,tint=.0,decay=.30,heat=0.); show(PMX.p.b); X,Y=c[:,0],c[:,1]; b=ga(PMX.me,"bead"); n=_nq(X,Y,1.3); n2=_nq(X+1.3,Y+.7,2.6); r=np.abs(Y)
    chor=np.clip(np.sin(X*7.3+1.2*np.sin(X*2.9))*.5+.5,0,1)**3*np.clip(1-(-Y-.40)/(.10+.75*g),0,1)*(Y<0)*(-Y>.40); k=np.clip((g*2.5-1.05+n*.34)/.30,0,1)*b; e=np.clip((g*1.7-1.0+n*.25)/.35,0,1)*np.exp(-np.clip(r-.44,0,9)/.10)*(1-b); m=np.clip(k+e*.85+.62*chor*np.clip(g*1.8-.8,0,1),0,1); m=m*(X>-2.55)
    sa(PMX.me,"hie",m); sa(PMX.me,"hi2",np.clip(m*np.clip(n2*1.0-.15,0,1)*b,0,1)); sa(PMX.me,"hi3",np.clip(m*np.clip(-n2*.9-.05,0,1),0,1)); sa(PMX.me,"haz",np.zeros(len(X))); c[:,2]+=m*b*(.030*_vnz(X,Y,20,4)+.012*n); sco(PMX.me,c)
GOT=[]; _rg=random.Random(19)
for i in range(26):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=28,ring_count=16); o=own(bpy.context.object); o.data.materials.append(glassmat() if not i else GOT[0].data.materials[0]); [setattr(q,"use_smooth",True) for q in o.data.polygons]; r=_rg.uniform(.05,.13); o["d"]=(_rg.uniform(-1.9,1.9),_rg.choice((-1,1))*_rg.uniform(.05,1.25),r,_rg.uniform(.05,1.1)); GOT.append(o)
def _gotas(t):
    for o in GOT:
        x,y,r,t0=o["d"]; q=t-t0; z=.17*(1-min(1,abs(y)/.44)**2.2) if abs(y)<.44 else 0
        if q<-.35: o.hide_render=True; continue
        o.hide_render=False; h=max(0,-q)*7; e=eo(q/.12) if q>0 else 0; o.location=(x,y,z+h+.3*r); o.scale=(r*(1+.35*e),r*(1+.35*e),r*(1.2-.65*e))
def r_oxida(t,T):
    """cordón de inox limpio, caen gotas de agua salada (0-1,2 s) y solo el cordón se oxida (0,9-3,6 s); termina oxidado y con chorretones"""
    place(None); luz5(); k=CX(t); _rust(ss(t,.8,3.6)); _gotas(t); INFO["rate"]=0; camset((lerp(-3.0,-1.7,k),lerp(-6.6,-5.8,k),lerp(5.6,5.0,k)),(lerp(-.15,.05,k),-.05,.05),lerp(56,62,k),5,(0,-.2,.12)); key.data.energy=1600; fill.data.energy=620
# barandilla junto al mar
INT=mat("int19",(.60,.62,.65),1,.20,bump=.03,scale=6,stretch=(1,14,14),var=.08); OXC=mat("oxc19",(.20,.066,.022),.1,.92,bump=1.0,scale=9,var=.75); MAR=mat("mar19",(.03,.16,.24),.1,.10,bump=1.6,scale=1.1,stretch=(1,2.6,1),var=.3); CIE=mat("cie19",(0,0,0),0,1,emit=(.16,.34,.60),es=2.2); CIB=mat("cib19",(0,0,0),0,1,emit=(.95,.62,.38),es=1.0)
BR=[cyl(.50,14,(0,0,0),INT,(0,R(90),0),None,0,96),cyl(.42,7,(0,0,-3.6),INT,(0,0,0),None,0,96),cyl(.30,14,(0,0,-3.0),INT,(0,R(90),0),None,0,72)]
def _anillo(rx,ra,sad=0.,seed=0):
    """cordón ondulado alrededor del tubo vertical, asentado bajo el horizontal"""
    n,m=220,18; V=[]
    for i in range(n):
        a=2*math.pi*i/n; w=1+.10*abs(math.sin(a*22+seed)); px,py=rx*math.cos(a),rx*math.sin(a); pz=-math.sqrt(max(0,.50**2-min(.499,abs(py))**2)) if sad else 0
        for j in range(m):
            b=2*math.pi*j/m; q=ra*w; V.append((px+q*math.cos(b)*math.cos(a),py+q*math.cos(b)*math.sin(a),pz-.03+q*math.sin(b)))
    return own(mesh("an19",V,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)],OXC))
BRA=_anillo(.44,.10,1.); CHO=[]
EX.remove(BR[1]); bpy.data.objects.remove(BR[1])
_zz=[-7.1+7.0*(i/140) for i in range(141)]; _pt=lathe("pt19",[(.40,-7.1)]+[(.42,z) for z in _zz]+[(.40,-.1)],attrmix(attrmix(mat("int19b",(.60,.62,.65),1,.20,bump=.03,scale=6,stretch=(14,14,1),var=.08),"ox",(.36,.115,.030),.80,None,None),"ox2",(.15,.045,.014),.90,None,None),None,n=200)
_pc=gco(_pt.data); _pa=np.arctan2(_pc[:,1],_pc[:,0]); _pz=-_pc[:,2]-.42; _nn=lambda f,s:.5+.5*(np.sin(_pa*f+s)*.5+np.sin(_pa*f*2.3+s*2.1)*.3+np.sin(_pa*f*5.1+s*1.7)*.2)
_ln=.25+1.9*_nn(6,1.)**2.2+.5*_nn(17,.4)**3; _wd=np.clip((_nn(9,2.2)-.38)/.22,0,1); _ox=np.clip(_wd*np.clip(1-_pz/_ln,0,1)**.8*1.15+np.exp(-np.clip(_pz,0,9)/.09)*.9,0,1)*np.clip((_pz+.45)/.05,0,1); _ox*=.82+.18*np.sin(_pz*23+3*np.sin(_pa*11)); _pt.data.attributes.new("ox","FLOAT","POINT"); _pt.data.attributes.new("ox2","FLOAT","POINT"); sa(_pt.data,"ox",np.clip(_ox*2.0-.05,0,1)); sa(_pt.data,"ox2",np.clip(_ox*1.5-.55,0,1)*_nn(23,.9)); BR[1]=_pt
SEA=bx(0,23,-5.2,220,45,.1,MAR,0); CI1=bx(0,46,34,260,.2,80,CIE,0); CI2=bx(0,45.8,-1.5,260,.2,9,CIB,0)
def r_mar(t,T):
    """barandilla de inox junto al mar: tubos brillantes y solo el cordón oxidado, con chorretones"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; k=CX(t); show(*BR,BRA,*CHO,SEA,CI1,CI2); INFO["rate"]=0; aim(key,(-6,-8,6),(0,0,-.4)); key.data.energy=2300; key.data.color=(1,.94,.86); aim(fill,(7,-7,0),(0,0,-.6)); fill.data.energy=900; fill.data.color=(.70,.86,1); aim(rim,(4,6,5),(0,0,0)); rim.data.energy=1900; rim.data.color=(1,.72,.46); camset((lerp(-4.2,-1.9,k),lerp(-9.6,-7.0,k),lerp(-.1,-.35,k)),(0,0,lerp(-.75,-.62,k)),lerp(50,58,k),7,(0,-.45,-.5))
# parejas: tres uniones con su varilla
def _cordon(M,L=3.2,w=.24,h=.13):
    n,m=260,16; V=[]
    for i in range(n+1):
        y=-L/2+L*i/n; e=min(1,(i+1)/8,(n+1-i)/8)**.5; f=1+.05*math.sin(y*30)
        for j in range(m+1): a=math.pi*j/m; q=y+.055*math.sin(a); V.append((w*e*f*math.cos(a),q,h*e*(math.sin(a))*(1+.10*math.sin((y-.10*math.sin(a))*34))-.005))
    return own(mesh("cd19",V,[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)],M))
CDM=mat("cdm19",(.62,.55,.42),1,.27,bump=.05,scale=30,var=.12); CH1=mat("ch19",(.44,.455,.48),1,.34,bump=.06,scale=5,stretch=(14,1,14),var=.10); OXP=mat("oxp19",(.19,.075,.032),.1,.92,bump=.6,scale=8,var=.55); PAR=[]
for i in range(3):
    e=emp("par%d"%i); a=bx(-.80,0,.14,1.58,3.2,.28,CH1,.03,par=e); b=bx(.80,0,.14,1.58,3.2,.28,CH1 if i<2 else OXP,.03,par=e); c=_cordon(CDM); c.parent=e; c.location=(0,0,.27); v=cyl(.085,3.9,(1.95,-.10,.10),VRM if "VRM" in globals() else ROD,(R(90),0,0),e,.012,40); PAR.append((e,[a,b,c,v]))
def r_parejas(t,T):
    """tres uniones de inox en escalera, cada una con su varilla al lado: la tercera es inox con hierro oxidado; llegan una a una (0, 1,0 y 2,0 s)"""
    place(None); sala(); BANCO.location=(0,-1.2,-.25); luz(1.1,1.2,1.4); INFO["rate"]=0; k=CX(t)
    for i,(e,g) in enumerate(PAR):
        q=eo((t-.95*i)/.45) if i else 1; show(*g) if q>0 or not i else None; e.location=(0.,0,0); e.rotation_euler=(0,0,R(90)); e.location=(lerp(9,-1.2,q),3.75-3.75*i,0)
    camset((lerp(-.9,.6,k),lerp(-7.4,-7.0,k),lerp(15.6,15.2,k)),(0,-.05,0),lerp(33,34.5,k),11,(0,-.3,.2))
# imán y gota
PCH=[bx(x,0,.16,2.5,3.4,.32,CH1,.04) for x in(-1.45,1.45)]; IMR=mat("imr19",(.72,.025,.02),0,.35,coat=.5,bump=.03,scale=20); IMA=emp("ima19"); IMG=[]
_o=lathe("ima",[(.55,-.30),(1.05,-.30),(1.05,.30),(.55,.30)],IMR,IMA,0,math.pi,48,False); _o.rotation_euler=(R(90),0,0); _o.location=(0,0,1.0); IMG.append(_o)
for x in(-.80,.80): IMG+=[bx(x,0,.72,.50,.60,.60,IMR,.03,par=IMA),bx(x,0,.21,.50,.60,.42,mat("imp19%d"%int(x>0),(.72,.73,.75),1,.26,bump=.04,scale=20),.03,par=IMA)]
def r_iman(t,T):
    """un imán baja sobre una chapa de inox (0,2-0,7 s) y se levanta sin pegarse (1,2-1,6), y lo mismo en la otra (2,1-3,4)"""
    place(None); sala(); BANCO.location=(0,0,-.25); luz(1.05,1.2,1.7); INFO["rate"]=0; k=CX(t); show(*PCH,*IMG); d1=ss(t,.15,.65)*(1-ss(t,1.15,1.6)); d2=ss(t,2.1,2.6)*(1-ss(t,3.1,3.6)); IMA.location=(lerp(-1.45,1.45,ss(t,1.5,2.15)),0,.33+1.75*(1-max(d1,d2))); IMA.rotation_euler=(0,0,R(14)); camset((lerp(-1.6,1.0,k),lerp(-14.6,-14.0,k),lerp(7.0,6.4,k)),(0,0,.95),lerp(47,49,k),7,(0,-.4,.6))
FRM=mat("frm19",(.93,.94,.95),0,.35,coat=.4); GOM=mat("gom19",(.10,.10,.11),0,.6); FRE=emp("fre19"); FRG=[lathe("fr",[(.03,0),(.06,.0),(.11,.45),(.16,.55),(.42,.70),(.46,.85),(.46,2.3),(.002,2.3)],FRM,FRE,n=48),cyl(.47,.55,(0,0,1.55),mat("eti19",(.05,.25,.60),0,.4),(0,0,0),FRE,.0,64)]
LIQ=[mat("liq19%d"%i,(.80,.66,.28),0,.04,coat=1.) for i in range(2)]; CHA=[]
for i,x in enumerate((-1.45,1.45)): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=64,ring_count=24); o=own(bpy.context.object); o.data.materials.append(LIQ[i]); [setattr(q,"use_smooth",True) for q in o.data.polygons]; CHA.append(o)
def r_gota(t,T):
    """el frasco deja una gota en cada chapa (0,55 y 1,45 s); la de la derecha se oscurece hasta marrón (2,1-3,6 s), la otra no cambia"""
    place(None); sala(); BANCO.location=(0,0,-.25); luz(1.1,1.2,1.5); INFO["rate"]=0; k=CX(t); show(*PCH,*FRG); FRE.location=(lerp(-1.45,1.45,ss(t,.75,1.15)),-.25,1.35+3.2*ss(t,1.75,2.5)); FRE.rotation_euler=(R(-10),R(10),0)
    for i,(o,t0) in enumerate(zip(CHA,(.55,1.45))):
        q=t-t0
        if q<0:
            o.hide_render=q<-.30; o.scale=(.10,.10,.14); o.location=((-1.45,1.45)[i],-.25,.38+max(0,-q)*3.2); continue
        o.hide_render=False; e=eo(q/.35); r=lerp(.14,.52,e); o.scale=(r,r*.94,.085); o.location=((-1.45,1.45)[i],-.25,.325)
    h=ss(t,2.0,3.5); c=[lerp(a,b,h) for a,b in zip((.80,.66,.28),(.075,.022,.008))]; LIQ[1].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(*c,1)
    camset((lerp(-1.2,.7,k),lerp(-12.0,-11.2,k),lerp(9.0,8.6,k)),(0,-.1,.35),lerp(48,51,k),7,(0,-.4,.35))
# ---------- electrodos sueltos
COLS=dict(a=(.36,.30,.235),b=(.50,.47,.43),c=(.20,.075,.045),d=(.055,.055,.06)); REV={k:mat("rev19"+k,v,0,.82,bump=.35,scale=22,var=.18) for k,v in COLS.items()}; NUC=mat("nuc19",(.66,.65,.62),1,.28,bump=.04,scale=20); TIN9=mat("tin19",(.93,.92,.88),0,.55); TINN=mat("tinn19",(.02,.02,.022),0,.6)
def elec(k,L=6.4,r=.17,txt=None,sz=.20):
    e=emp("el19"); g=[cyl(r,L-.95,(.475,0,0),REV[k],(0,R(90),0),e,.03,48),cyl(r*.60,L,(0,0,0),NUC,(0,R(90),0),e,.01,40)]
    if txt: g+=texto(txt,0,sz,e,TIN9 if k in"cd" else TINN); o=g[-1]; o.rotation_euler=(0,0,0); o.location=(-L/2+1.75,0,r+.003)
    return e,g
_c=random.Random(5); CAJ=[]
for i in range(12): e,g=elec("abcd"[i%4]); CAJ.append((e,g,_c.uniform(-1.3,1.3),_c.uniform(-2.0,2.2),_c.uniform(-70,70),_c.uniform(0,.75),.17+.17*(i//5)*1.0+.02*(i%3)))
LAT=[bx(0,0,0,3.0,1.5,.06,mat("lat19",(.10,.24,.46),.3,.38,coat=.3),.01),]; LATE=emp("lat19"); LATG=[bx(0,y,.0,7.2,.05,1.5,LAT[0].data.materials[0],.01,par=LATE) for y in(-.8,.8)]+[bx(0,0,-.75,7.2,1.65,.05,LAT[0].data.materials[0],.01,par=LATE),bx(3.6,0,0,.05,1.65,1.5,LAT[0].data.materials[0],.01,par=LATE),bx(0,0,.75,7.2,1.65,.05,LAT[0].data.materials[0],.01,par=LATE)]
def c_caja(t,T):
    """la caja vuelca y doce electrodos de cuatro clases caen revueltos sobre el banco (0-1,3 s)"""
    place(None); sala(); BANCO.location=(0,0,-.25); luz(1.1,1.2,1.7); INFO["rate"]=0; k=CX(t); show(*LATG); LATE.location=(lerp(-3.1,-4.4,ss(t,.5,2)),1.6,lerp(3.3,3.9,ss(t,.5,2))); LATE.rotation_euler=(0,R(38),R(-22))
    for e,g,x,y,a,t0,z in CAJ:
        q=clamp((t+.25-t0)/.62); show(*g); b=abs(math.sin(clamp((t+.25-t0-.62)/.35)*math.pi))*.30 if t+.25>t0+.62 else 0; s=q*q; e.location=(lerp(-2.0,x,q),lerp(1.3,y,q),lerp(2.8,z,s)+b); e.rotation_euler=(R(140*q),R(lerp(36,0,s)+4*b),R(lerp(-22,a,q)))
    camset((lerp(-1.4,.6,k),lerp(-10.8,-9.8,k),lerp(8.2,7.6,k)),(0,.1,.35),lerp(48,52,k),8,(0,-.6,.3))
MAR4=[elec(k,9.0,.44,tx,.52) for k,tx in zip("abcd",("E 6013","E 7018","E 6010","ENi-CI"))]
def _marca(t,sal=None):
    place(None); sala(); BANCO.location=(0,0,-.25); luz(1.15,1.25,1.3); INFO["rate"]=0
    for i,(e,g) in enumerate(MAR4): show(*g); q=0 if sal is None or i!=sal else ss(t,.1,.8); e.location=(1.75+.0*i,3.15-2.1*i-.0*q,.44+.95*q); e.rotation_euler=(0,0,0)
def c_marca(t,T):
    """cuatro electrodos de cerca con su número junto a la pinza: E 6013, E 7018, E 6010 y ENi-CI, de arriba abajo"""
    k=CX(t); _marca(t); camset((lerp(-.6,.5,k),lerp(-5.2,-4.7,k),lerp(12.6,12.2,k)),(lerp(-.05,.05,k),-.05,0),lerp(35,37,k),11,(0,0,.6))
# reja de tubo fino
TUF=mat("tuf19",(.17,.18,.20),.75,.42,bump=.08,scale=6,var=.12); REJ=[bx(0,0,0,9,.46,.46,TUF,.05),bx(0,0,3.4,9,.46,.46,TUF,.05)]+[bx(x,0,1.7,.40,.40,2.94,TUF,.04) for x in(-2.4,-1.2,0,1.2,2.4)]; CRB=_cordon(CDM,.44,.075,.06)
CRJ=[]
for x in(-2.4,-1.2,0,1.2,2.4):
    for sx in(0,): c=own(CRB.copy()); S.collection.objects.link(c); c.location=(x,-.215,.235); c.rotation_euler=(R(50),0,R(90)); CRJ.append(c)
def c_reja(t,T):
    """reja de tubo fino: el electrodo suelda el barrote del centro; los de la izquierda ya están"""
    place(None); sala(); BANCO.location=(0,0,-.50); luz(.95,1.1,1.7); k=CX(t); show(*REJ,*CRJ[:3]); x=lerp(-.17,.17,k); CRJ[2].scale=(1,max(.05,k),1); CRJ[2].location=(lerp(-.18,0,k),-.215,.235); RD["A"].show(True); pt=(x,-.50,.50); RD["A"].pose(pt,12,4.6); RD["A"].root.rotation_euler=(R(48),R(14),0); rodred("A",3,0); arcset("A",1.,(x-.02,-.36,.36),T,.26); LP["A"].location=(x,-.62,.55); INFO["rate"]=26
    camset((lerp(-3.8,-2.4,k),lerp(-9.2,-8.4,k),lerp(3.6,3.2,k)),(0,0,1.0),lerp(52,57,k),6,(0,-.4,.4))
def c_oxido(t,T):
    """chapas muy oxidadas: el electrodo celulósico entra con arco fuerte y chispas, y deja el cordón"""
    place(None); luz5(); k=CX(t); hd=-.75+.40*t; c=PMX.pose(hd,dep=.06,tint=0,decay=.42,heat=1.); show(PMX.p.b); X,Y=c[:,0],c[:,1]; b=ga(PMX.me,"bead"); d=hd-X; m=1-b; n=_nq(X,Y,1.4); q=(d>0)*np.exp(-np.clip(np.abs(Y)-.44,0,9)/.12)*(1-b); sa(PMX.me,"hie",m); sa(PMX.me,"hi2",m*np.clip(n*.8-.15+1.1*q,0,1)); sa(PMX.me,"hi3",m*np.clip(-n*.8-.35,0,1)*(1-q)); sa(PMX.me,"haz",np.zeros(len(X))); c[:,2]+=m*(.026*_vnz(X,Y,22,4)+.010*n)+b*.016*np.sin((d+.35*Y*Y)*26); c[:,2]-=.10*np.exp(-(Y/.05)**2)*(d<0); sco(PMX.me,c)
    px=hd-.30; w=.10*math.sin(T*9); RD["A"].show(True); RD["A"].pose((px+w,0,.40),14,4.8); rodred("A",4,.04); arcset("A",1.,(px+w*.4,-.04,.20),T,.42,1.3); INFO["rate"]=95; INFO["spread"]=1.5; camset((lerp(3.6,2.4,k),lerp(-8.0,-7.4,k),lerp(4.4,3.9,k)),(lerp(px*.4,px*.6,k),0,.75),lerp(56,61,k),5,(px,-.2,.3)); key.data.energy=1400
# carcasa de fundición
FUN=mat("fun19",(.115,.118,.122),.55,.72,bump=.55,scale=26,var=.22); MEC=mat("mec19",(.46,.47,.48),.9,.32,bump=.05,scale=8,var=.1); CAR=emp("car19"); CAG=[lathe("car",[(.002,0),(2.2,0),(2.30,.10),(2.30,.55),(1.75,.75),(1.70,1.2),(1.72,2.6),(1.66,2.9),(1.25,3.1),(1.20,3.6),(.75,3.6),(.75,3.2),(.002,3.2)],FUN,CAR,n=110),lathe("cam",[(.75,3.605),(1.20,3.605),(1.20,3.63),(.75,3.63)],MEC,CAR,n=80)]+[cyl(.17,.22,(2.0*math.cos(a),2.0*math.sin(a),.68),MEC,(0,0,0),CAR,.03,6) for a in[i*math.pi/3+.3 for i in range(6)]]
for o in CAG[2:]: o.location.z=.70
GRP=[(-.40+.14*i/28+(0,.03,.02,.05,.075,.06,.03,.045,.01,-.02,-.01,-.045,-.03,.0,.02,.01,.05,.07,.055,.09,.06,.035,.045,.01,.02,-.015,-.03,-.01,-.02)[i],1.05+1.45*i/28) for i in range(29)]
def _tira(pts,w,rad,M,lift=.004):
    V=[];F=[]
    for i,(a,z) in enumerate(pts):
        e=w*(1-abs(i/(len(pts)-1)*2-1)**3)+.004
        for s in(-1,1): q=-math.pi/2+(a+s*e)/1.72; V.append((rad*math.cos(q),rad*math.sin(q),z))
    return own(mesh("gr",V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)],M))
NEG=mat("neg19",(.002,.002,.002),0,1); GRI=_tira(GRP,.022,1.735,NEG); GRI.parent=CAR; NIQ=[]; NQM=[]
for i in range(3):
    M=heatmat("nq%d"%i,(.66,.62,.52),1,.30,1.1,.06,26); o=_cordon(M,.52,.15,.09); o.parent=CAR; z=1.30+.48*i; j=min(range(29),key=lambda u:abs(GRP[u][1]-z)); q=-math.pi/2+GRP[j][0]/1.72; o.location=(1.70*math.cos(q),1.70*math.sin(q),z); o.rotation_euler=(R(90),0,GRP[j][0]/1.72); o.data.attributes.get("heat") or o.data.attributes.new("heat","FLOAT","POINT"); NIQ.append(o)
def _carc(k,lz_=1.): place(None); sala(); BANCO.location=(0,0,-.25); luz(1.15*lz_,1.3,1.8); INFO["rate"]=0; show(*CAG,GRI); camset((lerp(-3.4,-1.6,k),lerp(-10.0,-8.4,k),lerp(4.2,3.4,k)),(-.05,0,1.75),lerp(50,56,k),7,(-.2,-1.6,1.8))
def c_grieta(t,T):
    """carcasa de fundición con una grieta en el costado"""
    _carc(CX(t))
def c_niquel(t,T):
    """tres cordones cortos de níquel, uno cada segundo (0,3 / 1,4 / 2,5 s) y dejando enfriar, tapan la grieta"""
    _carc(.5+.5*CX(t)); od=(0,2,1)
    for n,i in enumerate(od):
        t0=.3+1.1*n; q=t-t0
        if q<=0: continue
        o=NIQ[i]; o.hide_render=False; g=clamp(q/.75); o.scale=(1,max(.08,g),1); sa(o.data,"heat",np.full(len(o.data.vertices),.95*math.exp(-max(0,q-.7)/.55)))
        if q<.75: p=o.location; s=(g-.5)*.46; pt=(p[0]-.02,p[1]-.26,p[2]+s+.05); RD["A"].show(True); RD["A"].pose(pt,12,4.6); RD["A"].root.rotation_euler=(R(62),R(8),0); rodred("A",3,0); arcset("A",1.,(p[0],p[1]-.13,p[2]+s),T,.26); LP["A"].location=(p[0],p[1]-.45,p[2]+s+.1); INFO["rate"]=26
C={k:v for k,v in globals().items() if k in("r_oxida","r_mar","r_parejas","r_iman","r_gota","c_caja","c_marca","c_reja","c_oxido","c_grieta","c_niquel")}; FAST={}
_rh19=hideall
def hideall(): _rh19(); INFO.pop("humo",None); INFO.pop("arcs",None)
def need(c): return [f for f in range(N) if f%2==0 or f==N-1]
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
