import sys; sys.path.insert(0,"/home/claude/video/hib"); from hib_lib import *; from extra2d import velo
D="/home/claude/video/hib/pasadas2"; CP=Clip("p_pasadas"); CE=Clip("e_escoria"); CG=Clip("x_corte_abombado"); CR=Clip("d_grieta")
KW=dict(cx=.5,cy=.55)
def cont(c,n,k,x=880,y=560,tot=None):
    """contador de pasadas"""
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,10,128,PT((0,0,0),.5,blur=16)); c.drawCircle(0,0,124,PT((18,24,42))); c.drawCircle(0,0,124,PT(ORANGE,1,stroke=12)); f=F(170); s=str(n); c.drawString(s,-f.measureText(s)/2,60,f,PT(WHITE)); c.restore()
def barra(c,n,act,t,y=330):
    """cinco casillas que se encienden"""
    for i in range(5):
        x=W/2+(i-2)*150; on=i<n; a=i in act; r=1+.06*math.sin(t*8)*a; c.save(); c.translate(x,y); c.scale(r,r); rr(c,-62,-50,62,58,22,(0,0,0),.5); rr(c,-62,-56,62,52,22,ORANGE if a else (74,84,112) if on else (30,37,58)); f=F(72); s=str(i+1); c.drawString(s,-f.measureText(s)/2,24,f,PT(DARK if a else WHITE,1 if on else .45)); c.restore()
def hook(t,P):
    u=clamp(.06+t*.80,0,3.93); z=1.10+.05*math.sin(t*1.3); im=CP.frame(u,zoom=z,**KW)
    def ov(c):
        k=.9+.1*back((t+.1)/.25); c.save(); c.translate(W/2,250); c.scale(k,k); tx(c,"CUENTA LAS",0,0,104,WHITE); tx(c,"PASADAS",0,120,140,YEL); c.restore()
        tc=cuando(P,"cuenta")-.1; pill(c,"CUÁNTAS SON, AL FINAL",W/2,1380,70,WHITE,DARK,pop(t,P["fr"][1]["t"]))
    return im,ov
def opciones(t,P):
    im=cv2.addWeighted(CP.frame(3.95,zoom=1.16+.05*t,**KW),.30,desenfoque(CP.frame(3.95),.5),.7,0)
    ts=[cuando(P,"una")-.08,cuando(P,"tres")-.08,cuando(P,"cinco")-.08]; tq=ts[2]+.55
    def ov(c):
        tx(c,"¿CUÁNTAS LLEVAS?",W/2,330,94,YEL,min(1,t/.12))
        for i,(s,x) in enumerate((("1",210),("3",540),("5",870))):
            k=pop(t,ts[i]); 
            if k<=.01: continue
            y=760+10*math.sin(t*4+i*2); c.save(); c.translate(x,y); c.scale(k,k); rr(c,-140,-150,140,170,46,(0,0,0),.5); rr(c,-140,-160,140,160,46,(246,247,250)); rr(c,-140,-160,140,160,46,ORANGE,1,12); f=F(250); c.drawString(s,-f.measureText(s)/2,90,f,PT(DARK)); c.restore()
        if t>tq:
            x=t-tq; n=3-int(x/.42); fr=(x/.42)%1
            if n>0: c.save(); c.translate(W/2,1180); c.scale(1.25-.25*eo(fr*3),1.25-.25*eo(fr*3)); c.drawCircle(0,0,112,PT((18,24,42),.9)); p=skia.Path(); p.addArc(skia.Rect(-112,-112,112,112),-90,360*(1-fr)); c.drawPath(p,PT(ORANGE,1,stroke=16)); f=F(150); s=str(n); c.drawString(s,-f.measureText(s)/2,53,f,PT(WHITE)); c.restore()
    return im,ov
def pas(t,a,b,d): return lerp(a,b,clamp(t/d))
def raiz(t,P):
    t2=-1.; x=t; u=.02+.745*ss(x,.1,2.6); im=CP.frame(u,zoom=1.35+.03*x,cx=.52,cy=.63)
    def ov(c):
        velo(c,0,520,200); tx(c,"PRIMERO, EL FONDO",W/2,320,104,WHITE,min(1,t/.1)); pill(c,"RAÍZ",W/2,470,96,ORANGE,DARK,pop(t,cuando(P,"raíz")-.35))
    return im,ov
def relleno(t,P):
    u=.82+2.15*ss(t,.1,P["dur"]-.25)*.98; im=CP.frame(u,zoom=1.30-.02*t,cx=.52,cy=.60)
    def ov(c):
        velo(c,0,520,200); tx(c,"NO PIERDAS LA CUENTA" if t>cuando(P,"pierdas")-.4 else "CAPA A CAPA",W/2,320,78 if t>cuando(P,"pierdas")-.4 else 120,YEL if t>cuando(P,"pierdas")-.4 else WHITE,min(1,t/.1)); pill(c,"RELLENO",W/2,470,96,ORANGE,DARK,pop(t,cuando(P,"relleno")-.1))
    return im,ov
def peinado(t,P):
    u=2.98+.95*ss(t,.05,2.2); im=CP.frame(u,zoom=1.26+.06*t,cx=.52,cy=.52)
    def ov(c): velo(c,0,520,200); tx(c,"LA QUE SE VE",W/2,320,124,WHITE,min(1,t/.1)); pill(c,"PEINADO",W/2,470,96,ORANGE,DARK,pop(t,cuando(P,"peinado")-.1))
    return im,ov
BG=desenfoque(CP.frame(2.),.40)
def sol(t,P):
    im=CP.frame(3.95,zoom=1.12+.03*t,**KW); q=[cuando(P,"una")-.1,cuando(P,"tres")-.1,cuando(P,"peinado")-.1]
    def ov(c):
        velo(c,0,620,220); slam(c,"¡CINCO!",t,.05,330,YEL,190,9)
        n=0 if t<q[0] else 1 if t<q[1] else 4 if t<q[2] else 5; a=[0] if n==1 else [1,2,3] if n==4 else [4] if n==5 else []; barra(c,n,a,t,520)
        n and pill(c,"RAÍZ" if n==1 else "RELLENO" if n==4 else "PEINADO",W/2,680,84,ORANGE,DARK,1.)
    return im,ov
def porque(t,P):
    tl=cuando(P,"lados")-.2; th=cuando(P,"huecos")-.15; tm=P["fr"][1]["t"]-.1; q=ss(t,.35,1.7)
    def ov(c):
        tx(c,"¿Y DE UNA VEZ?",W/2,340,108,YEL,min(1,t/.12)); z=1+.012*t; c.save(); c.translate(W/2,900); c.scale(z,z); c.translate(-W/2,-900)
        y0,y1=700,1120; gt,gb=300,46; sh=lambda pts:(lambda p:(p.addPoly([skia.Point(*a) for a in pts],True),p)[1])(skia.Path())
        for sg in(-1,1):
            p=sh([(540+sg*gt,y0),(540+sg*560,y0),(540+sg*560,y1),(540+sg*gb,y1)]); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[skia.Color(142,150,168),skia.Color(84,92,112)]))); c.drawPath(p,PT((8,11,20),.9,stroke=6))
        g=sh([(540-gt,y0),(540+gt,y0),(540+gb,y1),(540-gb,y1)]); hot=1-ss(t,1.9,3.4); yl=lerp(y1+40,y0-46,q); m=skia.Path(); m.moveTo(540-gt-30,yl+ (46 if q>.95 else 14)); m.quadTo(540,yl-50*q+10*math.sin(t*6)*hot,540+gt+30,yl+(46 if q>.95 else 14)); m.lineTo(540+gt+30,y1+30); m.lineTo(540-gt-30,y1+30); m.close()
        full=skia.Path(); full.addPath(g); cap=skia.Path(); cap.addOval(skia.Rect(540-gt-20,y0-52,540+gt+20,y0+52)); full=skia.Op(full,cap,skia.PathOp.kUnion_PathOp); full=skia.Op(full,m,skia.PathOp.kIntersect_PathOp)
        mix=lambda a,b:skia.Color(*[int(a[i]*hot+b[i]*(1-hot)) for i in range(3)])
        if hot>.05: c.drawPath(full,PT((255,120,30),.55*hot,blur=34))
        c.drawPath(full,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0-60),skia.Point(0,y1)],[mix((255,236,170),(206,206,204)),mix((255,130,30),(150,152,158))]))); c.drawPath(full,PT((8,11,20),.9,stroke=6))
        kl=eo((t-tl)/.3)
        if kl>0:
            for sg in(-1,1):
                a=(540+sg*(gt-22),y0+30); b=(540+sg*(gb+26),y1-44); L=skia.Path(); L.moveTo(*a); n=9
                for i in range(1,n+1): f=i/n*kl; L.lineTo(lerp(a[0],b[0],f)+sg*(7 if i%2 else -7),lerp(a[1],b[1],f))
                c.drawPath(L,PT((10,8,12),1,stroke=17)); c.drawPath(L,PT(RED,.95,stroke=7))
        for i,(x,y,r) in enumerate(((500,930,26),(590,1010,20),(548,820,30),(520,1070,15),(610,860,17))):
            k=pop(t,th+.09*i)
            if k>.01: c.drawCircle(x,y,r*k,PT((14,12,18))); c.drawCircle(x,y,(r+7)*k,PT(RED,.9,stroke=5))
        c.restore(); pill(c,"LADOS SIN FUNDIR",W/2,1240,62,RED,WHITE,pop(t,tl+.1)); pill(c,"HUECOS",W/2,1350,62,RED,WHITE,pop(t,th+.1)); stamp(c,False,930,640,pop(t,th+.4)*.85)
    return BG,ov
def escoria(t,P):
    im=CE.frame(clamp(.40+.70*t,0,3.95),zoom=1.10+.02*t,cx=.5,cy=.6); t2=P["fr"][1]["t"]
    def ov(c):
        pill(c,"PICA",262,350,82,YEL,DARK,pop(t,cuando(P,"pica")-.1)); pill(c,"CEPILLA",700,350,82,YEL,DARK,pop(t,cuando(P,"cepilla")-.1))
        if t>t2: pill(c,"o la escoria se queda dentro",W/2,500,54,RED,WHITE,pop(t,t2+.1))
    return im,ov
def depende(t,P):
    tg=cuando(P,"gruesa")-.3; q=ss(t,tg-.2,tg+1.3)
    def ov(c):
        tx(c,"NO HAY UN",W/2,300,96,WHITE,min(1,t/.12)); tx(c,"NÚMERO FIJO",W/2,410,110,YEL,min(1,t/.12))
        for j,(x,hh,n,t0) in enumerate(((205,150,1,.25),(535,320,3,tg),(870,560,6,tg+.55))):
            k=pop(t,t0)
            if k<=.01: continue
            yb=1170; yt=yb-hh; w=150; c.save(); c.translate(x,yb); c.scale(k,k); c.translate(-x,-yb); c.drawRect(skia.Rect(x-w-3,yt,x+w+3,yb),PT((104,112,132))); gp=11; tp=gp+hh*.24; V=skia.Path(); V.addPoly([skia.Point(x-tp,yt),skia.Point(x+tp,yt),skia.Point(x+gp,yb),skia.Point(x-gp,yb)],True); c.drawPath(V,PT((12,16,30)))
            lay=dict([(1,[1]),(3,[1,1,1]),(6,[1,1,2,2])])[n]; c.save(); c.clipPath(V,True); y=yb; hL=hh/len(lay); idx=0
            for a,m in enumerate(lay):
                for b in range(m):
                    kk=clamp((t-t0-.25-.13*idx)/.18); idx+=1
                    if kk<=0: continue
                    hwid=gp+(tp-gp)*(a+1)/len(lay); xc=x if m==1 else x+(-1 if b==0 else 1)*hwid*.5; ho=1-clamp((t-t0-.25-.13*idx)/.7); col=[int(lerp((196,198,204)[i]-(a%2)*30,(255,150,50)[i],ho)) for i in range(3)]; e=skia.Path(); e.addOval(skia.Rect(xc-hwid*(1.25 if m==1 else .75),y-hL*1.10,xc+hwid*(1.25 if m==1 else .75),y+hL*.55)); c.drawPath(e,PT(tuple(col),kk)); c.drawPath(e,PT((30,34,46),.8*kk,stroke=4))
                y-=hL
            c.restore(); c.drawRect(skia.Rect(x-w-3,yt,x+w+3,yb),PT((8,11,20),.9,stroke=5)); c.restore(); pill(c,str(n)+(" PASADA" if n==1 else " PASADAS"),x,1250,42,ORANGE,DARK,pop(t,t0+.35))
        tx(c,"Ejemplos orientativos",W/2,1370,40,(200,208,225),.9*clamp((t-.6)/.3),k="semi" if False else "black")
    return BG,ov
def cierre(t,P):
    t2=P["fr"][1]["t"]; im=CP.frame(3.95,zoom=1.10+.022*t,cx=.5,cy=.55)
    def ov(c):
        tx(c,"¿LO HABÍAS",W/2,270,104,WHITE); tx(c,"ACERTADO?",W/2,390,124,YEL)
        for i,(s,ok) in enumerate((("1",0),("3",0),("5",1))):
            k=pop(t,.25+.12*i); x=300+240*i; c.save(); c.translate(x,540); c.scale(k,k); rr(c,-80,-70,80,76,26,GREEN if ok else (60,68,92)); f=F(110); c.drawString(s,-f.measureText(s)/2,42,f,PT(DARK if ok else WHITE,1 if ok else .6)); c.restore()
        pill(c,"COMENTA TU RESPUESTA",430,1320,52,DARK,WHITE,pop(t,.7))
        if t>t2: pill(c,"Guía gratis en mi perfil",380,1430,50,ORANGE,DARK,pop(t,t2+.1))
        if t>.5: sticker(c,"celebrar" if t<t2 else "senalar",t,915,1475+560*(1-eo((t-.5)/.4)),.62,face=-1)
    return im,ov
M=Montaje(D,dict(hook=hook,opciones=opciones,sol=sol,raiz=raiz,relleno=relleno,peinado=peinado,porque=porque,escoria=escoria,depende=depende,cierre=cierre))
T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}
M.cortes=[q for q in M.cortes if q!=round(T0["relleno"]*30)]
if __name__=="__main__":
    a=sys.argv[1]
    if a=="st": M.stills([int(x) for x in sys.argv[2].split(",")],col=6)
    elif a=="r": M.render(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif a=="tot": print(M.tot)
    elif a=="a":
        c=lambda i,w,n=0:T0[i]+cuando(Q[i],w,n); tq=c("opciones","cinco")+.47
        ev=[("whoosh_metal",q/30-.12,.40) for q in M.cortes]+[("clic_contador",.10+.70*i,.7) for i in range(5)]+[("impacto_grave",c("opciones",w)-.05,.45) for w in("una","tres","cinco")]+[("clic_contador",tq+.42*i,.9) for i in range(3)]
        ev+=[("ding_acierto",T0["sol"]+.08,.7),("clic_contador",c("sol","una")-.1,.6),("clic_contador",c("sol","tres")-.1,.6),("clic_contador",c("sol","peinado")-.1,.6),("clic_contador",c("raiz","raíz")-.3,.6),("clic_contador",c("relleno","relleno")-.1,.6),("ding_acierto",c("peinado","peinado")-.05,.45),("golpe_metal_seco",c("porque","lados")-.1,.6),("golpe_metal_seco",c("porque","huecos")-.1,.7),("picar_escoria",T0["escoria"]+.6,.55),("golpe_metal_seco",T0["escoria"]+Q["escoria"]["fr"][1]["t"]+.1,.5),("clic_contador",T0["depende"]+.3,.6),("clic_contador",c("depende","gruesa"),.6),("clic_contador",c("depende","gruesa")+.6,.6),("ding_acierto",T0["cierre"]+.55,.45)]
        r2=T0["raiz"]
        g=[("arco_soldadura_loop",0,T0["porque"],.20),("arco_soldadura_loop",T0["peinado"],T0["peinado"]+2.2,.20),("arco_soldadura_loop",T0["porque"]+.35,T0["porque"]+1.7,.22)]; sonido(D,ev,M.tot,g)
