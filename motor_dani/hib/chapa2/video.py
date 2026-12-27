import sys; sys.path.insert(0,"/home/claude/video/hib"); from hib_lib import *
D="/home/claude/video/hib/chapa2"; AG=Clip("e_agujero"); CO=Clip("e_corto"); TR=Clip("c_tramos"); CU=Clip("c_cobre"); RJ=Clip("x_al_rojo")
BG=desenfoque(AG.frame(1.2),.34); BG2=desenfoque(CO.frame(1.5),.34)
def grad(c,p,y0,y1,a,b): c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[skia.Color(*a),skia.Color(*b)])))
def termo(c,q,t,k=1.):
    """medidor de calor a la izquierda: q 0-1"""
    if k<=.01: return
    x,y0,y1=92,560,1180; q=clamp(q+.012*math.sin(t*9)*(q>.05)); col=[int(lerp(lerp((90,200,255)[i],(255,200,60)[i],clamp(q*2)),(255,50,40)[i],clamp(q*2-1))) for i in range(3)]
    c.save(); c.translate(-160*(1-k),0); rr(c,x-34,y0-34,x+34,y1+20,34,(0,0,0),.5); rr(c,x-32,y0-36,x+32,y1+10,32,(246,247,250)); c.drawCircle(x,y1+40,60,PT((246,247,250))); rr(c,x-20,y0-22,x+20,y1+20,20,(24,30,48)); c.drawCircle(x,y1+40,46,PT(tuple(col))); yt=lerp(y1,y0,q); rr(c,x-20,yt-20,x+20,y1+30,20,tuple(col)); c.drawCircle(x-14,y1+26,10,PT(WHITE,.6))
    for i in range(1,6): yy=lerp(y1,y0,i/6); c.drawLine(x+4,yy,x+20,yy,PT(WHITE,.55,stroke=4))
    c.restore()
def cab(c,n,s,t,sz=88):
    k=pop(t,.04); badge(c,n,130,300,k,70); f=F(sz); s_=min(1,800/f.measureText(s)); tx(c,s,228,332,sz*s_,WHITE,min(1,k),al="l")
def hook(t,P):
    u=clamp(1.0+.62*t,0,3.95); td=cuando(P,"demasiado")-.1; sh=6*math.exp(-abs(t-1.45)*9)*math.sin(t*90)*(t>1.4); im=AG.frame(u,zoom=1.08+.035*t,cx=.5+sh/1080,cy=.6)
    def ov(c):
        k=.88+.12*back((t+.1)/.25); c.save(); c.translate(W/2,250); c.scale(k,k); tx(c,"OTRA VEZ",0,0,110,WHITE); tx(c,"UN AGUJERO",0,118,120,YEL); c.restore(); termo(c,.35+.65*ss(t,0,1.5),t,1.)
        t2_=P["fr"][1]["t"]-.05; (slam(c,"DEMASIADO CALOR",t,td,1330,RED,112,9,585) if td<t<t2_ else None); pill(c,"CÓMO CERRARLO, AL FINAL",W/2,1390,62,GREEN,DARK,pop(t,t2_+.1))
    return im,ov
def placa(c,x0,x1,y0,h,cx,q,sag=0.,fina=False,t=0):
    """sección de chapa con el calor extendiéndose"""
    p=skia.Path(); p.moveTo(x0,y0); s=sag
    if s>0: p.lineTo(cx-90,y0); p.cubicTo(cx-55,y0,cx-50,y0+105*s,cx,y0+110*s); p.cubicTo(cx+50,y0+105*s,cx+55,y0,cx+90,y0)
    p.lineTo(x1,y0); p.lineTo(x1,y0+h)
    if s>0: p.lineTo(cx+95,y0+h); p.cubicTo(cx+62,y0+h,cx+52,y0+h+128*s,cx,y0+h+132*s); p.cubicTo(cx-52,y0+h+128*s,cx-62,y0+h,cx-95,y0+h)
    p.lineTo(x0,y0+h); p.close(); c.drawPath(p,PT((0,0,0),.5,blur=14)); grad(c,p,y0,y0+h,(150,158,176),(88,96,116))
    c.save(); c.clipPath(p,True); R_=(250 if not fina else 330)*q+20; c.drawCircle(cx,y0,R_*1.0,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(cx,y0),R_,[skia.Color(255,236,170,255),skia.Color(255,140,40,255),skia.Color(215,50,20,200),skia.Color(120,30,20,0)],[0,.30 if not fina else .48,.6 if not fina else .72,1]))); c.restore(); c.drawPath(p,PT((8,11,20),.9,stroke=5))
def porque(t,P):
    t2=P["fr"][1]["t"]-.1; ts=cuando(P,"hunde")-.35; tc=cuando(P,"cae")-.12
    def ov(c):
        q=eo((t-.15)/1.9); k=pop(t,.0); c.save(); c.translate(0,560*(1-min(1,k))); placa(c,150,1010,560,210,580,q,t=t); c.restore(); e=.5+.5*math.sin(t*5)
        for a in(25,65,115,155):
            if t>.7: r0,r1=150+18*e,205+18*e; an=math.radians(a); arrow(c,580+r0*math.cos(an),560+r0*math.sin(an)*.75,580+r1*math.cos(an),560+r1*math.sin(an)*.75,1,WHITE)
        pill(c,"CHAPA GRUESA: el calor se reparte",580,480,42,GREEN,(10,30,18),pop(t,.35))
        if t>t2:
            x=t-t2; sg=ss(t,ts,tc+.1); y=1040; brk=t>tc
            if not brk: placa(c,150,1010,y,44,580,eo(x/1.0),sg,True,t)
            else:
                g=ss(t,tc,tc+.3); hw=62+34*g
                for sd in(-1,1):
                    p=skia.Path(); xa=580+sd*hw; p.addRoundRect(skia.Rect(min(xa,580+sd*430),y,max(xa,580+sd*430),y+48),22,22); grad(c,p,y,y+48,(150,158,176),(88,96,116)); c.save(); c.clipPath(p,True); c.drawCircle(xa,y+22,170,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(xa,y+22),170,[skia.Color(255,190,80,255),skia.Color(230,70,20,230),skia.Color(120,30,20,0)],[0,.4,1]))); c.restore(); c.drawPath(p,PT((8,11,20),.9,stroke=5))
                for i,(dx,r) in enumerate(((0,42),(-30,18),(26,22))):
                    z=t-tc-.04*i; yy=y+110+900*z*z; 
                    if yy<1420: c.drawCircle(580+dx,yy,r+14,PT((255,120,30),.5,blur=16)); c.drawCircle(580+dx,yy,r,PT((255,205,110)))
            pill(c,"CHAPA FINA: no tiene adónde ir",580,960,44,RED,WHITE,pop(t,t2+.15))
        termo(c,lerp(.45,1.,ss(t,t2,tc)),t)
    return BG,ov
def varil(c,x,y,r,L,k,tcol=(196,176,140)):
    """electrodo vertical con su revestimiento"""
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); rr(c,-r+4,-L,r+4,10,10,(0,0,0),.4); p=skia.Path(); p.addRoundRect(skia.Rect(-r,-L,r,0),8,8); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(-r,0),skia.Point(r,0)],[skia.Color(120,104,80),skia.Color(224,206,170),skia.Color(132,114,88)]))); c.drawPath(p,PT((8,11,20),.9,stroke=5)); q=r*.56; rr(c,-q,-L-86,q,-L+4,4,(176,182,196)); rr(c,-q,-L-86,q,-L+4,4,(8,11,20),.9,4); rr(c,-q,-6,q,12,4,(206,210,220)); rr(c,-q,-6,q,12,4,(8,11,20),.9,4); c.restore()
def fino(t,P):
    tb=cuando(P,"baja")-.15; tc=cuando(P,"más")-.15; g=ss(t,tc-.1,tc+.4)
    def ov(c):
        cab(c,1,"ELECTRODO MÁS FINO",t); c.save(); c.translate(430-520*g*0,0); 
        c.save(); c.translate(-430*g-200*g,0); varil(c,0,1000,64,470,pop(t,.02)); c.restore(); varil(c,0,1000,34,470,pop(t,tc)); c.restore()
        p=skia.Path(); p.addRect(skia.Rect(190,1040,700,1062)); grad(c,p,1040,1062,(178,186,204),(110,118,138)); c.drawPath(p,PT((8,11,20),.9,stroke=4))
        if g<.5: pill(c,"DEMASIADO GORDO",440,1140,50,RED,WHITE,pop(t,.25))
        else: pill(c,"FINO",440,1140,62,GREEN,(10,30,18),pop(t,tc+.2))
        k=pop(t,max(.1,tb-.5)); q=lerp(.86,.30,ss(t,tb,tb+1.0)); c.save(); c.translate(860,800); c.scale(k,k); c.drawCircle(0,10,168,PT((0,0,0),.5,blur=16)); c.drawCircle(0,0,164,PT((246,247,250))); c.drawCircle(0,0,150,PT((24,30,48)))
        for i in range(28):
            f=i/27; a=math.radians(140+260*f); col=(64,214,120) if f<.45 else (255,200,60) if f<.7 else (255,60,50); c.drawLine(116*math.cos(a),116*math.sin(a),138*math.cos(a),138*math.sin(a),PT(col,1 if f<=q+.02 else .3,stroke=9))
        a=math.radians(140+260*q+1.5*math.sin(t*20)); c.drawLine(0,0,104*math.cos(a),104*math.sin(a),PT(ORANGE,1,stroke=12)); c.drawCircle(0,0,18,PT(WHITE)); f=F(56); c.drawString("A",-f.measureText("A")/2,104,f,PT(WHITE)); c.restore()
        if t>tb: pill(c,"MENOS AMPERIOS",780,1250,48,GREEN,(10,30,18),pop(t,tb+.1))
        termo(c,lerp(1.,.72,ss(t,tb,tb+1)),t)
    return BG2,ov
def ligero(t,P):
    kw=dict(vel=1.0,zoom=1.12+.02*t,cx=.5,cy=.62); im=CO.frame(clamp(t,0,3.9),**kw); ta=cuando(P,"avanza")-.1; tr=cuando(P,"arco")-.1
    def ov(c):
        cab(c,2,"NO TE PARES",t)
        if t>ta:
            for i in range(3):
                x=745+i*90+22*math.sin(t*9-i*.8); a=.45+.55*(.5+.5*math.sin(t*9-i*.8)); p=skia.Path(); p.moveTo(x-28,1235); p.lineTo(x+22,1285); p.lineTo(x-28,1335); c.drawPath(p,PT((6,9,18),a,stroke=34)); c.drawPath(p,PT(YEL,a,stroke=20))
            pill(c,"AVANZA LIGERO",420,1285,54,YEL,DARK,pop(t,ta))
        pill(c,"ARCO CORTO",W/2,1400,58,GREEN,(10,30,18),pop(t,tr)); termo(c,lerp(.72,.5,ss(t,ta,ta+1.2)),t)
    return im,ov
TRX=[-3.4,-1.7,0.,1.7,3.4]; TRO=[0,2,4,1,3]
def tramos(t,P):
    v=.80; u=clamp(t*v,0,3.95); kw=dict(zoom=1.0+.0*t,cx=.5,cy=.5); im=TR.frame(u,**kw); td=cuando(P,"enfríe")-.2
    def ov(c):
        cab(c,3,"A TRAMOS Y SALTEADOS",t)
        for j,i in enumerate(TRO):
            t0=(.12+.74*j)/v
            if t>t0: q=TR.punto(u,(TRX[i],-1.15,.07),**kw); 
            if t>t0: badge(c,j+1,clamp(q[0],205,985),clamp(q[1],560,1300),pop(t,t0+.1),44)
        pill(c,"DEJA ENFRIAR",W/2,1400,62,CY,DARK,pop(t,td)); termo(c,lerp(.5,.28,ss(t,.5,4)),t)
    return im,ov
def cobre(t,P):
    v=.68; u=clamp(t*v,0,3.95); kw=dict(zoom=1.04,cx=.5,cy=.6); im=CU.frame(u,**kw); tc=cuando(P,"cobre")-.1; tl=P["fr"][1]["t"]
    def ov(c):
        tx(c,"EL TRUCO",W/2,300,118,YEL,min(1,t/.12)); pill(c,"COBRE",700,1395,80,(255,160,95),DARK,pop(t,tc))
        if t>tl:
            hd=-1.3+.92*u-.4; 
            for i,dy in enumerate((470,620,770)):
                f=(t*1.1+i*.33)%1; a=(dy,1060+230*f+(dy-470)*-.10); al=math.sin(math.pi*f)*min(1,(t-tl)*3); p=skia.Path(); x,y=a; p.moveTo(x-30,y-16); p.lineTo(x,y+16); p.lineTo(x+30,y-16); c.drawPath(p,PT((6,9,18),al*.8,stroke=26)); c.drawPath(p,PT((255,120,50),al,stroke=14))
        termo(c,lerp(.28,.12,ss(t,tl,tl+1.5)),t)
    return im,ov
def arreglo(t,P):
    tb=cuando(P,"deja")-.1; tp=cuando(P,"ciérralo")-.1; dur=P["dur"]
    def ov(c):
        tx(c,"¿YA HAY AGUJERO?",W/2,320,92,WHITE,min(1,t/.12)); cx,cy=560,840; z=1+.015*t; c.save(); c.translate(cx,cy); c.scale(z,z); p=skia.Path(); p.addRoundRect(skia.Rect(-400,-360,400,380),30,30); c.drawPath(p,PT((0,0,0),.5,blur=18)); grad(c,p,-360,380,(150,158,176),(92,100,120)); c.drawPath(p,PT((8,11,20),.9,stroke=5))
        for i in range(26): y=-350+i*28; c.drawLine(-396,y,396,y+6,PT((255,255,255),.05,stroke=3))
        h=skia.Path(); n=80
        for i in range(n): a=i/n*2*math.pi; r=185*(1+.05*math.sin(3*a+1)+.03*math.sin(7*a)); (h.moveTo if i==0 else h.lineTo)(r*math.cos(a),r*math.sin(a))
        h.close(); cool=1-ss(t,tb,tb+1.0); c.drawPath(h,PT((60,44,44),.8,stroke=70,blur=16)); c.drawPath(h,PT((255,110,30),.85*cool,stroke=54,blur=14)); c.drawPath(h,PT((10,12,20))); c.drawPath(h,PT((150,150,156),1,stroke=16)); c.drawPath(h,PT((8,11,20),.8,stroke=4))
        S=[(162,i/12*2*math.pi) for i in range(12)]+[(100,(i+.5)/8*2*math.pi) for i in range(8)]+[(42,i/4*2*math.pi) for i in range(4)]+[(0,0)]; st=(dur-.45-tp)/len(S)
        for i,(r,a) in enumerate(S):
            x=t-tp-st*i
            if x<=0: continue
            k=min(1,x/.08); ho=math.exp(-x/.35); X,Y=r*math.cos(a-1.57),r*math.sin(a-1.57); R_=46*k; col=[int(lerp((186,188,196)[j],(255,190,90)[j],ho)) for j in range(3)]; c.drawCircle(X,Y,R_+16,PT((255,140,40),.6*ho,blur=14)); c.drawCircle(X,Y,R_,PT(tuple(col))); c.drawCircle(X,Y,R_,PT((40,44,58),.9,stroke=4)); c.drawCircle(X-10,Y-12,R_*.34,PT(WHITE,.35,blur=5))
        c.restore(); pill(c,"DEJA ENFRIAR",560,1290,58,CY,DARK,pop(t,tb)*(1-clamp((t-tp)/.15))); pill(c,"PUNTOS DEL BORDE AL CENTRO",560,1290,48,GREEN,(10,30,18),pop(t,tp+.05)); stamp(c,True,940,520,pop(t,dur-.5)*.85)
    return BG2,ov
def cierre(t,P):
    im=cv2.convertScaleAbs(CU.frame(clamp(2.0+.26*t,0,3.95),zoom=1.05+.02*t,cx=.5,cy=.55),alpha=.62); t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        tx(c,"CHAPA FINA",W/2,290,130,YEL,min(1,t/.12))
        for i,s in enumerate(("Electrodo fino, menos amperios","Avanza ligero, arco corto","Tramos cortos y salteados","Cobre por detrás")):
            q=eo((t-.10-.10*i)/.25); y=440+128*i; c.save(); c.translate(-700*(1-q),0); rr(c,70,y-52,1010,y+58,30,(0,0,0),.4); rr(c,70,y-56,1010,y+52,30,(246,247,250),.96); badge(c,i+1,132,y-2,1,42); c.drawString(s,196,y+17,F(50),PT(DARK)); c.restore()
        pill(c,"GUÁRDALO",250,1010,60,YEL,DARK,pop(t,.5)*(1+.03*math.sin(t*6)))
        if t>t2: pill(c,"¿A CUÁNTOS AMPERIOS? COMENTA",430,1340,40,DARK,WHITE,pop(t,t2+.1))
        if t>t3: pill(c,"Guía gratis en mi perfil",360,1435,46,ORANGE,DARK,pop(t,t3+.1))
        if t>.9: sticker(c,"asentir" if t<t2 else "senalar" if t>t3 else "encogerse",t,925,1475+560*(1-eo((t-.9)/.4)),.60,face=-1)
    return im,ov
M=Montaje(D,dict(hook=hook,porque=porque,fino=fino,ligero=ligero,tramos=tramos,cobre=cobre,arreglo=arreglo,cierre=cierre))
T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}
if __name__=="__main__":
    a=sys.argv[1]
    if a=="st": M.stills([int(x) for x in sys.argv[2].split(",")],col=6)
    elif a=="r": M.render(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif a=="tot": print(M.tot)
    elif a=="a":
        c=lambda i,w,n=0:T0[i]+cuando(Q[i],w,n); ev=[("whoosh_metal",q/30-.12,.40) for q in M.cortes]
        ev+=[("impacto_grave",1.38,.7),("golpe_metal_seco",c("hook","demasiado")-.1,.6),("ding_acierto",T0["porque"]+.4,.35),("golpe_metal_seco",T0["porque"]+Q["porque"]["fr"][1]["t"],.5),("impacto_grave",c("porque","cae")-.1,.7),("clic_contador",c("fino","más")-.1,.8),("ding_acierto",c("fino","baja")+.1,.45),("clic_contador",c("ligero","avanza")-.1,.7),("ding_acierto",c("ligero","arco")-.1,.4)]
        ev+=[("arco_encendido_zap",T0["tramos"]+(.12+.74*j)/.80,.35) for j in range(5)]+[("clic_contador",c("cobre","cobre")-.1,.8),("ding_acierto",T0["cobre"]+Q["cobre"]["fr"][1]["t"]+.1,.4)]
        tp=c("arreglo","ciérralo")-.1; st=(Q["arreglo"]["dur"]-.45-(tp-T0["arreglo"]))/25; ev+=[("clic_contador",tp+st*i,.45) for i in range(0,25,2)]+[("ding_acierto",T0["cierre"]-.5,.5)]+[("clic_contador",T0["cierre"]+.10+.1*i,.5) for i in range(4)]
        g=[("arco_soldadura_loop",0,1.62,.24),("arco_soldadura_loop",T0["ligero"],T0["tramos"],.22),("arco_soldadura_loop",T0["cobre"],T0["arreglo"],.18)]+[("arco_soldadura_loop",T0["tramos"]+(.12+.74*j)/.80,T0["tramos"]+(.68+.74*j)/.80,.22) for j in range(5)]; sonido(D,ev,M.tot,g)
