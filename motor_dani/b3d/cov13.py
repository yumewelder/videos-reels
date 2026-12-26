import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips13.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips13.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_iguales():
    d_dos(2.,3.); camset((-.9,-9.6,12.6),(0,.10,-.2),54,12,(0,-.8,.2))
def k_poro():
    p_corte(3.6,3.); camset((7.0,-2.0,2.7),(0,0,.06),96,9,(0,0,0)); key.data.energy=2200
def k_tumbado():
    a_tumba(3.0,8.); _rodt((X13+VE13*3.0,0,.56),52,8.,1.,.40); camset((1.0,-13.4,3.8),(1.95,0,1.75),46,9,(1.2,-.2,1.2)); key.data.energy=2600; fill.data.energy=900
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
