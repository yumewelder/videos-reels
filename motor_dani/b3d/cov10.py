import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips10.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips10.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_tipos():
    place(None); sala(); [setattr(o,"hide_render",True) for o in BEN]; show(*TPE); BANCO.location=(0,.4,-.25); INFO["rate"]=0
    for i,(e,_) in enumerate(TR): e.location=(1.75+.30*(i%2),2.35-1.12*i,.29); e.rotation_euler=(0,R(-90),R((4,-3,5,-4,3)[i]))
    aim(key,(-5,-6,9),(0,0,0)); key.data.energy=2700; key.data.color=(1,.98,.95); aim(fill,(8,-8,4),(0,0,0)); fill.data.energy=1000; fill.data.color=(.8,.88,1); aim(rim,(4,8,5),(0,0,0)); rim.data.energy=2100; rim.data.color=(1,.80,.58); camset((-1.4,-8.6,12.4),(-.10,-.25,.2),52,12,(0,-.4,.3))
def k_toca2(): 
    t_tiembla(2.28,9.); camset((-2.6,-6.6,2.5),(-.10,0,.80),74,6,(-.1,-.2,.3))
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
