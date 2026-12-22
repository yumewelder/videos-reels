import sys; sys.path.insert(0,"/home/claude/video/hib"); from hib_lib import *
D="/home/claude/video/hib/toca"; CO=Clip("t_contam"); CL=Clip("t_colores"); CT=Clip("t_corte"); AP=Clip("t_aporte")
BG1=desenfoque(CT.frame(1.)); BG2=desenfoque(CL.frame(2.4),.36)
def grad(c,l,t,r,b,cols,pos,vert=True,clip=None):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(l,t),skia.Point(l,b) if vert else skia.Point(r,t)],[skia.Color(*x) for x in cols],pos)); c.drawPath(clip,p) if clip else c.drawRect(skia.Rect(l,t,r,b),p)
MET=([(46,50,60),(150,156,168),(226,230,236),(120,126,138),(38,42,52)],[0,.22,.38,.7,1])
def tung(c,xt,y,r,xe,cono,romo=6,marcas=None,k=1.,seed=0):
    """tungsteno horizontal: punta en xt (derecha), cuerpo hasta xe (izquierda)"""
    b=skia.Path(); b.moveTo(xe,y-r); b.lineTo(xt-cono,y-r); b.lineTo(xt,y-romo); b.lineTo(xt,y+romo); b.lineTo(xt-cono,y+r); b.lineTo(xe,y+r); b.close(); c.drawPath(b,PT((0,0,0),.5,blur=14)); grad(c,xe,y-r,xt,y+r,*MET,clip=b)
    c.save(); c.clipPath(b,True)
    if marcas=="largo":
        for i in range(23):
            q=-1+2*(i+.5)/23; x1=xt-cono+cono*k; f=1-k; c.drawLine(xt-cono,y+q*r,x1,y+q*(r*f+romo*k),PT((20,24,34) if i%2 else (245,247,250),.55,stroke=2.4))
    if marcas=="circulo":
        for i in range(int(17*k)):
            x=xt-cono+cono*(i+.5)/17; h=r*(1-(i+.5)/17)+romo; e=skia.Path(); e.addArc(skia.Rect(x-h*.30,y-h,x+h*.30,y+h),-90,180); c.drawPath(e,PT((20,24,34) if i%2 else (245,247,250),.75,stroke=4))
    c.restore(); c.drawPath(b,PT((8,11,20),.9,stroke=4))
def hook(t,P):
    ta=cuando(P,"para"); u=.72+.62*t if t<1.1 else 1.40+(t-1.1)*.42; z=1.18+.10*eo(t/4); sh=9*math.exp(-abs(t-.75)*9)*math.sin(t*90)*(t>.70); im=CO.frame(u,zoom=z+.16*ss(t,ta-.05,ta+.12),cx=.42+sh/1080,cy=.62,espejo=True)
    if t>ta: im=cv2.convertScaleAbs(im,alpha=1-.22*ss(t,ta,ta+.2))
    def ov(c):
        k=.86+.14*back((t+.10)/.25); c.save(); c.translate(W/2,255); c.scale(k,k); tx(c,"¿HAS TOCADO EL BAÑO",0,-30,84,WHITE); tx(c,"CON EL TUNGSTENO?",0,68,96,YEL); c.restore()
        if t>ta: slam(c,"PARA",t,ta,830,RED,300,9); 
        if t>ta+.35: sticker(c,"alto",t,215,1440+600*(1-eo((t-ta-.35)/.3)),.95,mask=0)
    return im,ov
def punta(t,P):
    tb=cuando(P,"arco")-.45
    if t<tb: kw=dict(vel=1,zoom=1.5+.16*t,cx=.60,cy=.42); u=3.15+.32*t; im=CO.frame(u,**kw)
    else: x=t-tb; kw=dict(vel=1,zoom=1.75-.10*x,cx=.46,cy=.66); u=1.72+.46*x; im=CO.frame(u,**kw)
    def ov(c):
        if t<tb:
            a=CO.arco(u,**kw); 
            j=CO.J[min(int(u*30),119)]["arcs"]["T"]; q=CO.punto(u,(j[0],0,j[2]+.62),**kw); T_=cuando(P,"pegado"); arrow(c,800,1330,q[0]+120,q[1]-150,(t-T_+.35)/.3,YEL); pill(c,"METAL PEGADO",760,1370,66,YEL,DARK,pop(t,T_-.38))
        else: slam(c,"EL ARCO BAILA",t,tb+.45,520,YEL,130,9)
    return im,ov
def pelicula():
    w,h=960,820; rg=np.random.default_rng(4); Y,X=np.mgrid[0:h,0:w].astype(np.float32); yc=h*.52+6*np.sin(X/140); u=(Y-yc)/118; b=np.clip(1-u**2,0,1)**.55; im=52+64*b+7*b*np.sin((X+38*u**2)/13); n=cv2.GaussianBlur(rg.normal(size=(h,w)).astype(np.float32),(0,0),1.1); im+=n/n.std()*3.6; n=cv2.GaussianBlur(rg.normal(size=(h,w)).astype(np.float32),(0,0),40); im+=n/n.std()*3
    d=np.hypot((X-600)*1.0,(Y-h*.50)*1.25); th=np.arctan2(Y-h*.5,X-600); r=17+4*np.sin(th*3+1)+2.5*np.sin(th*5); im=im+(250-im)*np.clip((r-d)/2.2+.5,0,1)
    d=np.hypot(X-634,Y-h*.545); im=im+(235-im)*np.clip((5-d)/2+.5,0,1); im=np.clip(im,0,255).astype(np.uint8); im=cv2.merge([cv2.convertScaleAbs(im,alpha=1.06),im,cv2.convertScaleAbs(im,alpha=.93)])
    for i in range(6): cv2.line(im,(70+i*24,70),(70+i*24,235),(150-i*8,)*3,max(1,5-i),cv2.LINE_AA)
    cv2.putText(im,"TIG-07",(690,120),cv2.FONT_HERSHEY_DUPLEX,1.7,(205,205,200),4,cv2.LINE_AA); cv2.putText(im,"A",(60,h-60),cv2.FONT_HERSHEY_DUPLEX,1.7,(205,205,200),4,cv2.LINE_AA); cv2.putText(im,"B",(w-100,h-60),cv2.FONT_HERSHEY_DUPLEX,1.7,(205,205,200),4,cv2.LINE_AA)
    return skia.Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGBA))
PEL=pelicula()
def dentro(t,P):
    tr=P["fr"][1]["t"]-.05; kr=eo((t-tr)/.4)
    if t<tr: im=CL.frame(1.75+.30*t,zoom=1.25+.03*t,cx=.5,cy=.52)
    else: im=BG1
    def ov(c):
        if t<tr:
            w=cuando(P,"dentro"); k=pop(t,cuando(P,"trocito")-.1); x,y=600,985; slam(c,"¿Y DENTRO?",t,.12,330,YEL,140,9)
            if k>0:
                c.save(); c.translate(x,y); c.scale(k,k); q=1+.05*math.sin(t*7)
                for w_,cl in((20,(6,9,18)),(11,YEL)): c.drawCircle(0,0,120*q,PT(cl,1,stroke=w_))
                tx(c,"?",0,52,150,WHITE); c.restore()
        else:
            x=t-tr; z=.92+.08*kr+.012*x; c.save(); c.translate(W/2,860+40*(1-kr)); c.scale(z,z); rr(c,-500,-450,500,450,30,(0,0,0),.6); rr(c,-500,-460,500,440,30,(214,228,240)); c.drawImage(PEL,-480,-430)
            sw=(x*.9)%2.6; c.save(); c.clipRect(skia.Rect(-480,-430,480,390)); c.drawRect(skia.Rect(-600+sw*900,-430,-560+sw*900,390),PT((190,225,255),.16,blur=24)); c.restore()
            tp=cuando(P,"punto")-.15; k=eo((t-tp)/.3)
            if k>0:
                r=78*(1+.05*math.sin(t*8))+120*(1-k)
                for w_,cl in((18,(6,9,18)),(10,RED)): c.drawCircle(124,-22,r,PT(cl,k,stroke=w_))
            c.restore(); tx(c,"RADIOGRAFÍA",W/2,330,110,WHITE,kr); 
            if t>tp+.1: pill(c,"TUNGSTENO",664,1105,62,RED,WHITE,pop(t,tp+.1))
    return im,ov
def cab(c,n,s,t,t0=.05,col=WHITE):
    k=pop(t,t0); f=F(92); s_=min(1,760/f.measureText(s)); badge(c,n,150,300,k,72); tx(c,s,250,333,92*s_,col,min(1,k),al="l")
def fix1(t,P):
    tc=cuando(P,"corta")+.12
    def ov(c):
        cab(c,1,"CORTA LA PUNTA",t); y=880; X=820; q=max(0,t-tc); r=112; z=1+.03*t; c.save(); c.translate(540,y); c.scale(z,z); c.translate(-540,-y)
        cut=600; fall=q>0
        def bola(cc):
            cc.save(); g=skia.Path(); 
            for i in range(60):
                a=i/60*2*math.pi; R=128*(1+.06*math.sin(a*3+1)+.04*math.sin(a*5)); (g.moveTo if i==0 else g.lineTo)(X+10+R*1.05*math.cos(a),y+R*math.sin(a))
            g.close(); cc.drawPath(g,PT((0,0,0),.5,blur=14)); p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(X-30,y-55),190,[skia.Color(150,142,138),skia.Color(84,78,78),skia.Color(34,32,38)],[0,.45,1])); cc.drawPath(g,p); cc.drawPath(g,PT((8,11,20),.9,stroke=4)); cc.restore()
        if not fall: tung(c,X,y,r,-200,300,40); bola(c)
        else:
            c.save(); c.clipRect(skia.Rect(-300,0,cut,1920)); tung(c,X,y,r,-200,300,40); c.restore(); e=skia.Path(); e.addOval(skia.Rect(cut-26,y-86,cut+26,y+86)); c.drawPath(e,PT((176,182,194))); c.drawPath(e,PT((8,11,20),.9,stroke=4))
            c.save(); c.translate(150*q,1500*q*q-120*q); c.rotate(70*q,X,y); c.clipRect(skia.Rect(cut,0,1500,1920)); tung(c,X,y,r,-200,300,40); bola(c); c.restore()
        # disco de corte
        yd=lerp(330,y+40,ss(t,tc-.45,tc)) if t<tc else lerp(y+40,300,ss(t,tc+.15,tc+.6)); c.restore(); xd=540+(cut-540)*z; a=ss(t,tc-.55,tc-.35)*(1-ss(t,tc+.22,tc+.40))
        if a>0:
            for w_,cl in((30,(8,11,20)),(20,(92,72,58)),(6,(170,140,110))): c.drawLine(xd,yd-330,xd,yd+80,PT(cl,a,stroke=w_))
            if tc-.18<t<tc+.12: chispas(c,xd,y,t,70,-math.pi/2,1.2,1000)
        if t<tc-.05: pill(c,"PARTE SUCIA",800,1160,58,RED,WHITE,pop(t,.35)); arrow(c,800,1115,826,1022,(t-.45)/.25,RED)
        elif q>.35: pill(c,"METAL LIMPIO",560,1160,62,GREEN,(10,30,18),pop(t,tc+.35))
    return BG1,ov
def fix2(t,P):
    t1=cuando(P,"largo")-.35; t2=cuando(P,"nunca")-.05; t3=P["fr"][1]["t"]
    def ov(c):
        cab(c,2,"AFILA A LO LARGO",t)
        for i,(y,m,a0,ok) in enumerate(((680,"largo",t1-.25,True),(1105,"circulo",t2,False))):
            k=pop(t,.10+.12*i); 
            if k<=.01: continue
            c.save(); c.translate(540,y); c.scale(k,k); c.translate(-540,-y); rr(c,60,y-190,1020,y+190,36,(0,0,0),.5); rr(c,60,y-198,1020,y+182,36,(24,30,48)); rr(c,60,y-198,1020,y+182,36,(GREEN if ok else RED) if t>a0+.35 else (90,100,125),1,7); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(66,y-192,1014,y+176),30,30),True); q=clamp((t-a0)/.55); tung(c,700,y-8,88,-50,430,7,m,q)
            # arco resultante
            if q>.6:
                xb=0 if ok else 70*math.sin(t*9)+45*math.sin(t*23); e=skia.Path(); e.moveTo(703,y-14); e.lineTo(880,y-8+xb-72*(1 if ok else .8)); e.quadTo(905,y-8+xb,880,y-8+xb+72*(1 if ok else .8)); e.lineTo(703,y-2); e.close(); al=clamp((q-.6)/.3)*(.9+.1*math.sin(t*40)); c.drawPath(e,PT((90,160,255),.55*al,blur=26)); c.drawPath(e,PT((205,228,255),.92*al,blur=7)); rr(c,893,y-150,960,y+134,8,(120,128,146)); c.drawOval(skia.Rect(872,y-8+xb-70,912,y-8+xb+70),PT((255,170,70),al,blur=4))
            c.restore(); c.restore()
            if t>a0+.4: stamp(c,ok,985,y-180,pop(t,a0+.4)*.62)
            pill(c,"A LO LARGO: arco recto" if ok else "EN CÍRCULO: arco que baila",540,y+185,40,DARK,WHITE,pop(t,a0+.2))
        if t>t3: pill(c,"MUELA SOLO PARA TUNGSTENO",540,1410,50,YEL,DARK,pop(t,t3+.25))
    return BG2,ov
def fix3(t,P):
    ts=cuando(P,"radial")-.55; g=ss(t,ts,ts+1.1)
    def ov(c):
        yb=960; dep=lerp(-10,170,g); R_=300; xd=640; yd=yb-150-R_+dep if t<ts+1.5 else yb-150-R_+dep-900*ss(t,ts+1.5,ts+1.95)
        cc=skia.Path(); cc.addCircle(xd,yb-150-R_+dep,R_+3); pl=skia.Path(); pl.addRect(skia.Rect(0,yb,1080,yb+300)); pl=skia.Op(pl,cc,skia.PathOp.kDifference_PathOp); grad(c,0,yb,1080,yb+300,[(104,112,128),(58,64,80)],[0,1],clip=pl);
        b=skia.Path(); b.moveTo(-20,yb+110)
        for x in range(-20,1101,6): b.lineTo(x,yb-118-13*abs(math.sin(x/34)))
        b.lineTo(1100,yb+110)
        for x in range(1100,-21,-20): b.lineTo(x,yb+104+10*math.sin(x/60))
        b.close(); b2=skia.Op(b,cc,skia.PathOp.kDifference_PathOp); grad(c,0,yb-130,1080,yb+115,[(232,206,150),(176,150,110),(120,116,122)],[0,.45,1],clip=b2); c.drawPath(b2,PT((8,11,20),.85,stroke=5))
        xi,yi=640,yb-18; vis=yb-150+dep<yi-8
        if vis: c.drawOval(skia.Rect(xi-26,yi-18,xi+26,yi+18),PT((255,255,255))); c.drawOval(skia.Rect(xi-26,yi-18,xi+26,yi+18),PT((8,11,20),1,stroke=4)); r=62*(1+.06*math.sin(t*8)); c.drawCircle(xi,yi,r,PT(RED,1,stroke=8)); pill(c,"TUNGSTENO ATRAPADO",430,yb+190,46,RED,WHITE,pop(t,.2))
        a=ss(t,ts-.45,ts-.1)
        if a>0:
            y0=yd-600*(1-a); c.save(); c.translate(xd,y0); c.drawCircle(0,8,R_,PT((0,0,0),.5,blur=16)); c.drawCircle(0,0,R_,PT((70,58,52))); c.save(); c.rotate(t*1500%360)
            for i in range(40): c.rotate(9); c.drawLine(0,-R_+4,14,-R_+60,PT((120,98,80) if i%2 else (48,40,38),1,stroke=11))
            for i in range(3): c.rotate(120); c.drawCircle(0,-150,22,PT((40,34,34)))
            c.restore(); c.drawCircle(0,0,R_,PT((8,11,20),.9,stroke=6)); c.drawCircle(0,0,112,PT((178,184,196))); c.drawCircle(0,0,112,PT((8,11,20),.9,stroke=5)); c.drawCircle(0,0,46,PT((96,102,116))); c.restore()
            if 0<g<1 or ts<t<ts+1.35: chispas(c,xd+40,yb-150+dep-14,t,110,-.55,.42,1250)
        if t>ts+1.5: stamp(c,True,850,yb-260,pop(t,ts+1.5)*1.1); pill(c,"LIMPIO",560,yb+190,60,GREEN,(10,30,18),pop(t,ts+1.55))
        cab(c,3,"SANEA EL CORDÓN",t)
    return BG1,ov
def evitar(t,P):
    tm=P["fr"][1]["t"]; kw=dict(vel=.55,zoom=lerp(1.45,1.95,ss(t,tm-.3,tm+.5)),cx=.50,cy=lerp(.60,.68,ss(t,tm-.3,tm+.5)),espejo=False); im=CT.frame(t,**kw)
    if t<tm-.1: kw=dict(vel=1,zoom=1.12+.03*t,cx=.5,cy=.6); im=AP.frame(t+.2,**kw)
    def ov(c):
        tx(c,"PARA QUE NO TE PASE",W/2,310,84,YEL,min(1,t/.15))
        if t<tm-.1: pill(c,"APOYA LA MANO",W/2,1330,76,ORANGE,DARK,pop(t,cuando(P,"apoya")-.1))
        else:
            td=cuando(P,"dos")-.2; j=CT.J[min(int(t*.55*30),119)]["arcs"]["T"]; a=CT.punto(t,(j[0]+.0,0,.42),**kw); b=CT.punto(t,(j[0],-.25,.07),**kw); k=eo((t-td)/.3); x=a[0]+118
            if k>0:
                for w_,cl in((18,(6,9,18)),(10,GREEN)):
                    q=PT(cl,1,stroke=w_); m=(a[1]+b[1])/2; y0,y1=m+(a[1]-m)*k,m+(b[1]-m)*k; c.drawLine(x,y0,x,y1,q); c.drawLine(x-34,y0,x+34,y0,q); c.drawLine(x-34,y1,x+34,y1,q)
                pill(c,"2–3 mm",min(890,x+178),(a[1]+b[1])/2,56,GREEN,(10,30,18),pop(t,td+.05))
    return im,ov
def cierre(t,P):
    L=("Para y corta el arco","Quita la punta sucia","Afila a lo largo","Sanea el cordón")
    def ov(c):
        k=eo(t/.3); c.save(); c.translate(0,70*(1-k)); rr(c,60,330,1020,1130,44,(0,0,0),.5*k); rr(c,60,320,1020,1120,44,(246,247,250),k); rr(c,60,320,1020,480,44,ORANGE,k); c.drawRect(skia.Rect(60,430,1020,480),PT(ORANGE,k)); f=F(66); s="SI TOCAS EL BAÑO"; c.drawString(s,540-f.measureText(s)/2,424,f,PT(DARK,k))
        for i,s in enumerate(L):
            y=580+148*i; q=eo((t-.12-.10*i)/.25)
            if i%2==0: c.drawRect(skia.Rect(60,y-72,1020,y+74),PT((228,231,239),k))
            badge(c,i+1,150,y,q,46); c.drawString(s,232-40*(1-q),y+23,F(64),PT(DARK,q))
        c.restore(); pill(c,"GUÁRDALO",270,1215,62,YEL,DARK,pop(t,.45)*(1+.03*math.sin(t*6))); t2=P["fr"][1]["t"]; t3=P["fr"][2]["t"]
        if t>t2: pill(c,"¿CUÁNTAS VECES AL DÍA? COMENTA",430,1330,38,DARK,WHITE,pop(t,t2+.1))
        if t>t3: pill(c,"Guía gratis en mi perfil",350,1425,46,ORANGE,DARK,pop(t,t3+.1))
        if t>.9: sticker(c,"explicar" if t<t2 else "senalar" if t>t3 else "encogerse",t,925,1475+560*(1-eo((t-.9)/.4)),.58,face=-1)
    return BG2,ov
M=Montaje(D,dict(hook=hook,punta=punta,dentro=dentro,fix1=fix1,fix2=fix2,fix3=fix3,evitar=evitar,cierre=cierre))
T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}
M.cortes+=[round((T0["punta"]+cuando(Q["punta"],"arco")-.45)*30),round((T0["dentro"]+Q["dentro"]["fr"][1]["t"]-.05)*30),round((T0["evitar"]+Q["evitar"]["fr"][1]["t"]-.1)*30)]
if __name__=="__main__":
    a=sys.argv[1]
    if a=="st": M.stills([int(x) for x in sys.argv[2].split(",")],col=6)
    elif a=="r": M.render(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif a=="tot": print(M.tot)
    elif a=="a":
        c=lambda i,w,n=0:T0[i]+cuando(Q[i],w,n); ev=[("whoosh_metal",q/30-.12,.40) for q in M.cortes]
        ev+=[("arco_encendido_zap",.62,.6),("impacto_grave",c("hook","para"),.8),("golpe_metal_seco",c("punta","pegado")-.38,.5),("clic_contador",c("dentro","trocito")-.1,.7),("ding_acierto",c("dentro","punto")-.1,.35),("golpe_metal_seco",c("dentro","punto")-.15,.5),("radial_corte",c("fix1","corta")-.10,.40,.5),("chapa_cae_clang",c("fix1","corta")+.55,.45),("ding_acierto",T0["fix2"]+cuando(Q["fix2"],"largo")+.05,.45),("golpe_metal_seco",c("fix2","nunca")+.35,.6),("clic_contador",T0["fix2"]+Q["fix2"]["fr"][1]["t"]+.25,.7),("radial_corte",c("fix3","radial")-.55,.38,1.4),("ding_acierto",c("fix3","radial")+.95,.5),("clic_contador",c("evitar","apoya")-.1,.7),("clic_contador",c("evitar","dos")-.15,.8),("ding_acierto",T0["cierre"]+.45,.35)]+[("clic_contador",T0["cierre"]+.12+.1*i,.5) for i in range(4)]
        g=[("gas_siseo_loop",0,T0["punta"]+4.2,.10),("arco_soldadura_loop",.0,.70,.16),("arco_soldadura_loop",1.1,c("hook","para"),.22),("arco_soldadura_loop",T0["punta"]+cuando(Q["punta"],"arco")-.45,T0["dentro"],.26),("gas_siseo_loop",T0["evitar"],T0["cierre"],.12)]; sonido(D,ev,M.tot,g)
