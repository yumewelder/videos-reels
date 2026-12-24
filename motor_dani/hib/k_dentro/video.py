import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_dentro"; ES=Clip("e_escoria"); RA=Clip("r_radial"); AB=Clip("x_corte_abombado"); PE=Clip("x_corte_penetracion")
def preg(t,P):
    def ov(c): velo(c); T1(c,"POR FUERA, BIEN",t,340,120); stamp(c,1,W/2,1330,pop(t,.7)*1.15)
    return ES.frame(clamp(2.75+.55*t,0,ES.dur-.05),zoom=1.18+.05*t,cx=.5,cy=.6),ov
def corte(t,P):
    def ov(c): velo(c); T1(c,"¿Y POR DENTRO?",t,340,124,YEL)
    return RA.frame(clamp(.5+1.4*t,0,RA.dur-.05),zoom=1.1+.04*t),ov
def resp(t,P):
    z=1.12+.55*eo(t/1.1); im=AB.frame(clamp(.9+.9*t,0,AB.dur-.05),zoom=z,cx=.47,cy=.50)
    def ov(c): velo(c); T1(c,"NO HA ENTRADO",t,340,124); pill(c,"PEGADO ENCIMA",W/2,1390,92,RED,WHITE,pop(t,cuando(P,"pegado")-.12))
    return im,ov
def fin(t,P):
    def ov(c): velo(c); T1(c,"MÁS AMPERIOS",t,340,124,YEL); pill(c,"AHORA SÍ ENTRA",W/2,1390,92,GREEN,DARK,pop(t,cuando(P,"entra")-.12))
    return PE.frame(clamp(.52*t,0,PE.dur-.04),zoom=1.12+.03*t,cx=.5,cy=.58),ov
cliC(D,dict(preg=preg,corte=corte,resp=resp,fin=fin),lambda T,Q:[("ding_acierto",.7,.4),("impacto_grave",T["resp"],.8),("golpe_metal_seco",T["resp"]+cuando(Q["resp"],"pegado")-.1,.6),("ding_acierto",T["fin"]+cuando(Q["fin"],"entra")-.1,.5)],lambda T,Q:[("radial_corte",T["corte"],T["resp"],.26),("arco_soldadura_loop",T["fin"],T["fin"]+Q["fin"]["dur"],.17)],93)
