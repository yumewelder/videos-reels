import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_vert"
SU=Clip("v_sube"); BA=Clip("v_baja")
def par(t,ka=1.,kb=1.,cxa=540,cxb=540):
    A=SU.frame(clamp(.1+.42*t,0,3.95),zoom=1.0); B=BA.frame(clamp(.1+.42*t,0,3.95),zoom=1.0); return np.hstack([cv2.convertScaleAbs(A[:,cxa-270:cxa+270],alpha=ka),cv2.convertScaleAbs(B[:,cxb-270:cxb+270],alpha=kb)])
def fle(c,x,y,up,k,t,col):
    if k<=.01: return
    s=-1 if up else 1; y+=s*14*math.sin(t*6); c.save(); c.translate(x,y); c.scale(k,k)
    for w,q in((48,(6,9,18)),(28,col)): c.drawLine(0,-s*110,0,s*90,PT(q,1,stroke=w)); p=skia.Path(); p.moveTo(-70,s*30); p.lineTo(0,s*110); p.lineTo(70,s*30); c.drawPath(p,PT(q,1,stroke=w))
    c.restore()
def raya(c): c.drawRect(skia.Rect(W/2-6,0,W/2+6,H),PT(WHITE))
def a(t,P):
    t2=P["fr"][1]["t"]-.05; tc=P["dur"]-2.45
    def ov(c): raya(c); velo(c,0,560,240); T1(c,"¿ARRIBA O ABAJO?" if t<t2 else "¿CUÁL AGUANTA MÁS?",t if t<t2 else t-t2,320,110,WHITE if t<t2 else YEL); fle(c,150,1220,True,pop(t,.1),t,ORANGE); fle(c,930,1220,False,pop(t,.6),t,CY); cuenta3(c,t,tc,540,1330,120,.8)
    return par(t),ov
def b(t,P):
    im=SU.frame(clamp(1.6+.5*t,0,3.95),zoom=1.06+.02*t)
    def ov(c): velo(c); T1(c,"HACIA ARRIBA",t,340,136,GREEN); fle(c,930,1150,True,pop(t,.1),t,GREEN); pill(c,"EL METAL ENTRA MÁS",W/2,1400,80,GREEN,DARK,pop(t,cuando(P,"entra")-.3))
    return im,ov
def cc(t,P):
    im=BA.frame(clamp(.7+.6*t,0,3.95),zoom=1.06+.02*t)
    def ov(c): velo(c); T1(c,"HACIA ABAJO",t,340,136,CY); fle(c,150,1150,False,pop(t,.1),t,CY); pill(c,"BIEN EN CHAPA FINA",W/2,1400,80,CY,DARK,pop(t,cuando(P,"chapa")-.4))
    return im,ov
def d(t,P):
    im=SU.frame(clamp(.6+.45*t,0,3.95),zoom=1.16+.02*t); t2=P["fr"][1]["t"]-.05
    def ov(c): velo(c); T1(c,"SI TIENE QUE AGUANTAR,",t,320,88); T1(c,"SUBE",t-cuando(P,"sube")+1 if t>cuando(P,"sube")-.1 else -9,470,170,YEL) if t>cuando(P,"sube")-.1 else None; pill(c,"¿TÚ CÓMO LO HACES?",W/2,1390,84,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",Q["a"]["dur"]-2.45+.8*i,.8) for i in range(3)]+[("ding_acierto",T["b"]+.05,.55),("clic_contador",T["c"]+cuando(Q["c"],"chapa")-.3,.6),("impacto_grave",T["d"]+cuando(Q["d"],"sube")-.1,.5)],lambda T,Q:[("arco_soldadura_loop",0,T["c"],.14),("arco_mig_fritura",T["c"],T["d"],.15),("arco_soldadura_loop",T["d"],T["d"]+Q["d"]["dur"],.13)],105)
