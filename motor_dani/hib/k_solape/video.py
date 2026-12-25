import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_solape"
SO=Clip("j_solape"); PTS=dict(A=(1.35,.10,.47),B=(1.35,-.02,.03),C=(1.35,-.55,0)); LET=dict(A=(930,600),B=(600,790),C=(700,1235))
def letras(c,ct,kw,t,k0=0.,act=None,dt=.16):
    for i,n in enumerate("ABC"):
        k=pop(t,k0+dt*i); 
        if k<=.05: continue
        p=SO.punto(ct,PTS[n],**kw); x,y=LET[n]; col=ORANGE if act is None else GREEN if n==act else (120,128,146); [c.drawLine(x,y,p[0],p[1],PT(q,1,stroke=w)) for q,w in(((6,9,18),15),(col,7))]; c.drawCircle(*p,20,PT((6,9,18))); c.drawCircle(*p,14,PT(col)); c.save(); c.translate(x,y); c.scale(k*(1.12 if act==n else 1),k*(1.12 if act==n else 1)); c.drawCircle(0,7,74,PT((0,0,0),.5,blur=10)); c.drawCircle(0,0,70,PT(col)); ts(c,n,0,36,104,DARK); c.restore()
def a(t,P):
    tc=P["dur"]-2.45; ct=.05+.10*t; kw=dict(zoom=1.02+.006*t); im=SO.frame(ct,**kw)
    def ov(c): velo(c); T1(c,"¿DÓNDE APUNTAS?",t,340,122,YEL); letras(c,ct,kw,t,.5); cuenta3(c,t,tc,215,1330,115,.8)
    return im,ov
def b(t,P):
    ct=.75+.12*t; kw=dict(zoom=1.07+.01*t); im=SO.frame(ct,**kw)
    def ov(c): velo(c); T1(c,"LA C",t,340,170,GREEN); letras(c,ct,kw,t+9,0,"C"); pill(c,"LA CHAPA DE ABAJO",W/2,1430,78,GREEN,DARK,pop(t,cuando(P,"chapa")-.15))
    return im,ov
def cc(t,P):
    t2=P["fr"][1]["t"]-.05; im=SO.frame(clamp(1.0+.5*t,0,3.95),zoom=1.40+.03*t,cx=.5,cy=.55)
    def ov(c): velo(c); T1(c,"EL CANTO DE ARRIBA",t,340,108); pill(c,"SE FUNDE ENSEGUIDA",W/2,1400,82,ORANGE,DARK,pop(t,cuando(P,"funde")-.12)) if t<t2 else pill(c,"TE LO COMES",W/2,1400,100,RED,WHITE,pop(t,cuando(P,"comes")-.3))
    return im,ov
def d(t,P):
    im=SO.frame(clamp(1.4+.52*t,0,3.95),espejo=True,zoom=1.08+.02*t); t2=P["fr"][1]["t"]-.05
    def ov(c): velo(c); T1(c,"APUNTA ABAJO",t,340,136,YEL); pill(c,"Y QUE EL BAÑO SUBA",W/2,1390,80,GREEN,DARK,pop(t,cuando(P,"deja")-.1)) if t<t2 else pill(c,"¿CUÁL HABÍAS DICHO?",W/2,1390,82,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",.5+.16*i,.6) for i in range(3)]+[("clic_contador",Q["a"]["dur"]-2.45+.8*i,.8) for i in range(3)]+[("ding_acierto",T["b"]+.05,.6),("golpe_metal_seco",T["c"]+cuando(Q["c"],"comes")-.2,.6)],lambda T,Q:[("arco_soldadura_loop",0,T["d"]+Q["d"]["dur"],.12)],106)
