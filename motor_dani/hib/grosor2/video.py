import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *; from planos import plano,cu
D="/home/claude/video/hib/grosor2"
TG=Clip("t_grosor"); AP=Clip("t_aporte"); TC=Clip("t_colores"); BG=desenfoque(TG.frame(2.),.5); XP=(-1.95,0,1.95)
def tops(ct,i,**kw): return TG.punto(ct,(XP[i],-2.0,.34*(i+1)*.5),**kw)
AG=Clip("t_agujero")
a=plano([(0,AG,.95,1.05,1.06,.015,.5,.5),("#1",AG,3.0,.4,1.10,.02,.5,.5)],[(0,"80 A EN 1 mm",YEL),("#1","SIN CHAPA",RED)],[])
b=plano([(0,AP,.2,.75,1.06,.015,.5,.5)],[(0,"80 A: PARA 2 mm",WHITE),("cuarenta","40 A POR mm",YEL)],[("máximo" if 0 else "mucho","COMO MUCHO",1400,"o")])
def placa(i,a0,a1,var,pv):
    def f(t,P):
        t2=P["fr"][1]["t"]-.05; ct=clamp(.3+1.1*i+.30*t,0,3.95); p=tops(ct,i); z=2.05+.04*t; im=TG.frame(ct,zoom=z,cx=min(max(p[0]/W,.0),1.),cy=(p[1]-40)/H)
        def ov(c):
            velo(c); cab(c,"%d mm"%(i+1),t+1,350,170,YEL); q=lerp((a0-20)/140 if i==0 else (a0-30)/140,(a0+a1)/2/140,eo((t-.2)/.8)); dial(c,220,620,q,t,pop(t,.0),150); pill(c,"%d – %d A"%(a0,a1),650,620,104,GREEN,DARK,pop(t,.35)); pill(c,"VARILLA "+var+" mm",W/2,1290,86,(214,120,62),WHITE,pop(t,t2+.1)); pill(c,{"1,0":'0,040"',"1,6":'1/16"',"2,4":'3/32"'}[var],W/2,1404,72,WHITE,DARK,pop(t,t2+.3))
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
def reto(t,P):
    ct=clamp(2.2+.10*t,0,3.95); p=tops(ct,2); z=1.95+.04*t; im=TG.frame(ct,zoom=z,cx=min(max(p[0]/W,.0),1.),cy=(p[1]-40)/H); tq=cuando(P,"cuenta")+.45
    def ov(c):
        velo(c); cab(c,"¿Y EN 3 mm?",t+1,350,150,YEL); pill(c,"3 × 40 = ¿?",W/2,620,110,WHITE,DARK,pop(t,cuando(P,"haz")-.1)); x=t-tq; n=2-int(x/.45) if x>0 else 0
        if x>0 and n>0: fr=(x/.45)%1; c.save(); c.translate(W/2,1330); c.drawCircle(0,0,100,PT((18,24,42),.92)); q=skia.Path(); q.addArc(skia.Rect(-100,-100,100,100),-90,360*(1-fr)); c.drawPath(q,PT(ORANGE,1,stroke=16)); f=F(130); s=str(n); c.drawString(s,-f.measureText(s)/2,46,f,PT(WHITE)); c.restore()
    return im,ov
def pulg(c,t):
    for i,(a_,b_) in enumerate((('0,040"','0,040"'),('5/64"','1/16"'),('1/8"','3/32"'))):
        q=eo((t-.12-.10*(i+1)-.15)/.25); y=390+160*(i+1)
        if q>0: [ts(c,s,x,y+133,42,(150,74,20),a=q) for s,x in((a_,200),(b_,860))]
def fin(t,P):
    ts=cuando(P,"sígueme")-.1
    def ov(c): cab(c,"TIG EN ACERO",t+1,310,124,YEL); tabla(c,t+.45,390,("GROSOR","AMPERIOS","VARILLA"),(("1 mm","30–40","1,0"),("2 mm","60–80","1,6"),("3 mm","90–120","2,4")),(200,535,860),h=160); pulg(c,t+.45); tx(c,"orientativo: ajusta mirando el baño",W/2,1078,44,(205,214,232),eo((t-.5)/.3)); pill(c,"MÁNDASELO",330,1185,66,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6))); pill(c,"Chuleta gratis en mi perfil",400,1295,52,ORANGE,DARK,pop(t,1.2)); pill(c,"SÍGUEME",400,1400,60,WHITE,DARK,pop(t,ts)); sticker(c,"asentir",t,915,1475+560*(1-eo((t-.5)/.4)),.60,face=-1)
    return oscuro(TG.frame(clamp(2.6+.12*t,0,3.95)),.35),ov
M=Montaje(D,dict(a=a,b=b,uno=placa(0,30,40,"1,0",1),dos=placa(1,60,80,"1,6",1.6),reto=reto,tres=placa(2,90,120,"2,4",2.4),varilla=varilla,inox=inox,fin=fin)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
if __name__=="__main__":
    ev=[("impacto_grave",.95,.8),("golpe_metal_seco",f2("a"),.6),("impacto_grave",w("b","cuarenta")-.1,.7)]+[("clic_contador",T0[i]+.35,.7) for i in("uno","dos","tres")]+[("ding_acierto",f2(i)+.1,.4) for i in("uno","dos","tres")]+[("clic_contador",w("reto","cuenta")+.45+.45*i,.9) for i in range(2)]+[("golpe_metal_seco",w("varilla","pegada")-.25,.6),("clic_contador",w("inox","baja")-.1,.6)]+[("clic_contador",T0["fin"]+.07*i,.4) for i in range(3)]+[("whoosh_metal",w("fin","sígueme")-.1,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,1.1,.16),("gas_siseo_loop",0,T0["uno"],.10),("arco_soldadura_loop",T0["b"],T0["uno"],.08),("arco_soldadura_loop",T0["varilla"],T0["inox"],.12)])
