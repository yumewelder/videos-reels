"""historias de ~10 s: pregunta, respuesta y «en el último reel». Zona libre: 250 px arriba y 340 abajo"""
from extra3 import *
def marca(c): pill(c,"TIPS DANI",W/2,285,40,ORANGE,DARK)
def cuenta3(c,t,t0,x,y,r=120):
    """cuenta atrás 3-2-1"""
    u=t-t0
    if 0<=u<1.35:
        n=3-int(u/.45); q=(u%.45)/.45; c.drawCircle(x,y,r,PT((0,0,0),.55,blur=14)); c.drawCircle(x,y,r,PT(DARK)); c.drawArc(skia.Rect(x-r+12,y-r+12,x+r-12,y+r-12),-90,360*(1-u/1.35),False,PT(ORANGE,1,stroke=18)); ts(c,str(n),x,y+r*.42,r*1.2*(1.25-.25*eo(q*3)),WHITE)
def final(clip,l1,l2,t0c=0.,kw={}):
    def f(t,P):
        im=oscuro(clip.frame(clamp(t0c+.45*t,0,clip.dur-.05),zoom=1.08+.015*t,**kw),.5)
        def ov(c):
            marca(c); cab(c,l1,t,520,118); cab(c,l2,t,660,140,YEL); y=900+10*math.sin(t*5); k=pop(t,.35)
            if tarj(c,190,y-110,890,y+110,k,borde=ORANGE,r=60): ts(c,"ÚLTIMO REEL",540,y+32,92,DARK,mx=600); c.restore()
            pill(c,"Está en mi perfil",W/2,1100,58,DARK,WHITE,pop(t,.7)); sticker(c,"senalar_arriba",t,900,1470+500*(1-eo((t-.5)/.4)),.62)
        return im,ov
    return f
def cliH(D,planos,ev,g,sem,out):
    M=Montaje(D,planos); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}
    if sys.argv[1]=="st": M.stills([int(M.tot*q) for q in(0,.12,.25,.36,.46,.58,.75,.95)],col=8)
    else: M.render(0,M.tot,D+"/mudo.mp4"); sonido(D,[("whoosh_metal",q/30-.12,.4) for q in M.cortes]+ev(T0,Q),M.tot,g(T0,Q)); mezcla(D,D+"/mudo.mp4",out,sem)
