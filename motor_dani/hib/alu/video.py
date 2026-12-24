import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/alu"; AB=Clip("t_alu"); AM=Clip("t_alu_mal"); BG=desenfoque(AB.frame(1.),.42)
def hook(t,P):
    ts_=cuando(P,"sucio")-.2; tb=cuando(P,"brillante")-.2; a=AM.frame(clamp(.2+.8*t,0,3.95),zoom=1.12,cx=.45,cy=.66); b=AB.frame(clamp(.2+.8*t,0,3.95),zoom=1.12,cx=.45,cy=.66); q=lambda im,y0,y1,k:cv2.convertScaleAbs(im[y0:y1],alpha=k)
    kA=1. if t<ts_ or t<tb else .55; kB=1. if t<ts_ or t>=tb else .55; im=np.vstack([q(a,545,1305,kA)[:760],q(b,560,1720,kB)]); im=im[:H]
    def ov(c):
        c.drawRect(skia.Rect(0,752,W,768),PT(WHITE)); tit(c,t,"MISMO ALUMINIO","MISMA MANO",112,130); velo(c,1920,1420,220); pill(c,"SUCIO",800,680,76,RED,WHITE,pop(t,ts_)); pill(c,"BRILLANTE",W/2,1400,84,GREEN,DARK,pop(t,tb))
    return im,ov
def boton(c,x,y,k,q,t):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); rr(c,-430,-250,436,270,54,(0,0,0),.5); rr(c,-430,-260,430,260,54,(34,42,66)); rr(c,-430,-260,430,260,54,ORANGE,1,8); X=lerp(-200,200,q)
    for s,xx,l in(("DC",-200,"CONTINUA"),("AC",200,"ALTERNA")): on=(q<.5)==(xx<0); ts(c,s,xx,-120,120,WHITE if on else (110,120,150)); ts(c,l,xx,210,58,WHITE if on else (110,120,150))
    rr(c,-320,-50,320,100,75,(12,16,28)); c.drawCircle(X,25,86,PT((0,0,0),.5,blur=8)); c.drawCircle(X,20,82,PT(GREEN if q>.5 else RED)); c.drawCircle(X-20,-4,20,PT(WHITE,.5)); c.restore()
def promesa(t,P):
    tb=cuando(P,"botón")-.1; im=oscuro(AB.frame(clamp(.4+.5*t,0,3.95),zoom=1.1+.02*t),.45)
    def ov(c): cab(c,"SOLO CAMBIA",t,330,120); cab(c,"UN BOTÓN",t,460,140,YEL); boton(c,W/2,930,pop(t,.02),ss(t,tb,tb+.3),t)
    return im,ov
def oxido(t,P):
    t2,t3=P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05
    def ov(c):
        cab(c,"UNA PIEL DE ÓXIDO",t,320,116,YEL); pieza(c,70,860,1010,1240,(168,176,192)); p=skia.Path(); p.moveTo(70,866); [p.lineTo(70+47*i,790+9*math.sin(i*1.3)) for i in range(21)]; p.lineTo(1010,866); p.close(); c.drawPath(p,PT((232,226,206))); c.drawPath(p,PT((120,112,90),1,stroke=6)); ts(c,"ÓXIDO",540,846,46,DARK); ts(c,"ALUMINIO",540,1000 if t<t2 else 960,76,DARK)
        m=ss(t,t2+.2,t2+1.0); 
        if m>0: c.save(); c.clipRect(skia.Rect(74,870,1006,1236)); c.drawOval(skia.Rect(540-430*m,980-160*m,540+430*m,1060+260*m),PT((255,150,50),.95,blur=10)); c.drawOval(skia.Rect(540-330*m,1010-120*m,540+330*m,1050+170*m),PT((255,226,150),.95,blur=14)); ts(c,"FUNDE A 660 °C",540,1090,92,DARK,mx=780,a=m); c.restore()
        if t>t3: k=pop(t,cuando(P,"dos")-.15); pill(c,"MÁS DE 2.000 °C",W/2,650,96,(232,226,206),DARK,k); arrow(c,540,715,540,782,(t-cuando(P,"dos"))/.25) if k>.5 else 0
    return BG,ov
def continua(t,P):
    im=AM.frame(clamp(.5+.6*t,0,3.95),zoom=1.12+.025*t,cx=.42,cy=.62)
    def ov(c): velo(c); cab(c,"EN CONTINUA",t,330,130); pill(c,"LA PIEL NO SE ROMPE",W/2,1390,76,RED,WHITE,pop(t,cuando(P,"piel")-.1))
    return im,ov
def alterna(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.2+.55*t,0,3.95); k=dict(zoom=1.05,cx=.5,cy=.6) if t<t2 else dict(zoom=1.05+.35*eo((t-t2)/.8),cx=.34,cy=.60); im=AB.frame(ct,**k)
    def ov(c):
        velo(c,0,1000 if t<t2 else 560,225)
        cab(c,"EN ALTERNA" if t<t2 else "FRANJA BLANCA = LIMPIA",t,310,124 if t<t2 else 96,YEL)
        if t<t2:
            rr(c,60,400,1020,760,34,(12,18,34),.92); c.drawLine(90,580,990,580,PT((120,134,170),.8,stroke=4)); T1,T3=cuando(P,"rompe")-.15,cuando(P,"funde")-.25
            for i in range(180):
                x=90+5*i; f=lambda X:580-135*math.sin((X-90)/900*4*math.pi-t*3.2); y0,y1=f(x),f(x+5); up=y0<580; hi=(t>T1 and up) or (t>T3 and not up); c.drawLine(x,y0,x+5,y1,PT(((110,205,255) if up else ORANGE) if hi or t<T1 else (90,100,130),1,stroke=15))
            pill(c,"ROMPE",220,455,50,CY,DARK,pop(t,T1)); pill(c,"FUNDE",860,705,50,ORANGE,DARK,pop(t,T3))
        else:
            for y in(-.62,.62): p=AB.punto(ct,(-1.1,y,0),**k); arrow(c,p[0]+(230 if y<0 else 120),p[1]+(120 if y<0 else -230),p[0],p[1],(t-t2-.2)/.3,YEL)
            pill(c,"ESTÁ LIMPIANDO",W/2,1400,84,GREEN,DARK,pop(t,cuando(P,"limpiando")-.3))
    return im,ov
def antes(t,P):
    im=oscuro(AB.frame(clamp(2.+.4*t,0,3.95),zoom=1.12+.02*t),.45)
    def ov(c):
        cab(c,"ANTES DE SOLDAR",t,320,116,YEL)
        for i,(a,b,p) in enumerate((("QUITA LA GRASA","acetona y trapo","grasa"),("CEPILLO DE INOX","solo para aluminio","cepillo"))):
            k=pop(t,cuando(P,p)-.12); y=680+360*i
            if tarj(c,60,y-140,1020,y+140,k): badge(c,i+1,185,y,1,82); ts(c,a,300,y-8,84,DARK,al="l",mx=680); ts(c,b,300,y+82,62,(200,60,20),al="l",mx=680); c.restore()
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"TIG: ¿QUÉ CORRIENTE?",t,300,100,YEL); tabla(c,t,370,("METAL","CORRIENTE"),(("Acero","Continua"),("Inox","Continua"),("Aluminio","ALTERNA"),("Magnesio","ALTERNA")),(290,740),h=135); pie(c,t,P,"¿TU MÁQUINA TIENE AC?",t2,t3,y=1300)
    return oscuro(AB.frame(clamp(.3+.4*t,0,3.95),zoom=1.05+.012*t),.42),ov
M=Montaje(D,dict(hook=hook,promesa=promesa,oxido=oxido,continua=continua,alterna=alterna,antes=antes,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("alterna")-.05)*30)]
if __name__=="__main__":
    ev=[("golpe_metal_seco",w("hook","sucio")-.2,.7),("ding_acierto",w("hook","brillante")-.2,.5),("impacto_grave",w("promesa","botón"),.7),("impacto_grave",f2("oxido")+.3,.5),("golpe_metal_seco",w("oxido","dos")-.15,.7),("golpe_metal_seco",w("continua","piel")-.1,.6),("clic_contador",w("alterna","rompe")-.15,.7),("clic_contador",w("alterna","funde")-.2,.7),("ding_acierto",w("alterna","limpiando")-.3,.5),("clic_contador",w("antes","grasa")-.1,.7),("clic_contador",w("antes","cepillo")-.1,.7)]+[("clic_contador",T0["cierre"]+.2+.1*i,.45) for i in range(4)]
    g=[("arco_soldadura_loop",0,T0["promesa"],.16),("arco_soldadura_loop",T0["continua"],T0["antes"],.13)]; cli(M,Q,T0,D,ev,g)
