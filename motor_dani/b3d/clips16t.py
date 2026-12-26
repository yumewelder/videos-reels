"""Decimosexta tanda, tubo (26/12/2026): la antorcha camina con la tobera apoyada. bl/bin/python clips16t.py <pct> <spp> <id> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips3.py").read().rsplit('if __name__=="__main__":',1)[0])
_tp=lathe("tapa16",[(.88,5.38),(.90,5.45),(.86,5.62),(.60,5.75),(.56,6.6),(.50,8.6),(.002,8.7)],BLK,TG.r); TG.all.append(_tp)
def _paso(t,T,am=1.):
    hd=R(-20)+R(5.0)*t; w=math.sin(T*4.4); cordon_peine(R(-150),hd); th=hd-.40/RO; [setattr(o,"location",(0,0,-.42)) for o in TG.all if o is not TG.w]; tigp(th,RO+.24,RO+.07,T,1.,.46*w*am,33,.42*w*am,1.05); varilla(hd,RO+.04,T,99,.10*w,-.10,.75); INFO["rate"]=0; INFO["arcs"]["T"][3]=.0; return hd,w
def w_camina(t,T):
    """de cerca: la tobera apoyada en el tubo rueda de un lado a otro y el cordón sale parejo"""
    place(None); tubeset(); luces(.85); k=CX(t); show(*WHOLE,FILL); hd,w=_paso(t,T); camset((lerp(-3.2,-1.6,k),lerp(-12.6,-11.8,k),lerp(5.6,6.0,k)),(.0,lerp(-1.6,-1.4,k),lerp(3.35,3.55,k)),lerp(56,60,k),5,pol(0,RO,hd-.15))
def w_arriba(t,T):
    """desde atrás y arriba: se ve el zigzag que hace la punta"""
    place(None); tubeset(); luces(.85); k=CX(t); show(*WHOLE,FILL); hd,w=_paso(t,T); camset((lerp(6.2,5.4,k),lerp(-9.6,-9.2,k),lerp(7.0,7.4,k)),(.1,lerp(-1.7,-1.5,k),lerp(3.1,3.2,k)),lerp(56,60,k),5,pol(0,RO,hd-.15))
C=dict(w_camina=w_camina,w_arriba=w_arriba)
_h16=hideall
def hideall(): _h16(); [setattr(o,"location",(0,0,0)) for o in TG.all]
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
