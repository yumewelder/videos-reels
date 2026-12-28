import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips19.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips19.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_mar():
    r_mar(2.6,4.); camset((-2.6,-8.4,.5),(.05,0,-.55),60,8,(0,-.45,-.4)); key.data.energy*=1.35; fill.data.energy*=1.3; aim(LUZX,(-7,-6,-1),(0,0,-1.5)) if 0 else None
def k_cual():
    _carc(.6); CAR.location=(.1,2.6,0); place_=None
    for i,(e,g) in enumerate(MAR4[:3]+MAR4[3:]): show(*g); e.scale=(.62,)*3; e.location=(.75,-1.15-1.0*i,.28); e.rotation_euler=(R(38),0,R((3,-2,2,-3)[i]))
    BANCO.location=(0,-1.2,-.25); camset((-.5,-11.2,7.6),(.0,-.15,1.45),38.6,9,(0,-1.5,.6)); key.data.energy*=1.2
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
