import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips23.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips23.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_reloj():
    _reg(.5); [setattr(o,"hide_render",True) for o in RSET if o.name.startswith("cr")]; A1(20); A2(0.); camset((-3.6,-11.6,.9),(-.02,0,1.75),50,11,(-.6,-.3,2.5)); key.data.energy*=1.25; fill.data.energy*=1.5
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
