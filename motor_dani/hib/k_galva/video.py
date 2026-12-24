import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_galva"; GA=Clip("s_galva"); RA=Clip("r_radial")
def a(t,P):
    tc=P["dur"]-2.45; im=GA.frame(clamp(.55+.38*t,0,3.95),zoom=1.03+.012*t)
    def ov(c): velo(c); T1(c,"¿ES NORMAL?",t,340,138,YEL); cuenta3(c,t,tc,820,1000,125,.8); pill(c,"¿SÍ O NO?",W/2,1400,96,DARK,WHITE,pop(t,tc-.1))
    return im,ov
def b(t,P):
    im=GA.frame(clamp(1.9+.45*t,0,3.95),zoom=1.40+.05*t,cx=.52,cy=.78)
    def ov(c): velo(c); slam(c,"NO",t,.08,390,RED,250); pill(c,"CHAPA GALVANIZADA",W/2,1265,76,ORANGE,DARK,pop(t,cuando(P,"galvanizada")-.15)); pill(c,"SE QUEMA EL ZINC",W/2,1400,82,RED,WHITE,pop(t,cuando(P,"quemando")-.12))
    return im,ov
def cc(t,P):
    im=oscuro(GA.frame(clamp(.6+.5*t,0,3.95),zoom=1.15+.02*t),.5)
    def ov(c): velo(c); T1(c,"HORAS DESPUÉS",t,340,120); sticker(c,"mareado",t,540,1290,1.45); pill(c,"COMO UNA GRIPE",W/2,1400,92,YEL,DARK,pop(t,cuando(P,"gripe")-.25))
    return im,ov
def d(t,P):
    im=RA.frame(clamp(.1+.60*t,0,3.95),zoom=1.08+.02*t); t1=cuando(P,"saca")-.12; t2=P["fr"][1]["t"]-.05
    def ov(c): velo(c); T1(c,"QUITA EL ZINC",t,340,126,YEL); pill(c,"Y SACA EL HUMO",W/2,1390,90,GREEN,DARK,pop(t,t1)) if t<t2 else pill(c,"¿TE HA PASADO?",W/2,1390,92,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",Q["a"]["dur"]-2.45+.8*i,.8) for i in range(3)]+[("impacto_grave",T["b"]+.05,.9),("golpe_metal_seco",T["b"]+cuando(Q["b"],"quemando")-.1,.5),("impacto_grave",T["c"]+cuando(Q["c"],"gripe")-.2,.5),("ding_acierto",T["d"]+cuando(Q["d"],"saca")-.1,.45)],lambda T,Q:[("arco_soldadura_loop",0,T["c"],.15),("radial_corte",T["d"],T["d"]+Q["d"]["fr"][1]["t"],.14)],99)
