"""piezas del 25/12/2026: abanico de la chuleta, coche, inversor con cables, filas con más y menos"""
from extra3 import *
_CH=[skia.Image.fromarray(cv2.cvtColor(cv2.imread(f"/home/claude/video/hib/chu-{i}.png"),cv2.COLOR_BGR2RGBA)) for i in(1,2,3)]
def abanico(c,t,t0,cen=1,y=760,w=400):
    """tapa la pantalla con las tres páginas de la chuleta"""
    q=eo((t-t0)/.3)
    if q<=0: return
    c.drawRect(skia.Rect(0,0,W,H),PT((6,9,20),.90*q)); cab(c,"CHULETA GRATIS",t-t0+1,330,120,YEL)
    for i in(0,2,1):
        k=pop(t,t0+.06*i); I=_CH[(cen+(i-1))%3]; s=w/I.width(); 
        if k<=.02: continue
        c.save(); c.translate(W/2+(i-1)*250*k,y+(30 if i!=1 else 0)); c.rotate((i-1)*9*k+1.2*math.sin(t*2+i)); c.scale(s*k,s*k); c.translate(-I.width()/2,-I.height()/2); c.drawRect(skia.Rect(8,16,I.width()+8,I.height()+22),PT((0,0,0),.6,blur=18)); c.drawImage(I,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
    pill(c,"Está en mi perfil",420,1180,66,ORANGE,DARK,pop(t,t0+.35)); sticker(c,"senalar",t,925,1475+560*(1-eo((t-t0-.15)/.35)),.60,face=-1)
def coche(c,x,y,k,col=(214,40,36)):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawOval(skia.Rect(-190,62,190,92),PT((0,0,0),.5,blur=10)); p=skia.Path(); p.moveTo(-190,50); p.cubicTo(-196,0,-180,-14,-140,-22); p.lineTo(-92,-78); p.cubicTo(-80,-94,-60,-98,-30,-98); p.lineTo(44,-98); p.cubicTo(74,-98,88,-84,104,-62); p.lineTo(126,-26); p.cubicTo(176,-20,194,-4,192,50); p.close(); c.drawPath(p,PT((6,9,18),.95,stroke=16)); c.drawPath(p,PT(col))
    for q in(((-78,-30),(-48,-78),(2,-78),(2,-30)),((16,-30),(16,-78),(46,-78),(62,-72),(84,-30))): g=skia.Path(); g.moveTo(*q[0]); [g.lineTo(*z) for z in q[1:]]; g.close(); c.drawPath(g,PT((190,220,245)))
    c.drawCircle(-182,14,10,PT((255,236,170))); c.drawCircle(184,14,9,PT((255,120,90))); [(c.drawCircle(q,52,40,PT((14,16,24))),c.drawCircle(q,52,20,PT((190,196,208)))) for q in(-108,112)]; c.restore()
def signo(c,mas,x,y,r,k=1.):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,6,r,PT((0,0,0),.45,blur=8)); c.drawCircle(0,0,r,PT(RED if mas else (44,120,226))); c.drawLine(-r*.5,0,r*.5,0,PT(WHITE,1,stroke=r*.26)); mas and c.drawLine(0,-r*.5,0,r*.5,PT(WHITE,1,stroke=r*.26)); c.restore()
def inversor(c,x,y,k,t,q=0.,labs=("ELECTRODO","MASA")):
    """frontal de la máquina; q 0-1 cruza los dos cables"""
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); rr(c,-330,-300,340,232,40,(0,0,0),.5); rr(c,-150,-372,150,-280,40,(26,30,44)); rr(c,-110,-344,110,-290,24,(8,11,22)); p=skia.Path(); p.addRoundRect(skia.Rect(-330,-310,330,220),40,40); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-310),skia.Point(0,220)],[skia.Color(255,150,40),skia.Color(206,96,14)]))); rr(c,-292,-272,292,60,26,(20,25,42)); rr(c,-250,-236,40,-110,16,(8,24,18)); ts(c,"110 A",-105,-142,92,(110,255,170),mx=260)
    c.drawCircle(170,-120,88,PT((44,50,70))); a=math.radians(-60+20*math.sin(t*1.5)); c.drawLine(170,-120,170+66*math.sin(a),-120-66*math.cos(a),PT(ORANGE,1,stroke=14)); [c.drawCircle(-230+50*i,0,13,PT((64,214,120) if i==0 else (70,80,110))) for i in range(4)]
    S_=((-170,140),(170,140)); [(c.drawCircle(*s,58,PT((14,18,30))),c.drawCircle(*s,44,PT((60,66,84)))) for s in S_]; signo(c,True,-170,40,34); signo(c,False,170,40,34); e=q*q*(3-2*q)
    for i,(lb,col) in enumerate(zip(labs,((236,236,240),(120,128,146)))):
        x0=-170+340*i; x1=lerp(x0,-x0,e); yy=140-(70*math.sin(math.pi*e) if i==0 else -70*math.sin(math.pi*e)); g=skia.Path(); g.moveTo(x1,yy); g.cubicTo(x1,yy+190,x0*1.1,250,x0*1.1,430)
        for w,cl in((46,(6,9,18)),(32,(34,38,52)),(8,(90,98,120))): c.drawPath(g,PT(cl,1,stroke=w))
        c.drawCircle(x1,yy,40,PT((6,9,18))); c.drawCircle(x1,yy,32,PT((34,38,52))); c.drawCircle(x1,yy,14,PT((200,130,70)))
    c.restore(); [pill(c,lb,x+(-1+2*i)*187*k,y+450*k,50*k,WHITE,DARK,1.) for i,lb in enumerate(labs)]
def fsig(c,y,h,a,mas,k,act,t,nota=None):
    if k<=.01: return
    c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+8,1030,y+h-8,28,(0,0,0),.45); rr(c,50,y,1030,y+h-16,28,(255,236,200) if act else (240,243,249)); act and rr(c,50,y,1030,y+h-16,28,ORANGE,1,9); ts(c,a,95,y+h*.56+(-14 if nota else 0),min(74,h*.42),DARK,al="l",mx=700); nota and ts(c,nota,97,y+h*.56+36,36,(96,104,126),al="l",mx=700); signo(c,mas,925,y+h/2-8,min(56,h*.36),1+.06*act*math.sin(t*7)); c.restore()
