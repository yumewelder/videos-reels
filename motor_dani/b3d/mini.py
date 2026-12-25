import sys; sys.argv=["clips8.py","70","10","x"]
exec(open("/home/claude/video/b3d/clips8.py").read().rsplit('if __name__=="__main__":',1)[0])
S.render.resolution_x,S.render.resolution_y=1920,1080; hideall(); t_aporte(1.15,8.15); k=(-1.5,-8.6,3.6); camset(k,(-1.25,0,1.0),92,7,(0,-.3,.3)); bpy.context.view_layer.update(); o="bib/t_L_mini"; os.makedirs(o,exist_ok=True); m=cam.matrix_world.inverted()
json.dump(dict(shot="mini",t=0,view=[list(r) for r in m],lens=cam.data.lens,arcs=INFO.get("arcs",{}),rate=0,spread=1,gas=None),open(o+"/00000.json","w")); S.render.filepath=os.path.abspath(o+"/00000.png"); bpy.ops.render.render(write_still=True)
