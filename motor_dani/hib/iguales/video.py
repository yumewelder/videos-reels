import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/iguales"
DO=Clip("d_dos"); BO=Clip("d_bolas"); ZA=Clip("d_zanja"); XR=Clip("x_al_rojo"); RA=Clip("d_rapido"); BG=desenfoque(DO.frame(2.),.45); AZ=(110,205,255)
YB,YA=705,1105
def dosim(t,z=1.08): return DO.frame(clamp(t,0,3.95),zoom=z,cx=.5,cy=.42)
def caso(c,t,n):
    """expediente abajo: tres huecos que se van marcando"""
    x0,y=150,1395
    for i,s in enumerate(("BOLITAS","ZANJA","ROJO")):
        x=235+305*i; on=n>i; k=1 if not on or i<n-1 else pop(t,.0,.25) if False else 1; rr(c,x-140,y-46,x+140,y+52,26,(0,0,0),.45); rr(c,x-140,y-50,x+140,y+44,26,(255,90,70) if on else (26,32,50)); ts(c,s if on else "PISTA %d"%(i+1),x,y+14,46,WHITE if on else (150,160,186),mx=250)
def lupa(c,x,y,r,t,k=1.):
    if k<=.01: return
    c.save(); c.translate(x+6*math.sin(t*2.2),y+5*math.cos(t*1.8)); c.scale(k,k); c.drawLine(r*.74,r*.74,r*1.45,r*1.45,PT((6,9,18),1,stroke=46)); c.drawLine(r*.76,r*.76,r*1.42,r*1.42,PT(ORANGE,1,stroke=30)); c.drawCircle(0,0,r,PT((6,9,18),1,stroke=26)); c.drawCircle(0,0,r,PT(WHITE,1,stroke=13)); c.restore()
def flech(c,x0,y0,x1,y1,k):
    if k<=0: return
    x,y=x0+(x1-x0)*k,y0+(y1-y0)*k; a=math.atan2(y1-y0,x1-x0)
    for w,cl in((44,(6,9,18)),(26,YEL)): p=skia.Path(); p.moveTo(x0,y0); p.lineTo(x,y); p.moveTo(x-62*math.cos(a-.6),y-62*math.sin(a-.6)); p.lineTo(x,y); p.lineTo(x-62*math.cos(a+.6),y-62*math.sin(a+.6)); c.drawPath(p,PT(cl,1,stroke=w))
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=dosim(.1+.62*t)
    def ov(c):
        velo(c,0,620,230)
        if t<t2: cab(c,"DOS CORDONES",t+1,300,116); cab(c,"IGUALES",t+1,440,170,YEL); pill(c,"ANCHOS Y APLASTADOS",W/2,1395,74,WHITE,DARK,pop(t,cuando(P,"anchos")-.12))
        else: cab(c,"EL FALLO,",t-t2+1,300,130); cab(c,"NO",t-t2+1,450,190,(255,100,76)); pill(c,"3 PISTAS PARA SABERLO",W/2,1395,72,RED,WHITE,pop(t,t2+.35))
    return im,ov
def causa(t,P):
    tb=cuando(P,"otro")-.35
    def ov(c): velo(c,0,560,225); cab(c,"¿CUÁL ES CUÁL?",t+1,310,122,YEL); pill(c,"SOBRAN AMPERIOS",W/2,455,70,RED,WHITE,pop(t,cuando(P,"sobran")-.12)); pill(c,"MANO LENTA",W/2,572,70,AZ,DARK,pop(t,cuando(P,"lenta")-.45)); [tx(c,"?",x,y,170,YEL,1) for x,y in((905,790),(905,1330))]
    return dosim(2.6+.32*t,1.12),ov
def bolas(t,P):
    t2=P["fr"][1]["t"]-.05; im=BO.frame(clamp(.15+.72*t,0,3.95),zoom=1.06)
    def ov(c):
        velo(c); cab(c,"MIRA ALREDEDOR" if t<t2 else "BOLITAS PEGADAS",t+1 if t<t2 else t-t2+1,350,118,WHITE if t<t2 else YEL); t>t2 and pill(c,"SOBRAN AMPERIOS",W/2,1255,82,RED,WHITE,pop(t,cuando(P,"sobran")-.1)); caso(c,t,1 if t>cuando(P,"bolitas") else 0)
    return im,ov
def zanja(t,P):
    tz=cuando(P,"zanja")-.12; im=ZA.frame(clamp(.1+.8*t,0,3.95),zoom=1.06)
    def ov(c):
        velo(c); cab(c,"MIRA LOS BORDES" if t<tz else "UNA ZANJA AL LADO",t+1 if t<tz else t-tz+1,350,112,WHITE if t<tz else YEL); pill(c,"TAMBIÉN AMPERIOS",W/2,1255,82,RED,WHITE,pop(t,cuando(P,"dice")-.1)); caso(c,t,2 if t>tz else 1); u=pop(t,tz+.05)
        if u>.01: x,y=ZA.punto(clamp(.1+.8*t,0,3.95),(-.05,-.75,0),zoom=1.06); flech(c,x+120,y+135,x+20,y+26,eo((t-tz)/.3))
    return im,ov
def rojo(t,P):
    tr=cuando(P,"rojo")-.15; im=XR.frame(clamp(.6+.8*t,0,XR.dur-.05),zoom=1.05)
    def ov(c): velo(c); cab(c,"EL ELECTRODO",t+1,350,122,WHITE) if t<tr else cab(c,"AL ROJO A LA MITAD",t-tr+1,350,106,(255,120,80)); pill(c,"BAJA LA MÁQUINA",W/2,1255,86,GREEN,DARK,pop(t,cuando(P,"baja")-.12)); caso(c,t,3 if t>tr else 2)
    return im,ov
def medio(t,P):
    im=oscuro(dosim(1.+.4*t,1.14+.04*t),.40)
    def ov(c):
        cab(c,"¿Y SI NO VES",t+1,420,124); cab(c,"NINGUNA?",t+1,565,170,YEL)
        for i in range(3): k=pop(t,.35+.16*i); stamp(c,0,270+270*i,960,k*1.25)
    return im,ov
def lento(t,P):
    tv=cuando(P,"avanza")-.12; t3=P["fr"][1]["t"]-.05; im=RA.frame(clamp(.05+.55*t if t<tv else .05+.55*tv+.72*(t-tv),0,3.95),zoom=1.06,cx=.45,cy=.55)
    def ov(c):
        velo(c)
        if t<tv: cab(c,"NO TOQUES",t+1,330,140); cab(c,"LA MÁQUINA",t+1,465,120,(255,110,80)); stamp(c,0,W/2,1395,pop(t,.5)*1.1)
        elif t<t3: cab(c,"MÁS RÁPIDO",t-tv+1,370,160,YEL); q=(t*1.6)%1; [c.drawPath(chev(300+170*i+40*q),PT(YEL,.35+.65*(((i/3-t*1.6)%1)),stroke=30)) for i in range(4)]
        else: cab(c,"SE ESTRECHA",t-t3+1,370,150,GREEN); pill(c,"IBAS LENTO",W/2,1395,100,GREEN,DARK,pop(t,cuando(P,"era")-.15))
    return im,ov
def chev(x,y=1395,r=46): p=skia.Path(); p.moveTo(x-r*.6,y-r); p.lineTo(x+r*.4,y); p.lineTo(x-r*.6,y+r); return p
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"ANCHO Y APLASTADO",t+1,290,96,YEL)
        for i,(co,ti,a,b) in enumerate(((RED,"HAY BOLITAS, ZANJA O ROJO","Sobran amperios","BAJA LA MÁQUINA"),(AZ,"NO HAY NADA DE ESO","Vas lento","AVANZA MÁS RÁPIDO"))):
            k=eo((t-.05-.12*i)/.28); y=350+345*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,55,y+10,1025,y+325,36,(0,0,0),.5); rr(c,55,y,1025,y+315,36,(242,244,250)); q=skia.Path(); q.addRoundRect(skia.Rect(55,y,1025,y+315),36,36); c.save(); c.clipPath(q,True); c.drawRect(skia.Rect(55,y,1025,y+88),PT(co)); c.restore(); ts(c,ti,W/2,y+62,54,WHITE if i==0 else DARK,mx=900); ts(c,a,W/2,y+170,68,(90,98,122),mx=900); ts(c,b,W/2,y+272,92,(24,120,70),mx=900); c.restore()
        if t<t3: pill(c,"MÁNDASELO AL DE LA MÁQUINA",430,1115,42,YEL,DARK,pop(t,.4)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿AMPERIOS O VELOCIDAD?",400,1235,46,DARK,WHITE,pop(t,t2+.1)); sticker(c,"pensar" if t>t2 else "encogerse",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,1)
    return oscuro(dosim(.8+.3*t),.34),ov
M=Montaje(D,dict(hook=hook,causa=causa,bolas=bolas,zanja=zanja,rojo=rojo,medio=medio,lento=lento,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
if __name__=="__main__":
    ev=[("golpe_metal_seco",.05,.5),("golpe_metal_seco",wd("hook","anchos")-.1,.4),("impacto_grave",f2("hook")-.02,.7),("clic_contador",wd("causa","sobran")-.1,.7),("clic_contador",wd("causa","lenta")-.4,.7),("clic_contador",wd("bolas","bolitas"),.8),("golpe_metal_seco",wd("bolas","sobran")-.1,.5),("clic_contador",wd("zanja","zanja")-.1,.8),("golpe_metal_seco",wd("zanja","dice")-.1,.5),("clic_contador",wd("rojo","rojo")-.1,.8),("golpe_metal_seco",wd("rojo","baja")-.1,.5),("impacto_grave",T0["medio"]+.05,.7)]+[("golpe_metal_seco",T0["medio"]+.35+.16*i,.4) for i in range(3)]+[("golpe_metal_seco",T0["lento"]+.5,.5),("whoosh_metal",wd("lento","avanza")-.1,.4),("ding_acierto",f2("lento")+.1,.45)]+[("golpe_metal_seco",T0["cierre"]+.1+.12*i,.4) for i in range(2)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",T0["bolas"],T0["zanja"],.12),("arco_soldadura_loop",T0["rojo"],T0["medio"],.12),("arco_soldadura_loop",T0["lento"],T0["cierre"],.10)])
