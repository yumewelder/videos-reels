import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_llueve"; GO=Clip("t_gotas"); AP=Clip("t_aporte")
def a(t,P):
    im=GO.frame(clamp(t,0,3.95),zoom=1.06+.02*t,cx=.5,cy=.55)
    def ov(c): velo(c); T1(c,"LLUEVE METAL",t,330,138,YEL)
    return im,ov
def b(t,P):
    q=cuando(P,"aire")-.25; im=GO.frame(clamp(.98+.44*t,0,3.95),zoom=1.55+.03*t,cx=.45,cy=.50)
    def ov(c):
        velo(c); T1(c,"ESTÁ EN EL ARCO" if t<q else "SE FUNDE EN EL AIRE",t if t<q else t-q,330,112,WHITE if t<q else RED); pill(c,"CAE DONDE QUIERE",W/2,1400,84,RED,WHITE,pop(t,cuando(P,"cae")-.1))
    return im,ov
def cc(t,P):
    im=AP.frame(clamp(.02+.92*t,0,3.95),zoom=1.10+.02*t,cx=.55,cy=.6)
    def ov(c):
        velo(c); T1(c,"BÁJALA",t,330,140,GREEN); t<cuando(P,"borde")-.15 and pill(c,"CASI TUMBADA",W/2,1400,90,WHITE,DARK,pop(t,cuando(P,"tumbada")-.15)); pill(c,"AL BORDE DEL CHARCO",W/2,1400,80,GREEN,DARK,pop(t,cuando(P,"borde")-.15))
    return im,ov
def d(t,P):
    q=P["fr"][1]["t"]-.05; im=AP.frame(clamp(.8+.68*t,0,3.95),zoom=1.38+.02*t,cx=.50,cy=.62)
    def ov(c): velo(c); T1(c,"SIN GOTAS",t,330,134); pill(c,"¿TE HA LLOVIDO?",W/2,1390,90,YEL,DARK,pop(t,q))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("golpe_metal_seco",x,.42) for x in(1.27,2.32,3.37)]+[("impacto_grave",T["b"]+cuando(Q["b"],"cae")-.1,.6),("ding_acierto",T["c"]+.05,.5),("clic_contador",T["c"]+cuando(Q["c"],"tumbada")-.15,.7),("clic_contador",T["c"]+cuando(Q["c"],"borde")-.15,.7)],lambda T,Q:[("arco_mig_irregular",0,T["c"],.10),("gas_siseo_loop",0,T["d"]+Q["d"]["dur"],.13)],112,cortes=lambda T,Q:[])
