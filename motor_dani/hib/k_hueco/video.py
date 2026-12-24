import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_hueco"; HU=Clip("j_hueco"); CO=Clip("c_cobre")
def a(t,P):
    im=HU.frame(clamp(round(t*30)/30,0,3.95),zoom=1.05+.02*t,cx=.5,cy=.55)
    def ov(c): velo(c); T1(c,"SE CAE TODO",t,340,136,YEL)
    return im,ov
def b(t,P):
    q=P["fr"][1]["t"]-.05; n=round((t if t<q else t-q)*30)/30; im=HU.frame(clamp(2.2+n,0,3.95),zoom=1.18+.03*t,cx=.5,cy=.55) if t<q else HU.frame(clamp(.6+n,0,3.95),zoom=1.36+.03*t,cx=.42,cy=.54); t2=cuando(P,"bordes")
    def ov(c): velo(c); T1(c,"DEMASIADO HUECO",t,340,112); pill(c,"SE COME LOS BORDES",W/2,1265,76,ORANGE,DARK,pop(t,t2-.12)); pill(c,"Y EL AGUJERO CRECE",W/2,1400,76,RED,WHITE,pop(t,cuando(P,"agujero")-.12))
    return im,ov
def cc(t,P):
    im=CO.frame(clamp(.1+.66*t,0,3.95),zoom=1.08+.02*t)
    def ov(c):
        velo(c); T1(c,"COBRE DEBAJO",t,340,130,YEL); k=pop(t,cuando(P,"cobre")-.15); p=CO.punto(clamp(.1+.66*t,0,3.95),(2.6,-.55,-.05),zoom=1.08+.02*t); pill(c,"COBRE",p[0],p[1]+10,58,ORANGE,DARK,k)
        pill(c,"NO SE PEGA",W/2,1400,96,GREEN,DARK,pop(t,cuando(P,"pega")-.3))
    return im,ov
def d(t,P):
    im=CO.frame(clamp(3.2+.25*t,0,3.95),zoom=1.22-.02*t)
    def ov(c): velo(c); T1(c,"¿Y TÚ?",t,340,160); pill(c,"CUÉNTAME TU TRUCO",W/2,1390,82,YEL,DARK,pop(t,.45)*(1+.03*math.sin(t*6)))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("impacto_grave",T["b"]+cuando(Q["b"],"agujero")-.12,.7),("ding_acierto",T["c"]+cuando(Q["c"],"pega")-.2,.45),("golpe_metal_seco",T["c"]+cuando(Q["c"],"cobre")-.1,.45),("clic_contador",T["d"]+.45,.7)],lambda T,Q:[("arco_soldadura_loop",0,T["c"],.17),("arco_soldadura_loop",T["c"]+.05,T["d"]+Q["d"]["dur"],.11)],97,cortes=lambda T,Q:[T["b"]+Q["b"]["fr"][1]["t"]-.05])
