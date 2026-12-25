import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/ojo"
OA=Clip("o_arco"); OR=Clip("o_rojo"); OC=Clip("o_capa"); CO=Clip("e_corto"); BG=desenfoque(OA.frame(3.5),.55); LED=(255,120,60)
def reloj(c,h,k=1.,col=LED,y=395,sz=230):
    """reloj digital de mesilla; h en horas"""
    if k<=.01: return
    h=h%24; hh,mm=int(h),int(round((h%1)*60))%60; s=f"{hh:02d}:{mm:02d}"; c.save(); c.translate(W/2,y); c.scale(k,k); w=F(sz).measureText("00:00")/2+60; rr(c,-w,-sz*.62+12,w,sz*.62+14,46,(0,0,0),.55); rr(c,-w,-sz*.62,w,sz*.62,46,(9,11,20)); rr(c,-w,-sz*.62,w,sz*.62,46,(70,78,104),1,5); f=F(sz); x=-f.measureText(s)/2; c.drawString(s,x,sz*.36,f,PT(col,.65,blur=18)); c.drawString(s,x,sz*.36,f,PT(col)); c.restore()
def uv(c,t,x0,y0,x1,y1,k,n=3):
    """ondas ultravioleta que llegan"""
    if k<=.01: return
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    for j in range(n):
        o=(j-(n-1)/2)*95; p=skia.Path()
        for i in range(61): s=i/60*L*k; a=22*math.sin(s*.05-t*16+j); X,Y=x0+ux*s-uy*(o+a),y0+uy*s+ux*(o+a); p.moveTo(X,Y) if i==0 else p.lineTo(X,Y)
        c.drawPath(p,PT((150,70,255),.6,stroke=26,blur=10)); c.drawPath(p,PT((206,160,255),1,stroke=9))
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; u=(t-t2-.1)/1.3; h=18 if t<t2 else 18+9*(lambda x:x*x*(3-2*x))(clamp(u)); im=OA.frame(clamp(.40+.62*t,0,2.6) if t<t2 else 3.0+.2*(t-t2),zoom=1.10+.015*t,cx=.55,cy=.6) if t<t2+1.35 else OR.frame(clamp(.5+.8*(t-t2-1.35),0,3.95),zoom=1.12)
    def ov(c):
        velo(c,0,760,225); reloj(c,h,1 if t<t2 else 1+.05*math.sin(t*24)*(u<1),LED if h<26.9 else (255,60,50))
        if t<t2: pill(c,"SIN CARETA",W/2,1290,86,RED,WHITE,pop(t,cuando(P,"careta")-.55)); pill(c,"Y NO DUELE NADA",W/2,1420,80,GREEN,DARK,pop(t,cuando(P,"duele")-.25))
        elif u>1: pill(c,"AHORA SÍ",W/2,1400,110,RED,WHITE,pop(t,t2+1.45))
    return im,ov
def quema(t,P):
    t2=P["fr"][1]["t"]-.05; tc=cuando(P,"quemado")-.2; im=OA.frame(clamp(.5+.55*t,0,2.6),zoom=1.12,cx=.55,cy=.6) if t<tc else OC.frame(clamp(.05+.42*(t-tc),0,1.18),zoom=1.05+.02*(t-tc))
    def ov(c):
        velo(c)
        if t<tc: cab(c,"ULTRAVIOLETA",t+1,360,140,(206,160,255)); uv(c,t,-60,1420,400,960,eo((t-.5)/.6)) 
        elif t<t2: cab(c,"LA CAPA DE FUERA",t-tc+1,350,112); cab(c,"QUEMADA",t-tc+1,490,150,YEL); uv(c,t,120,560,420,900,.9*(1-ss(t,t2-.6,t2)))
        else: cab(c,"COMO UNA QUEMADURA",t-t2+1,350,100); cab(c,"DE SOL",t-t2+1,500,170,YEL); k=pop(t,t2+.35); c.save(); c.translate(W/2,1290); c.scale(k,k); [(c.save(),c.rotate(30*i+t*25),rr(c,-13,-172,13,-112,12,YEL),c.restore()) for i in range(12)]; c.drawCircle(0,0,92,PT((255,190,40))); c.restore()
    return im,ov
def medio(t,P):
    def ov(c): cab(c,"¿POR QUÉ",t+1,440,150); cab(c,"NO TE AVISA?",t+1,590,140,YEL); reloj(c,18+min(6,t*3.4),pop(t,.02),y=1190,sz=170)
    return oscuro(OA.frame(clamp(3.+.3*t,0,3.95),zoom=1.15+.04*t,cx=.45,cy=.55),.45),ov
def capa(t,P):
    tq=cuando(P,"cae",0)-.35; ct=.95+.25*t if t<tq else .95+.25*tq+.72*(t-tq); im=OC.frame(clamp(ct,0,3.95),zoom=1.05)
    def ov(c):
        velo(c,0,620,225); reloj(c,18+clamp(t/3.)*7,1,y=350,sz=150); 
        if t<tq: pill(c,"TARDA HORAS EN CAERSE",W/2,1395,74,WHITE,DARK,pop(t,cuando(P,"horas")-.3))
        else: pill(c,"NERVIOS AL AIRE",W/2,1395,100,(255,190,40),DARK,pop(t,cuando(P,"nervios")-.15)*(1+.03*math.sin(t*14)))
    return im,ov
def noche(t,P):
    im=OR.frame(clamp(.3+.75*t,0,3.95),zoom=1.12+.01*t)
    def ov(c): velo(c,0,620,225); reloj(c,27,1,(255,60,50),y=350,sz=150); [pill(c,s,x,y,z,WHITE if i<2 else RED,DARK if i<2 else WHITE,pop(t,cuando(P,w)-.12)) for i,(s,w,x,y,z) in enumerate((("ARENA EN LOS OJOS","arena",W/2,1170,70),("LÁGRIMAS","lágrimas",W/2,1295,70),("NO AGUANTAS LA LUZ","aguantas",W/2,1420,74)))]
    return im,ov
def hacer(t,P):
    t2=P["fr"][1]["t"]-.05; im=oscuro(OR.frame(clamp(.8+.45*t,0,3.95),zoom=1.12),.42)
    def ov(c):
        if t<t2:
            cab(c,"QUÉ HAGO",t+1,360,150,YEL)
            for i,(ok,s,w) in enumerate(((0,"NO TE FROTES","frotes"),(1,"FUERA LENTILLAS","lentillas"),(1,"VE AL MÉDICO","médico"))):
                k=eo((t-cuando(P,w)+.35)/.28); y=500+270*i
                if k>0: c.save(); c.translate(-1000*(1-k),0); rr(c,60,y+10,1020,y+220,40,(0,0,0),.5); rr(c,60,y,1020,y+210,40,(242,244,250)); c.save(); c.translate(180,y+105); c.scale(.85,.85); c.translate(-180,-y-105); stamp(c,ok,180,y+105,1); c.restore(); ts(c,s,300,y+136,88,DARK,al="l",mx=680); c.restore()
        else: cab(c,"SE CURA EN",t-t2+1,560,130); cab(c,"1 O 2 DÍAS",t-t2+1,760,190,GREEN); tx(c,"Es lo normal. Si no mejora, vuelve al médico",W/2,900,42,(215,222,238),eo((t-t2-.6)/.3))
    return im,ov
def otro(t,P):
    im=CO.frame(clamp(.3+.6*t,0,3.95),zoom=1.05,cx=.4,cy=.6)
    def ov(c):
        velo(c); cab(c,"TAMBIÉN EL ARCO",t+1,340,116); cab(c,"DEL DE AL LADO",t+1,475,124,YEL); sticker(c,"sorpresa",t,840,1480,.92,face=-1); a=min(1,t/.4); c.save(); uv(c,t,300,1020,690,930,.95*eo((t-.4)/.5),2); c.restore(); pill(c,"MAMPARA O CARETA",400,1420,62,GREEN,DARK,pop(t,cuando(P,"compañero")-.1))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; L=(("18:00","miras el arco","no duele"),("00:00","la capa se cae","empieza"),("03:00","arena, lágrimas","médico"),("+ 2 días","curado","lo normal"))
    def ov(c):
        cab(c,"OJO DE ARCO, HORA A HORA",t+1,290,84,YEL); q=eo((t-.1)/.6); c.drawLine(150,400,150,400+560*q,PT((90,100,130),1,stroke=10))
        for i,(h,a,b) in enumerate(L):
            k=eo((t-.12-.12*i)/.25); y=352+172*i
            if k>0: c.drawCircle(150,y+76,30*k,PT((6,9,18))); c.drawCircle(150,y+76,22*k,PT((GREEN,ORANGE,RED,GREEN)[i])); c.save(); c.translate(900*(1-k),0); rr(c,215,y+8,1030,y+150,30,(0,0,0),.5); rr(c,215,y,1030,y+144,30,(242,244,250)); ts(c,h,250,y+98,72,DARK,al="l",mx=250); ts(c,a,530,y+66,48,DARK,al="l",mx=480); ts(c,b,530,y+118,42,(190,70,20),al="l",mx=480); c.restore()
        pill(c,"MÁNDASELO AL QUE PUNTEA",410,1115,46,YEL,DARK,pop(t,.45)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿TE HA PASADO?",330,1225,58,WHITE,DARK,pop(t,t2+.1)); pill(c,"Guía gratis en mi perfil",380,1340,54,ORANGE,DARK,pop(t,t3+.05)); sticker(c,"senalar" if t>t3 else "miedo" if t>t2 else "negar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
    return BG,ov
M=Montaje(D,dict(hook=hook,quema=quema,medio=medio,capa=capa,noche=noche,hacer=hacer,otro=otro,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("hook")+1.3)*30),round((wd("quema","quemado")-.2)*30)]
if __name__=="__main__":
    ev=[("arco_encendido_zap",.08,.6),("golpe_metal_seco",wd("hook","careta")-.5,.4)]+[("clic_contador",f2("hook")+.1+.13*i,.6) for i in range(10)]+[("impacto_grave",f2("hook")+1.35,1.),("arco_encendido_zap",T0["quema"]+.1,.4),("whoosh_metal",wd("quema","quemado")-.2,.5),("impacto_grave",T0["medio"]+.05,.7)]+[("clic_contador",T0["capa"]+.3*i,.4) for i in range(9)]+[("impacto_grave",wd("capa","nervios")-.1,.6)]+[("golpe_metal_seco",wd("noche",s)-.1,.5) for s in("arena","lágrimas","aguantas")]+[("golpe_metal_seco",wd("hacer","frotes")-.25,.5),("clic_contador",wd("hacer","lentillas")-.25,.7),("clic_contador",wd("hacer","médico")-.25,.7),("ding_acierto",f2("hacer")+.1,.5),("arco_encendido_zap",T0["otro"]+.1,.4)]+[("clic_contador",T0["cierre"]+.12+.12*i,.4) for i in range(4)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,f2("hook"),.14),("arco_soldadura_loop",T0["quema"],wd("quema","quemado"),.12),("arco_soldadura_loop",T0["otro"],T0["cierre"],.12)])
