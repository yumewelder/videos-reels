import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/sinvar"
SV=Clip("t_sinvar"); AG=Clip("e_agujero"); GR=Clip("v_grieta"); CO=Clip("i_sinvar"); BG=desenfoque(SV.frame(2.),.42)
def hook(t,P):
    im=SV.frame(clamp(.1+.6*t,0,3.95),zoom=1.05+.02*t)
    def ov(c): velo(c); cab(c,"¿SIN VARILLA?",t+1,340,138,YEL); pill(c,"NI UN GRAMO",W/2,1395,96,WHITE,DARK,pop(t,cuando(P,"gramo")-.35))
    return im,ov
def seccion(c,y,g,q,t,arco=True,hun=0.):
    """dos chapas de canto: g hueco, q fusión 0-1"""
    th=110; L=(60,540-g/2); R_=(540+g/2,1020)
    for a,b in(L,R_): pieza(c,a,y-th/2,b,y+th/2,(150,158,174))
    if q>0:
        w=150*q; p=skia.Path(); p.moveTo(540-w,y-th/2-2); p.quadTo(540,y-th/2+26+hun,540+w,y-th/2-2); p.lineTo(540+w*.55,y+th/2+4); p.quadTo(540,y+th/2+20,540-w*.55,y+th/2+4); p.close(); hot=1-clamp((t-2.2)/1.2) if not arco else 1; c.drawPath(p,PT((255,150,60),.5*hot,blur=24)); c.drawPath(p,PT((int(lerp(186,255,hot)),int(lerp(192,170,hot)),int(lerp(204,90,hot)))))
    if arco: c.drawCircle(540,y-th/2-40,70,PT((150,200,255),.6+.2*math.sin(t*30),blur=26)); c.drawCircle(540,y-th/2-34,22,PT(WHITE)); p=skia.Path(); p.moveTo(505,y-th/2-330); p.lineTo(505,y-th/2-150); p.lineTo(540,y-th/2-66); p.lineTo(575,y-th/2-150); p.lineTo(575,y-th/2-330); p.close(); c.drawPath(p,PT((6,9,18),.9,stroke=12)); c.drawPath(p,PT((190,196,208)))
def donde(t,P):
    t2=P["fr"][1]["t"]-.05; tb=cuando(P,"bordes")-.3
    def ov(c):
        cab(c,"¿DE DÓNDE SALE?" if t<tb else "DE LOS BORDES",t+1 if t<tb else t-tb+1,340,112,WHITE if t<tb else YEL); seccion(c,960,3,eo((t-t2+.2)/1.6),t)
        for s in(-1,1): k=pop(t,tb); k>.1 and arrow(c,540+s*330,1210,540+s*80,1030,(t-tb)/.3,YEL)
        pill(c,"SE FUNDEN Y SE UNEN",W/2,1345,76,GREEN,DARK,pop(t,cuando(P,"unen")-.3))
    return BG,ov
def pega(t,P):
    ct=clamp(1.4+.5*t,0,3.95); im=SV.frame(ct,zoom=1.35+.03*t,cx=.62,cy=.62)
    def ov(c): velo(c); cab(c,"BIEN PEGADOS",t+1,340,130,YEL); pill(c,"SIN NINGÚN HUECO",W/2,1395,84,GREEN,DARK,pop(t,cuando(P,"ningún")-.15))
    return im,ov
def hueco(t,P):
    t2=P["fr"][1]["t"]-.05
    if t<t2: im=BG
    else: im=AG.frame(clamp(2.95+.5*(t-t2),0,3.95),zoom=1.12+.03*(t-t2),cx=.5,cy=.52)
    def ov(c):
        if t<t2: cab(c,"¿Y SI QUEDA HUECO?",t+1,340,108); seccion(c,960,lerp(3,130,eo(t/.5)),0,t); pill(c,"NO HAY CON QUÉ RELLENAR",W/2,1330,66,ORANGE,DARK,pop(t,cuando(P,"rellenar")-.4))
        else: velo(c); slam(c,"AGUJERO",t,cuando(P,"agujero")-.12,390,RED,190)
    return im,ov
def cuando_(t,P):
    t2=P["fr"][1]["t"]-.05; im=CO.frame(clamp(.2+.6*t,0,3.95),zoom=1.05+.02*t)
    def ov(c): velo(c); cab(c,"EN CHAPA FINA, SÍ",t+1,340,112,GREEN); pill(c,"HASTA UNOS 2 mm",W/2,1265,84,WHITE,DARK,pop(t,cuando(P,"dos")-.25)); pill(c,"RÁPIDO Y LIMPIO",W/2,1395,80,GREEN,DARK,pop(t,t2+.1))
    return im,ov
def ojo(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        cab(c,"QUEDA HUNDIDO" if t<t2 else "SI TIENE QUE AGUANTAR",t+1 if t<t2 else t-t2+1,340,122 if t<t2 else 92,YEL); c.save(); c.translate(540,900); c.scale(1.9,1.9); c.translate(-540,-900); c.save(); c.clipRect(skia.Rect(0,0,1080,1500)); seccion(c,900,3,1,t+3,False); q=eo((t+.1)/.5); h=skia.Path(); h.moveTo(396,842); h.quadTo(540,842+92*q,684,842); h.close(); c.drawPath(h,PT((14,17,28))); c.restore(); k=eo((t-.35)/.3); k>0 and [c.drawLine(300+20*i,844,310+20*i,844,PT(YEL,k,stroke=5)) for i in range(25)]; c.restore(); t<t2 and arrow(c,540,560,540,868,(t-.5)/.3,RED); pill(c,"PON VARILLA",W/2,1330,110,GREEN,DARK,pop(t,cuando(P,"varilla")-.25))
    return BG,ov
def alu(t,P):
    im=GR.frame(clamp(.2+.8*t,0,3.95),zoom=1.08+.02*t,cx=.5,cy=.55,tono=(1.35,1.30,1.26))
    def ov(c): velo(c); cab(c,"¿Y EN ALUMINIO?",t+1,340,116); pill(c,"LA SERIE 6000 SE AGRIETA",W/2,1395,68,RED,WHITE,pop(t,cuando(P,"agrieta")-.35))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"TIG SIN VARILLA",t+1,300,122,YEL)
        for i,(s,o) in enumerate((("Chapa fina, bien pegada",1),("Donde se vea y no cargue",1),("Con hueco",0),("Donde tenga que aguantar",0),("Aluminio serie 6000",0))):
            k=eo((t-.05-.07*i)/.25); y=355+142*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+8,1030,y+132,28,(0,0,0),.45); rr(c,50,y,1030,y+124,28,(240,243,249)); ts(c,s,95,y+82,56,DARK,al="l",mx=740); stamp(c,o,945,y+62,.52); c.restore()
        pill(c,"PRUÉBALO HOY",280,1160,60,YEL,DARK,pop(t,.5)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿LO HABÍAS HECHO?",380,1285,52,DARK,WHITE,pop(t,t2+.1)); t>t3 and pill(c,"Guía gratis en mi perfil",360,1400,46,ORANGE,DARK,pop(t,t3+.1)); sticker(c,"asentir" if t<t2 else "senalar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
    return oscuro(SV.frame(clamp(.6+.3*t,0,3.95)),.4),ov
M=Montaje(D,dict(hook=hook,donde=donde,pega=pega,hueco=hueco,cuando=cuando_,ojo=ojo,alu=alu,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("hueco")-.05)*30)]
if __name__=="__main__":
    ev=[("clic_contador",wd("hook","gramo")-.3,.7),("impacto_grave",wd("donde","bordes")-.3,.6),("ding_acierto",wd("donde","unen")-.25,.4),("ding_acierto",wd("pega","ningún")-.1,.4),("impacto_grave",wd("hueco","agujero")-.12,.9),("clic_contador",wd("cuando","dos")-.2,.6),("ding_acierto",f2("cuando")+.1,.4),("golpe_metal_seco",T0["ojo"]+.5,.5),("clic_contador",wd("ojo","varilla")-.2,.7)]+[("golpe_metal_seco",T0["alu"]+(h-.2)/.8,.65) for h in(.5,1.1,1.7)]+[("clic_contador",T0["cierre"]+.05+.07*i,.4) for i in range(5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,f2("hueco")-.1,.10),("gas_siseo_loop",0,T0["hueco"],.08)])
