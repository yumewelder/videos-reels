import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_gas"
SG=Clip("t_sin_gas"); BO=Clip("g_caudal"); CT=lambda t:.27*t if t<4 else 1.08+.5*(t-4)
def crono(c,t,x,y,k=1.,col=DARK):
    c.save(); c.translate(x,y); c.scale(k,k); rr(c,-170,-78,176,92,44,(0,0,0),.5); rr(c,-170,-86,170,82,44,col); ts(c,("%.1f"%t).replace(".",","),0,40,118,WHITE); c.restore()
def a(t,P):
    im=SG.frame(clamp(CT(t),0,3.95),zoom=1.04+.012*t)
    def ov(c): velo(c); T1(c,"¿CUÁNDO SE ACABA",t,320,108); T1(c,"EL GAS?",t,450,140,YEL); crono(c,t,W/2,1390,1.)
    return im,ov
def b(t,P):
    im=SG.frame(clamp(1.75+.30*t,0,3.95),zoom=1.45+.03*t,cx=.45,cy=.58)
    def ov(c): velo(c); T1(c,"EN EL SEGUNDO 4",t,340,122,GREEN); pill(c,"DE BRILLANTE A NEGRO",W/2,1400,76,RED,WHITE,pop(t,cuando(P,"negro")-.6))
    return im,ov
def cc(t,P):
    im=BO.frame(clamp(3.0-.55*t,0,3.95),zoom=1.05+.02*t)
    def ov(c):
        velo(c); T1(c,"PARA Y MIRA",t,340,140,YEL)
        for i,(s,p) in enumerate((("LA BOTELLA","botella"),("LA MANGUERA","manguera"))): pill(c,s,W/2,1255+140*i,86,WHITE,DARK,pop(t,cuando(P,p)-.15))
    return im,ov
def d(t,P):
    im=SG.frame(clamp(2.9+.2*t,0,3.95),zoom=1.22+.02*t,cx=.45,cy=.58); t2=P["fr"][1]["t"]-.05
    def ov(c): velo(c); T1(c,"LÍMPIALO Y REPITE",t,340,114); pill(c,"¿LO HABÍAS PILLADO?",W/2,1390,82,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",i,.35) for i in range(1,6)]+[("ding_acierto",T["b"]+.05,.55),("impacto_grave",T["b"]+cuando(Q["b"],"negro")-.5,.5),("clic_contador",T["c"]+cuando(Q["c"],"botella")-.1,.7),("clic_contador",T["c"]+cuando(Q["c"],"manguera")-.1,.7)],lambda T,Q:[("gas_siseo_loop",0,4.1,.16),("arco_mig_irregular",4.2,T["b"]+1.6,.10)],104)
