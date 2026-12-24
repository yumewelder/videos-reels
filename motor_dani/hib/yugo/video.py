import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/yugo"; YU=Clip("x_yugo"); BG=desenfoque(YU.frame(2.6),.55); V=(110,255,70)
def hook(t,P):
    t2=P["fr"][1]["t"]; ta=cuando(P,"luz")-.1; im=YU.frame(clamp(.12+.80*t/ta*1.05,0,1.0) if t<ta else clamp(1.0+1.05*(t-ta),0,3.95),zoom=1.06+.015*t,cx=.5,cy=.55)
    def ov(c):
        tit(c,t,"AQUÍ HAY UNA GRIETA","APAGA LA LUZ",88,124)
        if t<ta: pill(c,"¿LA VES?",W/2,1390,96,DARK,WHITE,pop(t,.2))
        elif t>ta+1.0: pill(c,"AHÍ ESTÁ",W/2,1390,104,V,DARK,pop(t,ta+1.0))
    return im,ov
def promesa(t,P):
    im=YU.frame(clamp(.35+.25*t,0,1.02),zoom=1.35+.02*t,cx=.30,cy=.35)
    def ov(c): velo(c); cab(c,"EL TRUCO",t,320,132); pill(c,"UN IMÁN",330,1190,84,RED,WHITE,pop(t,cuando(P,"imán")-.1)); pill(c,"+ POLVO DE HIERRO",W/2,1390,80,ORANGE,DARK,pop(t,cuando(P,"polvo")-.1))
    return im,ov
def seccion(c,t,gr,pol):
    """yugo sobre la pieza y líneas de campo; gr=grieta abierta 0-1, pol=polvo 0-1"""
    pieza(c,50,900,1030,1240)
    p=skia.Path(); p.moveTo(340,902); p.cubicTo(420,846,660,846,740,902); p.close(); c.drawPath(p,PT((178,186,202)))
    for x in(130,830): rr(c,x,640,x+120,898,8,(170,176,190))
    rr(c,100,500,980,660,60,(206,44,24)); ts(c,"YUGO",540,608,84,WHITE)
    c.save(); c.clipRect(skia.Rect(50,850,1030,1240))
    for i in range(6):
        y=925+46*i; amp=max(0,1-i/3.2)*gr
        for j in range(16):
            u=(j/16+t*.35)%1; x=140+800*u; P_=[]
            for m in range(7):
                X=x+m*7; g=math.exp(-((X-540)/52)**2); P_.append((X,y-amp*g*(78 if i<2 else -30)))
            q=skia.Path(); q.moveTo(*P_[0]); [q.lineTo(*z) for z in P_[1:]]; c.drawPath(q,PT((255,240,120),.95*min(1,min(u,1-u)*8),stroke=7))
    c.restore()
    if gr>0:
        q=skia.Path(); d=130*gr; q.moveTo(528,858); q.lineTo(536,890+d*.4); q.lineTo(530,880+d*.7); q.lineTo(541,870+d); q.lineTo(546,880+d*.6); q.lineTo(543,890+d*.3); q.lineTo(554,858); q.close(); c.drawPath(q,PT((6,8,14)))
    for i in range(70):
        h=lambda q:(math.sin(i*91.7+q*37.3)*43758.5453)%1; a=clamp(pol*2.2-h(1)*1.2)
        if a<=0: continue
        x0=160+760*h(2); y0=720; X=540+(h(3)-.5)*92; Y=852-34*h(4)*(1-abs(h(3)-.5)*1.6); e=eo(a); c.drawCircle(lerp(x0,X,e),lerp(y0,Y,e*e),9,PT((20,60,12))); c.drawCircle(lerp(x0,X,e),lerp(y0,Y,e*e),7,PT(V))
def campo(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        s=("IMANTA LA PIEZA","EL CAMPO SE ESCAPA","Y ATRAPA EL POLVO")[(t>t2-.05)+(t>t3-.05)]; cab(c,s,t,330,112,YEL); seccion(c,t,ss(t,t2,t2+.5),clamp((t-t3+.1)/1.1) if t>t3-.1 else 0.); 
        if t<t2: pill(c,"CAMPO MAGNÉTICO",W/2,1360,72,(255,240,120),DARK,pop(t,.4))
        else: pill(c,"GRIETA",W/2,1360,88,RED,WHITE,pop(t,cuando(P,"grieta")-.1))
    return BG,ov
def verde(t,P):
    im=YU.frame(clamp(1.9+.55*t,0,3.95),zoom=1.38+.03*t,cx=.45,cy=.56)
    def ov(c): velo(c); cab(c,"BRILLA CON LUZ UV",t,320,116,V); pill(c,"POR ESO SALE VERDE",W/2,1390,76,V,DARK,pop(t,cuando(P,"verde")-.25))
    return im,ov
def planta(c,t,ang,ve):
    """vista desde arriba: la grieta va a lo largo; el campo gira con el yugo"""
    pieza(c,90,520,990,1240,(120,128,146)); rr(c,90,800,990,960,0,(176,184,200)); [c.drawArc(skia.Rect(x-60,800,x+30,960),-80,160,False,PT((110,118,136),1,stroke=6)) for x in range(170,990,46)]
    c.save(); c.translate(540,880); c.rotate(ang)
    for i in range(7):
        y=(i-3)*52
        for j in range(8): u=(j/8+t*.5)%1; x=-250+500*u; c.drawLine(x,y,x+34,y,PT((255,240,120),.95*min(1,min(u,1-u)*7),stroke=9))
    for s in(-1,1): rr(c,s*330-62,-110,s*330+62,110,26,(6,9,18),.8); rr(c,s*330-54,-102,s*330+54,102,22,(206,44,24)); 
    c.restore(); p=skia.Path(); X=[250+i*29 for i in range(21)]; p.moveTo(X[0],880); [p.lineTo(x,880+16*math.sin(i*1.9)+9*math.sin(i*4.1)) for i,x in enumerate(X)]
    if ve>0: c.drawPath(p,PT(V,.6*ve,stroke=44,blur=14)); c.drawPath(p,PT(V,ve,stroke=20))
    c.drawPath(p,PT((10,12,20),1-ve*.9,stroke=7))
def trampa(t,P):
    t2,t3=P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05; tg=cuando(P,"girando")-.1; g=ss(t,tg,tg+.7)
    def ov(c):
        cab(c,"PERO TIENE TRAMPA" if t<t2 else "MISMA DIRECCIÓN" if t<t3 else "GIRA EL YUGO 90°",t,330,116,YEL); planta(c,t,90*g,ss(t,tg+.6,tg+1.0))
        if t2<t<t3: stamp(c,0,540,1330,pop(t,cuando(P,"no")-.1)); 
        if t>tg+.6: stamp(c,1,540,1330,pop(t,tg+.7))
    return BG,ov
def limite(t,P):
    t2=P["fr"][1]["t"]-.05; im=oscuro(YU.frame(clamp(.2+.3*t,0,1.02),zoom=1.1+.015*t),.5); L=(("ACERO AL CARBONO",1,.5),("ALUMINIO",0,cuando(P,"aluminio")-.1),("INOX 304 Y 316",0,cuando(P,"aluminio")+.45))
    def ov(c):
        cab(c,"SI EL IMÁN NO SE PEGA,",t,310,96); cab(c,"NO SIRVE",t,430,132,YEL)
        for i,(s,ok,q) in enumerate(L):
            k=pop(t,q); y=640+240*i
            if tarj(c,60,y-95,1020,y+95,k): stamp(c,ok,175,y,.82); ts(c,s,295,y+28,80,DARK,al="l",mx=690); c.restore()
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"PARTÍCULAS MAGNÉTICAS",t,300,96,YEL); [fila(c,i+1,360+150*i,146,a,b,eo((t-.1-.08*i)/.25),False,t) for i,(a,b) in enumerate((("LIMPIA","sin grasa"),("IMANTA","y echa el polvo"),("GIRA 90°","y repite"),("SOLO SI","se pega el imán")))]; pie(c,t,P,"¿LO HABÍAS VISTO?",t2,t3,y=1290)
    return oscuro(YU.frame(clamp(2.4+.25*t,0,3.95),zoom=1.1+.01*t),.55),ov
M=Montaje(D,dict(hook=hook,promesa=promesa,campo=campo,verde=verde,trampa=trampa,limite=limite,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
if __name__=="__main__":
    ev=[("golpe_metal_seco",.45,.6),("impacto_grave",w("hook","luz")-.1,.8),("ding_acierto",w("hook","luz")+.95,.55),("golpe_metal_seco",w("promesa","imán")-.1,.6),("clic_contador",w("promesa","polvo")-.1,.7),("impacto_grave",w("campo","grieta")-.1,.5),("clic_contador",f2("campo",2)+.4,.7),("ding_acierto",w("verde","verde")-.2,.4),("impacto_grave",T0["trampa"]+.15,.5),("golpe_metal_seco",w("trampa","no")-.1,.7),("whoosh_metal",w("trampa","girando")-.1,.5),("ding_acierto",w("trampa","girando")+.6,.5),("ding_acierto",T0["limite"]+.5,.35),("golpe_metal_seco",w("limite","aluminio")-.1,.7),("golpe_metal_seco",w("limite","aluminio")+.45,.6)]+[("clic_contador",T0["cierre"]+.1+.08*i,.45) for i in range(4)]
    cli(M,Q,T0,D,ev,[])
