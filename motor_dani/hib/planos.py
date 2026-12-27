"""planos.py: montaje por fichas (27/12/2026). plano(segs, tits, pills, extra) -> función de plano
segs=[(cuándo,Clip,a,b,zoom,dz,cx,cy)]  tits=[(cuándo,texto,color)]  pills=[(cuándo,texto,y,tipo)] tipo: n neutro, v verde, r rojo, a amarillo, o naranja; un pill con la misma y sustituye al anterior
cuándo: número (s), "#1" (inicio de la frase 1) o "palabra" / "palabra+0.2" / "palabra@1" (segunda aparición)"""
import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
TP=dict(n=(WHITE,DARK),v=(GREEN,DARK),r=(RED,WHITE),a=(YEL,DARK),o=(ORANGE,DARK),k=(DARK,WHITE))
def cu(P,w,ad=-.12):
    if not isinstance(w,str): return float(w)
    of=0.
    if "+" in w: w,o=w.split("+"); of=float(o)
    if w[0]=="#": return P["fr"][int(w[1:])]["t"]-.05+of
    n=0
    if "@" in w: w,n=w.split("@"); n=int(n)
    return cuando(P,w,n)+ad+of
def sz(s,m,mx): return min(m,mx*m/F(m).measureText(s))
def plano(segs,tits=(),pills=(),extra=None,osc=1.,y=330):
    def f(t,P):
        sg=[x for x in segs if t>=cu(P,x[0])] or [segs[0]]; w,C,a,b,z,dz,cx,cy=sg[-1]; x=t-max(0,cu(P,w)); ct=clamp(a+b*x,0,C.dur-.05); kw=dict(zoom=z+dz*x,cx=cx,cy=cy); im=C.frame(ct,**kw); im=im if osc==1. else cv2.convertScaleAbs(im,alpha=osc)
        def ov(c):
            velo(c); tt=[q for q in tits if t>=cu(P,q[0])]
            if tt:
                q=tt[-1]; T1(c,q[1],t-max(0,cu(P,q[0])),y,sz(q[1],136,930),q[2])
            for h in sorted({p[2] for p in pills}):
                pp=[p for p in pills if p[2]==h and t>=cu(P,p[0])]
                if pp: p=pp[-1]; B,G=TP[p[3]]; pill(c,p[1],W/2,h,sz(p[1],92,800),B,G,pop(t,cu(P,p[0])))
            extra and extra(c,t,P,C,ct,kw)
        return im,ov
    f.segs,f.pills,f.tits=segs,pills,tits; return f
def cierre(C,a,b,preg,z=1.05,cx=.5,cy=.5,mandar="MÁNDASELO",chu="Chuleta gratis en mi perfil"):
    def f(t,P):
        t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; im=cv2.convertScaleAbs(C.frame(clamp(a+b*t,0,C.dur-.05),zoom=z+.012*t,cx=cx,cy=cy),alpha=.62)
        def ov(c):
            velo(c,0,620,220); T1(c,preg,max(0,t-t2+.05) if t>=t2 else 0,330,sz(preg,132,930),YEL) if t>=t2-.05 else T1(c,mandar,t,330,132,WHITE)
            pill(c,chu,400,1290,52,ORANGE,DARK,pop(t,t3+.1)); pill(c,"SÍGUEME",400,1400,60,WHITE,DARK,pop(t,cu(P,"sígueme"))); sticker(c,"senalar_arriba" if t<t2 else "pensar" if t<t3 else "senalar",t,890,1475+560*(1-eo((t-.25)/.4)),.70,face=-1)
        return im,ov
    f.segs,f.pills,f.tits=(),(),(); return f
SFX=dict(n=("clic_contador",.65),v=("ding_acierto",.5),r=("impacto_grave",.6),a=("clic_contador",.65),o=("clic_contador",.65),k=("clic_contador",.6))
def hacer(D,PL,ev,g,sem):
    E=lambda T,Q:[(SFX[p[3]][0],T[i]+max(.05,cu(Q[i],p[0])),SFX[p[3]][1]) for i,f in PL.items() for p in f.pills]+(ev(T,Q) if ev else [])
    K=lambda T,Q:[T[i]+cu(Q[i],s[0]) for i,f in PL.items() for s in f.segs[1:]]
    cliC(D,PL,E,g,sem,cortes=K)
