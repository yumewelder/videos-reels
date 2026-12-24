import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_viento"; MP=Clip("m_poros"); MA=Clip("m_arco"); dur=4.
def preg(t,P):
    tc=P["dur"]-2.45; im=MP.frame(clamp(3.05+.17*t,0,3.95),zoom=1.30+.03*t,cx=.55,cy=.50)
    def ov(c): velo(c); T1(c,"¿QUÉ LE PASA?",t,340,128,YEL); cuenta3(c,t,tc,540,1330,130,.8)
    return im,ov
def resp(t,P):
    tv=cuando(P,"viento")-.15; im=MP.frame(clamp(.0+.44*t,0,3.95),zoom=1.18+.03*t,cx=.38,cy=.55)
    def ov(c):
        velo(c); T1(c,"MIRA EL GAS",t,340,128)
        for i in range(9):
            u=(t*1.1+i*.23)%1; y=760+62*i+18*math.sin(t*5+i); x=1150-1500*u; a=ss(t,.3,.8)*math.sin(math.pi*u)*.75; c.drawLine(x,y,x+230,y+8*math.sin(t*6+i),PT(WHITE,a,stroke=9)); c.drawLine(x,y,x+230,y,PT(CY,a*.5,stroke=26,blur=10))
        pill(c,"SE LO LLEVA EL VIENTO",W/2,1390,80,RED,WHITE,pop(t,tv))
    return im,ov
def porq(t,P):
    im=MP.frame(clamp(2.9+.38*t,0,3.95),zoom=1.45+.05*t,cx=.55,cy=.50)
    def ov(c): velo(c); T1(c,"ENTRA AIRE",t,340,140); pill(c,"= POROS",W/2,1390,100,RED,WHITE,pop(t,cuando(P,"poros")-.12))
    return im,ov
def fin(t,P):
    im=MA.frame(clamp(.1+.75*t,0,3.95),zoom=1.12+.02*t)
    def ov(c): velo(c); T1(c,"TAPA EL VIENTO",t,340,120,YEL); pill(c,"SIN POROS",W/2,1390,96,GREEN,DARK,pop(t,cuando(P,"limpio")-.15)) if t<P["fr"][1]["t"]-.05 else pill(c,"¿LO HABÍAS ACERTADO?",W/2,1390,80,YEL,DARK,pop(t,P["fr"][1]["t"]-.05))
    return im,ov
cliC(D,dict(preg=preg,resp=resp,porq=porq,fin=fin),lambda T,Q:[("clic_contador",Q["preg"]["dur"]-2.45+.8*i,.8) for i in range(3)]+[("impacto_grave",T["resp"]+cuando(Q["resp"],"viento")-.15,.6),("ding_acierto",T["fin"]+cuando(Q["fin"],"limpio")-.1,.45),("golpe_metal_seco",T["porq"]+cuando(Q["porq"],"poros")-.1,.7)],lambda T,Q:[("arco_mig_irregular",T["resp"],T["porq"],.16),("gas_siseo_loop",T["resp"]+.3,T["porq"],.30),("arco_mig_fritura",T["fin"],T["fin"]+Q["fin"]["dur"],.16)],91)
