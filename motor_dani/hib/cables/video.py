import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/cables"; CO=Clip("e_corto"); EL=Clip("e_largo"); AB=Clip("x_corte_abombado"); PE=Clip("x_corte_penetracion"); TK=Clip("t_contam"); PB=Clip("p_bola"); BG=desenfoque(CO.frame(1.5),.36); YM=960
def par(t):
    a=CO.frame(clamp(.1+.6*t,0,3.95),zoom=1.05)[430:430+YM]; b=EL.frame(clamp(1.2+.45*t,0,3.95),zoom=1.05)[520:520+H-YM]; return np.vstack([a,b])
def hook(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        c.drawRect(skia.Rect(0,YM-7,W,YM+7),PT(WHITE)); velo(c,0,520,240)
        if t<t2: cab(c,"MISMA MÁQUINA",t+1,310,116); cab(c,"MISMO ELECTRODO",t+1,430,108)
        else: cab(c,"UNO TIENE LOS CABLES",t-t2+1,310,96); cab(c,"AL REVÉS",t-t2+1,440,140,YEL)
        k=pop(t,t2+.1); [tx(c,"?",150,y,190,YEL if (int(t*3)%2==i) else WHITE,k) for i,y in enumerate((830,1190)) if k>.05]
    return par(t),ov
def que(t,P):
    t2=P["fr"][1]["t"]-.05; q=ss(t,t2+.5,t2+1.5)
    def ov(c):
        cab(c,"DOS ENCHUFES" if t<t2 else "¿Y SI LOS CAMBIAS?",t if t<t2 else t-t2,320,124 if t<t2 else 106,YEL); inversor(c,W/2,860,pop(t,-.1)*1.18,t,q)
        if t<t2: anillo(c,W/2-200,1025,88,pop(t,cuando(P,"más")-.15),t,YEL); anillo(c,W/2+200,1025,88,pop(t,cuando(P,"menos")-.15),t,YEL)
    return BG,ov
def porque(t,P):
    t2=P["fr"][1]["t"]-.05; t3=cuando(P,"arco")-.15
    if t<t2: im=PE.frame(PE.dur*clamp(.12+.22*t,0,.97),zoom=1.08+.02*t,cx=.5,cy=.55)
    elif t<t3: x=t-t2; im=AB.frame(clamp(1.3+.6*x,0,AB.dur-.05),zoom=1.26+.03*x,cx=.45,cy=.55)
    else: x=t-t3; im=EL.frame(clamp(1.8+.7*x,0,3.95),zoom=1.10+.02*x)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"EL CALOR CAMBIA",t+1,320,116); cab(c,"DE SITIO",t+1,440,130,YEL)
        elif t<t3: cab(c,"ENTRA MENOS",t-t2+1,340,132); pill(c,"SE QUEDA ARRIBA",W/2,1395,84,RED,WHITE,pop(t,t2+.4))
        else: cab(c,"Y EL ARCO TIEMBLA",t-t3+1,340,112)
    return im,ov
R4=(("7018","electrodo básico",True),("HILO CON GAS","macizo",True),("HILO SIN GAS","tubular: mira la bobina",False),("ANTORCHA TIG","aluminio: va en alterna",False))
def tablaR(t,P):
    tt=[f["t"]-.05 for f in P["fr"]]; act=sum(t>=x for x in tt)-1
    def ov(c): cab(c,"¿A QUÉ ENCHUFE VA?",t+1,310,104,YEL); [fsig(c,400+250*i,236,a,m,eo((t-tt[i])/.25),i==act,t,n) for i,(a,n,m) in enumerate(R4)]
    return oscuro(CO.frame(clamp(.1+.38*t,0,3.95),zoom=1.05+.01*t),.36),ov
def trampa(t,P):
    t2=P["fr"][1]["t"]-.05; im=TK.frame(clamp(.2+.35*t,0,1.1),zoom=1.10+.02*t) if t<t2 else PB.frame(clamp(.3+.8*(t-t2),0,3.95),zoom=1.04+.02*t,cx=.5,cy=.42)
    def ov(c):
        velo(c); 
        if t<t2: cab(c,"ANTORCHA AL",t+1,320,116); cab(c,"POSITIVO",t+1,450,140,RED); signo(c,True,190,1180,86,pop(t,cuando(P,"positivo")-.15))
        else: cab(c,"SE FUNDE LA PUNTA",t-t2+1,340,112); pill(c,"SE HACE UNA BOLA",W/2,1395,84,RED,WHITE,pop(t,cuando(P,"bola")-.3))
    return im,ov
def duda(t,P):
    def ov(c):
        cab(c,"¿DUDAS?",t+1,320,150); cab(c,"MIRA LA CAJA",t+1,460,120,YEL); k=pop(t,.0)*1.3; c.save(); c.translate(W/2,900); c.scale(k,k); c.rotate(-3+1.2*math.sin(t*3)); rr(c,-330,-190,336,214,26,(0,0,0),.5); p=skia.Path(); p.addRoundRect(skia.Rect(-330,-200,330,200),26,26); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-200),skia.Point(0,200)],[skia.Color(52,120,210),skia.Color(24,62,130)]))); rr(c,-300,-60,300,176,16,(248,244,234)); ts(c,"ELECTRODOS 7018",0,-100,58,WHITE,mx=600); ts(c,"Ø 3,2 mm",0,36,84,DARK); rr(c,-190,66,190,158,20,YEL); ts(c,"= (+)",0,136,76,DARK); rr(c,-200,56,200,168,24,RED,.35+.6*(.5+.5*math.sin(t*9)),9); c.restore()
    return BG,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"¿A QUÉ ENCHUFE VA?",t+1,290,96,YEL); [fsig(c,345+185*i,176,a,m,eo((t+.1-.07*i)/.25),False,t,n) for i,(a,n,m) in enumerate(R4)]; pie(c,t,P,"¿LOS TENÍAS BIEN?",t2,t3,y=1325)
    return BG,ov
M=Montaje(D,dict(hook=hook,que=que,porque=porque,tabla=tablaR,trampa=trampa,duda=duda,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("porque")-.05)*30),round((w("porque","arco")-.15)*30),round((f2("trampa")-.05)*30)]
if __name__=="__main__":
    ev=[("impacto_grave",f2("hook"),.6),("clic_contador",w("que","más")-.1,.7),("clic_contador",w("que","menos")-.1,.7),("golpe_metal_seco",f2("que")+1.45,.7),("golpe_metal_seco",f2("porque")+.4,.55)]+[("clic_contador",f2("tabla",i),.75) for i in range(4)]+[("impacto_grave",w("trampa","positivo")-.15,.6),("golpe_metal_seco",w("trampa","bola")-.3,.7),("ding_acierto",T0["duda"]+.1,.5)]+[("clic_contador",T0["cierre"]+.07*i,.4) for i in range(4)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,T0["que"],.15),("arco_soldadura_loop",T0["porque"],T0["tabla"],.13)])
