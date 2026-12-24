import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/ultra"; XU=Clip("x_ultra"); TC=Clip("t_colores"); AF=Clip("p_pasadas"); BG=desenfoque(XU.frame(2.),.6); DEF=(.16,-.82,-1.16)
def S(t,**k): return XU.punto(t,(lerp(-4.6,-2.35,eo((t-.1)/1.1))+.32*math.sin((t-1.2)*1.9)*ss(t,1.2,1.7)+.1,-.82,0),**k)
def onda(c,ct,x,eco=True,per=1.15,**k):
    """frentes de onda de la sonda al defecto y vuelta. x=tiempo desde el inicio"""
    a=np.array(S(ct,**k)); b=np.array(XU.punto(ct,DEF,**k)); d=b-a; L=np.hypot(*d); an=math.degrees(math.atan2(d[1],d[0])); c.drawLine(*a,*b,PT(CY,.22,stroke=5))
    u=(x/per)%1; ida=clamp(u/.5); vu=clamp((u-.5)/.5)
    def arco(p,r,sgn,col,al):
        for j,q in enumerate((0,-26,-52)):
            R_=max(4,r+q); 
            if r+q<8: continue
            c.drawArc(skia.Rect(p[0]-R_,p[1]-R_,p[0]+R_,p[1]+R_),an+(0 if sgn>0 else 180)-15,30,False,PT((6,9,18),al*.7,stroke=17)); c.drawArc(skia.Rect(p[0]-R_,p[1]-R_,p[0]+R_,p[1]+R_),an+(0 if sgn>0 else 180)-15,30,False,PT(col,al*(1-.27*j),stroke=9))
    if u<.5 or not eco: arco(a,L*ida,1,CY,1)
    else: arco(b,L*vu,-1,YEL,1); c.drawCircle(*b,40+120*vu,PT(YEL,(1-vu)*.9,stroke=8))
    return u
def hook(t,P):
    t2=P["fr"][1]["t"]-.05
    if t<t2: im=TC.frame(clamp(1.5+.9*t,0,TC.dur-.05),zoom=1.08+.02*t); k=None
    else: x=t-t2; z=1.35+.5*eo(x/1.4); k=dict(zoom=z,cx=.56,cy=.60); im=XU.frame(clamp(1.6+.5*x,0,3.95),**k)
    def ov(c):
        tit(c,t,"POR FUERA, PERFECTO","¿Y POR DENTRO?",84,118)
        if t<t2: stamp(c,1,W/2,1330,pop(t,.15)*1.1)
        else: x=t-t2; p=XU.punto(clamp(1.6+.5*x,0,3.95),DEF,**k); anillo(c,*p,135,pop(t,cuando(P,"mira")-.1),t,RED); pill(c,"ESTO NO SE VE",W/2,1390,88,RED,WHITE,pop(t,cuando(P,"mira")+.1))
    return im,ov
def promesa(t,P):
    im=XU.frame(clamp(.05+.55*t,0,3.95),zoom=1.05+.01*t,cx=.5,cy=.6)
    def ov(c): velo(c); cab(c,"SE ENCUENTRA",t,320,120); cab(c,"SIN CORTAR",t,450,132,YEL); pill(c,"Aquí va cortada para que lo veas",W/2,1400,48,DARK,WHITE,pop(t,.3))
    return im,ov
def gel(t,P):
    k=dict(zoom=1.55+.03*t,cx=.24,cy=.50); ct=clamp(.62+.40*t,0,3.95); im=XU.frame(ct,**k)
    def ov(c):
        velo(c); cab(c,"PRIMERO, UN GEL",t,320,120,YEL); q=pop(t,cuando(P,"gel")-.1); g=XU.punto(ct,(-1.75,-.82,.02),**k)
        if q>.1: arrow(c,700,1290,g[0]+10,g[1]+30,(t-cuando(P,"gel")+.05)/.3,CY); pill(c,"GEL",740,1310,76,CY,DARK,q)
        pill(c,"SIN AIRE EN MEDIO",W/2,1430,64,DARK,WHITE,pop(t,cuando(P,"aire")-.3))
    return im,ov
def ondaP(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(1.3+.45*t,0,3.95); im=XU.frame(ct)
    def ov(c):
        velo(c); cab(c,"MANDA UN SONIDO" if t<t2 else "CHOCA Y VUELVE",t,320,116,WHITE if t<t2 else YEL)
        if t<t2:
            a=S(ct); b=XU.punto(ct,DEF); u=(t/.7)%1; L=math.hypot(b[0]-a[0],b[1]-a[1])*.88
            an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); [(c.drawArc(skia.Rect(a[0]-r,a[1]-r,a[0]+r,a[1]+r),an-15,30,False,PT((6,9,18),.7,stroke=21)),c.drawArc(skia.Rect(a[0]-r,a[1]-r,a[0]+r,a[1]+r),an-15,30,False,PT(CY,1-r/L*.4,stroke=13))) for j in range(4) for r in [((u+j)/4)*L] if r>10]; pill(c,"TÚ NO LO OYES",W/2,1390,80,DARK,WHITE,pop(t,cuando(P,"oír")-.5))
        else: onda(c,ct,t-t2+.1); pill(c,"ECO",W/2,1390,100,YEL,DARK,pop(t,cuando(P,"rebota")-.1))
    return im,ov
def pantalla(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(1.6+.35*t,0,3.95); im=XU.frame(ct,zoom=1.0)
    def ov(c):
        velo(c,0,900,235); cab(c,"EL ECO ES UN PICO" if t<t2 else "Y DICE DÓNDE ESTÁ",t,300,100,YEL); u=onda(c,ct,t+.1,per=1.3); h=.86*ss(t,.45,.6) if t<1.4 else .80+.08*math.sin(t*9)
        ascan(c,110,400,970,800,t,[(.05,.98,0),(.56,h,0)],pop(t,-.1)); x=110+14+832*.56
        if t>cuando(P,"pico")-.2 and t<t2: anillo(c,x,560,105,pop(t,cuando(P,"pico")-.2),t,RED)
        if t>t2:
            q=eo((t-t2-.1)/.5); x0=110+14+832*.05; c.drawLine(x0,850,x0+(x-x0)*q,850,PT((6,9,18),1,stroke=20)); c.drawLine(x0,850,x0+(x-x0)*q,850,PT(ORANGE,1,stroke=11)); pill(c,"LO QUE TARDA",(x0+x)/2,905,50,ORANGE,DARK,pop(t,cuando(P,"tarda")-.1)); a=XU.punto(ct,(.16,-.82,0)); b=XU.punto(ct,DEF); k=pop(t,cuando(P,"dónde")-.15)
            if k>.1: c.drawLine(b[0],a[1],b[0],b[1],PT((6,9,18),1,stroke=18)); c.drawLine(b[0],a[1],b[0],b[1],PT(YEL,1,stroke=10)); pill(c,"PROFUNDIDAD",W/2,1400,76,YEL,DARK,k)
    return im,ov
def dato(t,P):
    t2=P["fr"][1]["t"]
    def ov(c):
        cab(c,"EN EL ACERO VA",t,310,112); cab(c,"CASI 10 VECES MÁS RÁPIDO",t,420,112,YEL)
        for y,n,v,col,s in((640,"AIRE","340 m/s",(200,212,235),.095),(940,"ACERO","3.250 m/s",CY,.93)):
            tarj(c,60,y,1020,y+230,1.,(20,28,48),borde=(60,74,110)); ts(c,n,100,y+74,60,WHITE,al="l"); ts(c,v,980,y+74,64,col,al="r"); x0=110; u=clamp((t%2.2)/1.5)*s; rr(c,x0,y+140,970,y+160,10,(50,62,94)); X=x0+860*u; rr(c,x0,y+140,X,y+160,10,col); c.drawCircle(X,y+150,40,PT(col,.4,blur=12)); c.drawCircle(X,y+150,27,PT(col)); c.restore()
        if t>t2: pill(c,"0,000001 s",W/2,1340,110,ORANGE,DARK,pop(t,cuando(P,"millonésimas")-.1))
    return BG,ov
def pero(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(2.6+.4*t,0,3.95); im=oscuro(XU.frame(ct,zoom=1.12+.02*t,cx=.4,cy=.6),.55)
    def ov(c):
        cab(c,"LO DIFÍCIL:",t,300,100); cab(c,"LEER LOS PICOS",t,410,120,YEL); ascan(c,110,520,970,960,t,[(.05,.98,0),(.24,.30+.12*nz(t*3,1),0),(.41,.62+.2*nz(t*4,2),0),(.56,.80+.1*nz(t*5,3),0),(.70,.36+.2*nz(t*3,5),0),(.86,.70+.2*nz(t*4,7),0)],1.,14)
        if t<t2: [tx(c,"?",110+14+832*q,1090,120,WHITE,pop(t,.5+.15*i)) for i,q in enumerate((.24,.41,.56,.70,.86))]
        else: pill(c,"INSPECTOR FORMADO",600,1330,68,GREEN,DARK,pop(t,cuando(P,"inspector")-.1)); sticker(c,"explicar",t,170,1470+500*(1-eo((t-t2)/.35)),.62)
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"¿QUÉ ENSAYO MIRA DENTRO?",t,300,92,YEL); tabla(c,t,370,("ENSAYO","DÓNDE MIRA"),(("Visual","Superficie"),("Líquidos","Superficie"),("Partículas","Superficie"),("Ultrasonidos","POR DENTRO"),("Radiografía","POR DENTRO")),(290,740),h=122); pie(c,t,P,"¿TE LO HAN HECHO?",t2,t3,y=1315)
    return oscuro(XU.frame(clamp(1.4+.3*t,0,3.95),zoom=1.05+.01*t),.4),ov
M=Montaje(D,dict(hook=hook,promesa=promesa,gel=gel,onda=ondaP,pantalla=pantalla,dato=dato,pero=pero,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("hook")-.05)*30)]
if __name__=="__main__":
    ev=[("ding_acierto",.15,.4),("impacto_grave",w("hook","mira")-.1,.8),("clic_contador",w("gel","gel")-.1,.7),("ding_acierto",w("onda","rebota")-.1,.55),("ding_acierto",w("pantalla","pico")-.15,.5),("clic_contador",w("pantalla","tarda")-.1,.7),("impacto_grave",w("pantalla","dónde")-.1,.4),("clic_contador",w("dato","millonésimas")-.1,.7),("clic_contador",w("pero","inspector")-.1,.7)]+[("clic_contador",T0["pero"]+.5+.15*i,.4) for i in range(5)]+[("clic_contador",T0["cierre"]+.2+.1*i,.45) for i in range(5)]
    cli(M,Q,T0,D,ev,[])
