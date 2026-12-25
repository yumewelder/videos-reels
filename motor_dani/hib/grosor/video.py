import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/grosor"
TG=Clip("t_grosor"); AP=Clip("t_aporte"); TC=Clip("t_colores"); BG=desenfoque(TG.frame(2.),.5); XP=(-1.95,0,1.95)
def tops(ct,i,**kw): return TG.punto(ct,(XP[i],-2.0,.34*(i+1)*.5),**kw)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.1+.55*t,0,3.95); kw=dict(zoom=1.06+.012*t,cx=.5,cy=.5); im=TG.frame(ct,**kw)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"MISMO TIG",t+1,310,116); cab(c,"TRES GROSORES",t+1,430,116,YEL)
        else: cab(c,"MISMOS AMPERIOS",t-t2+1,310,106); cab(c,"Y FALLAS EN DOS",t-t2+1,430,112,YEL)
        for i,(s,p) in enumerate((("1 mm","uno"),("2 mm","dos"),("3 mm","tres"))):
            q=tops(ct,i,**kw); pill(c,s,q[0],q[1]+110,56,WHITE,DARK,pop(t,cuando(P,p)-.12)); k=pop(t,cuando(P,"fallas")-.2+.14*i); k>.05 and stamp(c,i==1,q[0],q[1]+235,k*.82)
    return im,ov
def cuenta(t,P):
    t2=P["fr"][1]["t"]-.05; tm=cuando(P,"máximo") if any(w[0].startswith("máx") for f in P["fr"] for w in f["w"]) else cuando(P,"mucho"); im=oscuro(AP.frame(clamp(.2+.62*t,0,3.95),zoom=1.10+.02*t),.55)
    def ov(c):
        velo(c,0,620,220); cab(c,"LA CUENTA EN TIG",t+1,320,116,YEL); k=pop(t,t2 if t>t2 else 9); 
        if t>=t2: c.save(); c.translate(W/2,800); c.scale(k,k); tx(c,"40 A",0,0,250,WHITE); tx(c,"por cada milímetro",0,130,84,WHITE); c.restore(); pill(c,"COMO MUCHO, AL EMPEZAR",W/2,1330,66,ORANGE,DARK,pop(t,tm-.35))
        else: tx(c,"mm × ¿?",W/2,850,190,WHITE,min(1,t/.2))
    return im,ov
def placa(i,a0,a1,var,pv):
    def f(t,P):
        t2=P["fr"][1]["t"]-.05; ct=clamp(.3+1.1*i+.30*t,0,3.95); p=tops(ct,i); z=2.05+.04*t; im=TG.frame(ct,zoom=z,cx=min(max(p[0]/W,.0),1.),cy=(p[1]-40)/H)
        def ov(c):
            velo(c); cab(c,"%d mm"%(i+1),t+1,350,170,YEL); q=lerp((a0-20)/140 if i==0 else (a0-30)/140,(a0+a1)/2/140,eo((t-.2)/.8)); dial(c,220,620,q,t,pop(t,.0),150); pill(c,"%d – %d A"%(a0,a1),650,620,104,GREEN,DARK,pop(t,.35)); pill(c,"VARILLA "+var+" mm",W/2,1390,86,(214,120,62),WHITE,pop(t,t2+.1))
        return im,ov
    return f
def varilla(t,P):
    im=AP.frame(clamp(1.0+.5*t,0,3.95),zoom=1.45+.03*t,cx=.55,cy=.62)
    def ov(c): velo(c); cab(c,"¿VARILLA MUY GORDA?",t+1,340,100,YEL); pill(c,"ENFRÍA EL BAÑO",W/2,1265,80,CY,DARK,pop(t,cuando(P,"enfría")-.12)); pill(c,"Y SE PEGA",W/2,1400,86,RED,WHITE,pop(t,cuando(P,"pegada")-.3))
    return im,ov
def inox(t,P):
    im=TC.frame(clamp(.9+.8*t,0,TC.dur-.05),zoom=1.10+.02*t)
    def ov(c): velo(c); cab(c,"¿ES INOX?",t+1,340,150); pill(c,"BAJA UN POCO",W/2,1265,86,GREEN,DARK,pop(t,cuando(P,"baja")-.12)); pill(c,"GUARDA MÁS EL CALOR",W/2,1400,74,ORANGE,DARK,pop(t,cuando(P,"guarda")-.12))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"TIG EN ACERO",t+1,310,124,YEL); tabla(c,t+.3,390,("GROSOR","AMPERIOS","VARILLA"),(("1 mm","30–40","1,0"),("2 mm","60–80","1,6"),("3 mm","90–120","2,4")),(200,535,860),h=145); tx(c,"orientativo: ajusta mirando el baño",W/2,1050,44,(205,214,232),eo((t-.5)/.3)); pill(c,"GUÁRDALO",250,1185,62,YEL,DARK,pop(t,.45)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿QUÉ GROSOR SUELDAS?",400,1310,50,DARK,WHITE,pop(t,t2+.1)); sticker(c,"asentir",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1); abanico(c,t,t3,0)
    return oscuro(TG.frame(clamp(2.6+.12*t,0,3.95)),.35),ov
M=Montaje(D,dict(hook=hook,cuenta=cuenta,uno=placa(0,30,40,"1,0",1),dos=placa(1,60,80,"1,6",1.6),tres=placa(2,90,120,"2,4",2.4),varilla=varilla,inox=inox,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
if __name__=="__main__":
    ev=[("clic_contador",w("hook",p)-.1,.7) for p in("uno","dos","tres")]+[("golpe_metal_seco",w("hook","fallas")-.2,.6),("ding_acierto",w("hook","fallas")-.06,.4),("golpe_metal_seco",w("hook","fallas")+.08,.6),("impacto_grave",f2("cuenta"),.8)]+[("clic_contador",T0[i]+.35,.7) for i in("uno","dos","tres")]+[("ding_acierto",f2(i)+.1,.4) for i in("uno","dos","tres")]+[("golpe_metal_seco",w("varilla","pegada")-.25,.6),("clic_contador",w("inox","baja")-.1,.6)]+[("clic_contador",T0["cierre"]+.07*i,.4) for i in range(3)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("gas_siseo_loop",T0["cuenta"],T0["uno"],.10),("arco_soldadura_loop",T0["cuenta"],T0["uno"],.08),("arco_soldadura_loop",T0["varilla"],T0["inox"],.12)])
