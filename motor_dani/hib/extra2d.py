from hib_lib import *
def velo(c,y0=0,y1=560,a=215):
    c.drawRect(skia.Rect(0,min(y0,y1),W,max(y0,y1)),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[skia.Color(4,7,16,a),skia.Color(4,7,16,0)])))
def tit(c,t,a,b,sa=100,sb=112,y=240,ca=WHITE,cb=YEL):
    fit=lambda s,z:min(z,960*z/F(z).measureText(s)); velo(c); k=.88+.12*back((t+.1)/.25); c.save(); c.translate(W/2,y); c.scale(k,k); tx(c,a,0,0,fit(a,sa),ca); 
    if b: tx(c,b,0,sb*1.02,fit(b,sb),cb)
    c.restore()
def tarj(c,x0,y0,x1,y1,k,col=(246,247,250),r=34,borde=None):
    if k<=.01: return False
    cx,cy=(x0+x1)/2,(y0+y1)/2; c.save(); c.translate(cx,cy); c.scale(k,k); c.translate(-cx,-cy); rr(c,x0,y0+10,x1,y1+12,r,(0,0,0),.45); rr(c,x0,y0,x1,y1,r,col); 
    if borde: rr(c,x0,y0,x1,y1,r,borde,1,10)
    return True
def ts(c,s,x,y,sz,col=DARK,al="c",mx=None,a=1.):
    f=F(sz)
    if mx and f.measureText(s)>mx: sz*=mx/f.measureText(s); f=F(sz)
    w=f.measureText(s); c.drawString(s,x-w/2 if al=="c" else x-w if al=="r" else x,y,f,PT(col,a))
def dial(c,x,y,q,t,k=1.,R_=164,lab="A"):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k*R_/164,k*R_/164); c.drawCircle(0,10,168,PT((0,0,0),.5,blur=16)); c.drawCircle(0,0,164,PT((246,247,250))); c.drawCircle(0,0,150,PT((24,30,48)))
    for i in range(28):
        f=i/27; a=math.radians(140+260*f); col=(110,205,255) if f<.28 else (64,214,120) if f<.68 else (255,60,50); c.drawLine(116*math.cos(a),116*math.sin(a),138*math.cos(a),138*math.sin(a),PT(col,1 if f<=q+.02 else .3,stroke=9))
    a=math.radians(140+260*q+1.5*math.sin(t*20)); c.drawLine(0,0,104*math.cos(a),104*math.sin(a),PT(ORANGE,1,stroke=12)); c.drawCircle(0,0,18,PT(WHITE)); ts(c,lab,0,104,56,WHITE); c.restore()
def tabla(c,t,y0,cab,filas,xs,dt=.10,t0=.12,h=112,hl=None):
    """tabla de consulta: cabecera naranja y filas blancas"""
    k=eo((t-t0+.1)/.25)
    if k>0: rr(c,60,y0-6,1020,y0+h*.78,26,ORANGE,k); [ts(c,s,x,y0+h*.53,44,DARK,mx=300,a=k) for s,x in zip(cab,xs)]
    for i,f in enumerate(filas):
        q=eo((t-t0-dt*(i+1))/.25)
        if q<=0: continue
        y=y0+h*(i+1); c.save(); c.translate(-900*(1-q),0); rr(c,60,y-2,1020,y+h-10,24,(0,0,0),.4); rr(c,60,y-8,1020,y+h-18,24,(255,232,190) if hl==i else (246,247,250)); [ts(c,s,x,y+h*.58,64 if j==0 else 58,DARK,mx=330) for j,(s,x) in enumerate(zip(f,xs))]; c.restore()
def pie(c,t,P,preg,t2,t3,anim2="encogerse",y=1300):
    pill(c,"GUÁRDALO",250,y-105,60,YEL,DARK,pop(t,.55)*(1+.03*math.sin(t*6)))
    if t>t2: pill(c,preg,420,y+5,46,DARK,WHITE,pop(t,t2+.1))
    if t>t3: pill(c,"Guía gratis en mi perfil",360,y+105,46,ORANGE,DARK,pop(t,t3+.1))
    if t>.9: sticker(c,"asentir" if t<t2 else "senalar" if t>t3 else anim2,t,925,1475+560*(1-eo((t-.9)/.4)),.56,face=-1)
def cli(M,Q,T0,D,ev,g):
    a=sys.argv[1]
    if a=="st": M.stills([int(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else [int(i*M.tot/24+8) for i in range(24)],col=8)
    elif a=="r": M.render(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif a=="tot": print(M.tot)
    elif a=="a": sonido(D,[("whoosh_metal",q/30-.12,.40) for q in M.cortes]+ev,M.tot,g)
