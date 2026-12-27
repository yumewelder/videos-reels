import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips18.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips18.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_sol():
    s_junto(1.2,4.); camset((-2.2,-12.6,1.5),(.15,0,1.75),50,9,(0,-.2,.5))
def k_llueve():
    t_gotas(3.22,4.); camset((-.6,-9.6,2.5),(.35,0,.80),58,9,(0,-.2,.4)); key.data.energy*=1.25
def _ch(t): t_charco(t,4.); camset((-1.0,-6.2,4.6),(.05,0,.10),80,9,(0,-.2,.1))
def k_ch1(): _ch(.62)
def k_ch2(): _ch(1.45)
def k_ch3(): _ch(3.3)
def k_punta():
    v_corta(1.05,4.); camset((-3.6,-9.4,2.6),(-.55,0,1.0),60,9,(-.8,-.2,.95)); key.data.energy*=1.2
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02),rot=INFO.get("rot")),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
