import sys; sys.path.insert(0,"/home/claude/video/hib"); from historia import *
D="/home/claude/video/hib/h_tobera"; CT=Clip("t_corte"); CA=Clip("g_caudal"); AP=Clip("t_aporte")
def preg(t,P):
    t2=.5; tc=P["dur"]-1.35
    def ov(c):
        velo(c,0,900,235); marca(c); cab(c,"TOBERA DEL",t+1,470,140); badge(c,"6",540,680,pop(t,-.1)*(1+.03*math.sin(t*6)),150)
        if t>t2: pill(c,"¿CUÁNTOS LITROS?",W/2,1390,92,YEL,DARK,pop(t,t2))
        cuenta3(c,t,tc,540,1130)
    return CT.frame(clamp(.2+.6*t,0,3.95),zoom=1.04+.015*t),ov
def resp(t,P):
    def ov(c):
        velo(c,0,900,220); marca(c); cab(c,"EMPIEZA POR",t,470,130); k=pop(t,.0); c.save(); c.translate(540,870); c.scale(k,k); rr(c,-360,-190,366,206,60,(0,0,0),.5); rr(c,-360,-200,360,190,60,GREEN); ts(c,"6 L/min",0,62,190,(8,30,16),mx=640); c.restore(); pill(c,"Si sale gris, sube un par",W/2,1390,58,DARK,WHITE,pop(t,.7))
    return CA.frame(clamp(1.2+.7*t,0,3.95),zoom=1.05),ov
cliH(D,dict(preg=preg,resp=resp,fin=final(AP,"¿Y LA TUYA?","TABLA DEL 4 AL 8",.4)),lambda T,Q:[("clic_contador",Q["preg"]["dur"]-1.35+.45*i,.8) for i in range(3)]+[("ding_acierto",T["resp"]+.05,.6),("clic_contador",T["fin"]+.35,.6)],lambda T,Q:[("arco_soldadura_loop",0,Q["preg"]["dur"],.07),("gas_siseo_loop",T["resp"],T["fin"],.15)],81,"/home/claude/Historia ejemplo dato.mp4")
