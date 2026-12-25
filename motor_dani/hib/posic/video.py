import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/posic"
TE=Clip("v_techo"); EC=Clip("e_corto"); CO=Clip("v_cornisa"); SU=Clip("v_sube"); BA=Clip("v_baja"); UP=Clip("u_peinado"); UF=Clip("u_final"); JE=Clip("j_esquina"); PP=Clip("j_mixta"); BG=desenfoque(SU.frame(2.),.4)
techo=lambda t,a=0.:TE.frame(clamp(round((a+t)*30)/30%3.9,0,3.95))
def num(c,n,t,t0=0.): k=pop(t,t0-.12); badge(c,n,170,360,k,112)
def tit2(c,s,t,col=WHITE): z=min(118,720*118/F(118).measureText(s)); tx(c,s,315,360+z*.36,z,col,min(1,(t+.1)/.1),al="l")
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=techo(t) if t<3.9 else SU.frame(clamp(.6+.6*(t-3.9),0,3.95),zoom=1.05)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"¿TE ATREVERÍAS",t+1,310,118); cab(c,"A SOLDAR ASÍ?",t+1,430,122,YEL)
        else: cab(c,"CADA POSTURA",t-t2+1,310,120); cab(c,"TIENE SU NÚMERO",t-t2+1,430,108,YEL); [badge(c,i+1,150+156*i,1395,pop(t,t2+.35+.22*i),62+3*i) for i in range(6)]
    return im,ov
def uno(t,P):
    im=EC.frame(clamp(.1+.8*t,0,3.95),zoom=1.08+.02*t)
    def ov(c): velo(c); num(c,1,t); tit2(c,"EN PLANO",t); pill(c,"EL METAL SE QUEDA",W/2,1395,82,GREEN,DARK,pop(t,cuando(P,"queda")-.2))
    return im,ov
def dos(t,P):
    im=CO.frame(clamp(.1+.75*t,0,3.95),zoom=1.05+.02*t)
    def ov(c): velo(c); num(c,2,t); tit2(c,"EN HORIZONTAL",t); pill(c,"SE QUIERE DESCOLGAR",W/2,1395,78,ORANGE,DARK,pop(t,cuando(P,"descolgar")-.35))
    return im,ov
def tres(t,P):
    t2=P["fr"][1]["t"]-.05; t3=cuando(P,"bajando")-.12; im=SU.frame(clamp(.5+.7*t,0,3.95),zoom=1.05+.02*t) if t<t3 else BA.frame(clamp(.6+.8*(t-t3),0,3.95),zoom=1.05+.02*(t-t3))
    def ov(c): velo(c); num(c,3,t); tit2(c,"EN VERTICAL",t); t2<t<t3 and pill(c,"SUBIENDO ENTRA MÁS",W/2,1395,78,GREEN,DARK,pop(t,t2+.05)); t>t3 and pill(c,"BAJANDO VAS RÁPIDO",W/2,1395,78,CY,DARK,pop(t,t3+.05))
    return im,ov
def cuatro(t,P):
    im=cv2.flip(techo(t if t<3.8 else 3.8-(t-3.8)*0,.05),1)
    def ov(c): velo(c); num(c,4,t); tit2(c,"BAJO TECHO",t); pill(c,"ARCO MUY CORTO",W/2,1395,88,YEL,DARK,pop(t,cuando(P,"arco")-.12))
    return im,ov
def cinco(t,P):
    t2=P["fr"][1]["t"]-.05
    if t<t2: im=UP.frame(clamp(.2+.9*t,0,3.95),zoom=1.04+.01*t)
    else: x=t-t2; im=cv2.warpAffine(UF.frame(clamp(.3+.9*x,0,3.95)),cv2.getRotationMatrix2D((540,960),lerp(0,45,eo(x/.9)),1+.42*eo(x/.9)),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    def ov(c):
        velo(c)
        if t<t2: num(c,5,t); tit2(c,"TUBO TUMBADO",t); pill(c,"NO PUEDES GIRARLO",W/2,1395,80,ORANGE,DARK,pop(t,cuando(P,"girar")-.45))
        else: num(c,6,t,t2); tit2(c,"TUBO INCLINADO",t-t2); pill(c,"TODAS A LA VEZ",W/2,1395,90,RED,WHITE,pop(t,cuando(P,"inclinado")-.1))
    return im,ov
def letra(t,P):
    t2=P["fr"][1]["t"]-.05; A=PP.frame(clamp(.5+.6*t,0,3.95),zoom=1.0)[420:420+930]; B=JE.frame(clamp(.6+.6*t,0,3.95),zoom=1.08)[430:430+990]; im=np.vstack([A,B])
    def ov(c):
        c.drawRect(skia.Rect(0,923,W,937),PT(WHITE)); velo(c,0,430,240); cab(c,"¿Y LA LETRA?",t+1,310,136,YEL)
        for s,l,y,p in(("G","A TOPE",800,"tope"),("F","EN RINCÓN",1330,"rincón")):
            k=pop(t,(t2 if s=="G" else cuando(P,"f",0) if any(w[0].lower().strip(",.")=="f" for f in P["fr"] for w in f["w"]) else cuando(P,"rincón")-.6)); k>.05 and (c.save(),c.translate(150,y),c.scale(k,k),c.drawCircle(0,8,100,PT((0,0,0),.5,blur=12)),c.drawCircle(0,0,96,PT(ORANGE)),ts(c,s,0,54,150,DARK),c.restore()); pill(c,l,600,y,84,WHITE,DARK,pop(t,cuando(P,p)-.12))
    return im,ov
def ojo(t,P):
    im=oscuro(JE.frame(clamp(.3+.6*t,0,3.95),espejo=True,zoom=1.12+.02*t),.75)
    def ov(c): velo(c,0,620,230); cab(c,"OJO",t+1,340,190,RED); pill(c,"NORMA AMERICANA",W/2,520,56,DARK,WHITE,pop(t,cuando(P,"norma")-.1)); pill(c,"APRUEBAS EN RINCÓN (F)",W/2,1130,68,GREEN,DARK,pop(t,cuando(P,"aprobar")-.1)); pill(c,"NO TE VALE A TOPE (G)",W/2,1280,72,RED,WHITE,pop(t,cuando(P,"vale")-.25)); stamp(c,0,W/2,1420,0)
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"LAS POSICIONES (A TOPE)",t+1,275,80,YEL); tabla(c,t+.3,315,("AWS","POSTURA","EUROPA"),(("1G","Plano","PA"),("2G","Horizontal","PC"),("3G","Vertical","PF · PG"),("4G","Techo","PE"),("5G","Tubo fijo","PH · PJ"),("6G","Tubo a 45°","H-L045")),(170,500,850),h=122,dt=.06); pie(c,t,P,"¿HASTA CUÁL LLEGAS?",t2,t3,y=1330)
    return BG,ov
M=Montaje(D,dict(hook=hook,uno=uno,dos=dos,tres=tres,cuatro=cuatro,cinco=cinco,letra=letra,ojo=ojo,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[117,round((w("tres","bajando")-.12)*30),round((f2("cinco")-.05)*30)]
if __name__=="__main__":
    ev=[("clic_contador",f2("hook")+.3+.22*i,.6) for i in range(6)]+[("impacto_grave",T0[i]+.02,.5) for i in("uno","dos","tres","cuatro","cinco")]+[("impacto_grave",f2("cinco"),.6),("clic_contador",f2("letra"),.7),("clic_contador",w("letra","rincón")-.4,.7),("ding_acierto",w("ojo","aprobar")-.1,.4),("golpe_metal_seco",w("ojo","vale")-.25,.7)]+[("clic_contador",T0["cierre"]+.06*i,.4) for i in range(6)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,w("tres","bajando")-.1,.12),("arco_mig_fritura",w("tres","bajando")-.1,T0["cuatro"],.13),("arco_soldadura_loop",T0["cuatro"],T0["cinco"],.13),("arco_soldadura_loop",T0["cinco"],f2("cinco"),.10)])
