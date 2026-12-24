import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_techo"; TE=Clip("v_techo")
def a(t,P):
    q=P["fr"][1]["t"]-.08; im=TE.frame(clamp(round(t*30)/30,0,3.95),zoom=1.16+.01*t,cx=.70,cy=0) if t<q else TE.frame(clamp(1.0+round((t-q)*30)/30,0,3.95),zoom=1.42+.02*t,cx=.66,cy=0)
    def ov(c): velo(c); T1(c,"¿TE ATREVERÍAS?",t,320,118,YEL)
    return im,ov
def b(t,P):
    im=TE.frame(clamp(.6+round(t*30)/30,0,3.95),zoom=1.12+.02*t,cx=.62,cy=0)
    def ov(c): velo(c); T1(c,"TODO CAE",t,320,130); pill(c,"TE CAE A TI",W/2,1400,100,RED,WHITE,pop(t,cuando(P,"cae")-.1))
    return im,ov
def cc(t,P):
    im=TE.frame(clamp(2.05+.45*t,0,3.95),zoom=1.62+.03*t,cx=.60,cy=.22)
    def ov(c):
        velo(c); T1(c,"QUE NO SE DESCUELGUE",t,340,100,YEL); [pill(c,s,W/2,y,72,GREEN,DARK,pop(t,cuando(P,w)-.12)) for s,y,w in(("BAÑO PEQUEÑO",1160,"pequeño"),("ARCO CORTO",1280,"corto"),("SIN PARARTE",1400,"pararte"))]
    return im,ov
def d(t,P):
    t2=P["fr"][1]["t"]-.05; n=round((t if t<t2 else t-t2)*30)/30; im=TE.frame(clamp(1.7+n,0,3.95),zoom=1.12,cx=.62,cy=0) if t<t2 else TE.frame(clamp(.9+n,0,3.95),zoom=1.36,cx=.64,cy=0)
    def ov(c):
        velo(c); T1(c,"NUNCA DEBAJO" if t<t2 else "¿TE ATREVES?",t if t<t2 else t-t2,320,120,WHITE if t<t2 else YEL); q=t2+.55; pill(c,"SÍ",330,1390,130,GREEN,DARK,pop(t,q)*(1+.04*math.sin(t*6))); pill(c,"NO",750,1390,130,RED,WHITE,pop(t,q+.25)*(1+.04*math.sin(t*6+2)))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("impacto_grave",T["b"]+cuando(Q["b"],"cae")-.1,.7)]+[("clic_contador",T["c"]+cuando(Q["c"],w)-.12,.7) for w in("pequeño","corto","pararte")]+[("ding_acierto",T["d"]+Q["d"]["fr"][1]["t"]+.5,.45)],lambda T,Q:[("arco_soldadura_loop",0,T["d"]+Q["d"]["dur"],.15),("chispas",T["b"],T["c"],.22)],98,cortes=lambda T,Q:[Q["a"]["fr"][1]["t"]-.08,T["d"]+Q["d"]["fr"][1]["t"]-.05])
