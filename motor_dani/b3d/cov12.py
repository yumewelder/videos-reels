import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips12.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips12.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_dorado():
    _mesa(); BANCO.location=(0,.4,-.72); k=.5
    for n,sg in(("dorado",1),("azul",-1)): e,q=LN[n]; show(*q); e.location=(0,.35 if sg<0 else -.25,2.35); e.scale=(1.15,)*3; e.rotation_euler=(.4,R(-56*sg)+(math.pi if sg<0 else 0),0) if False else (0,R(-58) if sg>0 else R(-122),0)
    camset((.3,-13.4,4.1),(0,0,2.35),58,9,(0,-.2,2.35)); aim(key,(-6,-7,8),(0,0,2.3)); key.data.energy=2600; key.data.color=(1,.98,.95); aim(fill,(8,-7,3),(0,0,2.3)); fill.data.energy=1300; fill.data.color=(.78,.87,1); aim(rim,(3,7,6),(0,0,2.3)); rim.data.energy=2200; rim.data.color=(1,.78,.55)
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
