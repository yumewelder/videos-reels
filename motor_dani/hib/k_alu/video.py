import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_alu"
XS=Clip("x_sin_color"); TA=Clip("t_alu")
def tag(c,ct,kw,k1=1.,k2=1.):
    for s,z,k in(("ACERO",2.62,k1),("ALUMINIO",-.88,k2)): p=XS.punto(ct,(-.9,-.4,z),**kw); pill(c,s,p[0]+40,p[1],58,DARK,WHITE,k)
def a(t,P):
    t2=P["fr"][1]["t"]-.05; tc=P["dur"]-2.45; ct=.02+.27*t; kw=dict(zoom=1.02+.006*t,cx=.5,cy=.5); im=XS.frame(ct,**kw)
    def ov(c): velo(c); T1(c,"MISMO FUEGO" if t<t2 else "¿CUÁL SE CAE ANTES?",t if t<t2 else t-t2,340,136 if t<t2 else 102,WHITE if t<t2 else YEL); tag(c,ct,kw,pop(t,cuando(P,"acero")-.1),pop(t,cuando(P,"aluminio")-.1)); cuenta3(c,t,tc,215,1075,105,.8)
    return im,ov
def b(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(1.85+.20*t if t<t2 else 1.85+.20*t2+.50*(t-t2),0,3.95); kw=dict(zoom=1.07+.012*t,cx=.5,cy=.5); im=XS.frame(ct,**kw)
    def ov(c): velo(c); T1(c,"EL ACERO AVISA" if t<t2 else "EL ALUMINIO, NO",t if t<t2 else t-t2,340,122,ORANGE if t<t2 else CY); pill(c,"SE PONE ROJO",W/2,1050,90,ORANGE,DARK,pop(t,cuando(P,"rojo")-.4)) if t<t2 else pill(c,"SE CAE DE GOLPE",W/2,1050,90,RED,WHITE,pop(t,cuando(P,"golpe")-.12))
    return im,ov
def cc(t,P):
    im=TA.frame(clamp(.3+.7*t,0,3.95),zoom=1.14+.02*t)
    def ov(c): velo(c); T1(c,"MIRA EL BRILLO",t,340,130,YEL); pill(c,"NO EL COLOR",W/2,1400,96,WHITE,DARK,pop(t,cuando(P,"color")-.25))
    return im,ov
def d(t,P):
    im=XS.frame(clamp(3.3+.2*t,0,3.95),zoom=1.35,cx=.6,cy=.72)
    def ov(c): velo(c); T1(c,"¿SE TE HA CAÍDO?",t,340,118); pill(c,"SÍ O NO",W/2,520,110,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6)))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",Q["a"]["dur"]-2.45+.8*i,.8) for i in range(3)]+[("ding_acierto",T["b"]+cuando(Q["b"],"rojo")-.4,.45),("golpe_metal_seco",T["b"]+cuando(Q["b"],"golpe")-.1,.8),("clic_contador",T["c"]+cuando(Q["c"],"color")-.2,.7)],lambda T,Q:[("gas_siseo_loop",0,T["c"],.15),("arco_soldadura_loop",T["c"],T["d"],.12)],107)
