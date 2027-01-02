import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips27.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips27.py").read().replace("\nexec(_r0)","\nexec(_r0.rsplit('if __name__',1)[0])"))
AM=mat("am27",(0,0,0),emit=(1,.72,.05),es=2.0)
def curva(pts,r=.05):
    cu=bpy.data.curves.new("cv","CURVE"); cu.dimensions="3D"; cu.bevel_depth=r; cu.bevel_resolution=4; sp=cu.splines.new("POLY"); sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new("cv",cu); S.collection.objects.link(o); cu.materials.append(AM); own(o); o.hide_render=False
def k_empalme():
    place(None); _frio(); _bead(-.45,crater=1.,hc=-.45); INFO["rate"]=0; RD["B"].show(True); RD["B"].pose((1.15,0,.75),18,5.0); rodred("B",.6,0)
    P0=[(1.05*(1-u)+(-.60)*u+.0,0,.42+1.0*4*u*(1-u)*.55) for u in np.linspace(.06,.97,50)]; curva(P0); e=P0[-1]; [curva([e,(e[0]+.30,0,e[2]+d)]) for d in(.06,.40)]
    camset((-1.0,-8.4,5.6),(.15,0,.75),50,6,(0,-.2,.2)); key.data.energy=1700; fill.data.energy=600
def k_hueco():
    place(None); _frio(); _gap([]); INFO["rate"]=0; RD["B"].show(True); RD["B"].pose((.25,.0,-.55),16,6.0); rodred("B",0,0)
    camset((-4.6,-6.6,6.2),(.15,0,.15),50,6,(.2,-.2,0)); key.data.energy=2000; fill.data.energy=650; aim(key,(-5,-3,8),(0,0,0))
def k_7018():
    place(None); _vis(P1,P2_); INFO["rate"]=0
    for E,x in((E1,-.62),(E2,.62)): E.rotation_mode="XYZ"; E.location=(x,-1.2,1.15); E.rotation_euler=(R(-74),0,R(5 if x<0 else -5))
    _frio(); camset((0,-7.2,2.3),(0,0,1.28),58,6,(0,-1.2,1.1)); key.data.energy=1500; aim(key,(-3,-7,6),(0,-1,1.1)); fill.data.energy=650; rim.data.energy=900
for c in ids:
    hideall(); _rz(); INFO["arcs"]={}; globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
