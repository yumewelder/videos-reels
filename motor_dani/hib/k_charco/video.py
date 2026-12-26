import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_charco"; CH_=Clip("t_charco"); PE=Clip("t_pegada"); AP=Clip("t_aporte"); CT=lambda t:.05+.62*t
def a(t,P):
    im=CH_.frame(clamp(CT(t),0,3.95),zoom=1.04+.015*t)
    def ov(c):
        velo(c); T1(c,"¿CUÁNDO METES",t,320,112); T1(c,"LA VARILLA?",t,450,132,YEL); q=P["fr"][1]["t"]+.7; k=pop(t,q)*(1+.05*math.sin(t*9))
        pill(c,"¿YA?",W/2,1390,130,ORANGE,DARK,k)
    return im,ov
def b(t,P):
    ct=clamp(3.25+.17*t,0,3.95); kw=dict(zoom=1.42+.03*t,cx=.48,cy=.60); im=CH_.frame(ct,**kw)
    def ov(c):
        velo(c); T1(c,"AHORA",t,340,160,GREEN); pill(c,"BRILLA",W/2,1260,86,WHITE,DARK,pop(t,cuando(P,"brilla")-.12)); pill(c,"Y ES BASTANTE ANCHO",W/2,1400,80,WHITE,DARK,pop(t,cuando(P,"ancho")-.2))
    return im,ov
def cc(t,P):
    q=cuando(P,"varilla")-.05; im=PE.frame(clamp(.25+.80*t,0,3.95),zoom=1.12+.02*t,cx=.56,cy=.6)
    def ov(c): velo(c); T1(c,"DEMASIADO PRONTO",t,330,114,RED); pill(c,"LA CHAPA SIGUE FRÍA",W/2,1260,78,WHITE,DARK,pop(t,cuando(P,"chapa")-.1)); pill(c,"SE QUEDA PEGADA",W/2,1400,86,RED,WHITE,pop(t,cuando(P,"pegada")-.2))
    return im,ov
def d(t,P):
    q=P["fr"][1]["t"]-.05; im=AP.frame(clamp(.02+.80*t,0,3.95),zoom=1.12+.02*t,cx=.54,cy=.6)
    def ov(c):
        velo(c); T1(c,"1. EL CHARCO",t,320,116); t>cuando(P,"varilla")-.2 and T1(c,"2. LA VARILLA",t-cuando(P,"varilla")+.2,450,116,GREEN); pill(c,"¿HABÍAS ESPERADO?",W/2,1390,86,YEL,DARK,pop(t,q))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",T["a"]+Q["a"]["fr"][1]["t"]+.7,.7),("ding_acierto",T["b"]+.05,.6),("clic_contador",T["b"]+cuando(Q["b"],"brilla")-.12,.6),("clic_contador",T["b"]+cuando(Q["b"],"ancho")-.2,.6),("impacto_grave",T["c"]+cuando(Q["c"],"pegada")-.2,.6),("golpe_metal_seco",T["c"]+.85,.45),("clic_contador",T["d"]+cuando(Q["d"],"varilla")-.2,.6)],lambda T,Q:[("gas_siseo_loop",0,T["d"]+Q["d"]["dur"],.13),("arco_soldadura_loop",0,T["d"]+Q["d"]["dur"],.09)],114)
