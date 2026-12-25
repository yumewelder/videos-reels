import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips8.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips8.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_fuera(): u_final(2.6,8.); camset((1.2,-11.5,4.6),(0,-1.2,1.5),52,8,(0,-3,2))
def k_azucar(): u_azucar(5.6,12.)
def k_sinvar(): t_sinvar(2.4,9.); camset((4.6,-11.5,6.4),(-.35,0,1.5),50,6,(-.2,-.2,.3))
def k_notas():
    place(None); sala(); luz(1.25,1.1,.8); [colorea(i,-1.62,3.1-3.1*j) for j,i in enumerate((0,3,4))]; BANCO.scale=(1.3,2.2,1); INFO["rate"]=0; camset((3.4,-11.5,15.5),(0,-.5,-1.6),52,14,(0,0,-1.5)); aim(key,(-3,-3,10),(0,0,-1)); key.data.energy=5200; key.data.color=(1,.98,.95); aim(rim,(8,10,7),(0,0,-1)); rim.data.energy=3600; fill.data.energy=2400
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
