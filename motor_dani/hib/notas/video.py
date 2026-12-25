import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/notas"
IT=Clip("i_todos"); K={k:Clip("i_"+k) for k in("plata","paja","dorado","azul","gris")}
def nota(c,n,x,y,k,col):
    if k<=.02: return
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(-7); c.drawCircle(0,10,150,PT((0,0,0),.5,blur=16)); c.drawCircle(0,0,146,PT(WHITE)); c.drawCircle(0,0,128,PT(col)); ts(c,n,0,62,176,WHITE,mx=210); c.restore()
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.2+.75*t,0,3.95); im=IT.frame(ct,zoom=1.04+.012*t,cx=.5,cy=.5)
    def ov(c):
        velo(c,0,520,235); cab(c,"¿QUÉ NOTA LE PONES?",t+1,290,98,YEL)
        for i in range(5): p=IT.punto(ct,(0,6.2-3.1*i,-1.5),zoom=1.04+.012*t,cx=.5,cy=.5); k=pop(t,t2+.15+.2*i); k>.05 and tx(c,"?",930 if i%2 else 150,p[1]+30,120,YEL,k)
    return im,ov
def uno(k,nom,n,col,sub,pal,colr):
    def f(t,P):
        im=K[k].frame(clamp(.2+.75*t,0,3.95),zoom=1.05+.015*t)
        def ov(c): velo(c); cab(c,nom,t+1,340,150); nota(c,n,800,760,pop(t,P["fr"][0]["w"][-1][1]-.15),col); pill(c,sub,W/2,1395,78,colr,WHITE if colr==RED else DARK,pop(t,cuando(P,pal)-.15))
        return im,ov
    return f
def oxido(t,P):
    t2=P["fr"][1]["t"]-.05; im=K["azul"].frame(clamp(3.4-.45*t,0,3.95),zoom=1.40+.03*t)
    def ov(c): velo(c); cab(c,"NO ES PINTURA",t+1,310,126); cab(c,"ES ÓXIDO",t-cuando(P,"óxido")+1.0,440,140,YEL) if t>cuando(P,"óxido")-.15 else None; pill(c,"EL INOX PROTEGE MENOS",W/2,1395,74,RED,WHITE,pop(t,cuando(P,"protege")-.15))
    return im,ov
def quita(t,P):
    tc=cuando(P,"cepillo")-.1; q=ss(t,tc,P["dur"]-.5); A=K["azul"].frame(clamp(1.9+.2*t,0,3.95),zoom=1.12); B=K["plata"].frame(clamp(1.9+.2*t,0,3.95),espejo=True,zoom=1.12); x=int(W*q); im=A.copy(); im[:,:x]=B[:,:x]
    def ov(c):
        velo(c); cab(c,"QUÍTALO SIEMPRE",t+1,340,116,GREEN)
        if 0<q<1: c.drawRect(skia.Rect(x-7,520,x+7,1330),PT(WHITE)); c.drawRect(skia.Rect(x-30,520,x+30,1330),PT(WHITE,.35,blur=18))
        pill(c,"CEPILLO SOLO PARA INOX",W/2,1265,68,WHITE,DARK,pop(t,tc)); pill(c,"O MEJOR, DECAPANTE",W/2,1395,76,GREEN,DARK,pop(t,cuando(P,"decapante")-.2))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"¿QUÉ NOTA SACAS TÚ?",t+1,300,98,YEL)
        for i,(k,s,n,col) in enumerate((("plata","PLATA","10",(30,150,80)),("paja","PAJA","9",(60,160,80)),("dorado","DORADO","7",(200,140,20)),("azul","AZUL","4",(220,100,30)),("gris","GRIS","0",(210,40,36)))):
            q=eo((t-.05-.07*i)/.25); y=355+146*i
            if q<=0: continue
            c.save(); c.translate(-1000*(1-q),0); rr(c,50,y+8,1030,y+136,28,(0,0,0),.45); rr(c,50,y,1030,y+128,28,(240,243,249)); p=skia.Path(); p.addRoundRect(skia.Rect(70,y+16,420,y+112),18,18); c.save(); c.clipPath(p,True); c.drawImageRect(MI[k],skia.Rect(70,y+16,420,y+112)); c.restore(); ts(c,s,460,y+86,66,DARK,al="l",mx=330); c.drawCircle(945,y+64,54,PT(col)); ts(c,n,945,y+86,64,WHITE); c.restore()
        pill(c,"DÍMELA ABAJO",280,1180,60,YEL,DARK,pop(t,.5)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"MÁNDASELO",280,1310,60,ORANGE,DARK,pop(t,t2+.1)); sticker(c,"pensar" if t<t2 else "senalar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1); abanico(c,t,t3,0)
    return oscuro(IT.frame(clamp(1.+.3*t,0,3.95)),.4),ov
MI={k:skia.Image.fromarray(cv2.cvtColor(np.ascontiguousarray(v.frame(2.)[850:1070,140:942]),cv2.COLOR_BGR2RGBA)) for k,v in K.items()}
M=Montaje(D,dict(hook=hook,plata=uno("plata","PLATEADO","10",(30,150,80),"NI SE ENTERÓ DEL AIRE","aire",GREEN),paja=uno("paja","PAJA","9",(60,160,80),"BIEN DE GAS","gas",GREEN),dorado=uno("dorado","DORADO","7",(200,140,20),"SUELE VALER","suele",YEL),azul=uno("azul","AZUL O MORADO","4",(220,100,30),"MUCHO CALOR O POCO GAS","quitaste",ORANGE),gris=uno("gris","GRIS","0",(210,40,36),"LIMPIA Y REPITE","limpia",RED),oxido=oxido,quita=quita,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n); N5=("plata","paja","dorado","azul","gris")
if __name__=="__main__":
    ev=[("clic_contador",f2("hook")+.1+.2*i,.6) for i in range(5)]+[("sello" if 0 else "golpe_metal_seco",T0[i]+Q[i]["fr"][0]["w"][-1][1]-.1,.75) for i in N5]+[("ding_acierto",T0[i]+Q[i]["fr"][0]["w"][-1][1],.4) for i in N5[:3]]+[("impacto_grave",wd("oxido","óxido")-.1,.6),("picar_escoria",wd("quita","cepillo"),.35),("ding_acierto",wd("quita","decapante")-.15,.5)]+[("clic_contador",T0["cierre"]+.05+.07*i,.4) for i in range(5)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[])
