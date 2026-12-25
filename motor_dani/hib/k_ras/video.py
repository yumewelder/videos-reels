import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_ras"
RA=Clip("r_radial"); PE=Clip("x_corte_penetracion"); AB=Clip("x_corte_abombado")
def a(t,P):
    t2=P["fr"][1]["t"]-.05; im=RA.frame(clamp(.15+.62*t,0,3.95),zoom=1.12+.02*t)
    def ov(c): velo(c); T1(c,"UN CORDÓN A RAS",t,340,116) if t<t2 else (T1(c,"¿MÁS FUERTE",t-t2,320,124,YEL),T1(c,"O MÁS BONITO?",t-t2,445,112,YEL))
    return im,ov
def b(t,P):
    im=PE.frame(PE.dur*clamp(.15+.23*t,0,.97),zoom=1.10+.02*t,cx=.5,cy=.55)
    def ov(c): velo(c); T1(c,"ENTRÓ HASTA EL FONDO",t,340,100); pill(c,"APENAS PIERDE",W/2,1400,96,GREEN,DARK,pop(t,cuando(P,"apenas")-.12))
    return im,ov
def cc(t,P):
    im=AB.frame(clamp(1.3+.55*t,0,AB.dur-.05),zoom=1.28+.03*t,cx=.45,cy=.55)
    def ov(c): velo(c); T1(c,"SE QUEDÓ ARRIBA",t,340,116); pill(c,"QUITAS LO QUE AGUANTABA",W/2,1400,70,RED,WHITE,pop(t,cuando(P,"quitar")-.12))
    return im,ov
def d(t,P):
    im=RA.frame(clamp(2.0+.42*t,0,3.95),espejo=True,zoom=1.20+.02*t); t1=cuando(P,"radial")-.35; t2=P["fr"][1]["t"]-.05
    def ov(c):
        velo(c); T1(c,"PRIMERO, QUE ENTRE",t,340,108,YEL)
        if t<t2: pill(c,"LUEGO, LA RADIAL",W/2,1390,86,WHITE,DARK,pop(t,t1))
        else: pill(c,"¿LO DEJAS A RAS?",W/2,1390,92,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("ding_acierto",T["b"]+cuando(Q["b"],"apenas")-.1,.5),("golpe_metal_seco",T["c"]+cuando(Q["c"],"quitar")-.1,.8),("clic_contador",T["d"]+Q["d"]["fr"][1]["t"],.7)],lambda T,Q:[("radial_corte",0,T["b"],.16),("radial_corte",T["d"],T["d"]+Q["d"]["dur"],.12)],101)
