"""Máquina de soldar que se para por temperatura (29/12/2026). bl/bin/python clips24.py <pct> <spp> <ids> [frames]"""
_src=open("/home/claude/video/b3d/clips23.py").read(); _pre,_post=_src.split("C=dict(g_bares",1); exec(_pre)
ACE=mat("mc_ace",(.045,.05,.06),.0,.45,bump=.10,scale=60); FRO=mat("mc_fro",(.80,.25,.03),0,.42,bump=.06,scale=50,coat=.15); GOM=mat("mc_gom",(.012,.012,.014),0,.65); PAN=mat("mc_pan",(.02,.022,.028),0,.35); BAN=mat("mc_ban",(.10,.105,.12),.5,.5,bump=.15,scale=7,var=.12)
def es(M,v): _n(M)[0]["Principled BSDF"].inputs["Emission Strength"].default_value=v
def gira(o,a=None): return o
BSET=[bx(0,1.0,-.25,16,8,.5,BAN,.04)]
def maquina(n,w=3.4,d=4.2,h=3.0,front=FRO):
    """soldadora: frontal, pantalla, piloto de temperatura, mando, bornes con cables, asa y rejillas"""
    i0=len(EX); e=emp("mq"+n); G=dict(e=e); z=lambda q:q*h/3.
    bx(0,d/2+.12,h/2+.14,w,d,h,ACE,.10,par=e); bx(0,.10,h/2+.14,w+.10,.26,h+.10,front,.10,par=e); bx(0,d+.18,h/2+.14,w+.10,.20,h+.10,front,.10,par=e)
    bx(0,-.04,z(2.22)+.14,w*.84,.06,z(1.15),PAN,.05,par=e)
    for sx in(-1,1):
        for yy in(.7,d-.4): bx(sx*w*.38,yy,.07,.5,.4,.14,GOM,.03,par=e)
        for i in range(9): bx(sx*(w/2+.004),d*.42+i*.20,h*.50,.02,.09,h*.52,GOM,.0,par=e)
    for yy in(.55,d-.35): cyl(.10,.5,(0,yy,h+.36),GOM,par=e)
    cyl(.15,d-.5,(0,d/2+.1,h+.62),GOM,(R(90),0,0),e,.05)
    DM=mat("mc_dig"+n,(.02,.02,.02),0,.5,emit=(.04,1.,.22),es=1.5); DR=mat("mc_rj"+n,(.02,.02,.02),0,.5,emit=(1.,.02,.01),es=1.8); LM=mat("mc_pil"+n,(.35,.16,.01),0,.3,emit=(1.,.30,.0),es=0)
    px,pz=-w*.17,z(2.28)+.14; bx(px,-.075,pz,w*.42,.03,z(.66),mat("mc_vid"+n,(.004,.006,.006),0,.12),.02,par=e)
    G["n"]=txt("200",px-w*.03,-.10,pz,z(.52),e,DM); G["a"]=txt("A",px+w*.165,-.10,pz-z(.10),z(.24),e,DM); G["x"]=txt("- - -",px,-.10,pz,z(.55),e,DR)
    lx=w*.26; cyl(.17,.10,(lx,-.09,z(2.45)+.14),CHR,(R(90),0,0),e,.02); cyl(.125,.14,(lx,-.12,z(2.45)+.14),LM,(R(90),0,0),e,.04); G["lm"]=LM; txt("TEMP",lx,-.078,z(2.08)+.14,z(.20),e,WHT); G["l"]=(lx,z(2.45)+.14)
    k=emp("mk"+n); k.parent=e; k.location=(0,-.22,z(1.18)+.14); cyl(.40*h/3,.34,(0,0,0),GOM,(R(90),0,0),k,.05,12); bx(0,-.18,.24*h/3,.05,.02,.20*h/3,WHT,.004,par=k); G["k"]=k
    for i in range(11): a=R(225-27*i); q=bx(.56*h/3*math.cos(a),-.045,z(1.18)+.14+.56*h/3*math.sin(a),.09,.012,.022,WHT,0,par=e); q.rotation_euler=(0,-a,0)
    for s_,x in(("-",-w*.30),("+",w*.30)):
        cyl(.27,.16,(x,-.06,z(.52)+.14),GOM,(R(90),0,0),e,.03); cyl(.17,.6,(x,-.34,z(.52)+.14),GOM,(R(90),0,0),e,.04); txt(s_,x,-.045,z(.96)+.14,.34,e,WHT)
        cv=bpy.data.curves.new("cb","CURVE"); cv.dimensions="3D"; cv.bevel_depth=.10; sp=cv.splines.new("BEZIER"); sp.bezier_points.add(2); sg=1 if x>0 else -1; Zc=z(.52)+.14
        for b,(c,hl,hr) in zip(sp.bezier_points,(((x,-.55,Zc),(x,-.3,Zc),(x,-1.0,Zc)),((x+sg*.35,-1.7,.10),(x+sg*.1,-1.45,.10),(x+sg*.8,-2.1,.10)),((x+sg*4.5,-2.4,.10),(x+sg*2.5,-2.5,.10),(x+sg*6,-2.3,.10)))): b.co,b.handle_left,b.handle_right=c,hl,hr
        q=own(bpy.data.objects.new("cb",cv)); S.collection.objects.link(q); cv.materials.append(GOM); q.parent=e
    G["o"]=EX[i0:]; return G
def pon(G,x=0,y=0,rz=0,sc=1.,lam=0.,off=False):
    show(*G["o"]); G["e"].location=(x,y,0); G["e"].rotation_euler=(0,0,R(rz)); G["e"].scale=(sc,)*3; es(G["lm"],lam*2.6); [setattr(G[q],"hide_render",off) for q in "na"]; G["x"].hide_render=not off
M1=maquina("a"); M2=maquina("b",2.7,3.2,2.35)
def luz(z=2.):
    place(None); show(*BSET); aim(key,(-5,-9,8),(0,0,z)); key.data.energy=1500; aim(rim,(6,7,7),(0,1,z)); rim.data.energy=1300; fill.location=(6,-8,4); fill.data.energy=460; INFO["rate"]=0
def mq_para(t,T):
    """máquina de frente: a 0,7 s salta el piloto ámbar y la pantalla pasa de 200 A a tres rayas; la cámara entra"""
    k=ss(t,.1,3.4); luz(); on=t>.70; bl=1. if on and (t<1.0 or (t*1.6)%1<.68) else .12 if on else 0; pon(M1,0,0,0,1.,bl,on)
    camset((lerp(-3.4,-.6,k),lerp(-12.0,-8.8,k),lerp(4.0,3.4,k)),(lerp(0,.12,k),0,lerp(1.75,2.25,k)),lerp(48,54,k),10,(0,-.2,2.2))
# trasera con ventilador
_n3=len(EX); bx(0,.35,2.2,4.6,.5,4.4,ACE,.10); FH=mat("mc_hot",(.03,.01,.005),0,.8,emit=(1.,.16,.02),es=3); cyl(1.62,.10,(0,.06,2.25),GOM,(R(90),0,0),None,0); HOT=cyl(1.50,.04,(0,.0,2.25),FH,(R(90),0,0),None,0); FA=emp("fan"); FA.location=(0,-.16,2.25); cyl(.42,.24,(0,0,0),GOM,(R(90),0,0),FA,.04)
FBM=mat("mc_fb",(.10,.11,.13),0,.38,coat=.2)
for i in range(7):
    a=2*math.pi*i/7; V=[]; m=9
    for j in range(m):
        r=lerp(.38,1.40,j/(m-1)); sw=.35*(r-.38); wd=lerp(.30,.42,j/(m-1)); V+=[(r*math.cos(a+sw-wd/2),-.10,r*math.sin(a+sw-wd/2)),(r*math.cos(a+sw+wd/2),.10,r*math.sin(a+sw+wd/2))]
    q=own(mesh("fb",V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(m-1)],FBM,True)); q.parent=FA; sd=q.modifiers.new("s","SOLIDIFY"); sd.thickness=.03
for r in(.35,.68,1.01,1.34,1.62):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.032 if r<1.6 else .07,major_segments=96,minor_segments=10,location=(0,-.42,2.25),rotation=(R(90),0,0)); q=own(bpy.context.object); q.data.materials.append(CHR); [setattr(p,"use_smooth",True) for p in q.data.polygons]
for i in range(4): q=bx(0,-.44,2.25,3.24,.04,.05,CHR,.01); q.rotation_euler=(0,R(45*i),0)
for sx in(-1,1):
    for zz in(.35,4.05): cyl(.12,.08,(sx*2.05,.07,zz),CHR,(R(90),0,0),None,.02,6)
FSET=EX[_n3:]
def mq_vent(t,T):
    """ventilador trasero girando; el interior pasa de naranja a oscuro (0,4-3,6 s)"""
    k=CX(t); luz(2.2); show(*FSET); FA.rotation_euler=(0,t*12.5,0); es(FH,1.25*(1-.97*ss(t,.4,3.6))); camset((lerp(-2.6,1.0,k),lerp(-10.8,-9.6,k),lerp(3.4,2.8,k)),(0,0,2.25),lerp(52,56,k),10,(0,-.4,2.3)); fill.data.energy=560
# placa de características
_n4=len(EX); bx(0,.45,2.2,7.4,.6,4.6,ACE,.10); PLA=mat("mc_pla",(.62,.63,.65),.75,.40,bump=.06,scale=40,stretch=(1,10,1),var=.06); bx(0,.12,2.2,5.8,.06,3.3,PLA,.03)
for sx in(-1,1):
    for zz in(.80,3.60): cyl(.10,.08,(sx*2.68,.07,zz),CHR,(R(90),0,0),None,.03)
for x,zz,w_,h_ in((0,3.12,5.0,.035),(0,2.06,5.0,.035),(0,1.0,5.0,.035),(-2.5,2.06,.035,2.15),(-1.42,2.06,.035,2.15),(.54,2.06,.035,2.15),(2.5,2.06,.035,2.15)): bx(x,.08,zz,w_,.012,h_,INK,0)
txt("SOLDADORA INVERTER",0,.08,3.42,.30); txt("X",-1.96,.08,2.58,.52); txt("I2",-1.96,.08,1.52,.52); txt("60 %",-.44,.08,2.58,.66); txt("100 %",1.52,.08,2.58,.62); txt("200 A",-.44,.08,1.52,.62); txt("155 A",1.52,.08,1.52,.62); PSET=EX[_n4:]
def mq_placa(t,T):
    """placa de características: 60 % a 200 A y 100 % a 155 A; la cámara pasa de una columna a la otra (2-3 s)"""
    luz(2.2); show(*PSET); a=ss(t,0,1.9); b=ss(t,2.0,3.0); x=lerp(lerp(-.15,-.62,a),1.12,b); camset((x-lerp(1.6,.9,a)+1.6*b,lerp(lerp(-13.6,-9.6,a),-9.4,b)-.10*max(0,t-3),lerp(3.0,2.5,a)),(x,0,2.05),52,11,(x,0,2.1)); aim(key,(-6,-7,8),(0,0,2.2)); key.data.energy=1150; rim.data.energy=700
def mq_dos(t,T):
    """dos máquinas que marcan 200 A; a la pequeña se le enciende el piloto y se para (1,2 s)"""
    k=CX(t); luz(1.7); on=t>1.2; pon(M1,-1.95,0,6); pon(M2,1.75,-.1,-6,1.,(1. if t<1.5 or (t*1.6)%1<.68 else .12) if on else 0,on); camset((lerp(-1.0,1.0,k),lerp(-16.6,-15.6,k),lerp(3.9,3.5,k)),(-.10,0,1.75),lerp(45,46,k),12,(0,-.2,1.9))
def mq_corta(t,T):
    """electrodo soldando; a 0,95 s el arco se corta a mitad de cordón y el metal se enfría"""
    place(None); k=CX(t); tc=.95; hd=.20+.30*min(t,tc); c=math.exp(-max(0,t-tc)/1.1); PL2.pose(hd,heat=.98*c+.02); sa(PL2.me,"pore",np.zeros(len(PL2.me.vertices))); on=1. if t<tc-.18 else (1. if nz(T*14,4)>.45 else .2) if t<tc else 0.
    x=hd-.28; z=.33; RD["B"].show(True); RD["B"].pose((x,0,z),14,5.0); rodred("B",2.6*c+.05,0); arcset("B",on,(x-.03,0,z-.12),T,.26); INFO["rate"]=24*on; camset((lerp(2.5,1.9,k),lerp(-8.2,-7.2,k),lerp(2.4,2.7,k)),(.10,0,.70),lerp(60,64,k),3.6,(x,-.2,.3)); key.data.energy=1500
C=dict(mq_corta=mq_corta,mq_para=mq_para,mq_vent=mq_vent,mq_placa=mq_placa,mq_dos=mq_dos)
FAST=dict(mq_vent=[(0,4)],mq_corta=[(.7,1.1)])
exec(_post.split("\n",2)[2])
