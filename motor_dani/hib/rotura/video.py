import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/rotura"
QL_=Clip("q_lejos"); QB=Clip("q_borde"); XM=Clip("x_corte_mordeduras"); EC=Clip("e_corto"); DF=Clip("d_deforma"); XS_=Clip("x_sin_color"); BG=desenfoque(QB.frame(2.),.5)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=QL_.frame(clamp(1.05+.85*t,0,3.95),zoom=1.08+.02*t,cx=.55,cy=.46)
    def ov(c): velo(c,0,620,235); cab(c,"SE HA ROTO",t+1,320,140); t>1.1 and cab(c,"LA CHAPA",t-1.1+.02,450,140,YEL); t>t2 and (pill(c,"¿BUENO?",290,1360,84,GREEN,DARK,pop(t,cuando(P,"bueno")-.15)),pill(c,"¿MALO?",800,1360,84,RED,WHITE,pop(t,cuando(P,"malo")-.15)))
    return im,ov
def bueno(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(2.6+.25*t,0,3.95); kw=dict(zoom=1.16+.02*t,cx=.55,cy=.44); im=QL_.frame(ct,**kw)
    def ov(c):
        velo(c); cab(c,"LEJOS DEL CORDÓN",t+1,330,104); a=QL_.punto(ct,(0,0,.4),**kw); b=QL_.punto(ct,(1.9,0,.2),**kw); anillo(c,b[0],b[1],150,pop(t,.35),t,GREEN); t>t2 and (anillo(c,a[0],a[1],165,pop(t,t2+.1),t,YEL)); stamp(c,1,880,1210,pop(t,cuando(P,"buena")-.1)*1.1); pill(c,"EL CORDÓN AGUANTA MÁS",W/2,1395,70,GREEN,DARK,pop(t,cuando(P,"aguantado")-.15))
    return im,ov
def malo(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.45+.80*t,0,3.95); kw=dict(zoom=1.10+.02*t,cx=.52,cy=.44); im=QB.frame(ct,**kw)
    def ov(c): velo(c); cab(c,"JUSTO AL LADO",t+1,330,124,YEL); b=QB.punto(ct,(.6,0,.2),**kw); anillo(c,b[0],b[1],170,pop(t,1.35),t,RED); stamp(c,0,880,1210,pop(t,1.5)*1.1); pill(c,"FALLO DE SOLDADURA",W/2,1395,76,RED,WHITE,pop(t,cuando(P,"problema")-.1))
    return im,ov
def porque(t,P):
    t2=P["fr"][1]["t"]-.05; tf=cuando(P,"dura")-.15; h=1-ss(t,t2,t2+1.2)
    def ov(c):
        cab(c,"LA FRANJA DE AL LADO" if t<t2 else "SI SE ENFRÍA DE GOLPE",t+1 if t<t2 else t-t2+1,330,92,YEL if t<t2 else CY); y0,y1=800,1010; pieza(c,40,y0,1040,y1)
        c.save(); p=skia.Path(); p.addRect(skia.Rect(40,y0,1040,y1)); c.clipPath(p)
        for sg in(-1,1):
            z=skia.Path(); z.moveTo(540+sg*170,y0); z.lineTo(540+sg*330,y0); z.lineTo(540+sg*190,y1); z.lineTo(540+sg*60,y1); z.close(); c.drawPath(z,PT((255,int(90+70*h),40),.92*h+.0)); c.drawPath(z,PT((60,74,110),(1-h)*.95)); c.drawPath(z,PT(YEL if t<t2 else CY,.9*pop(t,.4),stroke=8))
        c.restore(); m=skia.Path(); m.moveTo(540-175,y0+4); m.quadTo(540,y0-120,540+175,y0+4); m.lineTo(540+62,y1+8); m.quadTo(540,y1+34,540-62,y1+8); m.close(); c.drawPath(m,PT((int(lerp(196,255,h)),int(lerp(202,186,h)),int(lerp(214,96,h))))); c.drawPath(m,PT((6,9,18),.5,stroke=5))
        k=pop(t,.5); [arrow(c,540+sg*330,610,540+sg*235,790,(t-.5)/.3,WHITE) for sg in(-1,1)]; pill(c,"CORDÓN",540,1100,54,WHITE,DARK,k)
        if t<t2: pill(c,"SE CALIENTA MUCHÍSIMO",W/2,1370,64,ORANGE,DARK,pop(t,cuando(P,"calentado")-.2))
        else:
            [(ts(c,"❄" if 0 else "*",140+160*i+20*math.sin(t*2+i),700+((t*90+i*70)%80),90,CY,a=.8*ss(t,t2,t2+.3))) for i in range(6)]
            if t>tf: pts=[(805,800),(780,840),(796,872),(752,915),(766,948),(716,1010)]; n=eo((t-tf)/.25)*(len(pts)-1); g=skia.Path(); g.moveTo(*pts[0]); [g.lineTo(*pts[i]) for i in range(1,int(n)+1)]; c.drawPath(g,PT(RED,.8,stroke=24,blur=7)); c.drawPath(g,PT((6,8,14),1,stroke=13))
            pill(c,"DURA Y FRÁGIL" if t<cuando(P,"cristal")-.15 else "COMO EL CRISTAL",W/2,1370,86,RED,WHITE,pop(t,tf))
    return BG,ov
def mordida(t,P):
    im=XM.frame(clamp(.5+.62*t,0,XM.dur-.05),zoom=1.08+.03*t,cx=.5,cy=.55)
    def ov(c): velo(c); cab(c,"Y SI HAY MORDEDURA…",t+1,330,96); anillo(c,975,810,95,pop(t,cuando(P,"mordedura")),t,RED); pill(c,"LA GRIETA EMPIEZA AHÍ",W/2,1395,74,RED,WHITE,pop(t,cuando(P,"grieta")-.12))
    return im,ov
REG=(("AMPERIOS","los justos"),("CHAPA GRUESA","precalienta"),("AL ACABAR","sin agua"))
def sol(t,P):
    q=[0]+[P["fr"][i]["t"]-.05 for i in(1,2,3)]; i=sum(t>=x for x in q)-1; x=t-q[i]
    im=[QB.frame(3.2),EC.frame(clamp(.6+.6*x,0,3.95),zoom=1.1),XS_.frame(clamp(.5+.28*x,0,1.9),zoom=1.55,cx=.48,cy=.36),DF.frame(clamp(.3+.3*x,0,3.9),zoom=1.1)][i]
    def ov(c):
        velo(c); cab(c,("¿CÓMO SE EVITA?","NO TE PASES","PRECALIENTA","NADA DE AGUA")[i],x+(1 if i==0 else .02),330,(108,140,140,130)[i],YEL); i>0 and badge(c,i,130,560,pop(t,q[i]+.02),80)
        if i==1: dial(c,860,1210,.42+.02*math.sin(t*5),t,pop(t,q[1]+.1),150)
        if i==2: pill(c,"SI LA CHAPA ES GRUESA",W/2,1395,72,ORANGE,DARK,pop(t,cuando(P,"gruesa")-.3))
        if i==3:
            for j in range(16): u=(t*1.1+j*.137)%1; X=250+((j*173)%600); Y=520+560*u; g=skia.Path(); g.moveTo(X,Y-46); g.cubicTo(X+10,Y-20,X+24,Y,X,Y+14); g.cubicTo(X-24,Y,X-10,Y-20,X,Y-46); c.drawPath(g,PT(CY,.9*(1-u*.4)))
            stamp(c,0,W/2,800,pop(t,cuando(P,"nada")-.1)*1.5); pill(c,"QUE ENFRÍE SOLA",W/2,1395,88,GREEN,DARK,pop(t,cuando(P,"sola")-.2))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"PARA QUE NO SE ROMPA",t+1,300,92,YEL); [fila(c,i+1,360+190*i,180,a,b,eo((t-.05-.08*i)/.25),False,t,EUR) for i,(a,b) in enumerate(REG)]; tx(c,"Para trabajos importantes, consulta el procedimiento",W/2,985,36,(205,214,232),eo((t-.7)/.3)); pie(c,t,P,"¿TE HA PASADO?",t2,t3,y=1300)
    return oscuro(QL_.frame(clamp(.2+.3*t,0,1.7)),.42),ov
EUR=(26,120,70)
M=Montaje(D,dict(hook=hook,bueno=bueno,malo=malo,porque=porque,mordida=mordida,sol=sol,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("sol",i)-.05)*30) for i in(1,2,3)]
if __name__=="__main__":
    ev=[("golpe_metal_seco",1.1,1.),("chapa_cae_clang",1.18,.6),("ding_acierto",wd("bueno","buena")-.1,.5),("golpe_metal_seco",T0["malo"]+1.12,1.),("chapa_cae_clang",T0["malo"]+1.2,.6),("impacto_grave",wd("malo","problema")-.1,.6),("impacto_grave",wd("porque","calentado")-.2,.5),("golpe_metal_seco",wd("porque","dura")-.12,.9),("impacto_grave",wd("mordida","grieta")-.1,.7),("clic_contador",f2("sol",1),.8),("clic_contador",f2("sol",2),.8),("clic_contador",f2("sol",3),.8),("golpe_metal_seco",wd("sol","nada")-.1,.7)]+[("clic_contador",T0["cierre"]+.08*i,.4) for i in range(3)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",f2("sol",1),f2("sol",2),.12),("gas_siseo_loop",f2("sol",2),f2("sol",3),.12)])
