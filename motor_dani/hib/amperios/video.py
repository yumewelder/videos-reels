import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra2d import *
D="/home/claude/video/hib/amperios"; PN=Clip("x_corte_penetracion"); PG=Clip("e_pegado"); RJ=Clip("x_al_rojo"); CO=Clip("e_corto"); AB=Clip("x_corte_abombado"); MO=Clip("x_corte_mordeduras")
BG=desenfoque(RJ.frame(2.),.42)
def hook(t,P):
    tp=P["fr"][1]["t"]-.08; tr=cuando(P,"si",1)-.1 if len([1 for f in P["fr"] for w in f["w"] if w[0].lower().startswith("si")])>1 else cuando(P,"pasas")-.3
    if t<tp: im=PN.frame(clamp(.1+.55*t,0,1.5) if PN.dur<2 else clamp(.1+.6*t,0,PN.dur-.05),zoom=1.12+.02*t,cx=.5,cy=.55)
    elif t<tr: im=PG.frame(clamp(1.0+1.1*(t-tp),0,3.95),zoom=1.12,cx=.5,cy=.5)
    else: im=RJ.frame(clamp(1.4+1.2*(t-tr),0,RJ.dur-.05),zoom=1.05+.02*(t-tr),cx=.55,cy=.55)
    def ov(c):
        tit(c,t,"¿CUÁNTOS AMPERIOS","LE PONGO?",92,124)
        if t<tp: dial(c,820,1190,.5+.42*math.sin(t*3.1),t,pop(t,.05),190); tx(c,"?",540,1330,260,YEL,pop(t,.5)) if 0 else None
        elif t<tr: pill(c,"POCOS: SE PEGA",W/2,1390,84,CY,DARK,pop(t,tp)); dial(c,215,1130,lerp(.5,.10,eo((t-tp)/.4)),t,1,140)
        else: pill(c,"DE MÁS: AL ROJO",W/2,1390,84,RED,WHITE,pop(t,tr)); dial(c,215,1130,lerp(.10,.95,eo((t-tr)/.4)),t,1,140)
    return im,ov
def caja(c,x,y,k,t):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(-3+1.2*math.sin(t*2)); rr(c,-330,-190,336,214,26,(0,0,0),.5); p=skia.Path(); p.addRoundRect(skia.Rect(-330,-200,330,200),26,26); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-200),skia.Point(0,200)],[skia.Color(238,150,50),skia.Color(196,98,22)]))); rr(c,-300,-60,300,176,16,(248,244,234)); ts(c,"ELECTRODOS 6013",0,-100,58,WHITE,mx=600); ts(c,"Ø 3,2 mm",0,40,92,DARK); q=.5+.5*math.sin(t*7); rr(c,-210,68,210,156,20,YEL); ts(c,"90–130 A",0,134,66,DARK); rr(c,-218,60,218,164,24,RED,.35+.6*q,8); c.restore()
def promesa(t,P):
    tb=cuando(P,"antes")-.1
    def ov(c):
        tx(c,"HAY UNA CUENTA",W/2,320,104,WHITE,min(1,t/.1)); tx(c,"MUY FÁCIL",W/2,440,124,YEL,min(1,t/.1))
        if t<tb: k=pop(t,.15); c.save(); c.translate(W/2,900); c.scale(k,k); tx(c,"mm × ? = A",0,0,150,WHITE); c.restore()
        else: caja(c,W/2,900,pop(t,tb)*1.25,t); pill(c,"PRIMERO, LA CAJA",W/2,1340,74,ORANGE,DARK,pop(t,tb+.15))
    return BG,ov
FI=[("2,5","60–90 A",2.5),("3,2","90–130 A",3.2),("4","120–180 A",4.0)]
def tablaR(t,P):
    tt=[f["t"]-.05 for f in P["fr"]]
    def ov(c):
        tx(c,"LO QUE PONE LA CAJA",W/2,300,84,WHITE,min(1,t/.1)); tx(c,"(6013, orientativo)",W/2,370,44,(205,214,232),min(1,t/.1)); act=sum(t>=x for x in tt)-1
        for i,(a,b,d) in enumerate(FI):
            y=450+310*i; k=pop(t,tt[i])
            if not tarj(c,50,y,1030,y+270,k*(1.0+.012*(i==act)*math.sin(t*6)),(255,236,200) if i==act else (232,236,244),borde=ORANGE if i==act else None): continue
            r=d*15; yy=y+88; p=skia.Path(); p.addRoundRect(skia.Rect(170,yy-r,480,yy+r),8,8); rr(c,90,yy-r*.55,180,yy+r*.55,4,(150,156,172)); rr(c,90,yy-r*.55,180,yy+r*.55,4,(8,11,20),.9,4); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,yy-r),skia.Point(0,yy+r)],[skia.Color(226,206,166),skia.Color(150,128,94)]))); c.drawPath(p,PT((8,11,20),.9,stroke=5)); h=math.sin(t*22+i)*.5+.5
            if i==act: c.drawCircle(486,yy,r*1.25,PT((255,190,80),.35+.3*h,blur=22)); c.drawCircle(484,yy,r*.62,PT((255,250,220)))
            ts(c,a+" mm",90,y+236,78,DARK,al="l"); ts(c,b,995,y+182,92,(200,60,20),al="r",mx=440); c.restore()
    return BG,ov
def cuenta(t,P):
    tm=cuando(P,"multiplica")-.1; t2=P["fr"][1]["t"]; tr=cuando(P,"noventa")-.2; im=cv2.convertScaleAbs(PN.frame(PN.dur*(.05+.9*clamp(t/P["dur"])),zoom=1.12+.015*t),alpha=.62)
    def ov(c):
        velo(c,0,520,190); tx(c,"¿SIN CAJA?" if t<tm else "LA CUENTA",W/2,310,130,YEL,min(1,t/.1))
        def ln(s,y,k,col):
            if k>.01: sz=min(168,960*168/F(168).measureText(s)); c.save(); c.translate(W/2,y); c.scale(k,k); tx(c,s,0,0,sz,col); c.restore()
        ln("mm × 30",720,pop(t,tm),WHITE)
        if t>=t2: ln("3,2 × 30",920,pop(t,t2),WHITE); 
        if t>=tr:
            k=pop(t,tr); c.save(); c.translate(W/2,1170); c.scale(k,k); rr(c,-300,-130,306,146,50,(0,0,0),.5); rr(c,-300,-140,300,130,50,GREEN); ts(c,"96 A",0,66,200,(8,30,16)); c.restore(); pill(c,"AQUÍ EMPIEZAS",W/2,1390,62,DARK,WHITE,pop(t,tr+.25))
    return im,ov
def cordon(t,P):
    t2=P["fr"][1]["t"]-.05; tb=cuando(P,"si",1 if [w[0] for f in P["fr"] for w in f["w"]].count("Si")>1 else 0)-.08
    if t<t2: im=CO.frame(clamp(.2+.8*t,0,3.95),zoom=1.10+.02*t,cx=.5,cy=.6)
    elif t<tb: x=t-t2; im=AB.frame(clamp(1.0+.8*x,0,AB.dur-.05),zoom=1.25+.03*x,cx=.45,cy=.55)
    else: x=t-tb; im=MO.frame(clamp(1.2+.7*x,0,MO.dur-.05),zoom=1.15+.03*x,cx=.5,cy=.55)
    def ov(c):
        velo(c,0,500,180)
        if t<t2: tx(c,"SUBE POCO A POCO",W/2,310,96,WHITE,min(1,t/.1)); dial(c,840,1180,lerp(.30,.52,ss(t,.5,2.6)),t,pop(t,.1),180); pill(c,"MIRA EL CORDÓN",400,1390,62,YEL,DARK,pop(t,cuando(P,"mirando")-.1))
        elif t<tb: tx(c,"ALTO Y ESTRECHO",W/2,310,104,WHITE); pill(c,"TE FALTA: SUBE",W/2,1390,88,CY,DARK,pop(t,cuando(P,"falta")-.25))
        else: tx(c,"MUERDE LOS BORDES",W/2,310,92,WHITE); pill(c,"TE SOBRA: BAJA",W/2,1390,88,RED,WHITE,pop(t,cuando(P,"sobra")-.25))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; im=cv2.convertScaleAbs(CO.frame(clamp(.3+.5*t,0,3.95),zoom=1.05+.012*t),alpha=.42)
    def ov(c): tx(c,"mm × 30 = AMPERIOS",W/2,310,88,YEL,min(1,t/.1)); tabla(c,t,430,("Ø mm","EMPIEZA","RANGO"),(("2,5","75 A","60–90"),("3,2","96 A","90–130"),("4","120 A","120–180")),(190,500,840),h=140); tx(c,"6013 orientativo: manda la caja",W/2,1075,44,(205,214,232),eo((t-.8)/.3)); pie(c,t,P,"¿QUÉ DIÁMETRO USAS?",t2,t3,y=1310)
    return im,ov
M=Montaje(D,dict(hook=hook,promesa=promesa,tabla=tablaR,cuenta=cuenta,cordon=cordon,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
SI=lambda i:w(i,"si",1)
M.cortes+=[round((f2("hook")-.08)*30),round((SI("hook")-.1)*30),round((f2("cordon")-.05)*30),round((SI("cordon")-.08)*30)]
if __name__=="__main__":
    ev=[("clic_contador",.1,.7),("golpe_metal_seco",f2("hook")+.35,.7),("golpe_metal_seco",f2("hook")+1.0,.6),("impacto_grave",SI("hook"),.6),("clic_contador",T0["promesa"]+.2,.6),("impacto_grave",w("promesa","antes"),.5)]+[("clic_contador",f2("tabla",i),.7) for i in range(3)]+[("impacto_grave",w("cuenta","multiplica")-.1,.55),("clic_contador",f2("cuenta"),.7),("ding_acierto",w("cuenta","noventa")-.15,.6),("clic_contador",w("cordon","mirando")-.1,.6),("ding_acierto",w("cordon","falta")-.2,.35),("golpe_metal_seco",w("cordon","sobra")-.2,.5)]+[("clic_contador",T0["cierre"]+.2+.1*i,.5) for i in range(3)]
    g=[("arco_soldadura_loop",0,f2("hook"),.18),("arco_soldadura_loop",SI("hook"),T0["promesa"],.22),("arco_soldadura_loop",T0["cuenta"],T0["cuenta"]+Q["cuenta"]["dur"],.10),("arco_soldadura_loop",T0["cordon"],f2("cordon"),.17)]; cli(M,Q,T0,D,ev,g)
