import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/torio"; AF=Clip("t_afilar"); AP=Clip("t_aporte"); BG=desenfoque(AP.frame(1.),.45); RO=(214,30,34); AZ=(40,96,214); GR=(132,138,150); VE=(40,160,80)
def hook(t,P):
    t2=P["fr"][1]["t"]; te=cuando(P,"esto")-.15 if [1 for f in P["fr"] for w in f["w"] if w[0].lower().startswith("esto")] else P["dur"]-.6; im=AF.frame(clamp(.5+.85*t,0,3.95),zoom=1.08+.02*t,cx=.5,cy=.55)
    def ov(c):
        tit(c,t,"¿TU TUNGSTENO TIENE","LA PUNTA ROJA?",86,122)
        if t<t2+.2: tung(c,540,1330,860,RO,.6+.4*eo((t+.1)/.2),-3+2*math.sin(t*3),36)
        elif t>te: slam(c,"AFILARLO",t,te,1390,RED,170)
        else: pill(c,"SOLDAR, NO",W/2,1390,84,GREEN,DARK,pop(t,t2+.2))
    return im,ov
def que(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        cab(c,"ROJO = TORIO",t,320,132,YEL)
        for i in range(4):
            u=(t*.6+i/4)%1; c.drawCircle(300,850,60+300*u,PT(YEL,(1-u)*.6,stroke=9))
        tung(c,540,850,900,RO,1,-4+1.5*math.sin(t*2),52)
        if t<t2: pill(c,"UN POCO RADIACTIVO",W/2,1340,80,YEL,DARK,pop(t,cuando(P,"poco")-.1))
        else: pill(c,"EN LA MANO:",W/2,1210,68,DARK,WHITE,pop(t,t2)); pill(c,"RIESGO MÍNIMO",W/2,1350,92,GREEN,DARK,pop(t,cuando(P,"riesgo")-.1))
    return BG,ov
def polvoR(t,P):
    im=AF.frame(clamp(.9+.42*t,0,3.95),zoom=1.22+.012*t,cx=.55,cy=.55)
    def ov(c):
        velo(c); cab(c,"EL PROBLEMA: EL POLVO",t); polvo(c,640,1080,t+3,130,.75); s=cuando(P,"respiras")-.3
        if t<s: pill(c,"NO SE VE, PERO ESTÁ",W/2,1390,72,DARK,WHITE,pop(t,cuando(P,"polvo")-.1))
        else: sticker(c,"nervioso",t,240,1440+500*(1-eo((t-s)/.35)),.75); pill(c,"A LOS PULMONES",650,1390,70,RED,WHITE,pop(t,cuando(P,"pulmones")-.35))
    return im,ov
def usas(t,P):
    im=oscuro(AF.frame(clamp(.6+.6*t,0,3.95),zoom=1.12+.02*t,cx=.5,cy=.55),.55); L=(("ASPIRACIÓN",1,"aspira"),("MASCARILLA",1,"mascarilla"),("PAÑO HÚMEDO",1,"húmedo"),("SOPLAR",0,"soplar"))
    def ov(c):
        cab(c,"SI TODAVÍA LO USAS",t,310,104,YEL)
        for i,(s,ok,p) in enumerate(L):
            k=pop(t,cuando(P,p)-.12); y=500+225*i
            if k>.01: tarj(c,70,y-88,1010,y+88,k); stamp(c,ok,180,y,.78); ts(c,s,300,y+30,84,DARK if ok else (200,30,30),al="l",mx=660); c.restore()
    return im,ov
def cambio(t,P):
    t2=P["fr"][1]["t"]-.05; im=oscuro(AP.frame(clamp(.2+.65*t,0,3.95),zoom=1.08+.015*t),.6)
    def ov(c):
        cab(c,"O CÁMBIALO",t,320,132,YEL); tung(c,540,620,820,RO,pop(t,.1),-2,38)
        if t>cuando(P,"cámbialo")+.3: stamp(c,0,860,620,pop(t,cuando(P,"cámbialo")+.3))
        for y,col,p,s in((900,AZ,"azul","LANTANO"),(1180,GR,"gris","CERIO")):
            k=pop(t,cuando(P,p)-.12); tung(c,540,y,820,col,k,-2+math.sin(t*2),38); stamp(c,1,860,y,k); pill(c,s,330,y+105,52,DARK,WHITE,k)
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"¿QUÉ LLEVA CADA UNO?",t,300,96,YEL); tabla(c,t,370,("COLOR","LLEVA","¿TORIO?"),(("Rojo","Torio","SÍ"),("Azul","Lantano","NO"),("Gris","Cerio","NO"),("Verde","Puro","NO")),(240,560,860),h=132); [c.drawCircle(108,370+132*(i+1)+58,24,PT(q,eo((t-.4-.1*i)/.2))) for i,q in enumerate((RO,AZ,GR,VE))]; pie(c,t,P,"¿DE QUÉ COLOR ES?",t2,t3,y=1310)
    return oscuro(AP.frame(clamp(.2+.5*t,0,3.95),zoom=1.05+.012*t),.42),ov
M=Montaje(D,dict(hook=hook,que=que,polvo=polvoR,usas=usas,cambio=cambio,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
if __name__=="__main__":
    ev=[("impacto_grave",w("hook","esto")-.15,.8),("clic_contador",f2("hook")+.2,.6),("ding_acierto",w("que","riesgo")-.1,.4),("impacto_grave",w("polvo","pulmones")-.3,.6)]+[("ding_acierto" if i<3 else "golpe_metal_seco",w("usas",p)-.1,.35 if i<3 else .7) for i,p in enumerate(("aspira","mascarilla","húmedo","soplar"))]+[("golpe_metal_seco",w("cambio","cámbialo")+.3,.6),("clic_contador",w("cambio","azul")-.1,.7),("clic_contador",w("cambio","gris")-.1,.7)]+[("clic_contador",T0["cierre"]+.2+.1*i,.45) for i in range(4)]
    g=[("radial_corte",0,T0["que"],.13),("radial_corte",T0["polvo"],T0["polvo"]+Q["polvo"]["dur"],.09)]; cli(M,Q,T0,D,ev,g)
