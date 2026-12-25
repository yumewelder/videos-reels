import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/toca2"
CO=Clip("t_contam"); AS=Clip("t_asoma"); TI=Clip("t_tiembla"); CH=Clip("t_choca"); AP=Clip("t_aporte"); PG=Clip("p_pegote"); CT=Clip("t_corte"); BG=desenfoque(AP.frame(1.),.42)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; u=.62+.62*t if t<1.1 else 1.30+(t-1.1)*.45; im=TI.frame(clamp(1.35+.85*t,0,3.95),zoom=1.12+.02*t,cx=.5,cy=.62) if t<t2 else CH.frame(clamp(1.75+.5*(t-t2),0,3.95),zoom=1.12,cx=.5,cy=.6)
    def ov(c):
        velo(c,0,640,235)
        if t<t2: cab(c,"NO ES POR",t+1,330,150); cab(c,"MAL PULSO",t+1,480,168,YEL)
        else: cab(c,"ES POR UNA",t-t2+1,330,140); cab(c,"DE ESTAS 3",t-t2+1,470,150,YEL); [badge(c,i+1,270+270*i,1330,pop(t,t2+.25+.22*i),100) for i in range(3)]
    return im,ov
def uno(t,P):
    t2=P["fr"][1]["t"]-.05; tm=cuando(P,"cinco")-.1; ct=clamp(.05+.28*t,0,.88) if t<t2 else clamp(.9+.62*(t-t2),0,3.95); kw=dict(zoom=1.05+.012*t,cx=.5,cy=.55); im=AS.frame(ct,**kw)
    def ov(c):
        velo(c); badge(c,1,130,330,1,80); ts(c,"ASOMA DEMASIADO" if t<t2 else "5 mm Y LISTO",240,362,92,YEL if t<t2 else GREEN,al="l",mx=790)
        if t>.7 and t<t2: pill(c,"TIEMBLA MÁS Y TOCA ANTES",W/2,1395,62,RED,WHITE,pop(t,1.2))
        if t>tm+.6: stamp(c,1,880,1160,pop(t,tm+.7)*1.1); pill(c,"UNOS 5 mm FUERA",W/2,1395,84,GREEN,DARK,pop(t,tm+.3))
    return im,ov
def mesa(c,t,ok):
    """Dani en el banco: mano en el aire o apoyada"""
    x,y=540,1210; rr(c,120,y+12,960,y+46,8,(0,0,0),.5); rr(c,120,y,960,y+36,8,(128,92,60)); rr(c,470,y-22,900,y,4,(176,184,200)); rr(c,470,y-22,900,y-16,3,(226,230,240)); j=0 if ok else 1; wx,wy=14*j*math.sin(t*15),16*j*math.sin(t*11+1); tx_,ty=640+wx+(40*ss(t,0,6) if ok else 0),y-30+wy-(0 if ok else 14)
    s=skia.Paint(AntiAlias=True); 
    def bra(pts,w,col): p=skia.Path(); p.moveTo(*pts[0]); p.cubicTo(*pts[1],*pts[2],*pts[3]); c.drawPath(p,PT((8,11,20),1,stroke=w+12)); c.drawPath(p,PT(col,1,stroke=w))
    hx,hy=tx_-98,(y-46 if ok else ty-150); bra([(-80,y-470),(90,y-300),(hx-170,hy+(-30 if ok else 40)),(hx-20,hy)],92,(60,112,206)); 
    c.save(); c.translate(tx_,ty); c.rotate(-32); rr(c,-9,-46,9,0,4,(196,202,214)); p=skia.Path(); p.moveTo(-26,-40); p.lineTo(26,-40); p.lineTo(38,-132); p.lineTo(-38,-132); p.close(); c.drawPath(p,PT((222,128,96))); rr(c,-44,-176,44,-130,10,(34,38,50)); rr(c,-32,-330,32,-170,16,(44,49,64)); c.restore()
    c.drawOval(skia.Rect(hx-62,hy-48,hx+52,hy+44),PT((8,11,20))); c.drawOval(skia.Rect(hx-55,hy-42,hx+45,hy+38),PT((232,196,140))); [rr(c,hx-8+j_*2,hy-40+19*j_,hx+64,hy-24+19*j_,8,(240,206,152)) for j_ in range(4)]
    a=.85+.15*math.sin(t*40); c.drawCircle(tx_+4,ty+6,64,PT((150,200,255),.55*a,blur=24)); c.drawCircle(tx_+4,ty+6,15,PT(WHITE)); 
    if ok: anillo(c,hx-6,y-6,88,pop(t,.35),t,GREEN)
def dos(t,P):
    t2=P["fr"][1]["t"]-.05; im=TI.frame(clamp(.1+.62*t,0,3.95),zoom=1.08) if t<t2 else BG
    def ov(c):
        velo(c); badge(c,2,130,330,1,80); ts(c,"LA MANO EN EL AIRE" if t<t2 else "APOYA LA MANO",240,360,92,YEL if t<t2 else GREEN,al="l",mx=790)
        if t<t2: pill(c,"LA PUNTA BAILA",W/2,1395,84,RED,WHITE,pop(t,cuando(P,"aire")-.35))
        else: mesa(c,t-t2,True); pill(c,"Y DEJA QUE SE DESLICE",W/2,1395,70,GREEN,DARK,pop(t,cuando(P,"deslice")-.45))
    return im,ov
def medio(t,P):
    im=oscuro(CH.frame(clamp(.1+.12*t,0,.6),zoom=1.10+.03*t),.42)
    def ov(c): badge(c,3,W/2,420,pop(t,.02)*1.1,120); cab(c,"CASI NADIE LA MIRA",t+1,690,96,YEL); pill(c,"NO ESTÁ EN ESTA MANO",W/2,1330,76,WHITE,DARK,pop(t,cuando(P,"antorcha")-.6))
    return im,ov
def tres(t,P):
    t2=P["fr"][1]["t"]-.05; tm=cuando(P,"metes")-.1; ct=clamp(.42+.62*(t-tm),0.1,3.95) if t>tm else .3; im=CH.frame(ct,zoom=1.12+.015*t,cx=.55,cy=.55) if t<t2 else AP.frame(clamp(.1+.75*(t-t2),0,3.95),zoom=1.12,cx=.55,cy=.62)
    def ov(c):
        velo(c); badge(c,3,130,330,1,80); ts(c,"LA OTRA MANO" if t<tm else "MUY DE PIE" if t<t2 else "CASI TUMBADA",240,362,100,YEL if t<t2 else GREEN,al="l",mx=790)
        if t<t2: stamp(c,0,870,1170,pop(t,cuando(P,"chocas")-.05)*1.1); pill(c,"CHOCAS CON LA PUNTA",W/2,1395,76,RED,WHITE,pop(t,cuando(P,"chocas")-.1))
        else: pill(c,"TOCA EL BORDE DEL CHARCO",W/2,1395,64,GREEN,DARK,pop(t,cuando(P,"toca")-.1))
    return im,ov
def prueba(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        cab(c,"HAZ ESTA PRUEBA",t+1,330,118,YEL); y=1010; pieza(c,70,y,1010,y+120); rr(c,120,y-10,960,y+6,6,(206,212,226)); q=ss(t,.7,P["dur"]-.4); x=lerp(170,900,q); [c.drawCircle(170+i*30,y-34,6,PT(YEL,.9 if 170+i*30<x else .25)) for i in range(25)]
        tr=t>t2; d=0; 
        c.save(); c.translate(x,y-26); c.rotate(-15+3*math.sin(t*3)); rr(c,-10,-70,10,0,4,(196,202,214)); p=skia.Path(); p.moveTo(-40,-60); p.lineTo(40,-60); p.lineTo(60,-210); p.lineTo(-60,-210); p.close(); c.drawPath(p,PT((222,128,96))); rr(c,-70,-270,70,-205,12,(34,38,50)); rr(c,-48,-430,48,-265,18,(44,49,64)); c.restore(); c.drawLine(x+44,y-38,x+330,y-150,PT((222,196,132),1,stroke=17))
        pill(c,"MÁQUINA APAGADA",W/2,1240,74,WHITE,DARK,pop(t,cuando(P,"apagada")-.15)); pill(c,"¿TE TROPIEZAS EN FRÍO?",W/2,1390,72,RED,WHITE,pop(t,t2+.15))
    return BG,ov
R=(("ASOMA MUCHO","5 mm"),("MANO AL AIRE","apóyala"),("VARILLA DE PIE","túmbala"))
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"¿POR QUÉ LO TOCAS?",t+1,300,96,YEL); [fila(c,i+1,365+185*i,176,a,b,eo((t-.05-.08*i)/.25),False,t,(26,120,70)) for i,(a,b) in enumerate(R)]
        if t<t3: pill(c,"MÁNDASELO AL QUE MÁS AFILA",440,1060,48,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"COMENTA 1, 2 O 3",330,1190,56,DARK,WHITE,pop(t,t2+.1)); sticker(c,"senalar" if t>t2 else "asentir",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,0)
    return oscuro(AP.frame(clamp(.4+.35*t,0,3.95)),.4),ov
M=Montaje(D,dict(hook=hook,uno=uno,dos=dos,medio=medio,tres=tres,prueba=prueba,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2(i)-.05)*30) for i in("hook","dos","tres")]
if __name__=="__main__":
    ev=[("arco_encendido_zap",.95,.6)]+[("clic_contador",f2("hook")+.25+.22*i,.7) for i in range(3)]+[("clic_contador",T0["uno"]+.05,.6),("ding_acierto",wd("uno","cinco")+.55,.45),("clic_contador",T0["dos"]+.05,.6),("ding_acierto",f2("dos")+.3,.45),("impacto_grave",T0["medio"]+.05,.9),("arco_encendido_zap",wd("tres","chocas")-.05,.7),("golpe_metal_seco",wd("tres","chocas"),.6),("ding_acierto",wd("tres","toca")-.05,.4),("clic_contador",wd("prueba","apagada")-.1,.6),("golpe_metal_seco",f2("prueba")+.15,.5)]+[("clic_contador",T0["cierre"]+.08*i,.4) for i in range(3)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,f2("hook"),.12),("arco_soldadura_loop",T0["uno"],f2("dos"),.10),("arco_soldadura_loop",T0["tres"],T0["prueba"],.12)])
