"""más piezas 2D: títulos ajustados, filas de reglas, pantalla de ultrasonidos, botes, tungstenos, chorro de gas, pieza en sección"""
from extra2d import *
def cab(c,s,t,y=310,sz=104,col=WHITE): z=min(sz,960*sz/F(sz).measureText(s)); tx(c,s,W/2,y,z,col,min(1,(t+.03)/.1))
def oscuro(im,a=.55): return cv2.convertScaleAbs(im,alpha=a)
def anillo(c,x,y,r,k,t,col=YEL):
    if k<=.01: return
    r=r*(1.6-.6*k)+5*math.sin(t*7); c.drawCircle(x,y,r,PT((6,9,18),.7,stroke=22)); c.drawCircle(x,y,r,PT(col,1,stroke=11))
def fila(c,i,y,h,a,b,k,act,t,col=(200,60,20)):
    if k<=.01: return
    c.save(); c.translate(-1000*(1-k),0); s=1+.012*act*math.sin(t*6); c.translate(540,y+h/2); c.scale(s,s); c.translate(-540,-y-h/2); rr(c,50,y+8,1030,y+h-8,28,(0,0,0),.45); rr(c,50,y,1030,y+h-16,28,(255,236,200) if act else (240,243,249)); 
    if act: rr(c,50,y,1030,y+h-16,28,ORANGE,1,9)
    badge(c,i,125,y+h/2-8,1,46); ts(c,a,195,y+h*.60,min(62,h*.42),DARK,al="l",mx=400); ts(c,b,1000,y+h*.60,min(62,h*.42),col,al="r",mx=390); c.restore()
def pieza(c,x0,y0,x1,y1,col=(150,158,174)):
    p=skia.Path(); p.addRoundRect(skia.Rect(x0,y0,x1,y1),10,10); rr(c,x0,y0+12,x1,y1+16,10,(0,0,0),.5); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[skia.Color(*[min(255,int(q*1.2)) for q in col]),skia.Color(*[int(q*.7) for q in col])])))
def ascan(c,x0,y0,x1,y1,t,ecos,k=1.,ruido=5,barr=None,lab=True):
    """pantalla de ultrasonidos. ecos=[(pos 0-1, alto 0-1, color)]"""
    if k<=.01: return
    cx,cy=(x0+x1)/2,(y0+y1)/2; c.save(); c.translate(cx,cy); c.scale(k,k); c.translate(-cx,-cy); rr(c,x0-26,y0-16,x1+26,y1+44,34,(0,0,0),.5); rr(c,x0-26,y0-26,x1+26,y1+34,34,(236,168,40)); rr(c,x0,y0,x1,y1,16,(8,22,26))
    for i in range(1,10): c.drawLine(x0+(x1-x0)*i/10,y0+8,x0+(x1-x0)*i/10,y1-8,PT((60,140,130),.28,stroke=2))
    for i in range(1,5): c.drawLine(x0+8,y0+(y1-y0)*i/5,x1-8,y0+(y1-y0)*i/5,PT((60,140,130),.28,stroke=2))
    n=240; B=y1-30; H_=y1-y0-70; p=skia.Path()
    for i in range(n+1):
        u=i/n
        if barr is not None and u>barr: break
        v=ruido*nz(i*.9+t*9,3)+sum(h*H_*math.exp(-((u-q)/.011)**2) for q,h,_ in ecos); y=B-v; p.moveTo(x0+14+(x1-x0-28)*u,y) if i==0 else p.lineTo(x0+14+(x1-x0-28)*u,y)
    c.drawPath(p,PT((90,255,190),.45,stroke=13,blur=6)); c.drawPath(p,PT((150,255,215),1,stroke=6)); c.restore()
def bote(c,x,y,col,s,k,t,spray=0.,ang=0.,fg=WHITE):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(ang)
    if spray>0:
        for i in range(46):
            h=lambda q:(math.sin(i*91.7+q*37.3)*43758.5453)%1; u=(t*1.9+h(1))%1; a=(h(2)-.5)*.62; d=60+360*u; c.drawCircle(-d*math.cos(a)-20,-205+d*math.sin(a),4+13*u*h(3)+3,PT(col if sum(col)<700 else (250,250,246),spray*(1-u)*.8))
    rr(c,-78,-150,86,196,22,(0,0,0),.45); rr(c,-80,-160,80,184,22,col); rr(c,-80,-160,-44,184,18,(255,255,255),.25); rr(c,-60,-186,60,-150,14,(196,202,214)); rr(c,-22,-228,22,-180,8,(240,242,246)); c.drawCircle(-20,-206,7,PT(DARK)); rr(c,-80,-46,80,80,0,(248,248,250)); ts(c,s,0,34,46,DARK,mx=146); c.restore()
def tung(c,x,y,L_,col,k,ang=0.,r=30):
    """tungsteno con su banda de color"""
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(ang); L=L_/2
    def g(a,b): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-r),skia.Point(0,r)],[skia.Color(*a),skia.Color(*b)]))
    rr(c,-L,-r+12,L*.8,r+14,8,(0,0,0),.5); p=skia.Path(); p.moveTo(-L,-r); p.lineTo(L-r*3,-r); p.lineTo(L,-3); p.lineTo(L,3); p.lineTo(L-r*3,r); p.lineTo(-L,r); p.close(); c.drawPath(p,g((226,230,238),(96,102,118))); q=skia.Path(); q.addRoundRect(skia.Rect(-L,-r,-L+L_*.17,r),8,8); c.drawPath(q,g([min(255,int(v*1.25)) for v in col],[int(v*.62) for v in col])); c.restore()
def polvo(c,x,y,t,n=70,a=.6,vx=-1.,col=(214,206,196)):
    for i in range(n):
        h=lambda q:(math.sin(i*71.3+q*29.1)*43758.5453)%1; u=(t*(.28+.3*h(1))+h(2))%1; X=x+vx*(420*u*h(3)+60*u)+30*math.sin(t*2+i); Y=y-(520*u*(.4+h(4))); c.drawCircle(X,Y,4+15*u*h(5),PT(col,a*math.sin(math.pi*u)*.7,blur=2+4*u))
def chorro(c,t,modo,k=1.):
    """tobera en sección y su gas. modo: 0 poco, 1 bien, 2 demasiado"""
    X=540; Y=760; pieza(c,60,1190,1020,1330); c.drawOval(skia.Rect(400,1168,680,1226),PT((255,190,80))); c.drawOval(skia.Rect(440,1178,640,1214),PT((255,244,200)))
    G=(110,205,255); n=11 if modo else 7
    for i in range(n):
        q=(i/(n-1)-.5)*2; ph=(t*(.55,1.0,2.2)[modo]+i*.137)
        for j in range(5):
            u=(ph+j/5)%1; P=[]
            for m in range(9):
                v=clamp(u+m*.018); yy=Y-150+v*570
                if yy<1165: xx=X+q*(112+(.55 if modo!=0 else -.25)*max(0,yy-Y)*.35)
                else: xx=X+q*(170 if modo else 80)+np.sign(q+1e-6)*(yy-1165)*2.2; yy=1165
                if modo==2 and yy>Y+40: g=(yy-Y-40)/360; xx+=g*62*math.sin(yy*.032+t*11+i*1.7); yy+=g*26*math.cos(xx*.05+t*9)
                P.append((xx,yy))
            pa=skia.Path(); pa.moveTo(*P[0]); [pa.lineTo(*z) for z in P[1:]]; a=math.sin(math.pi*u)*.95; c.drawPath(pa,PT(G,a*.35,stroke=22,blur=8)); c.drawPath(pa,PT((190,235,255),a,stroke=8))
    if modo!=1:
        for sg in(-1,1):
            for j in range(3):
                u=(t*.8+j/3)%1; x0=X+sg*(470-330*u); y0=(1010 if modo==0 else 960)+130*u+(40*math.sin(u*9+t*3) if modo==2 else 0); a=math.sin(math.pi*u); c.drawCircle(x0,y0,34,PT(RED,a*.35,blur=9)); c.drawCircle(x0,y0,26,PT(RED,a)); ts(c,"O₂",x0,y0+11,30,WHITE,a=a)
    for sg in(-1,1):
        p=skia.Path(); p.moveTo(X+sg*190,Y-330); p.lineTo(X+sg*190,Y-150); p.lineTo(X+sg*150,Y); p.lineTo(X+sg*112,Y); p.lineTo(X+sg*140,Y-150); p.lineTo(X+sg*140,Y-330); p.close(); c.drawPath(p,PT((6,9,18),.9,stroke=14)); c.drawPath(p,PT((222,128,96)))
    p=skia.Path(); p.moveTo(X-20,Y-330); p.lineTo(X-20,Y+20); p.lineTo(X,Y+92); p.lineTo(X+20,Y+20); p.lineTo(X+20,Y-330); p.close(); c.drawPath(p,PT((190,196,208))); L=.8+.2*math.sin(t*40); pa=skia.Path(); pa.moveTo(X-8,Y+92); pa.lineTo(X+8,Y+92); pa.lineTo(X+74,1180); pa.lineTo(X-74,1180); pa.close(); c.drawPath(pa,PT((150,200,255),.55*L,blur=20)); c.drawPath(pa,PT((235,246,255),.75*L,blur=6))
