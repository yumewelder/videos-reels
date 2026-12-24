import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips5.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips5.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_feo2(): v_cinco(2.,9.); camset((-6.5,-15.5,20.0),(-.1,.7,-1.6),58,14,(0,0,-1.5))
def k_todos(): d_deforma(.35,7.35); camset((-4.8,-7.6,4.6),(0,0,.9),46,8,(0,-.2,.3)); key.data.energy=1700; fill.data.energy=700
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=0,spread=1,gas=None),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
