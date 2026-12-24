import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_viento"; MP=Clip("m_poros"); MA=Clip("m_arco"); dur=4.
def preg(t,P):
    tc=P["dur"]-1.4; im=MP.frame(clamp(3.05+.30*t,0,3.95),zoom=1.30+.05*t,cx=.55,cy=.50)
    def ov(c): velo(c); T1(c,"¿QUÉ LE PASA?",t,340,128,YEL); cuenta3(c,t,tc,540,1330,115)
    return im,ov
def resp(t,P):
    tv=cuando(P,"viento")-.15; im=MP.frame(clamp(.0+.62*t,0,3.95),zoom=1.18+.03*t,cx=.38,cy=.55)
    def ov(c):
        velo(c); T1(c,"MIRA EL GAS",t,340,128)
        for i in range(9):
            u=(t*1.1+i*.23)%1; y=760+62*i+18*math.sin(t*5+i); x=1150-1500*u; a=ss(t,.3,.8)*math.sin(math.pi*u)*.75; c.drawLine(x,y,x+230,y+8*math.sin(t*6+i),PT(WHITE,a,stroke=9)); c.drawLine(x,y,x+230,y,PT(CY,a*.5,stroke=26,blur=10))
        pill(c,"SE LO LLEVA EL VIENTO",W/2,1390,80,RED,WHITE,pop(t,tv))
    return im,ov
def fin(t,P):
    im=MA.frame(clamp(.3+.8*t,0,3.95),zoom=1.12+.02*t)
    def ov(c): velo(c); T1(c,"TAPA EL VIENTO",t,340,120,YEL); pill(c,"SIN POROS",W/2,1390,96,GREEN,DARK,pop(t,.5))
    return im,ov
cliC(D,dict(preg=preg,resp=resp,fin=fin),lambda T,Q:[("clic_contador",Q["preg"]["dur"]-1.4+.45*i,.8) for i in range(3)]+[("impacto_grave",T["resp"]+cuando(Q["resp"],"viento")-.15,.6),("ding_acierto",T["fin"]+.5,.45)],lambda T,Q:[("arco_mig_irregular",T["resp"],T["fin"],.16),("gas_siseo_loop",T["resp"]+.3,T["fin"],.30),("arco_mig_fritura",T["fin"],T["fin"]+Q["fin"]["dur"],.16)],91)
