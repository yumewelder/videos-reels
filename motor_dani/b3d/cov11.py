import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips11.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips11.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_pegado():
    e_suelta(.75,3.); rodred("A",1.4,1.15); camset((-3.4,-12.2,4.4),(.85,0,2.55),47,7,(.4,-.2,1.8)); key.data.energy=1700
def k_empuje():
    m_dos(1.2,3.); camset((-.6,-11.2,11.0),(0,.05,-.25),55,9,(0,-1.4,.2))
def k_ojo():
    o_rojo(1.62,4.); OJ.rotation_euler=(R(-3),0,R(4)); OM.node_tree.nodes["ROJO"].inputs[0].default_value=1.; camset((-.5,-9.0,2.3),(0,0,2.42),58,7,(0,-1.7,2.0))
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
