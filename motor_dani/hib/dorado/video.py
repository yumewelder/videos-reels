import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/dorado"
NE,DO,AZ,BL,RO=(26,28,36),(238,176,58),(40,96,214),(236,236,232),(214,30,34)
U4=Clip("u_cuatro"); UD=Clip("u_dorado"); UP=Clip("u_probetas"); FA=Clip("t_falla"); PE=Clip("u_peinado"); IN=Clip("i_dorado"); AL=Clip("t_alu"); AP=Clip("t_aporte"); BG=desenfoque(UD.frame(2.5),.5)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=U4.frame(clamp(.12+.46*t if t<t2 else 1.88+.72*(t-t2),0,3.95),zoom=1.04+.012*t)
    def ov(c):
        velo(c,0,620,225)
        if t<t2: cab(c,"3 LLEVAN",t+1,290,112); cab(c,"LO MISMO",t+1,412,124,YEL); pill(c,"¿CUÁLES?",W/2,1395,92,WHITE,DARK,pop(t,1.1)*(1+.03*math.sin(t*7)))
        else: cab(c,"EL OTRO",t-t2+1,290,112); cab(c,"TE LA PUEDE LIAR",t-t2+1,408,108,(255,110,80)); pill(c,"¿CUÁL ES?",W/2,1395,96,RED,WHITE,pop(t,cuando(P,"cuarto")+.25))
    return im,ov
def lantano(t,P):
    t2=P["fr"][1]["t"]-.05; tl=cuando(P,"lantano")-.15; n=[P["fr"][1]["t"]-.02,cuando(P,"uno,",0) if False else P["fr"][1]["w"][1][1]-.08,cuando(P,"dos")-.08]; im=UP.frame(clamp(.05+.42*t if t<t2 else .05+.42*t2+.35*(t-t2),0,3.95),zoom=1.12+.01*t,cx=.5,cy=.46)
    def ov(c):
        velo(c); cab(c,"LANTANO" if t>tl else "NEGRO, DORADO Y AZUL",t-tl+1 if t>tl else t+1,305,140 if t>tl else 86,YEL if t>tl else WHITE); t>tl+.4 and cab(c,"SOLO CAMBIA LA CANTIDAD",t-tl+.6,390,62)
        for i,(s,x,bg,fg) in enumerate((("1 %",215,NE,WHITE),("1,5 %",540,DO,DARK),("2 %",865,AZ,WHITE))): pill(c,s,x,1385,84,bg,fg,pop(t,n[i]))
    return im,ov
def dorado(t,P):
    t2=P["fr"][1]["t"]-.05; q=[cuando(P,s)-.12 for s in("acero","inoxidable","aluminio")]
    if t<q[0]: im=UD.frame(clamp(.02+.62*t,0,3.95),zoom=1.02+.004*t,cx=.1,cy=.42)
    else: i=sum(t>=x for x in q)-1; im=(PE,IN,AL)[i].frame(clamp((.6,.8,.9)[i]+.6*(t-q[i]),0,3.95),zoom=1.08)
    def ov(c):
        velo(c)
        if t<q[0]: cab(c,"EL DORADO",t+1,330,150,DO); pill(c,"COMO EL ROJO",W/2,1255,86,RO,WHITE,pop(t,cuando(P,"rojo")-.35)); pill(c,"PERO SIN TORIO",W/2,1395,86,GREEN,DARK,pop(t,cuando(P,"sin")-.1))
        else:
            for i,s in enumerate(("ACERO","INOXIDABLE","ALUMINIO")):
                if t>=q[i] and (i==2 or t<q[i+1]): cab(c,s,t-q[i]+1,360,150,YEL); stamp(c,1,W/2,1340,pop(t,q[i]+.05)*1.1)
    return im,ov
def medio(t,P):
    ta=cuando(P,"dorado")-.12; tb=cuando(P,"azul")-.12
    def ov(c): cab(c,"ENTONCES,",t+1,370,96); cab(c,"¿CUÁL COMPRO?",t+1,500,130,YEL); tung(c,W/2-30,800,820,DO,pop(t,ta-.25),-4,56); tung(c,W/2+30,1180,820,AZ,pop(t,tb-.2),4,56); c.save(); c.translate(W/2,990); k=pop(t,.25)*(1+.05*math.sin(t*9)); c.scale(k,k); c.drawCircle(0,8,92,PT((0,0,0),.5,blur=10)); c.drawCircle(0,0,90,PT(RED)); ts(c,"VS",0,34,96,WHITE); c.restore()
    return BG,ov
def resp(t,P):
    t2=P["fr"][1]["t"]-.05; im=AP.frame(clamp(.3+.6*t,0,3.95),zoom=1.10) if t<t2 else BG
    def ov(c):
        velo(c)
        if t<t2: cab(c,"SOLDANDO A MANO",t+1,350,112); pill(c,"CASI NO SE NOTA",W/2,1390,96,GREEN,DARK,pop(t,cuando(P,"casi")-.1))
        else:
            u=t-t2; cab(c,"SI YA TIENES UNO",u+1,350,108); cab(c,"AHORRA",u+1,510,190,GREEN); tung(c,W/2,790,820,DO,1,-3,54); tung(c,W/2,1090,820,AZ,1,3,54); stamp(c,1,800,790,pop(t,t2+.35)*.9); stamp(c,0,800,1090,pop(t,cuando(P,"no",0) if u>.6 else 99)*.9); pill(c,"NO COMPRES EL OTRO",W/2,1390,80,WHITE,DARK,pop(t,cuando(P,"compres")-.15))
    return im,ov
def blanco(t,P):
    t2=P["fr"][1]["t"]-.05; ta=cuando(P,"aluminio")-.7; im=U4.frame(clamp(1.9+.7*t,0,3.1),zoom=1.55,cx=.40,cy=.72) if t<ta else AL.frame(clamp(1.6+.6*(t-ta),0,3.95),zoom=1.08) if t<t2 else FA.frame(clamp(.05+(t-t2)*1.05,0,3.95),zoom=1.08)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"EL BLANCO",t+1,330,160); pill(c,"LLEVA CIRCONIO",W/2,1255,80,WHITE,DARK,pop(t,cuando(P,"circonio")-.3)); pill(c,"ALUMINIO, EN ALTERNA",W/2,1395,76,GREEN,DARK,pop(t,ta+.12))
        else: cab(c,"EN ACERO",t-t2+1,330,160,YEL); cab(c,"CORRIENTE CONTINUA",t-t2+1,450,80); pill(c,"ENCIENDE MAL",W/2,1390,104,RED,WHITE,pop(t,cuando(P,"enciende")-.12))
    return im,ov
def codigo(t,P):
    tc=cuando(P,"código")-.2
    def ov(c):
        cab(c,"¿SOLO EL COLOR?" if t<tc else "MIRA EL CÓDIGO",t+1 if t<tc else t-tc+1,360,120,WHITE if t<tc else YEL); c.save(); c.translate(W/2,900); c.rotate(-2+1.2*math.sin(t*1.6)); k=.94+.06*eo(t/.3); c.scale(k,k); rr(c,-400,-330,410,350,40,(0,0,0),.55); rr(c,-400,-340,400,330,40,(30,38,62)); rr(c,-400,-340,400,-190,40,DO); c.drawRect(skia.Rect(-400,-240,400,-190),PT(DO)); ts(c,"TUNGSTENO TIG",0,-238,76,DARK,mx=720); rr(c,-340,-140,340,130,24,(242,244,250)); ts(c,"WL15",0,60,220,DARK,mx=620); ts(c,"2,4 × 175 mm   ·   10 uds.",0,240,46,(196,204,224),mx=700)
        if t>tc: rr(c,-356,-156,356,146,32,RED,1,14+4*math.sin(t*10))
        c.restore(); pill(c,"EN LA CAJA",W/2,1395,92,GREEN,DARK,pop(t,cuando(P,"caja")-.12))
    return BG,ov
R=((NE,"NEGRO","WL10","casi todo"),(DO,"DORADO","WL15","casi todo"),(AZ,"AZUL","WL20","casi todo"),(BL,"BLANCO","WZ8","solo aluminio, CA"))
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"GUÁRDATE LOS CÓDIGOS",t+1,300,92,YEL)
        for i,(co,a,b,d) in enumerate(R):
            k=eo((t-.05-.08*i)/.25); y=350+168*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+8,1030,y+158,28,(0,0,0),.45); p=skia.Path(); p.addRoundRect(skia.Rect(50,y,1030,y+150),28,28); c.drawPath(p,PT((224,229,240) if i==3 else (240,243,249))); c.save(); c.clipPath(p,True); c.drawRect(skia.Rect(50,y,140,y+150),PT(co if i!=3 else (255,255,255))); c.restore(); ts(c,a,170,y+66,50,(84,92,116),al="l",mx=330); ts(c,b,170,y+130,68,DARK,al="l",mx=330); ts(c,d,1000,y+96,56,(200,40,30) if i==3 else (24,120,70),al="r",mx=480); c.restore()
        if t<t3: pill(c,"MÁNDASELO AL QUE COMPRA POR COLOR",450,1125,36,YEL,DARK,pop(t,.4)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿CUÁL USAS TÚ?",320,1240,56,DARK,WHITE,pop(t,t2+.1)); sticker(c,"pensar" if t>t2 else "senalar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,0)
    return oscuro(U4.frame(clamp(.8+.3*t,0,1.85),zoom=1.1),.4),ov
M=Montaje(D,dict(hook=hook,lantano=lantano,dorado=dorado,medio=medio,resp=resp,blanco=blanco,codigo=codigo,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round(z*30) for z in(wd("dorado","acero")-.12,wd("dorado","inoxidable")-.12,wd("dorado","aluminio")-.12,f2("resp")-.05,wd("blanco","aluminio")-.7,f2("blanco")-.05)]
if __name__=="__main__":
    w1=T0["lantano"]+Q["lantano"]["fr"][1]["w"][1][1]
    ev=[("golpe_metal_seco",.05+.12*i,.35) for i in range(4)]+[("impacto_grave",f2("hook")-.05,.7),("clic_contador",f2("lantano"),.7),("clic_contador",w1-.05,.8),("clic_contador",wd("lantano","dos")-.05,.9),("golpe_metal_seco",T0["dorado"]+.2,.4),("golpe_metal_seco",wd("dorado","rojo")-.3,.4),("ding_acierto",wd("dorado","sin")-.05,.4)]+[("clic_contador",wd("dorado",s)-.08,.7) for s in("acero","inoxidable","aluminio")]+[("impacto_grave",T0["medio"]+.25,.7),("golpe_metal_seco",f2("resp")+.35,.5),("golpe_metal_seco",wd("resp","compres")-.1,.5),("impacto_grave",T0["blanco"]+.05,.7)]+[("arco_encendido_zap",f2("blanco")+q,.55) for q in(.15,.45,.9,1.45,2.05)]+[("golpe_metal_seco",wd("codigo","código")-.15,.6)]+[("clic_contador",T0["cierre"]+.08*i,.4) for i in range(4)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",wd("dorado","acero"),T0["medio"],.11),("arco_soldadura_loop",T0["resp"],f2("resp"),.10)])
