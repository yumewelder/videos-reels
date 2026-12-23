import sys; sys.path.insert(0,"/home/claude/video/hib"); from hib_lib import *
D="/home/claude/video/hib/tuberia"; DE=Clip("u_dentro"); BI=Clip("u_bisel"); MO=Clip("u_montaje"); RA=Clip("u_raiz"); CO=Clip("u_corte"); PE=Clip("u_peinado"); FI=Clip("u_final")
RO,WL,LD,G2=3.6,.9,.14,.13; RI=RO-WL; TOP=G2+(WL-LD)*math.tan(math.radians(37.5)); pol=lambda x,r,g:(x,r*math.sin(math.radians(g)),r*math.cos(math.radians(g)))
def fase(c,n,t,s):
    """cabecera: paso grande con línea de progreso"""
    k=eo(t/.3); tx(c,s,W/2,300,112,WHITE,k); y=372
    for i in range(5): x=W/2+(i-2)*128; rr(c,x-54,y-9,x+54,y+9,9,(6,9,18),.75); rr(c,x-50,y-6,x+50,y+6,6,ORANGE if i<n-1 else (96,106,132)); 
    x=W/2+(n-3)*128; rr(c,x-50,y-6,x-50+100*k,y+6,6,ORANGE)
def argon(c,t,cl,u,kw,al,n=46):
    """gas cian que llena el interior del tubo"""
    for i in range(n):
        h=lambda q:(math.sin(i*91.7+q*37.3)*43758.5453)%1; ph=(t*(.16+.10*h(1))+h(2))%1; r=.35+2.0*h(3)**.6; a=h(4)*360+40*ph; X=4.2-7.2*ph
        x,y=cl.punto(u,pol(X,r,a),**kw); x2,y2=cl.punto(u,pol(X+.55,r,a-3),**kw); q=al*math.sin(math.pi*ph)**.7
        if -50<x<1130 and 420<y<1480: c.drawLine(x2,y2,x,y,PT(CY,q*.40,stroke=16,blur=7)); c.drawLine(x2,y2,x,y,PT((205,240,255),q*.85,stroke=4))
def hook(t,P):
    v=.60; u=.25+v*t; t2=P["fr"][1]["t"]; kw=dict(zoom=1.0+.09*ss(t,t2-.2,t2+.5),cx=.5,cy=.50); im=DE.frame(u,**kw)
    def ov(c):
        p=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,520)],[skia.Color(4,7,16,215),skia.Color(4,7,16,0)])); c.drawRect(skia.Rect(0,0,W,520),p); k=.88+.12*back((t+.1)/.25); c.save(); c.translate(W/2,235); c.scale(k,k); tx(c,"ASÍ SE SUELDA UN TUBO",0,0,76,WHITE); tx(c,"VISTO DESDE DENTRO",0,104,84,YEL); c.restore()
        if t>t2: pill(c,"ESTO DECIDE SI VALE",W/2,1400,64,ORANGE,DARK,pop(t,t2+.35))
        p=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,1430),skia.Point(0,1560)],[skia.Color(4,7,16,0),skia.Color(4,7,16,150)])); 
    return im,ov
def bisel(t,P):
    u=clamp(.25+.62*t,0,3.93); t2=P["fr"][1]["t"]; kw=dict(zoom=1.04+.02*t,cx=.45,cy=.55); im=BI.frame(u,**kw); tb=cuando(P,"bisel")-.1
    def ov(c):
        fase(c,1,t,"EL BISEL")
        if t>tb: q=BI.punto(u,pol(.27,3.2,-62),**kw); arrow(c,360,1300,q[0],q[1],(t-tb)/.3,YEL); pill(c,"BORDE INCLINADO",360,1370,60,YEL,DARK,pop(t,tb+.05))
    return im,ov
def montaje(t,P):
    t2=P["fr"][1]["t"]; ts=cuando(P,"dos")-.1
    u=1.25*ss(t,.0,1.5) if t<t2-.25 else 1.25+(t-t2+.25)*1.12; kw=dict(zoom=1.0+.40*ss(t,1.0,1.8)*(1-ss(t,t2-.35,t2+.1)),cx=.5,cy=.50); im=MO.frame(clamp(u,0,3.95),**kw)
    def ov(c):
        fase(c,2,t,"MONTAJE")
        if ts<t<t2-.15:
            g=-52; a=MO.punto(u,pol(-G2,RI+LD,g),**kw); b=MO.punto(u,pol(G2,RI+LD,g),**kw); k=eo((t-ts)/.3); y=(a[1]+b[1])/2
            for x0,sg in((a[0],-1),(b[0],1)): arrow(c,x0+sg*(190),y,x0+sg*(190-172*k),y,1 if k>.02 else 0,GREEN)
            pill(c,"2–3 mm",W/2,1390,96,GREEN,(10,30,18),pop(t,ts+.05))
        if t>t2: pill(c,"PUNTOS",W/2,1390,90,ORANGE,DARK,pop(t,cuando(P,"puntos")-.15))
    return im,ov
def raiz(t,P):
    t2=P["fr"][1]["t"]; ta=cuando(P,"asoma")-.25; u=clamp(.05+.70*t,0,3.95)
    if t<ta: kw=dict(zoom=1.0+.03*t,cx=.5,cy=.58); im=RA.frame(u,**kw)
    else: x=t-ta; kw=dict(zoom=1.45+.05*x,cx=.80,cy=.38); u=1.7+.55*x; im=DE.frame(u,**kw)
    def ov(c):
        fase(c,3,t,"LA RAÍZ")
        if t2<t<ta: pill(c,"VARILLA A TOQUES",W/2,1400,66,YEL,DARK,pop(t,cuando(P,"toques")-.3))
        elif t>=ta: pill(c,"POR DENTRO",W/2,1400,84,YEL,DARK,pop(t,ta+.15))
    return im,ov
def oxida(im,u,kw,k):
    """vuelve gris oscuro y mate el cordón de raíz (solo la corona donde está el cordón)"""
    pts=[np.array([DE.punto(u,pol(x,RI-.06,g),**kw) for g in np.linspace(-176,-118+46*u-9,60)],np.float32) for x in(-.31,.33)]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.vstack([pts[0],pts[1][::-1]])*8).astype(np.int32)],255,cv2.LINE_AA,3); m=cv2.GaussianBlur(m,(0,0),5)
    hot=cv2.GaussianBlur(cv2.threshold(im[...,2],0,255,cv2.THRESH_BINARY)[1],(0,0),1); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); rng=RUG; d=cv2.multiply(g,rng,scale=1/255*.70); d=cv2.merge([cv2.convertScaleAbs(d,alpha=1.06),d,cv2.convertScaleAbs(d,alpha=.98)]); M_=cv2.merge([cv2.convertScaleAbs(m,alpha=k)]*3); return cv2.add(cv2.multiply(im,255-M_,scale=1/255),cv2.multiply(d,M_,scale=1/255))
_r=np.random.default_rng(3); RUG=cv2.resize(_r.normal(size=(H//9,W//9)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)+.8*cv2.resize(_r.normal(size=(H//4,W//4)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); RUG=np.clip(118+RUG*36,0,255).astype(np.uint8)
def dentro(t,P):
    t2=P["fr"][1]["t"]; u=clamp(2.55+.24*t,0,3.95); kw=dict(zoom=1.10+.02*t,cx=.62,cy=.45); im=DE.frame(u,**kw); ko=ss(t,t2+.1,t2+1.0); tg=cuando(P,"argón")-.9
    if ko>0: im=oxida(im,u,kw,ko)
    def ov(c):
        fase(c,3,t,"LA RAÍZ"); al=ss(t,.25,1.0)*(1-ss(t,t2-.1,t2+.4)); 
        if al>0: argon(c,t+3,DE,u,kw,al)
        if t<t2: pill(c,"INOX: ARGÓN DENTRO",W/2,1400,70,CY,DARK,pop(t,tg))
        else: pill(c,"SIN ARGÓN: OXIDADA",W/2,1400,70,RED,WHITE,pop(t,t2+.25)); stamp(c,False,900,1230,pop(t,t2+.7)*.9)
    return im,ov
def corte(t,P):
    u=clamp(1.95+.58*t,0,3.9); kw=dict(zoom=1.12,cx=.5,cy=.42); im=CO.frame(u,**kw)
    def ov(c): fase(c,4,t,"RELLENO"); pill(c,"CAPA A CAPA",W/2,1380,76,YEL,DARK,pop(t,cuando(P,"capa")-.1))
    return im,ov
def peinado(t,P):
    u=clamp(.1+t,0,3.95); kw=dict(zoom=1.0,cx=.5,cy=.6); im=PE.frame(u,**kw); tl=cuando(P,"lado")-.35
    def ov(c):
        fase(c,5,t,"PEINADO")
        if t>tl: s=math.sin((u+7)*6.4); k=eo((t-tl)/.3); y=1395; rr(c,W/2-330*k,y-9,W/2+330*k,y+9,9,(6,9,18),.8); rr(c,W/2-326*k,y-5,W/2+326*k,y+5,5,WHITE); c.drawCircle(W/2+300*s*k,y,40,PT((6,9,18),.9)); c.drawCircle(W/2+300*s*k,y,32,PT(YEL))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; im=FI.frame(clamp(.05+.57*t,0,3.95),zoom=1.0,cx=.5,cy=.5)
    def ov(c):
        k=back((t+.08)/.3); c.save(); c.translate(W/2,260); c.scale(k,k); tx(c,"¿TE ATREVERÍAS",0,0,104,WHITE); tx(c,"CON UN TUBO?",0,116,116,YEL); c.restore()
        pill(c,"GUÁRDALO",250,1210,62,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6)))
        if t>t2: pill(c,"COMENTA: SÍ o NO",330,1325,56,DARK,WHITE,pop(t,t2+.1))
        if t>t3: pill(c,"Guía gratis en mi perfil",360,1430,50,ORANGE,DARK,pop(t,t3+.1))
        if t>.9: sticker(c,"presentar" if t<t2 else "senalar" if t>t3 else "encogerse",t,915,1475+560*(1-eo((t-.9)/.4)),.64,face=-1)
    return im,ov
M=Montaje(D,dict(hook=hook,bisel=bisel,montaje=montaje,raiz=raiz,dentro=dentro,corte=corte,peinado=peinado,cierre=cierre))
T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}
M.cortes+=[round((T0["raiz"]+cuando(Q["raiz"],"asoma")-.25)*30)]
if __name__=="__main__":
    a=sys.argv[1]
    if a=="st": M.stills([int(x) for x in sys.argv[2].split(",")],col=6)
    elif a=="r": M.render(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif a=="tot": print(M.tot)
    elif a=="a":
        c=lambda i,w,n=0:T0[i]+cuando(Q[i],w,n); f2=lambda i:T0[i]+Q[i]["fr"][1]["t"]; ev=[("whoosh_metal",q/30-.12,.40) for q in M.cortes]
        tp=f2("montaje")-.25
        ev+=[("golpe_metal_seco",f2("hook")+.35,.5),("radial_corte",T0["bisel"]+.05,.42,5.4),("clic_contador",c("bisel","bisel"),.7),("golpe_metal_seco",T0["montaje"]+.95,.7),("ding_acierto",c("montaje","dos")-.05,.45)]+[("arco_encendido_zap",tp+(x-1.25)/1.12,.5) for x in(1.35,2.15,2.95) if tp+(x-1.25)/1.12<T0["raiz"]-.2]
        ev+=[("clic_contador",c("raiz","toques")-.3,.7),("ding_acierto",c("raiz","asoma")-.1,.4),("clic_contador",c("dentro","argón")-.9,.7),("impacto_grave",f2("dentro")+.85,.45),("clic_contador",c("corte","capa")-.1,.7),("clic_contador",c("peinado","lado")-.3,.6),("ding_acierto",T0["cierre"]+.4,.45)]
        g=[("arco_soldadura_loop",0,T0["bisel"],.13),("gas_siseo_loop",0,T0["bisel"],.10),("arco_soldadura_loop",T0["raiz"],T0["dentro"],.15),("gas_siseo_loop",T0["raiz"],f2("dentro")-.3,.12),("arco_soldadura_loop",T0["corte"],T0["cierre"],.15),("gas_siseo_loop",T0["corte"],T0["cierre"],.10)]; sonido(D,ev,M.tot,g)
