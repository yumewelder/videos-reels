import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_ab"; MA=Clip("m_arco"); HL=Clip("m_hilo_largo"); YM=930
def par(t,kA=1.,kB=1.):
    a=MA.frame(clamp(.1+.45*t,0,3.95),zoom=1.05)[470:470+YM]; b=HL.frame(clamp(1.9+.22*t,0,3.95),zoom=1.05)[520:520+H-YM]; return np.vstack([cv2.convertScaleAbs(a,alpha=kA),cv2.convertScaleAbs(b,alpha=kB)])
def letra(c,s,x,y,k,col=ORANGE): c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,8,92,PT((0,0,0),.5,blur=12)); c.drawCircle(0,0,88,PT(col)); ts(c,s,0,46,128,DARK); c.restore()
def preg(t,P):
    tc=P["dur"]-1.4
    def ov(c): c.drawRect(skia.Rect(0,YM-7,W,YM+7),PT(WHITE)); velo(c,0,430,235); T1(c,"¿CUÁL SUELDA MEJOR?",t,300,100,YEL); letra(c,"A",150,790,1+.04*math.sin(t*6)); letra(c,"B",150,1080,1+.04*math.sin(t*6+2)); cuenta3(c,t,tc,540,YM,115)
    return par(t),ov
def resp(t,P):
    im=par(t+3,1.,lerp(1,.32,ss(t,0,.25)))
    def ov(c):
        c.drawRect(skia.Rect(0,YM-7,W,YM+7),PT(WHITE)); velo(c,0,430,235); T1(c,"LA A",t,310,150,GREEN); letra(c,"A",150,790,pop(t,0)*1.1,GREEN); letra(c,"B",150,1080,.9,(120,128,146)); k=pop(t,cuando(P,"diez")-.2)
        if k>.1: tt=clamp(.1+.45*(t+3),0,3.95); a=MA.arco(tt,zoom=1.05); x=min(a[0]+150,730); y1=a[1]-470; y0=y1-300; [c.drawLine(x,y0,x,y1,PT(q,1,stroke=w)) or c.drawLine(x-34,y0,x+34,y0,PT(q,1,stroke=w)) or c.drawLine(x-34,y1,x+34,y1,PT(q,1,stroke=w)) for q,w in(((6,9,18),22),(YEL,11))]; pill(c,"10 mm",x+170,(y0+y1)/2,70,YEL,DARK,k)
    return im,ov
def fin(t,P):
    im=HL.frame(clamp(1.9+.62*t,0,3.95),zoom=1.10+.02*t,cx=.55,cy=.6)
    def ov(c): velo(c); T1(c,"DEMASIADO HILO",t,340,116); letra(c,"B",150,560,1.,RED); pill(c,"SALPICA",265,1405,66,RED,WHITE,pop(t,cuando(P,"salpica")-.12)); pill(c,"ENTRA MENOS",745,1405,66,RED,WHITE,pop(t,cuando(P,"entra")-.12))
    return im,ov
cliC(D,dict(preg=preg,resp=resp,fin=fin),lambda T,Q:[("clic_contador",Q["preg"]["dur"]-1.4+.45*i,.8) for i in range(3)]+[("ding_acierto",T["resp"]+.05,.55),("clic_contador",T["resp"]+cuando(Q["resp"],"diez")-.2,.7),("golpe_metal_seco",T["fin"]+cuando(Q["fin"],"salpica")-.1,.6),("golpe_metal_seco",T["fin"]+cuando(Q["fin"],"entra")-.1,.6)],lambda T,Q:[("arco_mig_fritura",0,T["fin"],.13),("arco_mig_irregular",T["fin"],T["fin"]+Q["fin"]["dur"],.2)],92)
