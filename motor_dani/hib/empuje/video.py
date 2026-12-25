import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/empuje"
DO=Clip("m_dos"); EM=Clip("m_emp"); AR=Clip("m_arr"); CA=Clip("m_cor_arr"); CE=Clip("m_cor_emp"); FI=Clip("m_arco"); TA=Clip("t_alu"); SO=Clip("e_escoria"); BG=desenfoque(DO.frame(2.),.5); BL=(110,190,255)
def letra(c,s,x,y,k,col=ORANGE,r=78):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,9,r,PT((0,0,0),.5,blur=10)); c.drawCircle(0,0,r,PT(WHITE)); c.drawCircle(0,0,r-9,PT(col)); ts(c,s,0,r*.46,r*1.25,DARK); c.restore()
def dosim(t,z=1.12): return DO.frame(clamp(t,0,3.95),zoom=z,cx=.5,cy=.50)
YB,YA=745,1090
def letras(c,t,t0=0.): letra(c,"B",170,YB,pop(t,t0+.12) if t0 else 1); letra(c,"A",170,YA,pop(t,t0+.30) if t0 else 1)
def flecha(c,y,k,t,dir_=1,col=YEL):
    if k<=.01: return
    q=(t*1.3)%1; x0,x1=300,300+480*k
    for w,cl in((40,(6,9,18)),(22,col)): p=skia.Path(); p.moveTo(x0,y); p.lineTo(x1,y); p.moveTo(x1-52,y-52); p.lineTo(x1,y); p.lineTo(x1-52,y+52); c.drawPath(p,PT(cl,1,stroke=w))
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; ws=("máquina","hilo","chapa")
    def ov(c):
        velo(c,0,700,235)
        if t<t2: cab(c,"MISMA MÁQUINA",t+1,300,122); t>cuando(P,"hilo")-.35 and cab(c,"MISMO HILO",t-cuando(P,"hilo")+.4,425,122); t>cuando(P,"chapa")-.35 and cab(c,"MISMA CHAPA",t-cuando(P,"chapa")+.4,550,122)
        else: cab(c,"¿POR QUÉ NO",t-t2+1,350,130); cab(c,"SE PARECEN?",t-t2+1,490,140,YEL)
        letras(c,t)
    return dosim(.1+.62*t),ov
def pista(t,P):
    ta=cuando(P,"arrastrándola")-.45; im=EM.frame(clamp(.3+.6*t,0,3.95),zoom=1.30,cx=.5,cy=.30) if t<ta else AR.frame(clamp(.3+.6*(t-ta),0,3.95),zoom=1.30,cx=.5,cy=.30)
    def ov(c):
        velo(c); s="UNO, EMPUJANDO" if t<ta else "OTRO, ARRASTRANDO"; cab(c,s,t+1 if t<ta else t-ta+1,360,112,YEL if t<ta else BL); flecha(c,1330,eo((t-(.6 if t<ta else ta+.1))/.35),t,col=YEL if t<ta else BL)
    return im,ov
def reto(t,P):
    t0=1.85; n=3-int(clamp((t-t0)/.55,0,2.99))
    def ov(c):
        velo(c,0,700,235); cab(c,"¿CUÁL ES EL",t+1,330,120); cab(c,"EMPUJADO?",t+1,475,160,YEL); letras(c,t)
        if t>t0: u=((t-t0)/.55)%1 if t<t0+1.65 else .99; c.drawCircle(W/2,1395,92,PT((8,12,24),.9)); c.drawArc(skia.Rect(W/2-78,1317,W/2+78,1473),-90,360*(1-u),False,PT(ORANGE,1,stroke=15)); ts(c,str(n),W/2,1434,112,WHITE)
        else: pill(c,"¿A O B?",W/2,1395,96,WHITE,DARK,pop(t,.4))
    return dosim(1.5+.3*t),ov
def resp(t,P):
    tb=cuando(P,"arrastrado")-.6
    def ov(c):
        velo(c,0,600,235); cab(c,"EL B, EMPUJANDO" if t<tb else "EL A, ARRASTRANDO",t+1 if t<tb else t-tb+1,360,110,YEL if t<tb else BL); letra(c,"B",170,YB,1+.12*(t<tb)*math.sin(t*8),YEL if t<tb else ORANGE); letra(c,"A",170,YA,1+.12*(t>=tb)*math.sin(t*8),BL if t>=tb else ORANGE); pill(c,"ANCHO Y PLANO",620,900,66,YEL,DARK,pop(t,cuando(P,"ancho")-.1)); pill(c,"ESTRECHO Y ALTO",W/2,1330,76,BL,DARK,pop(t,cuando(P,"estrecho")-.15))
    return dosim(.5+.5*t,1.16),ov
def medio(t,P):
    def ov(c): cab(c,"LO IMPORTANTE",t+1,420,116); cab(c,"NO SE VE",t+1,570,190,YEL); pill(c,"DESDE FUERA",W/2,1330,90,WHITE,DARK,pop(t,cuando(P,"desde")-.12))
    return oscuro(dosim(1.+.4*t,1.12+.05*t),.42),ov
def medias(t,k=1.):
    """dos cortes: arriba el arrastrado, abajo el empujado"""
    a=CA.frame(clamp(.2+.6*t,0,3.95),zoom=1.02,cx=.5,cy=.5); b=CE.frame(clamp(.2+.6*t,0,3.95),zoom=1.02,cx=.5,cy=.5); im=np.zeros((H,W,3),np.uint8); ga=cv2.resize(a,(W,H)); y0=675; im[420:950]=ga[y0-10:y0+520]; gb=cv2.resize(b,(W,H)); im[962:1492]=gb[y0-10:y0+520]; return im
def dentro(t,P):
    im=medias(t); tb=cuando(P,"empujado")-.25
    def ov(c):
        c.drawRect(skia.Rect(0,0,W,420),PT((8,12,24))); c.drawRect(skia.Rect(0,1492,W,H),PT((8,12,24))); c.drawRect(skia.Rect(0,948,W,964),PT(ORANGE)); cab(c,"CORTADOS POR LA MITAD",t+1,345,84); pill(c,"A · ARRASTRANDO",300,480,46,BL,DARK,1); pill(c,"B · EMPUJANDO",270,1024,46,YEL,DARK,1)
        pill(c,"ENTRA MÁS HONDO",790,600,50,BL,DARK,pop(t,cuando(P,"hondo")-.4)); pill(c,"SE QUEDA ARRIBA",800,1100,50,YEL,DARK,pop(t,cuando(P,"arriba")-.5))
    return im,ov
def cuando_(t,P):
    q=[P["fr"][i]["t"]-.05 for i in range(3)]; i=max(0,sum(t>=x for x in q)-1); u=t-q[i]; tal=cuando(P,"aluminio")-.12
    im=(EM.frame(clamp(.6+.6*u,0,3.95),zoom=1.12) if t<tal else EM.frame(clamp(2.2+.6*(t-tal),0,3.95),zoom=1.45,cx=.62,cy=.42)) if i==0 else AR.frame(clamp(.9+.6*u,0,3.95),zoom=1.12) if i==1 else SO.frame(clamp(.6+.75*u,0,3.95),zoom=1.08)
    def ov(c): velo(c); cab(c,("CHAPA FINA" if t<tal else "ALUMINIO") if i==0 else("ACERO GRUESO","HILO CON ESCORIA")[i-1],u+1,360,130); pill(c,("EMPUJA","ARRASTRA","ARRASTRA")[i],W/2,1390,120,YEL if i==0 else BL,DARK,pop(u,.55))
    return im,ov
def angulo(t,P):
    tc=cuando(P,"cinco")-.15
    def ov(c):
        cab(c,"INCLINA POCO",t+1,360,140,YEL); y=1230; pieza(c,90,y,990,y+110); rr(c,250,y-16,560,y+4,10,(206,212,226)); a=15*eo((t-.3)/.6)*(1 if t<2.4 else math.cos((t-2.4)*2.2)); x=560
        c.drawLine(x,y-10,x,y-640,PT(WHITE,.55,stroke=6)); r=470; p=skia.Path(); [p.moveTo(x,y-10) if j==0 else p.lineTo(x+r*math.sin(math.radians(-15+30*(j-1)/20)),y-10-r*math.cos(math.radians(-15+30*(j-1)/20))) for j in range(22)]; p.close(); c.drawPath(p,PT(GREEN,.28))
        c.save(); c.translate(x,y-12); c.rotate(a); rr(c,-6,-70,6,0,3,(222,150,96)); q=skia.Path(); q.moveTo(-50,-64); q.lineTo(50,-64); q.lineTo(72,-250); q.lineTo(-72,-250); q.close(); c.drawPath(q,PT((6,9,18),1,stroke=12)); c.drawPath(q,PT((196,190,184))); rr(c,-64,-300,64,-244,12,(34,38,50)); rr(c,-40,-540,40,-296,20,(200,126,70)); c.restore(); c.drawCircle(x,y-8,46,PT((150,200,255),.7*(.8+.2*math.sin(t*50)),blur=18)); c.drawCircle(x,y-8,13,PT(WHITE)); pill(c,"DE 5 A 15 GRADOS",W/2,1425,92,GREEN,DARK,pop(t,tc))
    return BG,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; F_=(("Cordón","ancho y plano","estrecho y alto"),("Por dentro","se queda arriba","entra hondo"),("Para","chapa fina, aluminio","acero grueso"),("Con escoria","no","sí"))
    def ov(c):
        k=eo(t/.25); 
        for x0,s,col in((50,"EMPUJA",YEL),(550,"ARRASTRA",BL)): rr(c,x0,262,x0+480,1008,36,(10,14,28),.92); rr(c,x0,262,x0+480,372,36,col); ts(c,s,x0+240,344,78,DARK,mx=430)
        for i,(a,b,d) in enumerate(F_):
            q=eo((t-.12-.09*i)/.25); y=402+150*i
            if q>0: ts(c,a,290,y+40,36,(150,164,196),a=q); ts(c,a,790,y+40,36,(150,164,196),a=q); ts(c,b,290,y+98,52,WHITE,mx=440,a=q); ts(c,d,790,y+98,52,WHITE,mx=440,a=q)
        if t<t3: pill(c,"MÁNDASELO AL CABEZÓN",400,1090,52,ORANGE,DARK,pop(t,.35)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿EMPUJAS O ARRASTRAS?",400,1210,50,WHITE,DARK,pop(t,t2+.1))
        sticker(c,"senalar" if t>t3 else "pensar" if t>t2 else "negar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1); pill(c,"Guía gratis en mi perfil",380,1330,54,ORANGE,DARK,pop(t,t3+.05))
    return BG,ov
M=Montaje(D,dict(hook=hook,pista=pista,reto=reto,resp=resp,medio=medio,dentro=dentro,cuando=cuando_,angulo=angulo,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((wd("pista","arrastrándola")-.45)*30),round((wd("cuando","aluminio")-.12)*30)]+[round((f2("cuando",i)-.05)*30) for i in(1,2)]
if __name__=="__main__":
    ev=[("impacto_grave",.05,.6),("clic_contador",wd("hook","hilo")-.3,.6),("clic_contador",wd("hook","chapa")-.3,.6),("impacto_grave",f2("hook"),.5),("whoosh_metal",wd("pista","arrastrándola")-.45,.5)]+[("clic_contador",T0["reto"]+1.85+.55*i,.9) for i in range(3)]+[("ding_acierto",T0["resp"]+.02,.6),("clic_contador",wd("resp","estrecho")-.1,.6),("impacto_grave",T0["medio"]+.05,.9),("radial_corte",T0["dentro"],.25,.5),("golpe_metal_seco",wd("dentro","hondo")-.35,.5),("golpe_metal_seco",wd("dentro","arriba")-.45,.5)]+[("golpe_metal_seco",f2("cuando",i)+.5,.55) for i in range(3)]+[("ding_acierto",wd("angulo","cinco")-.1,.45)]+[("clic_contador",T0["cierre"]+.12+.09*i,.4) for i in range(4)]
    cli(M,Q,T0,D,ev,[("arco_mig_fritura",T0["pista"],T0["reto"],.12),("arco_mig_fritura",T0["cuando"],f2("cuando",2),.10)])
