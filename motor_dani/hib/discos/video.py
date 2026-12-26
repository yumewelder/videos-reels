import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/discos"
RO=Clip("z_rompe"); CA=Clip("z_canto"); DE=Clip("z_desb"); LA=Clip("z_lam"); CJ=Clip("z_cajon"); FE=Clip("z_fecha"); RP=Clip("z_rpm"); GU=Clip("z_guarda"); R2=(255,104,78); AZ=(110,205,255)
INFO_=(("CORTE",90,8,(70,74,86)),("DESBASTE",30,24,(150,104,84)),("LÁMINAS",9,16,(214,120,44)))
def icono(c,x,y,i,s=1.,on=True):
    """pieza vista de perfil con el disco a su ángulo"""
    n,a,g,co=INFO_[i]; c.save(); c.translate(x,y); c.scale(s,s); al=1 if on else .35
    if a==90: c.drawRect(skia.Rect(-92,14,-6,48),PT((190,198,214),al)); c.drawRect(skia.Rect(6,14,92,48),PT((190,198,214),al)); c.drawRect(skia.Rect(-4,-74,4,40),PT(YEL if on else co,al))
    else: c.drawRect(skia.Rect(-92,22,92,48),PT((190,198,214),al)); c.save(); c.translate(-58,20); c.rotate(-a); c.drawRect(skia.Rect(0,-g,128,0),PT(YEL if on else co,al)); c.restore()
    c.restore()
def tira(c,act,t,y=1335):
    for i in range(3):
        x=205+335*i; on=i==act; k=1.+(.06*math.exp(-t*6) if on else 0); c.save(); c.translate(x,y); c.scale(k,k); rr(c,-155,-96,155,104,30,(0,0,0),.5); rr(c,-155,-100,155,96,30,(30,40,66) if on else (14,18,32),.95 if on else .8); 
        if on: rr(c,-155,-100,155,96,30,YEL,1,7)
        icono(c,0,-20,i,.78,on); ts(c,INFO_[i][0],0,76,40,WHITE if on else (130,138,160),mx=280); c.restore()
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; tb=.42; ct=(.80-tb)+t if t<tb else .80+.60*(t-tb); im=RO.frame(clamp(ct,0,3.95),zoom=1.10+.02*t,cx=.45,cy=.5)
    if tb<=t<tb+.10: im=cv2.addWeighted(im,.55,np.full_like(im,255),.45,0)
    def ov(c):
        velo(c,0,620,220)
        if t<tb: cab(c,"DISCO DE CORTE…",t+1,350,118,YEL)
        elif t<t2: cab(c,"HA REVENTADO",t-tb+1,350,140,R2); k=pop(t,tb,.18)*(1-ss(t,tb+.9,tb+1.1)); c.save(); c.translate(760,560); c.rotate(9); c.scale(max(k,.01),max(k,.01)); ts(c,"¡CRAC!",0,0,150,YEL); c.restore()
        else: cab(c,"¿POR QUÉ?",t-t2+1,350,170,WHITE); pill(c,"LO USABAN DE LADO",W/2,1395,90,RED,WHITE,pop(t,cuando(P,"usando")-.12))
    return im,ov
def corte(t,P):
    im=CA.frame(clamp(.25+.80*t,0,3.95),zoom=1.05); tm=cuando(P,"milímetro")-.12; tc=cuando(P,"canto")-.2; tr=cuando(P,"recta")-.35
    def ov(c): velo(c); cab(c,"1 MILÍMETRO" if t<tc else "SOLO DE CANTO" if t<tr else "Y EN LÍNEA RECTA",t+1 if t<tc else t-(tc if t<tr else tr)+1,350,150 if t<tc else 126,YEL); tira(c,0,t)
    return im,ov
def desb(t,P):
    im=DE.frame(clamp(.1+.70*t,0,3.95),zoom=1.05); tm=cuando(P,"seis")-.12; ti=cuando(P,"inclinado")-.12
    def ov(c): velo(c); cab(c,"COMER METAL" if t<tm else "6 MILÍMETROS" if t<ti else "INCLINADO 30°",t+1 if t<tm else t-(tm if t<ti else ti)+1,350,140,WHITE if t<tm else YEL); tira(c,1,t)
    return im,ov
def lami(t,P):
    im=LA.frame(clamp(.5+.85*t,0,3.95),zoom=1.05); ti=cuando(P,"casi")-.15
    def ov(c): velo(c); cab(c,"DEJARLO FINO" if t<ti else "CASI PLANO",t+1 if t<ti else t-ti+1,350,150,WHITE if t<ti else YEL); tira(c,2,t)
    return im,ov
def medio(t,P):
    im=CJ.frame(clamp(.02+.95*t,0,3.95),zoom=1.05); tv=cuando(P,"lleva")-.2
    def ov(c): velo(c); cab(c,"DISCO CORRECTO",t+1,340,122,GREEN) if t<tv else (cab(c,"¿Y SI LLEVA",t-tv+1,300,120),cab(c,"AÑOS AHÍ?",t-tv+1,440,160,R2))
    return im,ov
def fecha(t,P):
    tm=cuando(P,"mira")-.1; tp=cuando(P,"pasado")-.5; tb=cuando(P,"basura")-.3; ct=clamp(.1+.95*t,0,3.95); im=FE.frame(ct,zoom=1.02)
    def ov(c):
        velo(c); cab(c,"LA RESINA ENVEJECE",t+1,340,108) if t<tm else cab(c,"MIRA LA FECHA",t-tm+1,340,132,YEL)
        if t>tm+.35: x,y=FE.punto(ct,(0,-.05,2.415),zoom=1.02); k=pop(t,tm+.35); c.drawOval(skia.Rect(x-455*k,y-130*k,x+455*k,y+215*k),PT(RED,1,stroke=14))
        pill(c,"CADUCADO",W/2,1255,104,RED,WHITE,pop(t,tp)); pill(c,"A LA BASURA",W/2,1400,84,WHITE,DARK,pop(t,tb))
    return im,ov
def rpm(t,P):
    im=RP.frame(clamp(.1+.85*t,0,3.95),zoom=1.03); ti=cuando(P,"iguales")-.12; ta=cuando(P,"amoladora")-.45
    def ov(c):
        velo(c); cab(c,"MIRA LAS RPM",t+1,340,140,YEL); k=pop(t,ti)
        if k>.01:
            c.save(); c.translate(W/2,690); c.scale(k,k); rr(c,-470,-122,470,140,36,(0,0,0),.5); rr(c,-470,-130,470,132,36,(242,244,250)); ts(c,"DISCO",-265,-55,52,(96,104,128)); ts(c,"12.200",-265,60,112,(24,130,74),mx=350); ts(c,"≥",0,58,130,DARK); 
            if t>ta: ts(c,"TU MÁQUINA",265,-55,52,(96,104,128),mx=350); ts(c,"11.000",265,60,112,DARK,mx=350)
            c.restore()
    return im,ov
def guarda(t,P):
    tr=cuando(P,"revienta")-.10; im=GU.frame(clamp(.0+.18*t if t<tr else .66+.62*(t-tr),0,3.95),zoom=1.05,cx=.45,cy=.45)
    if t<tr: im=GU.frame(clamp(.66-.20*(tr-t),0,3.95),zoom=1.05,cx=.45,cy=.45)
    def ov(c): velo(c); (cab(c,"LA PROTECCIÓN",t+1,300,122),cab(c,"NO SE QUITA",t+1,430,140,YEL)) if t<tr else cab(c,"PARA ESTO ESTÁ",t-tr+1,350,130,GREEN); pill(c,"FRENA LOS TROZOS",W/2,1395,88,GREEN,DARK,pop(t,cuando(P,"frena")-.12))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"¿QUÉ DISCO MONTO?",t+1,290,96,YEL)
        for i,(a,b) in enumerate((("CORTE","de canto, 1 mm"),("DESBASTE","a 30°, 6 mm"),("LÁMINAS","casi plano, acabado"))):
            k=eo((t-.05-.10*i)/.28); y=340+198*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,55,y+8,1025,y+188,32,(0,0,0),.5); rr(c,55,y,1025,y+180,32,(242,244,250)); rr(c,75,y+18,290,y+162,24,(24,32,54)); icono(c,182,y+98,i,1.,True); ts(c,a,325,y+82,72,DARK,al="l",mx=660); ts(c,b,325,y+152,54,(24,120,70),al="l",mx=660); c.restore()
        k=eo((t-.4)/.3)
        if k>0: c.save(); c.translate(1000*(1-k),0); rr(c,55,938,1025,1040,30,RED); ts(c,"ANTES: FECHA, RPM Y PROTECCIÓN",W/2,1008,52,WHITE,mx=900); c.restore()
        if t<t3: pill(c,"MÁNDASELO AL DEL DISCO DE CORTE",430,1125,39,YEL,DARK,pop(t,.5)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿CUÁL GASTAS MÁS?",400,1240,52,DARK,WHITE,pop(t,t2+.1)); sticker(c,"negar" if t<t2 else "pensar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,1)
    return oscuro(CA.frame(clamp(.5+.3*t,0,2.8),zoom=1.1),.34),ov
M=Montaje(D,dict(hook=hook,corte=corte,desbaste=desb,laminas=lami,medio=medio,fecha=fecha,rpm=rpm,guarda=guarda,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
if __name__=="__main__":
    ev=[("radial_corte",0,.40,.42),("impacto_grave",.42,1.),("golpe_metal_seco",.44,.9),("golpe_metal_seco",.62,.5),("golpe_metal_seco",.95,.35),("impacto_grave",f2("hook")-.02,.5),("golpe_metal_seco",wd("hook","usando")-.1,.5),("radial_corte",T0["corte"],.30,3.2),("clic_contador",wd("corte","canto")-.2,.7),("clic_contador",wd("corte","recta")-.35,.7),("radial_corte",T0["desbaste"],.34,4.6),("clic_contador",wd("desbaste","seis")-.1,.7),("clic_contador",wd("desbaste","inclinado")-.1,.7),("radial_corte",T0["laminas"],.20,2.6),("clic_contador",wd("laminas","casi")-.1,.7),("whoosh_metal",T0["medio"]+.05,.5),("golpe_metal_seco",T0["medio"]+1.15,.5),("clic_contador",wd("fecha","mira")+.25,.7),("golpe_metal_seco",wd("fecha","pasado")-.5,.7),("impacto_grave",wd("fecha","basura")-.3,.6),("clic_contador",wd("rpm","iguales")-.1,.8),("clic_contador",wd("rpm","amoladora")-.45,.7),("impacto_grave",wd("guarda","revienta")-.08,.9),("golpe_metal_seco",wd("guarda","revienta")-.02,.8),("golpe_metal_seco",wd("guarda","revienta")+.25,.45),("ding_acierto",wd("guarda","frena")-.1,.4)]+[("clic_contador",T0["cierre"]+.1*i,.4) for i in range(4)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[])
