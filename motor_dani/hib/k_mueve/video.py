import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_mueve"; DF=Clip("d_deforma"); TR=Clip("c_tramos"); TRC=(-3.4,-1.7,0.,1.7,3.4); TRO=(0,2,4,1,3)
def ref(c,ct,k,kw,q):
    """línea de cómo estaba y flechas de lo que ha subido"""
    if k<=.02: return
    A=np.array(DF.punto(ct,(2.6,-1.5,-.18),**kw)); B=np.array(DF.punto(ct,(2.6,1.5,-.18),**kw)); d=B-A; A=A-d*.06; B=B+d*.06; n=22
    for w,col in((17,(6,9,18)),(9,YEL)):
        for i in range(0,n,2): a=A+(B-A)*i/n; b=A+(B-A)*(i+1)/n; c.drawLine(*a,*b,PT(col,k,stroke=w))
    if q>.05:
        for y in(-1.05,1.05):
            p=DF.punto(ct,(2.6,y,-.18),**kw); p=(min(max(p[0],110),970),p[1]-20); u=70+190*q; [c.drawLine(p[0],p[1]-60,p[0],p[1]-60-u,PT(col,k,stroke=w)) or c.drawLine(p[0]-30,p[1]-25-u,p[0],p[1]-60-u,PT(col,k,stroke=w)) or c.drawLine(p[0]+30,p[1]-25-u,p[0],p[1]-60-u,PT(col,k,stroke=w)) for col,w in(((6,9,18),26),(RED,14))]
def a(t,P):
    ct=clamp(.05+.72*t,0,3.95); kw=dict(zoom=1.04+.01*t,cx=.5,cy=.55); im=DF.frame(ct,**kw)
    def ov(c): velo(c); T1(c,"SE MUEVE SOLA",t,340,128,YEL); ref(c,ct,min(1,t/.4),kw,ss(ct,.9,3.3))
    return im,ov
def b(t,P):
    ct=clamp(2.0+.42*t,0,3.95); kw=dict(zoom=1.20+.03*t,cx=.5,cy=.55); im=DF.frame(ct,**kw)
    def ov(c):
        velo(c); T1(c,"AL ENFRIARSE",t,340,130); pill(c,"EL CORDÓN ENCOGE",W/2,1265,78,ORANGE,DARK,pop(t,cuando(P,"encoge")-.15)); pill(c,"Y TIRA DE LA CHAPA",W/2,1400,78,RED,WHITE,pop(t,cuando(P,"tira")-.12))
    return im,ov
def cc(t,P):
    ct=clamp(3.95*t/(P["dur"]-.2),0,3.95); im=TR.frame(ct)
    def ov(c):
        velo(c); T1(c,"TRAMOS SALTEADOS",t,340,112,YEL)
        for j,i in enumerate(TRO):
            q=ct-(.12+.74*j)
            if q>0: p=TR.punto(ct,(TRC[i],0,.35)); badge(c,j+1,max(p[0],72),p[1]-70,pop(q,0),56)
        pill(c,"SE MUEVE MENOS",W/2,1400,84,GREEN,DARK,pop(t,cuando(P,"mueve")-.12))
    return im,ov
def d(t,P):
    im=DF.frame(clamp(3.5+.12*t,0,3.95),zoom=1.10-.015*t,cx=.5,cy=.55)
    def ov(c): velo(c); T1(c,"¿TE HA PASADO?",t,340,124); pill(c,"SÍ O NO",W/2,1390,110,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6)))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("impacto_grave",T["b"]+cuando(Q["b"],"encoge")-.15,.6),("golpe_metal_seco",T["b"]+cuando(Q["b"],"tira")-.1,.6)]+[("arco_encendido_zap",T["c"]+(.12+.74*j)*(Q["c"]["dur"]-.2)/3.95,.4) for j in range(5)]+[("ding_acierto",T["c"]+cuando(Q["c"],"mueve")-.1,.45),("clic_contador",T["d"]+.35,.7)],lambda T,Q:[("arco_soldadura_loop",T["c"],T["d"],.09)],95)
