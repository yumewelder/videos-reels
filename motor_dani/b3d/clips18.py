"""Decimoctava tanda (27/12/2026): el arco y el Sol. bl/bin/python clips18.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips17.py").read().rsplit('if __name__=="__main__":',1)[0])
def solmat():
    M=bpy.data.materials.new("sol18"); M.use_nodes=True; N_,L=M.node_tree.nodes,M.node_tree.links; o=next(x for x in N_ if x.type=="OUTPUT_MATERIAL"); e=N_.new("ShaderNodeEmission"); tc=N_.new("ShaderNodeTexCoord"); mp=N_.new("ShaderNodeMapping"); L.new(tc.outputs["Object"],mp.inputs[0])
    def nd(tp,sc,**k): n=N_.new(tp); n.inputs["Scale"].default_value=sc; L.new(mp.outputs[0],n.inputs["Vector"]); [n.inputs[a].__setattr__("default_value",v) for a,v in k.items()]; return n
    g=nd("ShaderNodeTexVoronoi",30.); n1=nd("ShaderNodeTexNoise",2.6,Detail=9.,Roughness=.68,Distortion=1.6); n2=nd("ShaderNodeTexNoise",9.,Detail=8.,Roughness=.7,Distortion=.8)
    def mt(op,a,b): m=N_.new("ShaderNodeMath"); m.operation=op; [L.new(v,m.inputs[i]) if not isinstance(v,(int,float)) else setattr(m.inputs[i],"default_value",v) for i,v in enumerate((a,b))]; return m.outputs[0]
    s=mt("ADD",mt("MULTIPLY",n1.outputs["Fac"],.95),mt("MULTIPLY",n2.outputs["Fac"],.45)); s=mt("SUBTRACT",s,mt("MULTIPLY",g.outputs["Distance"],.34)); cr=N_.new("ShaderNodeValToRGB"); c=cr.color_ramp.elements; c[0].position=.33; c[0].color=(.16,.012,.0,1); c[1].position=.80; c[1].color=(1,.66,.20,1)
    for p,cl in((.44,(.75,.10,.004,1)),(.58,(1,.27,.018,1))): q=c.new(p); q.color=cl
    L.new(s,cr.inputs[0]); lw=N_.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; f=mt("SUBTRACT",1.25,mt("MULTIPLY",lw.outputs["Facing"],.85)); st=mt("MULTIPLY",f,1.05); st_=N_.new("ShaderNodeMath"); st_.operation="MULTIPLY"; L.new(st,st_.inputs[0]); st_.inputs[1].default_value=1.; L.new(cr.outputs[0],e.inputs[0]); L.new(st_.outputs[0],e.inputs[1]); L.new(e.outputs[0],o.inputs[0]); return M,mp,st_
def halomat():
    M=bpy.data.materials.new("halo18"); M.use_nodes=True; N_,L=M.node_tree.nodes,M.node_tree.links; o=next(x for x in N_ if x.type=="OUTPUT_MATERIAL"); at=N_.new("ShaderNodeAttribute"); at.attribute_name="a"; e=N_.new("ShaderNodeEmission"); e.inputs[0].default_value=(1,.30,.05,1); mu=N_.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=.75; L.new(at.outputs["Fac"],mu.inputs[0]); L.new(mu.outputs[0],e.inputs[1]); t=N_.new("ShaderNodeBsdfTransparent"); a=N_.new("ShaderNodeAddShader"); L.new(e.outputs[0],a.inputs[0]); L.new(t.outputs[0],a.inputs[1]); L.new(a.outputs[0],o.inputs[0]); return M
SM18,SMP,SST=solmat(); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=128,ring_count=80); SOL18=own(bpy.context.object); SOL18.data.materials.append(SM18); [setattr(q,"use_smooth",True) for q in SOL18.data.polygons]
_nr,_na=26,240; _V=[];_A18=[]
for i in range(_nr):
    for j in range(_na): a=2*math.pi*j/_na; u=i/(_nr-1); r=.97+.75*u; _V.append((r*math.cos(a),r*math.sin(a),0)); _A18.append((1-u)**3.2*(.80+.10*math.sin(a*5+1)+.06*math.sin(a*11+2)+.04*math.sin(a*23)))
HAL18=own(mesh("hal18",_V,[(i*_na+j,i*_na+(j+1)%_na,(i+1)*_na+(j+1)%_na,(i+1)*_na+j) for i in range(_nr-1) for j in range(_na)],halomat())); HAL18.data.attributes.new("a","FLOAT","POINT"); sa(HAL18.data,"a",np.array(_A18))
def _sol(c,r,t,br=1.):
    show(SOL18,HAL18); SOL18.location=c; SOL18.scale=(r,)*3; SOL18.rotation_euler=(R(12),R(8),.05*t); SMP.inputs["Location"].default_value=(.03*t,.02*t,.05*t); SST.inputs[1].default_value=br; HAL18.location=c; HAL18.scale=(r,)*3; HAL18.rotation_mode="QUATERNION"; HAL18.rotation_quaternion=(cam.location-Vector(c)).to_track_quat("Z","Y")
def _torre(t,T,z0,z1,cx,cy=.42,til=-14):
    PT.pose(.05+.10*t,dep=.05,tint=1.,decay=.30); px=.05+.10*t-.36; TG.pose((px,0,.42),til); tarc((px,0,.42),.05,T); INFO["rate"]=0; return px
def s_junto(t,T):
    """el arco TIG sobre la chapa, con el Sol enorme detrás"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; tiglight(); k=CX(t); px=_torre(t,T,0,0,0); camset((lerp(-.9,-.3,k),lerp(-9.6,-8.6,k),lerp(1.75,1.55,k)),(px+.10,0,1.05),lerp(50,54,k),4.2,(px,-.2,.4)); _sol((.95,8.3,3.9),4.3,t,.85); rim.data.color=(1,.42,.12); rim.data.energy=2300; aim(rim,(3,8,4),(0,0,.5)); key.data.energy=900; fill.data.energy=260
def s_sol(t,T):
    """el Sol de cerca: gránulos que se mueven y halo"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; k=CX(t); key.data.energy=rim.data.energy=fill.data.energy=0; INFO["rate"]=0; camset((lerp(.6,-.2,k),lerp(-13.5,-11.8,k),lerp(.6,.2,k)),(0,0,lerp(.25,.0,k)),46,16,(0,-2.4,0)); _sol((0,0,0),2.75,t*1.6,1.)
def s_mini(t,T):
    """el arco muy de cerca, con el Sol lejos y pequeño detrás"""
    place(None); [setattr(o,"hide_render",True) for o in BEN]; tiglight(); k=CX(t); px=_torre(t,T,0,0,0); camset((px-.9,lerp(-7.0,-5.6,k),lerp(1.35,1.15,k)),(px+.08,0,.52),lerp(66,74,k),4,(px,-.1,.3)); _sol((1.75,7.5,2.0),.80,t,1.); rim.data.color=(1,.50,.18); rim.data.energy=1100; key.data.energy=950
# columnas de temperatura
_colm=[]
for i,(c,e) in enumerate((((1,.07,.0),.85),((1,.33,.01),1.15),((.10,.38,1),1.9))): m=mat("col18%d"%i,(.02,.02,.02),0,.3,emit=c,es=e); _colm.append(m)
XC18=(-1.62,0,1.62); HC18=(1500,5500,10000); COL18=[cyl(.52,1,(0,0,0),m,(0,0,0),None,0,64) for m in _colm]; BAS18=[cyl(.72,.22,(x,0,.11),BLK,(0,0,0),None,.05,64) for x in XC18]; VID18=[lathe("v18",[(.60,.2),(.62,.25),(.62,6.35),(.57,6.35),(.57,.25)],glassmat(),None,n=48) for _ in XC18]; [setattr(o,"location",(x,0,0)) for o,x in zip(VID18,XC18)]; ZC18=6.0/10000
def s_columnas(t,T):
    """tres tubos que se llenan a escala: 1.500, 5.500 y 10.000 grados (0,1-2,4 s)"""
    place(None); sala(); BANCO.location=(0,0,-.25); luz(.8,.9,1.6); INFO["rate"]=0; k=CX(t); show(*BAS18,*COL18)
    for o,x,h,t0,t1 in zip(COL18,XC18,HC18,(.1,.45,.95),(.7,1.3,2.5)): z=max(.02,h*ZC18*ss(t,t0,t1)); o.location=(x,0,.22+z/2); o.scale=(1,1,z)
    camset((lerp(-2.2,1.4,k),lerp(-16.8,-16.0,k),lerp(4.8,4.3,k)),(0,0,lerp(2.95,3.05,k)),lerp(58,61,k),9,(0,-.5,3))
C=dict(s_junto=s_junto,s_sol=s_sol,s_mini=s_mini,s_columnas=s_columnas); FAST={}
_rh18=hideall
def hideall(): _rh18(); INFO.pop("humo",None); INFO.pop("arcs",None)
def need(c): return [f for f in range(N) if f%2==0 or f==N-1]
if __name__=="__main__":
    import traceback
    B="/home/claude/video/b3d/bib"; ids=list(C) if _a[3]=="all" else _a[3].split(","); fr=[int(x) for x in _a[4].split(",")] if len(_a)>4 else None
    for c in ids:
        out=f"{B}/{'t_' if fr else ''}{c}"; os.makedirs(out,exist_ok=True)
        for f in fr or need(c):
            p=f"{out}/{f:05d}.png"
            if os.path.exists(p) and not fr: continue
            t0=time.time()
            try: render(c,f,p); print("OK",c,f,round(time.time()-t0,1),flush=True)
            except Exception: traceback.print_exc(); break
