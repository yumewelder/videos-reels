"""piezas del 1/1/2027: rótulo sobre la pieza, cierre con tabla, onda del pulsado, reparto de tiempo, cota y barra del voltaje"""
from planos import *; from extra4 import tabla
def rot(c,C,ct,kw,lst,t,hasta=99):
    """lst=[(texto,punto3d,tipo,t0)] rótulos pegados a la pieza"""
    if t>hasta: return
    for s,p3,tp,t0 in lst:
        p=C.punto(ct,p3,**kw); B,G=TP[tp]; pill(c,s,min(max(p[0],250),830),p[1],60,B,G,pop(t,t0))
def fint(cab_,filas,xs,nota=None,h=128,hl=None,y=430):
    def f(c,t,P,C,ct,kw):
        t2=P["fr"][1]["t"]; tabla(c,t+.2,y,cab_,filas,xs,h=h,hl=hl); ny=y+h*(len(filas)+1)+70
        if nota: tx(c,nota,W/2,ny,40,(214,222,240))
        if t>t2: pill(c,"Chuleta gratis en mi perfil",400,1290,52,ORANGE,DARK,pop(t,t2+.4)); pill(c,"SÍGUEME",400,1400,60,WHITE,DARK,pop(t,cu(P,"sígueme"))); sticker(c,"asentir",t,905,1475+560*(1-eo((t-t2-.1)/.4)),.62,face=-1)
    return f
AZ=(96,178,255)
def onda(c,ct,y0=1130,h=150,k=1.,arr=.36,bajo=.25,etq=True):
    """corriente frente al tiempo, en marcha con el clip (sube en cada segundo entero)"""
    if k<=.01: return
    rr(c,60,y0-40,1020,y0+h+46,30,(8,12,26),.80*k); N=240; x0,x1=300,980; p=skia.Path(); niv=lambda q:(lambda u:1. if .03<u<.03+arr else bajo)((q%1+1)%1); px=x1-120
    for i in range(N+1):
        x=x0+(x1-x0)*i/N; q=ct+(x-px)/230; y=y0+h*(1-niv(q)*.95); (p.moveTo if i==0 else p.lineTo)(x,y)
    c.save(); c.clipRect(skia.Rect(x0,y0-30,x1,y0+h+40)); c.drawPath(p,PT((70,82,112),k,stroke=9)); c.clipRect(skia.Rect(x0,y0-30,px,y0+h+40)); c.drawPath(p,PT(YEL,k,stroke=11)); c.restore(); v=niv(ct); c.drawCircle(px,y0+h*(1-v*.95),20,PT(WHITE,k))
    if etq: ts(c,"ARRIBA",85,y0+36,48,ORANGE if v>.5 else (120,128,150),al="l"); ts(c,"ABAJO",85,y0+h*.82+14,48,AZ if v<.5 else (120,128,150),al="l")
def ficha(c,y,a,b,t,t0,col=ORANGE):
    q=eo((t-t0)/.35)
    if q<=.01: return
    c.save(); c.translate(-1000*(1-q),0); rr(c,60,y+8,1020,y+168,30,(0,0,0),.45); rr(c,60,y,1020,y+160,30,(240,243,249)); ts(c,a,100,y+102,60,DARK,al="l",mx=430); ts(c,b,985,y+108,78,col,al="r",mx=430); c.restore()
def reparto(c,y,t,t0,n,A,B_,ca=ORANGE,cb=AZ):
    for i in range(10):
        q=pop(t,t0+.07*i)
        if q<=.01: continue
        x=W/2+(i-4.5)*92; c.save(); c.translate(x,y); c.scale(q,q); rr(c,-40,-46,40,50,16,(0,0,0),.5); rr(c,-40,-50,40,46,16,ca if i<n else cb); c.restore()
    if t>t0+.3: ts(c,A,W/2+(n/2-5)*92,y-72,58,WHITE); ts(c,B_,W/2+(n/2)*92,y-72,58,WHITE)
def cota(c,a,b,k,s=None,col=YEL,dx=0,sx=0,sy=0):
    """línea de medida entre dos puntos de pantalla"""
    if k<=.01: return
    (x0,y0),(x1,y1)=a[:2],b[:2]; L=max(1,math.hypot(x1-x0,y1-y0)); n=(-(y1-y0)/L,(x1-x0)/L)
    for w,cl in((20,(6,9,18)),(10,col)):
        c.drawLine(x0,y0,x1,y1,PT(cl,k,stroke=w)); [c.drawLine(x-n[0]*30,y-n[1]*30,x+n[0]*30,y+n[1]*30,PT(cl,k,stroke=w)) for x,y in((x0,y0),(x1,y1))]
    if s: pill(c,s,min(max((x0+x1)/2+sx,175),890),(y0+y1)/2+sy,54,col,DARK,k)
def barra(c,y,v,k,A,B_):
    """mando: v 0-1 con la zona buena en medio"""
    if k<=.01: return
    rr(c,90,y-34,990,y+34,34,(6,9,18),.85); rr(c,104,y-20,390,y+20,20,RED); rr(c,394,y-20,686,y+20,8,GREEN); rr(c,690,y-20,976,y+20,20,RED); x=104+872*v; c.drawCircle(x,y+4,46,PT((0,0,0),.5,blur=8)); c.drawCircle(x,y,42,PT(WHITE)); c.drawCircle(x,y,20,PT(ORANGE)); ts(c,A,104,y-66,46,WHITE,al="l"); ts(c,B_,976,y-66,46,WHITE,al="r")
