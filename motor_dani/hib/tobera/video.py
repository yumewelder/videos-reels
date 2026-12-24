import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra2d import *
D="/home/claude/video/hib/tobera"; CT=Clip("t_corte"); RA=Clip("u_raiz"); AP=Clip("t_aporte"); CA=Clip("g_caudal"); SG=Clip("t_sin_gas"); PE=Clip("u_peinado")
BG=desenfoque(CT.frame(1.),.45); MM={4:6.4,6:9.5,8:12.7}
def hook(t,P):
    im=CT.frame(clamp(.2+.62*t,0,3.95),zoom=1.06+.02*t,cx=.45,cy=.55); tl=cuando(P,"litros")-.15; t2=P["fr"][1]["t"]; tn=.05
    def ov(c):
        tit(c,t,"TU TOBERA TE DICE","CUÁNTOS LITROS PONER",96,88); badge(c,6,860,760,pop(t,tn),104); arrow(c,770,770,690,800,(t-.2)/.3,ORANGE)
        if t<t2: pill(c,"= ¿? LITROS",W/2,1390,104,CY,DARK,pop(t,tl)*(1+.03*math.sin(t*7)))
        else: pill(c,"LA CUENTA, AL FINAL",W/2,1390,74,YEL,DARK,pop(t,t2))
    return im,ov
def copa(c,x,y,n,k,act,t):
    """tobera a escala con su boca acotada"""
    if k<=.01: return
    m=MM[n]*13.5/2; top=m*.55+22; h=330; c.save(); c.translate(x,y); c.scale(k,k); s=1+.05*act; c.scale(s,s); p=skia.Path(); p.moveTo(-top,-h); p.lineTo(top,-h); p.lineTo(m+16,0); p.lineTo(-m-16,0); p.close(); c.drawPath(p,PT((0,0,0),.5,blur=16)); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(-m,0),skia.Point(m,0)],[skia.Color(176,92,78),skia.Color(246,168,150),skia.Color(168,86,74)]))); c.drawPath(p,PT((8,11,20),.95,stroke=7)); rr(c,-m,-16,m,2,6,(20,10,14)); rr(c,-13,-60,13,58,4,(150,156,172)); rr(c,-13,-60,13,58,4,(8,11,20),.9,4)
    for i in range(7): q=(t*1.6+i*.37)%1; xx=(i/6*2-1)*(m-14); c.drawLine(xx,10+70*q,xx,40+70*q,PT(CY,.8*(1-q),stroke=7))
    badge(c,n,0,-h*.55,1,62); y1=150; c.drawLine(-m,y1,m,y1,PT((6,9,18),.9,stroke=20)); c.drawLine(-m,y1,m,y1,PT(YEL if act>.3 else WHITE,1,stroke=9)); [c.drawLine(q,y1-24,q,y1+24,PT(YEL if act>.3 else WHITE,1,stroke=9)) for q in(-m,m)]; tx(c,f"{MM[n]}".replace(".",",")+" mm",0,y1+92,62,YEL if act>.3 else WHITE); c.restore()
def boca(t,P):
    t2=P["fr"][1]["t"]; ta=cuando(P,"seis")-.15; tb=cuando(P,"ocho")-.15
    def ov(c):
        tx(c,"ES EL ANCHO",W/2,300,104,WHITE); tx(c,"DE LA BOCA",W/2,412,112,YEL); z=1+.010*t; c.save(); c.translate(W/2,900); c.scale(z,z); c.translate(-W/2,-900)
        for i,(n,x) in enumerate(((4,205),(6,510),(8,850))): copa(c,x,960,n,pop(t,.10+.12*i),(ss(t,ta,ta+.2)*(1-ss(t,tb-.2,tb)) if n==6 else ss(t,tb,tb+.2) if n==8 else 0),t)
        c.restore(); pill(c,"Nº ÷ 16 = pulgadas",W/2,1370,66,ORANGE,DARK,pop(t,cuando(P,"dieciseisavos")-.1)*(1-ss(t,t2+3.0,t2+3.2)))
    return BG,ov
def estrecha(t,P):
    im=RA.frame(clamp(.3+.8*t,0,3.95),zoom=1.02+.02*t,cx=.5,cy=.55)
    def ov(c): badge(c,4,150,300,pop(t,.03),84); velo(c,0,480,150); badge(c,4,150,300,pop(t,.03),84); tx(c,"ESTRECHA",620,340,124,WHITE,min(1,t/.1)); pill(c,"VES MEJOR",300,1380,66,YEL,DARK,pop(t,cuando(P,"ver")-.15)); pill(c,"ESQUINAS",760,1380,66,YEL,DARK,pop(t,cuando(P,"esquinas")-.15))
    return im,ov
def ancha(t,P):
    im=PE.frame(clamp(.3+t,0,3.95),zoom=1.0,cx=.5,cy=.6)
    def ov(c): velo(c,0,480,150); badge(c,8,190,300,pop(t,.03),84); tx(c,"ANCHA",620,340,136,WHITE,min(1,t/.1)); pill(c,"CUBRE MÁS CORDÓN",W/2,1390,70,CY,DARK,pop(t,cuando(P,"cubre")-.1))
    return im,ov
def cuenta(t,P):
    im=CA.frame(clamp(.35+.52*t,0,3.95),zoom=1.12+.015*t,cx=.60,cy=.55); im=cv2.convertScaleAbs(im,alpha=.85); tm=cuando(P,"mismo")-.15; t2=P["fr"][1]["t"]; t8=cuando(P,"ocho")-.15
    def fila(c,n,y,k,k2):
        if k>.01: badge(c,n,215,y,k,108); arrow(c,350,y,470,y,k,WHITE)
        if k2>.01: pill(c,f"{n} L/MIN",745,y,112,CY,DARK,k2)
    def ov(c):
        velo(c,0,520,220); tx(c,"LA CUENTA",W/2,300,130,YEL,min(1,t/.1)); 
        if t<t2-.05: pill(c,"MISMO NÚMERO",W/2,1330,92,ORANGE,DARK,pop(t,tm)); 
        else: fila(c,6,1130,pop(t,t2),pop(t,t2+.75)); fila(c,8,1370,pop(t,t8-.1),pop(t,cuando(P,"ocho",1)-.1))
    return im,ov
def ajuste(t,P):
    t2=P["fr"][1]["t"]-.08; tr=cuando(P,"remolinos")-.2
    if t<t2: u=clamp(2.35+.55*t,0,3.95); im=SG.frame(u,zoom=1.12+.02*t,cx=.42,cy=.62)
    else: x=t-t2; im=cv2.convertScaleAbs(CT.frame(clamp(.4+.7*x,0,3.95),zoom=1.35+.03*x,cx=.5,cy=.72),alpha=.9)
    def ov(c):
        velo(c,0,480,170)
        if t<t2: tx(c,"¿SALE GRIS?",W/2,310,124,WHITE,min(1,t/.1)); pill(c,"+2 LITROS",W/2,1390,100,CY,DARK,pop(t,cuando(P,"sube")-.05))
        else:
            x=t-t2; tx(c,"NO TE PASES",W/2,310,124,RED,min(1,x/.1))
            if t>tr:
                for sg in(-1,1):
                    for j in range(3):
                        cx,cy=540+sg*(250+90*j),1090+70*j; R_=62-8*j; p=skia.Path(); n=40
                        for i in range(n): a=sg*(t*9+i/n*2.0*2*math.pi); r=R_*i/n; (p.moveTo if i==0 else p.lineTo)(cx+r*math.cos(a),cy+r*math.sin(a)*.8)
                        c.drawPath(p,PT((6,9,18),.8,stroke=22)); c.drawPath(p,PT(CY,.95,stroke=9))
            pill(c,"EL GAS HACE REMOLINOS",W/2,1390,62,RED,WHITE,pop(t,tr))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; im=cv2.convertScaleAbs(AP.frame(clamp(.1+.5*t,0,3.95),zoom=1.05+.012*t),alpha=.42)
    def ov(c): tx(c,"TOBERA TIG: LITROS",W/2,290,88,YEL,min(1,t/.1)); tabla(c,t,370,("Nº","BOCA","L/MIN"),(("4","6,4 mm","4–6"),("5","8 mm","5–7"),("6","9,5 mm","6–8"),("7","11 mm","7–10"),("8","12,7 mm","8–11")),(190,520,850),h=108); tx(c,"Punto de partida: súbelo si hay aire",W/2,1088,42,(205,214,232),eo((t-.8)/.3)); pie(c,t,P,"¿QUÉ NÚMERO USAS?",t2,t3,y=1310)
    return im,ov
M=Montaje(D,dict(hook=hook,boca=boca,estrecha=estrecha,ancha=ancha,cuenta=cuenta,ajuste=ajuste,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("ajuste")-.08)*30)]
if __name__=="__main__":
    ev=[("clic_contador",.1,.7),("impacto_grave",w("hook","litros")-.1,.55),("ding_acierto",f2("hook"),.4)]+[("clic_contador",T0["boca"]+.12+.12*i,.6) for i in range(3)]+[("ding_acierto",w("boca","seis")-.1,.35),("ding_acierto",w("boca","ocho")-.1,.35),("clic_contador",w("estrecha","ver")-.1,.6),("clic_contador",w("estrecha","esquinas")-.1,.6),("clic_contador",w("ancha","cubre")-.1,.6),("impacto_grave",w("cuenta","mismo")-.1,.55),("ding_acierto",f2("cuenta")+.75,.5),("ding_acierto",w("cuenta","ocho",1)-.1,.5),("clic_contador",w("ajuste","sube"),.6),("golpe_metal_seco",w("ajuste","remolinos")-.15,.5)]+[("clic_contador",T0["cierre"]+.2+.1*i,.5) for i in range(5)]
    g=[("arco_soldadura_loop",0,T0["boca"],.13),("gas_siseo_loop",0,T0["boca"],.12),("gas_siseo_loop",T0["boca"],T0["estrecha"],.05),("arco_soldadura_loop",T0["estrecha"],T0["cuenta"],.14),("gas_siseo_loop",T0["cuenta"],T0["ajuste"],.14),("arco_soldadura_loop",T0["ajuste"],T0["cierre"],.12)]; cli(M,Q,T0,D,ev,g)
