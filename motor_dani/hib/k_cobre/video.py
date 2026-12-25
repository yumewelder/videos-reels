import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_cobre"
AG=Clip("e_agujero"); CB=Clip("c_cobre")
def a(t,P):
    im=AG.frame(clamp(.9+.72*t,0,3.95),zoom=1.12+.02*t,cx=.5,cy=.55)
    def ov(c): velo(c); T1(c,"CHAPA FINA",t,340,150); slam(c,"AGUJERO",t,1.45,1390,RED,170)
    return im,ov
def b(t,P):
    im=CB.frame(clamp(.05+.35*t,0,3.95),zoom=1.05+.02*t)
    def ov(c): velo(c); T1(c,"PON COBRE DEBAJO",t,340,116,YEL); arrow(c,560,1330,720,1235,(t-cuando(P,"pletina"))/.3,(255,170,110)); pill(c,"PLETINA DE COBRE",W/2,1400,84,(214,120,62),WHITE,pop(t,cuando(P,"pletina")-.1))
    return im,ov
def cc(t,P):
    im=CB.frame(clamp(1.0+.45*t,0,3.95),zoom=1.28+.03*t,cx=.5,cy=.62); t1=cuando(P,"acero")-.35
    def ov(c): velo(c); T1(c,"SE LLEVA EL CALOR" if t<t1 else "Y NO SE PEGA",t if t<t1 else t-t1,340,114 if t<t1 else 136,WHITE if t<t1 else YEL)
    return im,ov
def d(t,P):
    im=CB.frame(clamp(2.5+.32*t,0,3.95),zoom=1.12-.01*t); t2=P["fr"][1]["t"]-.05
    def ov(c): velo(c); T1(c,"SIN AGUJERO",t,340,140,GREEN); pill(c,"¿CONOCÍAS EL TRUCO?",W/2,1390,80,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("impacto_grave",1.45,.8),("chapa_cae_clang",T["b"]+.1,.45),("clic_contador",T["b"]+cuando(Q["b"],"pletina")-.1,.6),("ding_acierto",T["d"]+.05,.5)],lambda T,Q:[("arco_soldadura_loop",0,1.5,.2),("arco_soldadura_loop",T["b"],T["d"]+Q["d"]["dur"],.13)],103)
