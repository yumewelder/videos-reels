import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips4.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips4.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_e7018(): d_grieta(3.6,10.6); camset((3.4,-6.4,5.2),(-.15,0,.55),40,8,(0,0,.2)); key.data.energy=1500; fill.data.energy=700
def k_ultra(): x_ultra(1.9,8.9); PRB.location=(-2.1,-.30,.045); GEL.location=(-2.1,-.30,.018); camset((-3.4,-12.4,4.6),(-.75,0,.35),47,9,(0,-.8,-.6))
def k_yugo(): x_yugo(3.5,10.5); YK.location=(-1.15,0,0); camset((5.4,-6.8,6.6),(-.45,0,1.05),45,8,(0,0,.3)); UVL.data.energy=2100
def k_tintes(): x_tintes(3.9,10.9); camset((-1.2,-7.0,7.8),(.0,0,.55),43,9,(0,0,0))
def k_torio(): t_afilar(1.7,12.7); camset((-3.4,-10.8,WZ+WR+2.6),(-.1,0,WZ+WR+.75),58,8,(.2,-.2,WZ+WR+.3)); INFO["rate"]=160
def k_alu(): t_alu(1.9,12.9); camset((5.2,-8.6,4.4),(-.1,0,1.35),50,8,(0,0,.3))
def k_argon(): g_caudal(3.2,10.2); camset((-4.4,-14.0,4.2),(-.1,0,3.4),56,10,(TX,-.3,2.5)); key.data.energy=1700; fill.data.energy=700
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=INFO.get("rate",0),spread=1,gas=None,dir=INFO.get("dir"),sl=INFO.get("sl",1),gz=INFO.get("gz",.02)),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
