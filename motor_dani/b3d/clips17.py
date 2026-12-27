"""Decimoséptima tanda (27/12/2026): dos piezas iguales y una quema. bl/bin/python clips17.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips16.py").read().rsplit('if __name__=="__main__":',1)[0])
for _k in("α","β"): P[_k]=dict(hw=.50,h=.22,pen=.2,und=0,ex=(2.4,.9),rf=11,ra=.030,wob=.03)
PZ17=[Fine(k,poremat(),130) for k in("α","β")]; YP17=(1.85,-1.85); _aq=mat("agua17",(.10,.38,.80),0,.05,coat=.8); _n(_aq)[0]["Principled BSDF"].inputs["Transmission Weight"].default_value=.45; GT17=[]
for i in range(16):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=16); o=own(bpy.context.object); o.data.materials.append(_aq); [setattr(q,"use_smooth",True) for q in o.data.polygons]; GT17.append(o)
_t17=bpy.data.curves.new("tx17","FONT"); _t17.body="QUEMA"; _t17.font=bpy.data.fonts.load(FUENTE17) if (FUENTE17:="/usr/share/fonts/opentype/inter/Inter-Black.otf") and os.path.exists(FUENTE17) else _t17.font; _t17.size=1.0; _t17.align_x="CENTER"; _t17.align_y="CENTER"; _t17.extrude=.004; TX17=bpy.data.objects.new("tx17",_t17); S.collection.objects.link(TX17); EX.append(TX17)
def tizamat():
    M=mat("tiza17",(.93,.93,.88),0,.95); N_,L=_n(M); o=next(x for x in N_ if x.type=="OUTPUT_MATERIAL"); g=N_.new("ShaderNodeNewGeometry"); sx=N_.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Position"],sx.inputs[0]); gt=N_.new("ShaderNodeMath"); gt.operation="GREATER_THAN"; gt.name="LIM"; L.new(sx.outputs[0],gt.inputs[0]); n=N_.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=16; n.inputs["Detail"].default_value=6; tc=N_.new("ShaderNodeTexCoord"); L.new(tc.outputs["Object"],n.inputs["Vector"]); g2=N_.new("ShaderNodeMath"); g2.operation="LESS_THAN"; g2.inputs[1].default_value=.40; L.new(n.outputs["Fac"],g2.inputs[0]); mx=N_.new("ShaderNodeMath"); mx.operation="MAXIMUM"; L.new(gt.outputs[0],mx.inputs[0]); L.new(g2.outputs[0],mx.inputs[1]); t=N_.new("ShaderNodeBsdfTransparent"); m=N_.new("ShaderNodeMixShader"); L.new(mx.outputs[0],m.inputs[0]); L.new(N_["Principled BSDF"].outputs[0],m.inputs[1]); L.new(t.outputs[0],m.inputs[2]); L.new(m.outputs[0],o.inputs[0]); return M,gt
TM17,LIM17=tizamat(); _t17.materials.append(TM17); TIZ=cyl(.13,1.7,(0,0,0),mat("tz17",(.92,.92,.88),0,.9,bump=.3,scale=18),(0,0,0),None,.04,32)
def _dos(heat=0.):
    place(None); sala(); luz(1.25,1.15,.95); BANCO.location=(0,0,-1.13); INFO["rate"]=0
    for v,y in zip(PZ17,YP17): c=v.pose(9,dep=0,heat=heat,tint=0.); sa(v.me,"pore",np.zeros(len(c))); show(v.p.b); v.p.g.o.location=(0,y,0); v.p.b.location=(0,y,-TH/2-.05)
def _cam17(k): camset((lerp(1.8,-.9,k),lerp(-11.4,-11.0,k),lerp(10.2,10.5,k)),(0,.10,.0),lerp(57,60,k),9,(0,-1.4,.2)); aim(key,(lerp(5,-5,k),1.5,8.5),(0,0,0)); key.data.energy=3300; fill.data.energy=950; rim.data.energy=1500
def q_dos(t,T):
    """dos chapas soldadas idénticas, una encima de otra"""
    _dos(); _cam17(CX(t))
def q_gota(t,T):
    """cae una gota en cada chapa (0,7 s): en la de arriba se queda; en la de abajo hierve, corre y se va en vapor (hasta 2,8 s)"""
    _dos(); _cam17(CX(t)); th=.72; G=GT17
    for i,y0 in enumerate((YP17[0]-.95,YP17[1]-.90)):
        o=G[i]; x0=.35; q=t-th
        if q<0: o.hide_render=False; o.location=(x0,y0,.16+4.9*q*q*1.0*2.2); o.scale=(.21,.21,.26); continue
        if i==0: w=1+.18*math.exp(-q*5)*math.sin(q*26); o.hide_render=False; o.location=(x0,y0,.02); o.scale=(.42*w,.40*w,.16/w)
        else:
            for j in range(11):
                g=G[2+j]; a=j*2*math.pi/11+.4*math.sin(j*5); l=1.05+.75*h1(j*7+3); r=.10+.62*eo(clamp(q/l))*(.55+.6*h1(j*3)); s_=(.075+.075*h1(j*5+1))*max(0,1-q/l)**.45; g.hide_render=q>l; g.location=(x0+r*math.cos(a+.5*q),y0+r*math.sin(a+.5*q)*.75,s_*.9+.05*abs(math.sin(q*17+j))); g.scale=(s_,s_,s_*.85)
            INFO["humo"]=[x0,y0,.15,.55*ss(q,0,.18)*(1-ss(q,1.5,2.6))]
def q_enfria(t,T):
    """cordón al rojo que se apaga (0-2,6 s) hasta parecer frío"""
    place(None); sala(); luz(.95,1.,1.); BANCO.location=(0,0,-1.13); INFO["rate"]=0; k=CX(t); v=PZ17[0]; e=1-ss(t,.0,2.7); c=v.pose(9,dep=0,tint=0.,cool=lambda X:np.full_like(X,.92*e**1.25)); sa(v.me,"pore",np.zeros(len(c))); X,Y=c[:,0],c[:,1]; sa(v.me,"heat",np.clip(np.maximum(ga(v.me,"heat"),.80*e**1.3*np.exp(-np.clip(np.abs(Y)-.45,0,9)/(.38+.2*t))),0,1)); show(v.p.b); v.p.g.o.location=(0,0,0); v.p.b.location=(0,0,-TH/2-.05)
    LP["B"].location=(0,-.2,1.2); LP["B"].data.energy=70*e; camset((lerp(-3.4,-1.8,k),lerp(-7.8,-7.2,k),lerp(5.6,5.0,k)),(0,0,.05),lerp(56,61,k),5,(0,-.4,.1)); key.data.energy=lerp(900,2100,1-e)
def q_tiza(t,T):
    """la tiza escribe QUEMA en la chapa (0,2-2,4 s)"""
    place(None); sala(); luz(1.15,1.1,1.); BANCO.location=(0,0,-1.13); INFO["rate"]=0; k=CX(t); v=PZ17[0]; c=v.pose(9,dep=0,heat=0.,tint=0.); sa(v.me,"pore",np.zeros(len(c))); show(v.p.b,TX17); v.p.g.o.location=(0,0,0); v.p.b.location=(0,0,-TH/2-.05); TX17.location=(0,-1.00,.012); TX17.scale=(1.02,.98,1); q=clamp((t-.2)/2.2); x=lerp(-2.1,2.1,q); LIM17.inputs[1].default_value=x
    up=ss(t,2.45,3.0); z=.36*math.sin(t*19)*(0<q<1); TIZ.hide_render=False; d=Vector((.42,-.30,.86)).normalized(); TIZ.rotation_mode="QUATERNION"; TIZ.rotation_quaternion=d.to_track_quat("Z","Y"); TIZ.location=Vector((x+.05+1.6*up,-1.0+z,.03+2.6*up))+d*.85
    camset((lerp(-1.8,-.6,k),lerp(-9.4,-8.8,k),lerp(7.4,7.0,k)),(0,-.35,.0),lerp(60,65,k),7,(0,-1.0,.1))
C=dict(q_dos=q_dos,q_gota=q_gota,q_enfria=q_enfria,q_tiza=q_tiza); FAST=dict(q_gota=[(.3,1.6)],q_tiza=[(.2,2.5)])
def need(c): return [f for f in range(N) if f%(4 if c=="q_dos" else 2)==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh17=hideall
def hideall(): _rh17(); INFO.pop("humo",None); [setattr(v.p.g.o,"location",(0,0,0)) for v in PZ17]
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
