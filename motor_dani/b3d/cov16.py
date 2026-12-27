import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips16t.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips16t.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_baila():
    w_camina(1.0,4.); camset((-4.8,-14.6,8.2),(.2,-.4,3.9),50,9,(0,-1.5,3.3)); key.data.energy*=1.2
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
