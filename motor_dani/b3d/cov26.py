import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips26.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips26.py").read().replace("exec(_r0)","exec(_r0.rsplit('if __name__',1)[0])"))
ORO=mat("oroc",(.86,.60,.20),1,.24,bump=.05,scale=30,var=.05)
def curva(pts,col,r=.05,es=2.0):
    cu=bpy.data.curves.new("cv","CURVE"); cu.dimensions="3D"; cu.bevel_depth=r; cu.bevel_resolution=4; sp=cu.splines.new("POLY"); sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new("cv",cu); S.collection.objects.link(o); cu.materials.append(mat("cvm%d"%len(EX),(0,0,0),emit=col,es=es)); return own(o)
def k_monedas():
    place(None); _frio(); _mon(PO2,9,REG,0); INFO["rate"]=0
    for i in range(15):
        x=-1.9+.27*i; o=cyl(.50,.085,(x,-.98,.135+.0*i),ORO,(0,R(-13),0),None,.014,96); q=cyl(.41,.10,(x,-.98,.135),ORO,(0,R(-13),0),None,.012,96); o.hide_render=q.hide_render=False
    camset((-2.3,-5.0,4.0),(.0,-.50,.0),54,5,(.1,-.7,.1)); aim(key,(-4,1.5,7),(0,0,0)); key.data.energy=900; rim.data.energy=700; aim(rim,(4,6,4),(0,0,0)); fill.data.energy=420
def k_mover():
    place(None); _frio(); _mov(W3[0],9,0,.42,.24,.085,frio=True); _mueve(W3[0],-3.0); px=_mov(W3[1],.55,.26,.60,.24,.12,None,-.24); INFO["rate"]=14; key.data.energy=1700; fill.data.energy=520
    RD["B"].show(True); RD["B"].pose((px+.03,-.24,.38),13,5.0); rodred("B",3,0); arcset("B",1,(px,-.24,.25),3.1,.27)
    xs=np.linspace(-2.2,px-.1,220); curva([(x,.34*_osc(x,.62),.62) for x in xs],(1,.72,.05),.055); curva([(-2.2,-3.0,.62),(2.1,-3.0,.62)],(1,.72,.05),.055); [curva([(2.1,-3.0,.62),(1.75,-3.0+s*.30,.62)],(1,.72,.05),.055) for s in(-1,1)]; [setattr(o,"hide_render",False) for o in EX if o.name.startswith("cv")]
    camset((-2.6,-10.6,10.2),(.05,-1.35,.35),48,8,(0,-1,0))
def k_pulso():
    t_pulso(2.2,13.2); INFO["rate"]=0
def dup():
    r=emp("tig2"); L=[]
    for o in TG.all: q=o.copy(); S.collection.objects.link(q); q.parent=r; own(q); L.append(q)
    a=ARC["T"].copy(); S.collection.objects.link(a); own(a); return r,L,a
def k_arco():
    place(None); tiglight(); c,X,Y,d=_mon(PO2,1.35,REG,0); _mueve(PO2,-1.55); c=PO3.pose(1.45,dep=0,tint=.5,decay=.5); X,Y=c[:,0].copy(),c[:,1].copy(); hw=P["O"]["hw"]; a=np.abs(Y); w=2.0; c[:,1]=np.sign(Y)*np.where(a<hw,a*w,np.where(a<1.3,hw*w+(a-hw)*(1.3-hw*w)/(1.3-hw),a)); b=ga(PO3.me,"bead"); c[:,2]*=1-.5*b; sco(PO3.me,c); sa(PO3.me,"pore",np.clip(.8*np.clip((1.45-X-.55)/.5,0,1)*(b*.75+.4*np.exp(-np.clip(a-hw,0,9)/.18)*(1-b)),0,.8)); _mueve(PO3,1.55)
    r,L,A=dup(); r.location=(1.05,1.55,1.50); r.rotation_euler=(0,R(-15),0); [setattr(o,"hide_render",False) for o in L]; TG.pose((1.0,-1.55,.36)); tarc((1.05,1.55,1.50),.04,3.,1,0,1.9); A.hide_render=False; A.location=ARC["T"].location.copy(); A.scale=ARC["T"].scale.copy(); A.rotation_euler=ARC["T"].rotation_euler.copy(); tarc((1.0,-1.55,.36),.04,3.,1,0,.9); l=point((1.1,1.55,.7),110,(.70,.84,1),.12); own(l) if hasattr(l,"hide_render") else 0
    camset((14.6,-.5,4.9),(.9,0,1.45),58,12,(1.1,0,.6)); aim(key,(8,-5,7),(1,0,.5)); key.data.energy=2600; fill.data.energy=800; aim(rim,(-3,4,5),(0,0,0)); INFO["rate"]=0; INFO["arcs"]={}
FS=bx(0,.79,.085,5.24,1.44,.168,mat("fsh",(.60,.63,.68),1,.30,bump=.05,scale=6,stretch=(1,10,10)),.01)
def k_fina():
    t_flota(3.0,14.0); X,Y=np.meshgrid(LX,LY,indexing="ij"); show(FS); TG.pose((1.05,-.55,.46),-15); tarc((1.05,-.55,.46),.06,3.,1,0,1.1); FR.hide_render=True; INFO["rate"]=0
    _lapk(); camset((8.6,-4.6,4.3),(1.3,.05,.35),62,7,(1.6,-.2,.1)); aim(key,(8,-6,7),(1,0,0)); key.data.energy=1500; fill.data.energy=560; aim(rim,(-3,5,5),(0,0,0))
def _lapk(): LB.hide_render=False
BOX=emp("box"); BX=[bx(0,0,0,5.6,.5,3.4,mat("pnl",(.030,.036,.055),.3,.45,bump=.1,scale=40),.18,par=BOX)]
for sx in(-1,1):
    BX+=[cyl(.86,.16,(sx*1.32,-.28,.10),CHR,(R(90),0,0),BOX,.03,80),cyl(.70,.50,(sx*1.32,-.52,.10),BLK,(R(90),0,0),BOX,.08,20),cyl(.52,.06,(sx*1.32,-.79,.10),CHR,(R(90),0,0),BOX,.02,64)]
    th=R(-95 if sx<0 else 95); BX.append(bx(sx*1.32+.40*math.sin(th),-.80,.10+.40*math.cos(th),.10,.10,.52,mat("ptr%d"%sx,(0,0,0),emit=(1,.42,.04),es=2.2),.02,par=BOX)); BX[-1].rotation_euler=(0,th,0)
    for j in range(11): a=R(-135+27*j); BX.append(bx(sx*1.32+1.05*math.sin(a),-.27,.10+1.05*math.cos(a),.05,.04,.17 if j%5 else .27,WHT,.005,par=BOX)); BX[-1].rotation_euler=(0,a,0)
def k_mando():
    place(None); _frio(); show(*BX); BOX.location=(0,1.6,2.15); BOX.rotation_euler=(R(-14),0,0); m_funde(1.2,24.2); MG.r.location=(-9,0,50); ARC["M"].hide_render=True; LP["M"].data.energy=0; FD.hide_render=True; PM.g.o.hide_render=PM.b.hide_render=True
    v=W3[0]; P["W"].update(hw=.37,h=.34,wob=.1); c=v.pose(9,cool=lambda X:0*X); X=c[:,0]; b=ga(v.me,"bead"); lu=.17*np.sin(X*5.3)+.11*np.sin(X*9.7+1); c[:,2]*=1+b*lu; c[:,2]+=b*.012*np.sin(X*40); sco(v.me,c); sa(v.me,"pore",np.zeros(len(c))); _mueve(v,-.5)
    camset((-1.6,-12.0,5.2),(0,.4,1.75),45,11,(0,.4,1.6)); aim(key,(-5,-7,8),(0,1,1.5)); key.data.energy=1900; fill.data.energy=700; INFO["rate"]=0; INFO["arcs"]={}
for c in ids:
    hideall(); _rz(); fill.location=(6,-7,3); INFO["arcs"]={}; globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
