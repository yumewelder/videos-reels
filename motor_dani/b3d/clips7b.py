"""t_posgas: arco apagado, antorcha quieta y argón saliendo mientras se enfría la punta (corta a los 3 s). bl/bin/python clips7b.py <pct> <spp> t_posgas [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips7.py").read().rsplit('if __name__=="__main__":',1)[0])
def t_posgas(t,T):
    place(None); tiglight(); k=CX(t); hd=.45; px=hd-.36; cool=math.exp(-t/.85); PT.pose(hd,dep=.05,tint=1.,decay=.30,heat=cool); TS.pose((px,0,.42),-10,cool); key.data.energy=900; fill.data.energy=260; aim(key,(-5,-8,7),(0,0,1.5))
    camset((lerp(-1.6,-.5,k),lerp(-10.2,-9.0,k),lerp(2.5,2.1,k)),(px-.05,0,lerp(1.70,1.40,k)),lerp(62,68,k),4.5,(px,-.05,1.0)); INFO["rate"]=0; INFO["gas"]=dict(o=[px,0,.42],tilt=-10,ri=.66,rc=.42,z1=2.1,z0=.72,k=float(1-ss(t,3.1,3.5)),wind=0.,sec=1.)
C=dict(t_posgas=t_posgas); FAST={}
if __name__=="__main__":
    fr=[int(x) for x in _a[4].split(",")] if len(_a)>4 else None; out="/home/claude/video/b3d/bib/"+("t_" if fr else "")+"t_posgas"; os.makedirs(out,exist_ok=True)
    for f in fr or need("t_posgas"):
        p=f"{out}/{f:05d}.png"
        if os.path.exists(p) and not fr: continue
        render("t_posgas",f,p); print("OK",f,flush=True)
