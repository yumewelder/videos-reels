"""Los mismos clips en horizontal 1920x1080 para los largos: bl/bin/python land.py <pct> <spp> <ids> [frames] -> bib/L_<id>; componer con LAND=1 clipost.py <id>"""
import sys; _p=sys.argv[1:]; sys.argv=["clips8.py",_p[0],_p[1],"x"]
exec(open("/home/claude/video/b3d/clips8.py").read().rsplit('if __name__=="__main__":',1)[0])
S.render.resolution_x,S.render.resolution_y=1920,1080
def gros(t,T): t_grosor(t,T); cam.data.lens*=1.75
C=dict(t_aporte=t_aporte,t_corte=t_corte,t_grosor=gros,t_sinvar=t_sinvar)
fr=[int(x) for x in _p[3].split(",")] if len(_p)>3 else None
for c in _p[2].split(","):
    o=f"/home/claude/video/b3d/bib/{'t_' if fr else ''}L_{c}"; os.makedirs(o,exist_ok=True); fast=[(.8*i+.04,.8*i+.52) for i in range(5)] if c=="t_aporte" else []
    for f in fr or [f for f in range(N) if f%2==0 or f==N-1 or any(a<=f/30<=b for a,b in fast)]:
        p=f"{o}/{f:05d}.png"
        if os.path.exists(p) and not fr: continue
        t0=time.time(); render(c,f,p); print("OK",c,f,round(time.time()-t0,1),flush=True)
