import sys; sys.argv=["amp.py","75","16","st","x"]; exec(open("/home/claude/video/b3d/amp.py").read().split('if __name__=="__main__":')[0])
for k in "ABC":
    hideall(); section(k,3.0,3.0,1.0)
    if k=="B": camset((6.6,-1.5,1.7),(0,0,-.06),86,5.6,(0,0,0))
    bpy.context.view_layer.update(); S.render.filepath=f"/home/claude/video/b3d/st/sec_{k}.png"; bpy.ops.render.render(write_still=True)
