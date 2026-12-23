import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips3.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips3.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_tuberia():
    place(None); tubeset(); luces(1.0); show(*WHOLE,FILL); hd=R(14); cordon_peine(R(-170),hd); tigp(hd-.40/RO,RO+.36,RO+.08,3.,1.,.25,8,.16,1.1); varilla(hd,RO+.05,.25,.49,.1); INFO["rate"]=0; camset((-5.6,-15.5,6.2),(.35,-.4,3.25),56,9,pol(0,RO,-.5)); aim(fill,(8,-10,2),(0,-1,1)); fill.data.energy=1100
def k_chapa():
    e_agujero(2.25,5.); camset((-3.0,-6.6,6.6),(-.25,0,.55),58,7,(0,-.2,.05)); key.data.energy=1700; RD["A"].pose((.12,0,1.0),16,4.0); arcset("A",0,(0,0,0),3.); INFO["rate"]=0
def k_pasadas():
    p_pasadas(3.93,7.); INFO["arcs"]={}; INFO["rate"]=0; camset((10.5,.25,2.6),(1.7,0,.72),62,9,(2.6,0,.4)); aim(key,(9,-6,6),(1,0,0)); key.data.energy=1500; fill.data.energy=700
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=0,spread=1,gas=None),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
