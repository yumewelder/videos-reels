import sys; sys.path.insert(0,"/home/claude/video/hib"); from historia import *
D="/home/claude/video/hib/h_grieta"; YU=Clip("x_yugo"); V=(110,255,70); KW=dict(cx=.5,cy=.55)
def preg(t,P):
    t2=P["fr"][1]["t"]-.05; tc=P["dur"]-1.35; ct=lerp(.55,1.0,clamp(t/P["dur"])); z=dict(zoom=1.12+.02*t,**KW)
    def ov(c):
        velo(c,0,800,235); marca(c); cab(c,"AQUÍ HAY",t+1,450,130); cab(c,"UNA GRIETA",t+1,590,140,YEL); p=YU.punto(ct,(lerp(-1.2,1.2,.5-.5*math.cos(t*1.9)),-.05,.3),**z); anillo(c,*p,140,1,t); pill(c,"¿LA VES?",W/2,1390,110,YEL,DARK,pop(t,t2)); cuenta3(c,t,tc,900,1210,95)
    return YU.frame(ct,**z),ov
def resp(t,P):
    tl=cuando(P,"luz")-.15; im=YU.frame(clamp(1.0+1.1*max(0,t-tl)+.02*t,0,3.95),zoom=1.12+.03*t,**KW)
    def ov(c): velo(c); marca(c); cab(c,"APAGA LA LUZ",t,470,130,WHITE if t<tl else V); pill(c,"AHÍ ESTÁ",W/2,1390,110,V,DARK,pop(t,tl+1.1))
    return im,ov
cliH(D,dict(preg=preg,resp=resp,fin=final(YU,"UN IMÁN","Y POLVO DE HIERRO",2.4)),lambda T,Q:[("clic_contador",Q["preg"]["dur"]-1.35+.45*i,.8) for i in range(3)]+[("impacto_grave",T["resp"]+cuando(Q["resp"],"luz")-.15,.8),("ding_acierto",T["resp"]+cuando(Q["resp"],"luz")+.95,.55),("clic_contador",T["fin"]+.35,.6)],lambda T,Q:[],82,"/home/claude/Historia ejemplo reto.mp4")
