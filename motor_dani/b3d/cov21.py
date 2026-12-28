import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips21.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips21.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_entera():
    _cul(True,True,suc=1.); luz(1.6,1.5,2.0); camset((-14.5,-10.5,12.5),(-.4,-.3,-1.2),46,14,(-1,0,0)); key.data.energy*=1.5; fill.data.energy*=1.3
def k_grieta():
    _cul(True,True,suc=1.); luz(1.5,1.4,1.8); camset((-.4,-3.2,4.6),(.03,.18,FLO),92,11,(.05,.12,FLO))
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
