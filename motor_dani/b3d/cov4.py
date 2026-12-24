import sys; _p=sys.argv[1:3]; ids=sys.argv[3].split(","); sys.argv=["clips3.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips3.py").read().rsplit('if __name__=="__main__":',1)[0])
def k_tobera():
    C0["t_corte"](1.4,8.4) if "t_corte" in C0 else t_corte(1.4,8.4); camset((-3.6,-12.5,3.2),(-.1,0,2.35),66,9,(0,0,1)); INFO["rate"]=0
def k_amperios():
    C0['e_corto'](1.6,8.6) if 'e_corto' in C0 else e_corto(1.6,8.6); camset((-5.6,-9.6,4.6),(.1,0,2.1),50,8,(0,0,.4))
def k_ciclo():
    C0["m_arco"](1.6,8.6) if "m_arco" in C0 else m_arco(1.6,8.6); camset((5.5,-11.,4.2),(0,0,1.9),50,8,(0,0,.4))
C0=globals().get('C',{})
for c in ids:
    hideall(); fill.location=(6,-7,3); globals()["k_"+c](); bpy.context.view_layer.update(); o=f"bib/t_k_{c}"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
    json.dump(dict(shot=c,t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=0,spread=1,gas=None),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True); print("COV",c)
