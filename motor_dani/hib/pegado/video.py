import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/pegado"
PE=Clip("e_pegado"); GI=Clip("e_giro"); SU=Clip("e_suelta"); MA=Clip("e_masa"); M2=Clip("e_masa2"); RA=Clip("r_radial"); CO=Clip("e_corto"); XR=Clip("x_al_rojo"); BG=desenfoque(CO.frame(1.5),.42)
def calor(c,t,q,k=1.):
    """barra que se va poniendo al rojo: el tiempo que te queda"""
    if k<=.01: return
    x0,x1,y=110,970,505; c.save(); c.translate(W/2,y); c.scale(k,k); c.translate(-W/2,-y); rr(c,x0-12,y-34,x1+12,y+38,36,(0,0,0),.5); rr(c,x0-8,y-32,x1+8,y+32,32,(18,22,36)); w=(x1-x0)*clamp(q,.04); s=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x0,0),skia.Point(x1,0)],[skia.Color(90,70,70),skia.Color(255,150,40),skia.Color(255,40,20)],[0,.5,1])); c.drawRoundRect(skia.Rect(x0,y-24,x0+max(48,w),y+24),24,24,s); c.drawCircle(x0+max(48,w)-24,y,30+3*math.sin(t*14),PT((255,150,60),.55*clamp(q*1.4),blur=12)); c.restore()
def paso(c,t,n,s,col=YEL): cab(c,n,t+1,300,74,WHITE); cab(c,s,t+1,425,124,col)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=PE.frame(clamp(.75+.62*t,0,3.95),zoom=1.10+.02*t,cx=.5,cy=.55) if t<t2 else GI.frame(clamp(.1+.35*(t-t2),0,.9),zoom=1.12,cx=.55,cy=.5)
    def ov(c):
        velo(c,0,640,235)
        if t<t2: cab(c,"SE TE HA",t+1,290,118); cab(c,"PEGADO",t+1,430,170,YEL); pill(c,"EN SEGUNDOS, AL ROJO",W/2,1395,78,RED,WHITE,pop(t,cuando(P,"segundos")-.1)*(1+.03*math.sin(t*9)))
        else: cab(c,"HAZ ESTO",t-t2+1,300,150,YEL); cab(c,"EN ESTE ORDEN",t-t2+1,425,96); calor(c,t,.18+.05*(t-t2),pop(t,t2+.1))
    return im,ov
def uno(t,P):
    t2=P["fr"][1]["t"]-.05; im=GI.frame(clamp(.35+.62*t,0,3.95),zoom=1.12+.01*t,cx=.55,cy=.5)
    def ov(c): velo(c,0,640,235); paso(c,t,"PRIMERO","GIRO DE MUÑECA"); calor(c,t,.26+.05*t); pill(c,"A UN LADO Y AL OTRO",W/2,1395,76,WHITE,DARK,pop(t,cuando(P,"lado")-.15)) if t<t2 else pill(c,"MUCHAS VECES YA SALTA",W/2,1395,72,GREEN,DARK,pop(t,t2+.15))
    return im,ov
def dos(t,P):
    t2=P["fr"][1]["t"]-.05; tb=cuando(P,"suéltalo")-.35; ct=.25+.5*t if t<tb else .25+.5*tb+(.98-.25-.5*tb)*clamp((t-tb)/.2)+max(0,t-tb-.2)*.62; im=SU.frame(clamp(ct,0,3.95),zoom=1.10,cx=.55,cy=.48)
    def ov(c):
        velo(c,0,640,235); paso(c,t,"¿NO SALE?","ABRE LA PINZA"); calor(c,t,.55+.05*t)
        if t>t2: pill(c,"CON LA CARETA BAJADA",W/2,1255,76,GREEN,DARK,pop(t,cuando(P,"careta")-.15)); pill(c,"PUEDE DAR UN CHISPAZO",W/2,1395,70,RED,WHITE,pop(t,cuando(P,"chispazo")-.5))
    return im,ov
def tres(t,P):
    im=SU.frame(clamp(2.1+.45*t,0,3.95),zoom=1.32,cx=.55,cy=.52)
    def ov(c): velo(c,0,640,235); paso(c,t,"SUELTO, PERO…","¡NO LO TOQUES!",(255,110,80)); calor(c,t,1.-.06*t); stamp(c,0,800,1130,pop(t,.55)*1.2); pill(c,"SIGUE QUEMANDO",W/2,1395,90,RED,WHITE,pop(t,cuando(P,"sigue")-.12))
    return im,ov
def medio(t,P):
    im=oscuro(PE.frame(clamp(.9+.35*t,0,3.95),zoom=1.12+.03*t),.42)
    def ov(c): cab(c,"¿Y POR QUÉ SE",t+1,430,112); cab(c,"PEGA OTRA VEZ?",t+1,560,118,YEL); tx(c,"?",W/2,1190,420,RED,pop(t,cuando(P,"por")-.1)*(.92+.08*math.sin(t*6)))
    return im,ov
def masa(t,P):
    t2=P["fr"][1]["t"]-.05; tl=cuando(P,"ver")-.15; im=MA.frame(clamp(.15+.75*t,0,3.95),zoom=1.28+.01*t,cx=.60,cy=.50) if t<t2 else RA.frame(clamp(.5+.9*(t-t2),0,3.95),zoom=1.08) if t<tl else M2.frame(clamp(.6+.7*(t-tl),0,3.95),zoom=1.28,cx=.60,cy=.50)
    def ov(c):
        velo(c); cab(c,"MIRA LA MASA" if t<t2 else "HASTA VER METAL",t+1 if t<t2 else t-t2+1,350,130,YEL if t<t2 else GREEN)
        if t<t2: pill(c,"PINTURA U ÓXIDO",W/2,1255,80,WHITE,DARK,pop(t,cuando(P,"pintura")-.12)); pill(c,"CORRIENTE FLOJA",W/2,1395,84,RED,WHITE,pop(t,cuando(P,"corriente")-.1))
        else: t>tl and stamp(c,1,800,1290,pop(t,tl+.12)*1.2)
    return im,ov
def amperios(t,P):
    t2=P["fr"][1]["t"]-.05; im=XR.frame(.1,zoom=1.) if False else (PE.frame(clamp(.2+.75*t,0,3.95),zoom=1.12,cx=.5,cy=.55) if t<t2 else BG)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"Y LOS AMPERIOS",t+1,350,122,YEL); pill(c,"SI VAS CORTO, SE PEGA",W/2,1395,74,RED,WHITE,pop(t,cuando(P,"corto")-.15))
        else:
            u=t-t2; cab(c,"mm × 30",u+1,430,200,YEL); cab(c,"PARA EMPEZAR",u+1,555,72)
            for i,(a,b) in enumerate((("2 mm","60 A"),("2,5 mm","75 A"),("3,2 mm","95 A"))):
                k=eo((u-.35-.28*i)/.28); y=650+205*i
                if k>0: c.save(); c.translate(-1000*(1-k),0); rr(c,110,y+10,970,y+180,36,(0,0,0),.5); rr(c,110,y,970,y+170,36,(242,244,250)); ts(c,a,165,y+122,104,DARK,al="l",mx=400); ts(c,b,915,y+122,112,(206,84,10),al="r",mx=340); c.restore()
            tx(c,"Orientativo: manda la caja",W/2,1330,46,(205,214,232),eo((u-1.3)/.3))
    return im,ov
R=(("GIRO DE MUÑECA","si se pega"),("ABRE LA PINZA","si no sale"),("NO LO TOQUES","quema"),("MASA A METAL","sin óxido"),("mm × 30","amperios"))
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"ELECTRODO PEGADO",t+1,290,100,YEL)
        for i,(a,b) in enumerate(R): fila(c,i+1,335+138*i,136,a,b,eo((t-.05-.07*i)/.25),False,t,(26,120,70))
        if t<t3: pill(c,"MÁNDASELO AL QUE TIRA",410,1090,52,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿CUÁNTOS LLEVAS HOY?",385,1210,50,DARK,WHITE,pop(t,t2+.1)); sticker(c,"encogerse" if t>t2 else "asentir",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,2)
    return oscuro(CO.frame(clamp(.4+.35*t,0,3.95)),.40),ov
M=Montaje(D,dict(hook=hook,uno=uno,dos=dos,tres=tres,medio=medio,masa=masa,amperios=amperios,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2(i)-.05)*30) for i in("hook","masa","amperios")]+[round((wd("masa","ver")-.15)*30)]
if __name__=="__main__":
    tb=wd("dos","suéltalo")-.2
    ev=[("golpe_metal_seco",.45,.6),("impacto_grave",wd("hook","segundos")-.1,.5)]+[("golpe_metal_seco",T0["uno"]+.35+.62*i,.4) for i in range(4)]+[("chapa_cae_clang",T0["uno"]+2.82,.35),("ding_acierto",f2("uno")+.25,.4),("arco_encendido_zap",tb,.8),("golpe_metal_seco",wd("dos","careta")-.1,.4),("golpe_metal_seco",T0["tres"]+.55,.6),("impacto_grave",T0["medio"]+.05,.8),("arco_encendido_zap",T0["masa"]+.8,.35),("golpe_metal_seco",wd("masa","corriente")-.05,.4),("radial_corte",f2("masa"),.35,.95),("ding_acierto",wd("masa","ver")+.05,.45),("golpe_metal_seco",wd("amperios","corto")-.1,.5)]+[("clic_contador",f2("amperios")+.35+.28*i,.6) for i in range(3)]+[("clic_contador",T0["cierre"]+.07*i,.4) for i in range(5)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,.32,.12),("arco_soldadura_loop",f2("amperios"),T0["cierre"],.08)])
