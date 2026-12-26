import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_baila"; CA=Clip("w_camina"); AR=Clip("w_arriba"); FI=Clip("u_final")
def a(t,P):
    q=P["fr"][1]["t"]-.05; im=CA.frame(clamp(.05+.78*t,0,3.95),zoom=1.05+.02*t if t<q else 1.32+.03*(t-q),cx=.52,cy=.36)
    def ov(c): velo(c); T1(c,"¿POR QUÉ BAILA?" if t<q else "ESTÁ APOYADA",t if t<q else t-q,330,122,YEL if t<q else WHITE)
    return im,ov
def flecha2(c,t,y=1290,r=250):
    w=math.sin((.1+.8*t+7)*4.4)
    for s in(-1,1):
        k=1+.18*max(0,s*w); c.save(); c.translate(W/2+s*r,y); c.scale(s*k,k); p=skia.Path(); p.moveTo(-120,0); p.lineTo(30,0); p.moveTo(-28,-58); p.lineTo(34,0); p.lineTo(-28,58); [c.drawPath(p,PT(cl,1,stroke=w_)) for cl,w_ in(((6,9,18),42),(YEL if s*w>0 else WHITE,24))]; c.restore()
def b(t,P):
    im=AR.frame(clamp(.1+.80*t,0,3.95),zoom=1.04+.02*t)
    def ov(c): velo(c); T1(c,"RUEDA Y AVANZA",t,330,118); flecha2(c,t)
    return im,ov
def cc(t,P):
    im=FI.frame(clamp(.5+.72*t,0,3.95),zoom=1.05+.02*t)
    def ov(c):
        velo(c); T1(c,"SIEMPRE IGUAL",t,330,126,GREEN); pill(c,"LA MANO DESCANSA",W/2,1400,82,WHITE,DARK,pop(t,cuando(P,"mano")-.1))
    return im,ov
def d(t,P):
    q=P["fr"][1]["t"]-.05; im=CA.frame(clamp(.6+.58*t,0,3.95),zoom=1.12+.02*t)
    def ov(c):
        velo(c); T1(c,"¿DÓNDE SE USA?" if t<q else "¿LO HAS PROBADO?",t if t<q else t-q,330,116,WHITE if t<q else YEL)
        for i,(s,w,ok) in enumerate((("TUBERÍA","tuber",1),("CHAPA FINA","fina",0))):
            k=pop(t,cuando(P,w)-.35); pill(c,s,W/2-60,1200+165*i,92,WHITE,DARK,k); stamp(c,ok,W/2+360,1200+165*i,k*.72)
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("golpe_metal_seco",T["a"]+Q["a"]["fr"][1]["t"]-.05,.4),("clic_contador",T["c"]+cuando(Q["c"],"mano")-.1,.7),("ding_acierto",T["d"]+cuando(Q["d"],"tuber")-.35,.5),("impacto_grave",T["d"]+cuando(Q["d"],"fina")-.35,.45)],lambda T,Q:[("gas_siseo_loop",0,T["c"],.12),("arco_soldadura_loop",0,T["c"],.10),("gas_siseo_loop",T["d"],T["d"]+Q["d"]["dur"],.12)],111,cortes=lambda T,Q:[Q["a"]["fr"][1]["t"]-.05])
