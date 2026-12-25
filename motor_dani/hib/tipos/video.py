import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/tipos"
VE,GR,RO,MO,AZ=(40,170,84),(132,138,150),(214,30,34),(142,62,206),(40,96,214)
TT=Clip("tt_todos"); K={k:Clip("tt_"+k) for k in("verde","gris","rojo","morado","azul")}; AL=Clip("t_alu"); BO=Clip("p_bola"); SV=Clip("t_sinvar"); AF=Clip("t_afilar"); AP=Clip("t_aporte"); CL=Clip("t_colores"); BG=desenfoque(TT.frame(2.),.5)
def ficha(c,t,t0,nom,cod,col,filas,y=1010):
    """ficha del color: franja, código y dos datos"""
    k=eo((t-t0)/.32)
    if k<=0: return
    c.save(); c.translate(0,940*(1-k)); rr(c,56,y+12,1024,y+392,38,(0,0,0),.5); rr(c,56,y,1024,y+380,38,(242,244,250)); c.save(); p=skia.Path(); p.addRoundRect(skia.Rect(56,y,1024,y+380),38,38); c.clipPath(p,True); c.drawRect(skia.Rect(56,y,1024,y+132),PT(col)); c.restore(); ts(c,nom,100,y+100,100,WHITE,al="l",mx=520); ts(c,cod,980,y+94,72,WHITE,al="r",mx=300)
    for i,(a,b,ti) in enumerate(filas): q=eo((t-ti)/.25); yy=y+214+104*i; q>0 and (ts(c,a,100,yy,46,(110,118,140),al="l",mx=300,a=q),ts(c,b,980,yy+6,62,DARK,al="r",mx=600,a=q))
    c.restore()
def saca(k,t,vel=1.): return K[k].frame(clamp(.02+vel*t,0,3.95),zoom=1.06+.02*t,cx=.5,cy=.30)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=TT.frame(clamp(.1+.7*t,0,3.95),zoom=1.16+.025*t,cx=.5,cy=.48)
    def ov(c):
        velo(c,0,640,235); cab(c,"EL COLOR",t+1,330,170,YEL); cab(c,"NO ES UN ADORNO",t+1,460,104)
        if t>t2:
            pill(c,"¿PARA QUÉ SIRVE?",W/2,1270,80,WHITE,DARK,pop(t,cuando(P,"sirve")-.2)); pill(c,"¿ESTÁ MAL ELEGIDO?",W/2,1405,80,RED,WHITE,pop(t,cuando(P,"mal")-.2))
    return im,ov
def verde(t,P):
    ta=cuando(P,"aluminio")-.75; t2=P["fr"][1]["t"]-.05; im=saca("verde",t) if t<ta else AL.frame(clamp(.4+.6*(t-ta),0,3.95),zoom=1.08) if t<t2 else BO.frame(clamp(.3+.6*(t-t2),0,3.95),zoom=1.05)
    def ov(c):
        velo(c)
        if t<t2: ficha(c,t,.35,"VERDE","WP",VE,(("lleva","tungsteno puro",cuando(P,"tungsteno")-.1),("para","aluminio, en alterna",cuando(P,"alterna")-.2)))
        else: cab(c,"EN CONTINUA",t-t2+1,330,130,YEL); stamp(c,0,870,1180,pop(t,t2+.35)*1.15); pill(c,"LA PUNTA NO AGUANTA",W/2,1395,76,RED,WHITE,pop(t,cuando(P,"punta")-.1))
    return im,ov
def gris(t,P):
    tc=cuando(P,"perfecto")-.15; im=saca("gris",t) if t<tc else SV.frame(clamp(.4+.6*(t-tc),0,3.95),zoom=1.10)
    def ov(c): velo(c); ficha(c,t,.3,"GRIS","WC20",GR,(("lleva","cerio",cuando(P,"cerio")-.1),("para","chapa fina",tc+.1))); t>P["fr"][1]["t"] and t<tc and pill(c,"POCOS AMPERIOS",W/2,350,84,GREEN,DARK,pop(t,cuando(P,"pocos")-.15))
    return im,ov
def medio(t,P):
    im=oscuro(K["rojo"].frame(.05,zoom=1.10+.05*t,cx=.45,cy=.40),.40)
    def ov(c): cab(c,"¿SABES LO QUE",t+1,420,118); cab(c,"LLEVA?",t+1,570,190,YEL); tx(c,"?",W/2,1190,420,RED,pop(t,.15)*(.92+.08*math.sin(t*6)))
    return im,ov
def rojo(t,P):
    t2=P["fr"][1]["t"]-.05; tm=cuando(P,"mascarilla")-.15; im=saca("rojo",t,1.1) if t<t2 else AF.frame(clamp(.6+.5*(t-t2),0,3.95),zoom=1.14,cx=.5,cy=.55)
    def ov(c):
        velo(c)
        if t<t2: ficha(c,t,.2,"ROJO","WT20",RO,(("lleva","torio",cuando(P,"torio")-.1),("ojo","un poco radiactivo",cuando(P,"poco")-.1)))
        else: cab(c,"NO RESPIRES EL POLVO",t-t2+1,330,92,YEL); polvo(c,640,1050,t+3,110,.7); pill(c,"MASCARILLA",W/2,1260,84,GREEN,DARK,pop(t,tm)); pill(c,"Y ASPIRACIÓN",W/2,1395,84,GREEN,DARK,pop(t,cuando(P,"aspiración")-.15))
    return im,ov
def morado(t,P):
    im=saca("morado",t)
    def ov(c): velo(c); ficha(c,t,.2,"MORADO","E3",MO,(("lleva","tierras raras",.7),("para","casi todo, sin torio",cuando(P,"sustituirlo")-.1)))
    return im,ov
def azul(t,P):
    ta=cuando(P,"azul")-.12; t2=P["fr"][1]["t"]-.05; q=[cuando(P,s)-.12 for s in("acero","inoxidable","aluminio")]
    if t<ta: im=TT.frame(clamp(1.4+.6*t,0,3.95),zoom=1.12+.03*t,cx=.5,cy=.48)
    elif t<q[0]: im=saca("azul",t-ta,1.2)
    else: i=sum(t>=x for x in q)-1; im=(AP,CL,AL)[i].frame(clamp((.4,1.9,1.0)[i]+.6*(t-q[i]),0,3.95),zoom=1.08)
    def ov(c):
        velo(c)
        if t<ta: cab(c,"¿Y SI SOLO",t+1,330,120); cab(c,"COMPRO UNO?",t+1,460,130,YEL)
        else: ficha(c,t,ta,"AZUL","WL20",AZ,(("lleva","lantano",ta+.4),("para","casi todo",t2+.1))); [pill(c,s,W/2,350,96,GREEN,DARK,pop(t,q[i]+.02)) for i,s in enumerate(("ACERO","INOXIDABLE","ALUMINIO")) if t>=q[i] and (i==2 or t<q[i+1])]
    return im,ov
R=((VE,"VERDE","aluminio, en alterna"),(GR,"GRIS","chapa fina"),(RO,"ROJO","con mascarilla"),(MO,"MORADO","casi todo"),(AZ,"AZUL","si compras uno"))
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"¿DE QUÉ COLOR ES EL TUYO?",t+1,290,82,YEL)
        for i,(co,a,b) in enumerate(R):
            k=eo((t-.05-.07*i)/.25); y=340+138*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+8,1030,y+128,28,(0,0,0),.45); p=skia.Path(); p.addRoundRect(skia.Rect(50,y,1030,y+120),28,28); c.drawPath(p,PT((240,243,249))); c.save(); c.clipPath(p,True); c.drawRect(skia.Rect(50,y,150,y+120),PT(co)); c.restore(); ts(c,a,185,y+82,62,DARK,al="l",mx=330); ts(c,b,1000,y+80,52,(70,80,106),al="r",mx=470); c.restore()
        if t<t3: pill(c,"MÁNDASELO A TU COMPAÑERO",430,1145,48,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"COMENTA TU COLOR",340,1260,52,DARK,WHITE,pop(t,t2+.1)); sticker(c,"senalar" if t>t2 else "asentir",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,0)
    return oscuro(TT.frame(clamp(.6+.4*t,0,3.95),zoom=1.1),.4),ov
M=Montaje(D,dict(hook=hook,verde=verde,gris=gris,medio=medio,rojo=rojo,morado=morado,azul=azul,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round(z*30) for z in(wd("verde","aluminio")-.75,f2("verde")-.05,wd("gris","perfecto")-.15,f2("rojo")-.05,wd("azul","azul")-.12,wd("azul","acero")-.12,wd("azul","inoxidable")-.12,wd("azul","aluminio")-.12)]
if __name__=="__main__":
    ev=[("impacto_grave",.1,.5),("clic_contador",wd("hook","sirve")-.15,.6),("golpe_metal_seco",wd("hook","mal")-.15,.6)]+[("golpe_metal_seco",T0[i]+.12,.35) for i in("verde","gris","rojo","morado")]+[("clic_contador",T0[i]+.4,.6) for i in("verde","gris","rojo","morado")]+[("golpe_metal_seco",f2("verde")+.3,.6),("impacto_grave",T0["medio"]+.1,.9),("clic_contador",wd("rojo","mascarilla")-.1,.7),("clic_contador",wd("rojo","aspiración")-.1,.7),("ding_acierto",wd("azul","azul")-.05,.5)]+[("clic_contador",wd("azul",s)-.1,.7) for s in("acero","inoxidable","aluminio")]+[("clic_contador",T0["cierre"]+.07*i,.4) for i in range(5)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("radial_corte",f2("rojo"),T0["morado"],.08),("arco_soldadura_loop",wd("azul","acero"),T0["cierre"],.10)])
