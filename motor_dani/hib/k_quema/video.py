import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_quema"; DO=Clip("q_dos"); GO=Clip("q_gota"); EN=Clip("q_enfria"); TI=Clip("q_tiza")
def letra(c,s,x,y,k,col=ORANGE):
    if k<=.02: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,8,84,PT((0,0,0),.5,blur=12)); c.drawCircle(0,0,80,PT(col)); ts(c,s,0,42,116,DARK); c.restore()
Y1,Y2=560,1010
def a(t,P):
    q=P["fr"][1]["t"]-.05; im=DO.frame(clamp(.2+.55*t,0,3.95),zoom=1.03+.008*t)
    def ov(c):
        velo(c); T1(c,"UNA DE LAS DOS",t,300,108); T1(c,"TE QUEMA",t,432,142,YEL); letra(c,"A",120,Y1+60,pop(t,cuando(P,"arriba")-.2)*(1+.04*math.sin(t*6))); letra(c,"B",120,Y2+40,pop(t,cuando(P,"abajo")-.2)*(1+.04*math.sin(t*6+2))); pill(c,"¿A O B?",W/2,1400,100,WHITE,DARK,pop(t,P["dur"]-1.35))
    return im,ov
def b(t,P):
    im=GO.frame(clamp(.32+.86*t,0,3.95),zoom=1.06+.015*t)
    def ov(c): velo(c); T1(c,"LA B",t,330,170,RED); letra(c,"A",120,Y1+60,.85,(150,158,176)); letra(c,"B",120,Y2+40,1.1,RED); pill(c,"PARECE FRÍA",W/2,1400,92,WHITE,DARK,pop(t,cuando(P,"parece")-.1))
    return im,ov
def cc(t,P):
    ct=clamp(.66*t,0,3.95); q=ct/2.7; q=clamp(q); q=q*q*(3-2*q); T_=int(round(lerp(950,300,q)/10)*10); im=EN.frame(ct,zoom=1.05+.015*t); fr=T_<=500
    def ov(c):
        velo(c); T1(c,"YA NO BRILLA" if fr else "AL ROJO",t,330,130,WHITE if fr else ORANGE); pill(c,f"{T_} °C",W/2,1200,130,WHITE if fr else ORANGE,DARK,1.); pill(c,"SIGUE QUEMANDO",W/2,1395,86,RED,WHITE,pop(t,cuando(P,"sigue")-.1))
    return im,ov
def d(t,P):
    q=P["fr"][1]["t"]-.05; im=TI.frame(clamp(.12+1.0*t,0,3.95),zoom=1.03+.02*t)
    def ov(c): velo(c); T1(c,"ESCRÍBELO",t,330,140,GREEN); pill(c,"¿TE HAS QUEMADO ASÍ?",W/2,1395,82,YEL,DARK,pop(t,q))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",cuando(Q["a"],"arriba")-.2,.7),("clic_contador",cuando(Q["a"],"abajo")-.2,.7),("clic_contador",Q["a"]["dur"]-1.35,.8),("impacto_grave",T["b"]+.45,.6),("clic_contador",T["b"]+cuando(Q["b"],"parece")-.1,.7),("impacto_grave",T["c"]+cuando(Q["c"],"sigue")-.1,.6),("ding_acierto",T["d"]+2.2,.4)],lambda T,Q:[("gas_siseo_loop",T["b"]+.45,T["b"]+2.9,.34),("arco_mig_fritura",T["b"]+.45,T["b"]+2.0,.18)],116)
