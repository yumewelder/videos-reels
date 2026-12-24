import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_frio"; FR=Clip("m_frio"); MA=Clip("m_arco")
def a(t,P):
    tc=P["dur"]-2.45; t1=P["fr"][1]["t"]; ct=lerp(.25,1.75,clamp(t/t1)) if t<t1 else lerp(1.75,2.27,clamp((t-t1)/(P["dur"]-t1))); im=FR.frame(ct,zoom=1.08+.03*t,cx=.5,cy=.55)
    def ov(c): velo(c); T1(c,"BUENA PINTA" if t<t1 else "¿AGUANTA UN GOLPE?",t if t<t1 else t-t1,340,126 if t<t1 else 104,WHITE if t<t1 else YEL); cuenta3(c,t,tc,540,1330,130,.8)
    return im,ov
def b(t,P):
    im=FR.frame(clamp(2.28+.40*t,0,3.95),zoom=1.10+.02*t,cx=.5,cy=.55)
    def ov(c): velo(c); slam(c,"NO",t,.12,390,RED,250); pill(c,"SE SUELTA ENTERO",W/2,1400,86,RED,WHITE,pop(t,cuando(P,"soltado")-.12))
    return im,ov
def cc(t,P):
    im=FR.frame(clamp(3.35+.15*t,0,3.95),zoom=1.35+.05*t,cx=.55,cy=.48)
    def ov(c): velo(c); T1(c,"CHAPA FRÍA",t,340,136); pill(c,"NO LA FUNDIÓ",W/2,1400,96,ORANGE,DARK,pop(t,cuando(P,"fundió")-.2))
    return im,ov
def d(t,P):
    im=MA.frame(clamp(.05+.68*t,0,3.95),zoom=1.12+.02*t); t1=cuando(P,"delante")-.35; t2=P["fr"][1]["t"]-.05
    def ov(c): velo(c); T1(c,"MÁS CALOR",t,340,140,YEL); pill(c,"HILO POR DELANTE",W/2,1390,84,GREEN,DARK,pop(t,t1)) if t<t2 else pill(c,"¿LO HABÍAS ACERTADO?",W/2,1390,80,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",Q["a"]["dur"]-2.45+.8*i,.8) for i in range(3)]+[("martillo_yunque",T["b"]-.02,.8),("chapa_cae_clang",T["b"]+1.55,.6),("golpe_metal_seco",T["c"]+cuando(Q["c"],"fundió")-.15,.6),("ding_acierto",T["d"]+cuando(Q["d"],"delante")-.3,.45)],lambda T,Q:[("arco_mig_fritura",0,1.75,.15),("arco_mig_fritura",T["d"],T["d"]+Q["d"]["dur"],.15)],100)
