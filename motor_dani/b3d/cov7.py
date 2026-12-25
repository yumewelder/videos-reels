import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips7.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips7.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_tonelada(): w_tonelada(3.9,10.9,1.); camset((2.6,-17.0,-1.6),(.1,0,.55),43,14,(0,-.2,0)); COL.rotation_euler=(0,R(2),0)
def k_grosor(): t_grosor(1.2,8.2); camset((2.5,-13.4,6.6),(0,-.6,1.25),44,11,(0,-2.,.5))
def k_puntas(): p_todas(1.0,8.); camset((2.0,-13.0,3.4),(0,0,2.55),41,11,(0,-.2,2.8))
def k_mixta(): j_mixta(1.6,8.6); camset((.35,-4.6,9.6),(.0,.05,.55),44,8,(0,0,.1))
def k_posic(): v_techo(1.9,8.9); camset((1.2,-8.8,-3.6),(-.2,0,.55),50,6,(0,0,.7)); INFO["rate"]=130
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
