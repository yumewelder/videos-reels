import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips9.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips9.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_coste(): n_monedas(3.9,9.,True); camset((-3.4,-11.6,6.4),(.35,0,1.05),44,11,(0,-.5,.8))
def k_rotura(): probeta(.545,.25,.75,.03,1.); escq(3.,.545,lambda k:((3.2,-9.6,7.6),(.35,0,-.1),54,10,(.4,-.4,.1)))
def k_careta(): t_aporte(1.2,8.2); camset((-1.2,-9.6,4.6),(-.05,0,.95),58,7,(0,-.3,.3))
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
