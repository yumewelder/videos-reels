import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/tumbado"
TU=Clip("a_tumba"); BI=Clip("a_bien"); MA=Clip("a_mal"); EM=Clip("a_empuja"); AC=Clip("a_corte"); VS=Clip("v_sube"); BG=desenfoque(BI.frame(2.),.5); R2=(255,104,78); AZ=(110,205,255)
TIL=lambda t:lerp(8,60,ss(t,.35,3.5))
def col(g): return GREEN if g<=17 else YEL if g<=25 else R2
def medidor(c,g,k=1.,y=1290,x=W/2):
    """semicírculo graduado abajo con la aguja en los grados actuales; negativo = empujando"""
    if k<=.01: return
    r=235; c.save(); c.translate(x,y+120); c.scale(k,k); b=skia.Rect(-r,-r,r,r); p=skia.Path(); p.addArc(skia.Rect(-r-46,-r-46,r+46,r+46),180,180); p.close(); c.drawPath(p,PT((8,12,26),.92)); c.drawRoundRect(skia.Rect(-r-46,-8,r+46,34),20,20,PT((8,12,26),.92))
    for a,b_,co in((-60,0,R2),(0,17,GREEN),(17,25,YEL),(25,62,R2)): c.drawArc(b,-90+a,b_-a,False,PT(co,.95,stroke=30))
    for a in range(-60,61,15): q=R_(a); c.drawLine((r-34)*math.sin(q),-(r-34)*math.cos(q),(r-54)*math.sin(q),-(r-54)*math.cos(q),PT(WHITE,.8,stroke=5))
    q=R_(g); c.drawLine(0,0,(r+12)*math.sin(q),-(r+12)*math.cos(q),PT((6,9,18),1,stroke=30)); c.drawLine(0,0,(r+8)*math.sin(q),-(r+8)*math.cos(q),PT(WHITE,1,stroke=17)); c.drawCircle(0,0,28,PT(WHITE)); c.drawCircle(0,0,16,PT(col(g) if g>=0 else R2)); c.restore()
R_=math.radians
def grados(c,g,t,k=1.): pill(c,"%d°"%round(abs(g)),925,1385,84,col(g) if g>=0 else R2,DARK,k)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.15+.72*t,0,3.95); g=TIL(ct); im=TU.frame(ct,zoom=1.3,cx=.30,cy=1.)
    def ov(c): velo(c,0,600,225); (cab(c,"LO VOY",t+1,290,120),cab(c,"TUMBANDO",t+1,430,160,YEL)) if t<t2 else (cab(c,"¿CUÁNDO SE",t-t2+1,290,120),cab(c,"ESTROPEA?",t-t2+1,430,160,R2)); medidor(c,g); grados(c,g,t)
    return im,ov
def bien(t,P):
    im=BI.frame(clamp(.1+.8*t,0,3.95),zoom=1.3,cx=.30,cy=1.)
    def ov(c): velo(c); cab(c,"CASI RECTO",t+1,350,160,GREEN); medidor(c,10+1.2*math.sin(t*3)); stamp(c,1,925,1365,pop(t,.4)*.95); pill(c,"ESCORIA DETRÁS",W/2,500,66,WHITE,DARK,pop(t,cuando(P,"escoria")-.1)); 
    return im,ov
def mal(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(1.55+.55*t,0,3.95); im=TU.frame(ct,zoom=1.3,cx=.42,cy=1.) if t<t2 else MA.frame(clamp(.1+.85*(t-t2),0,3.95),zoom=1.25,cx=.35,cy=1.); g=TIL(ct) if t<t2 else 48+2*math.sin(t*4)
    def ov(c):
        velo(c); cab(c,"PASADOS LOS 25°",t+1,350,118,YEL) if t<t2 else cab(c,"SALPICA TODO",t-t2+1,350,140,R2); medidor(c,g)
        if t<t2: grados(c,g,t); pill(c,"EL ARCO SE ALARGA",W/2,490,66,RED,WHITE,pop(t,cuando(P,"alarga")-.2))
        else: stamp(c,0,925,1365,pop(t,t2+.35)*.95)
    return im,ov
def medio(t,P):
    im=oscuro(EM.frame(clamp(.0+.35*t,0,3.95),zoom=1.05+.03*t),.45); g=lerp(12,-36,ss(t,.5,1.5))
    def ov(c): cab(c,"¿Y HACIA EL",t+1,400,128); cab(c,"OTRO LADO?",t+1,545,150,YEL); medidor(c,g,1.35,1090)
    return im,ov
def otro(t,P):
    tc=cuando(P,"queda")-.2; im=EM.frame(clamp(.5+.85*t,0,3.95),zoom=1.25,cx=.60,cy=1.) if t<tc else AC.frame(clamp(.4+.8*(t-tc),0,3.95),zoom=1.2,cx=.5,cy=.45)
    def ov(c):
        velo(c)
        if t<tc: cab(c,"PEOR",t+1,350,190,R2); medidor(c,-36+1.5*math.sin(t*3)); pill(c,"ESCORIA DELANTE",W/2,505,72,WHITE,DARK,pop(t,cuando(P,"escoria")-.1))
        else: cab(c,"SE QUEDA DENTRO",t-tc+1,350,124,R2); pill(c,"ESCORIA ATRAPADA",W/2,1395,82,RED,WHITE,pop(t,tc+.3))
    return im,ov
def reloj(t,P):
    t2=P["fr"][1]["t"]-.05
    if t<t2: im=BI.frame(clamp(.8+.7*t,0,3.95),zoom=1.3,cx=.30,cy=1.)
    else: im=BG
    def ov(c):
        velo(c)
        if t<t2: cab(c,"DE 5° A 15°",t+1,350,170,GREEN); medidor(c,10+5*math.sin((t-.5)*3.2)); pill(c,"HACIA DONDE AVANZAS",W/2,500,64,WHITE,DARK,pop(t,cuando(P,"hacia")-.12))
        else:
            u=t-t2; k=pop(t,t2); cab(c,"COMO A LAS",u+1,330,110); cab(c,"DOCE Y MEDIA",u+1,460,140,YEL); c.save(); c.translate(W/2,985); c.scale(max(k,.01),max(k,.01)); r=380; c.drawCircle(0,12,r+20,PT((0,0,0),.5,blur=16)); c.drawCircle(0,0,r+20,PT(ORANGE)); c.drawCircle(0,0,r-8,PT((244,246,251)))
            for i in range(60): a=R_(6*i); b=26 if i%5 else 46; c.drawLine((r-28)*math.sin(a),-(r-28)*math.cos(a),(r-28-b)*math.sin(a),-(r-28-b)*math.cos(a),PT(DARK if i%5==0 else (150,158,178),1,stroke=12 if i%5==0 else 5))
            for n,a in((12,0),(3,90),(6,180),(9,270)): ts(c,str(n),(r-118)*math.sin(R_(a)),-(r-118)*math.cos(R_(a))+30,86,DARK)
            q=eo((u-.25)/.9); mm=R_(180*q); c.drawLine(0,0,(r-150)*math.sin(mm),-(r-150)*math.cos(mm),PT((150,158,178),1,stroke=16)); p=skia.Path(); p.moveTo(0,0); p.arcTo(skia.Rect(-300,-300,300,300),-90,15*q+.01,False); p.close(); c.drawPath(p,PT(GREEN,.55)); h=R_(15*q); c.save(); c.rotate(15*q); rr(c,-21,-318,21,-40,12,(206,190,160)); rr(c,-10,-40,10,0,4,(150,158,178)); c.drawCircle(0,-322,24,PT((255,150,60))); c.restore(); c.drawCircle(0,0,30,PT(DARK)); c.restore(); pill(c,"15°",830,1330 if False else 640,84,GREEN,DARK,pop(t,t2+1.0))
    return im,ov
def ojo(t,P):
    im=VS.frame(clamp(.3+.85*t,0,3.95),zoom=1.05)
    def ov(c): velo(c); cab(c,"OJO: EN VERTICAL",t+1,340,112,YEL); cab(c,"SUBIENDO",t+1,455,110); pill(c,"EMPUJA UN POCO",W/2,1395,90,AZ,DARK,pop(t,cuando(P,"empuja")-.25))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"¿CUÁNTO LO INCLINO?",t+1,290,96,YEL)
        for i,(g,a,b,co) in enumerate(((10,"5° a 15°","BIEN",(24,130,74)),(45,"Más de 25°","SALPICA",(206,50,38)),(-30,"Al revés","ESCORIA DENTRO",(206,50,38)))):
            k=eo((t-.05-.10*i)/.28); y=345+225*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,55,y+8,1025,y+213,32,(0,0,0),.5); rr(c,55,y,1025,y+205,32,(242,244,250)); c.save(); c.translate(175,y+172); c.drawLine(-88,8,88,8,PT((120,128,146),1,stroke=16)); c.rotate(g+1.5*math.sin(t*3+i)); rr(c,-13,-140,13,0,8,(196,180,148)); c.drawCircle(0,-2,15,PT((255,140,40))); c.restore(); ts(c,a,320,y+88,72,DARK,al="l",mx=660); ts(c,b,320,y+172,70,co,al="l",mx=660); c.restore()
        if t<t3: pill(c,"MÁNDASELO AL QUE SUELDA ACOSTADO",430,1105,37,YEL,DARK,pop(t,.4)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿A QUÉ HORA LO PONES?",400,1225,48,DARK,WHITE,pop(t,t2+.1)); sticker(c,"dormido" if t<t2 else "pensar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,1)
    return oscuro(BI.frame(clamp(.8+.3*t,0,3.95),zoom=1.1),.34),ov
M=Montaje(D,dict(hook=hook,bien=bien,mal=mal,medio=medio,otro=otro,reloj=reloj,ojo=ojo,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round(z*30) for z in(f2("mal")-.05,wd("otro","queda")-.2,f2("reloj")-.05)]
if __name__=="__main__":
    ev=[("golpe_metal_seco",.05,.4)]+[("clic_contador",.6+.42*i,.35) for i in range(8)]+[("ding_acierto",T0["bien"]+.4,.4),("impacto_grave",wd("mal","alarga")-.15,.5),("impacto_grave",f2("mal")-.02,.8),("golpe_metal_seco",f2("mal")+.35,.5),("whoosh_metal",T0["medio"]+.5,.4),("impacto_grave",T0["otro"]+.05,.6),("golpe_metal_seco",wd("otro","queda")-.2,.7),("ding_acierto",T0["reloj"]+.2,.35)]+[("clic_contador",f2("reloj")+.25+.18*i,.5) for i in range(5)]+[("golpe_metal_seco",wd("ojo","empuja")-.2,.5)]+[("golpe_metal_seco",T0["cierre"]+.1+.10*i,.35) for i in range(3)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,f2("mal"),.11),("arco_mig_irregular",f2("mal"),T0["medio"],.10),("arco_soldadura_loop",T0["otro"],wd("otro","queda")-.2,.11),("arco_soldadura_loop",T0["ojo"],T0["cierre"],.10)])
