import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/poro"
VP=Clip("v_poros"); TA=Clip("p_tapa"); CO=Clip("p_corte"); RA=Clip("p_radial"); MA=Clip("e_masa"); LA=Clip("e_largo"); EC=Clip("e_corto"); BG=desenfoque(CO.frame(2.),.45); R2=(255,104,78)
def cinta(c,s,t,col=RED,fg=WHITE,y=1395,sz=84):
    """cinta de obra inclinada en la parte de abajo (distintivo de este vídeo)"""
    k=eo(t/.22)
    if k<=0: return
    c.save(); c.translate(W/2-(1-k)*1300,y); c.rotate(-3); c.drawRect(skia.Rect(-640,-74,640,84),PT((0,0,0),.45,blur=10)); c.drawRect(skia.Rect(-640,-72,640,72),PT(col)); [c.drawPath(ray(-640+80*i,q),PT((16,20,34))) for q in(-72,56) for i in range(17)]; ts(c,s,0,sz*.36,sz,fg,mx=940); c.restore()
def ray(x,y): p=skia.Path(); p.moveTo(x,y+16); p.lineTo(x+22,y); p.lineTo(x+58,y); p.lineTo(x+36,y+16); p.close(); return p
def hook(t,P):
    ta=cuando(P,"sueldas")-.15; t2=P["fr"][1]["t"]-.05; im=VP.frame(clamp(2.0+.8*t,0,3.95),zoom=1.06) if t<ta else TA.frame(clamp(.5+1.25*(t-ta),0,3.95),zoom=1.05) if t<t2 else CO.frame(clamp(.0+.75*(t-t2),0,1.85),zoom=1.12+.03*(t-t2),cx=.5,cy=.42)
    def ov(c):
        velo(c,0,620,230)
        if t<ta: cab(c,"TE SALE UN PORO",t+1,350,122,YEL)
        elif t<t2: cab(c,"Y LO TAPAS",t-ta+1,350,160,YEL); cinta(c,"QUEDA PERFECTO…",t-ta-.35,GREEN,DARK)
        else: cab(c,"MIRA DENTRO",t-t2+1,350,150,R2); 
    return im,ov
def dentro(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(1.35+.22*t if t<t2 else 1.35+.22*t2+.85*(t-t2),0,3.95); im=CO.frame(ct,zoom=1.22+.03*t,cx=.5,cy=.42)
    def ov(c):
        velo(c)
        if t<t2:
            cab(c,"SIGUE AHÍ",t+1,350,160,WHITE); x,y=CO.punto(ct,(.01,-.03,-.06),zoom=1.22+.03*t,cx=.5,cy=.42); k=pop(t,.35); c.drawCircle(x,y,(118+8*math.sin(t*8))*max(k,.01),PT(RED,1,stroke=14)); cinta(c,"PERO YA NO LO VES",t-cuando(P,"pero")+.12,WHITE,DARK)
        else: cab(c,"Y POR AHÍ ROMPE",t-t2+1,350,120,R2); cinta(c,"AGUANTA MENOS",t-cuando(P,"aguanta")+.12)
    return im,ov
def quita(t,P):
    tq=cuando(P,"quita")-.15; tn=cuando(P,"punto")-.35; im=TA.frame(clamp(2.2+.5*t,0,3.95),zoom=1.05) if t<tq else RA.frame(clamp(.15+1.15*(t-tq),0,3.95),zoom=1.05)
    def ov(c):
        velo(c)
        if t<tq: cab(c,"NO SE TAPA",t+1,350,160); stamp(c,0,W/2,1360,pop(t,.45)*1.3)
        else: cab(c,"SE QUITA",t-tq+1,350,180,GREEN); cinta(c,"NI UN PUNTO NEGRO",t-tn,YEL,DARK)
    return im,ov
def cuanto(t,P):
    t2=P["fr"][1]["t"]-.05; a=RA.frame(clamp(.05+.5*t,0,1.6),zoom=1.1); b=VP.frame(clamp(2.4+.35*t,0,3.95),zoom=1.1); im=np.zeros((H,W,3),np.uint8); ya,yb=560,560; h=505; im[330:330+h]=a[ya:ya+h]; q=eo((t-t2+.05)/.25); im[855:855+h]=cv2.convertScaleAbs(b[yb+110:yb+110+h],alpha=.28+.72*q)
    def ov(c):
        c.drawRect(skia.Rect(0,0,W,330),PT((8,12,24))); c.drawRect(skia.Rect(0,1360,W,H),PT((8,12,24))); c.drawRect(skia.Rect(0,835,W,855),PT((8,12,24))); cab(c,"¿CUÁNTO QUITO?",t+1,285,104,YEL); pill(c,"UNO SUELTO: ESA ZONA",W/2,775,62,WHITE,DARK,pop(t,cuando(P,"suelto")-.1)); pill(c,"MUCHOS: TODO FUERA",W/2,1300,66,RED,WHITE,pop(t,cuando(P,"fuera")-.12))
    return im,ov
def medio(t,P):
    im=oscuro(VP.frame(clamp(.6+.62*t,0,3.95),zoom=1.08+.02*t),.62); tv=cuando(P,"vuelve")-.2
    def ov(c): velo(c); cab(c,"¿SUELDAS YA?",t+1,350,134) if t<tv else (cab(c,"TE VUELVE A SALIR",t-tv+1,350,112,R2),cinta(c,"FALTA UNA COSA",t-tv-.3,YEL,DARK))
    return im,ov
def gotas(c,x0,y0,x1,y1,t,n=26):
    for i in range(n):
        x=x0+(x1-x0)*nz(i*3.7+.5,3); u=(nz(i*5.3+.5,4)+t*.10*(1+i%3))%1; y=y0+(y1-y0)*u; r=7+7*nz(i*2.9+.5,5); c.drawOval(skia.Rect(x-r*.8,y-r,x+r*.8,y+r*1.25),PT((150,205,245),.75)); c.drawCircle(x-r*.25,y-r*.25,r*.26,PT(WHITE,.95))
def causa(t,P):
    ts_=[cuando(P,s)-.15 for s in("óxido","electrodo","arco")]; im=np.zeros((H,W,3),np.uint8); Y0=(330,690,1050); h=345
    src=(MA.frame(clamp(.3+.5*t,0,3.95),zoom=1.35,cx=.55,cy=.5)[640:985],EC.frame(clamp(.6+.5*t,0,3.95),zoom=1.25,cx=.62,cy=.35)[420:765],LA.frame(clamp(1.3+.45*t,0,3.95),zoom=1.25,cx=.5,cy=.62)[840:1185])
    for i in range(3): im[Y0[i]:Y0[i]+h]=cv2.convertScaleAbs(src[i],alpha=.25+.75*eo((t-ts_[i])/.2))
    def ov(c):
        c.drawRect(skia.Rect(0,0,W,330),PT((8,12,24))); c.drawRect(skia.Rect(0,1395,W,H),PT((8,12,24))); cab(c,"BUSCA LA CAUSA",t+1,285,104,YEL); t>ts_[1] and gotas(c,430,700,700,1030,t)
        for i,s in enumerate(("ÓXIDO O GRASA","ELECTRODO HÚMEDO","ARCO LARGO")): k=pop(t,ts_[i]); badge(c,i+1,95,Y0[i]+70,k,52); pill(c,s,W/2+50,Y0[i]+285,64,WHITE,DARK,k)
    return im,ov
def bien(t,P):
    ta=cuando(P,"ahora")-.15; im=RA.frame(clamp(3.2+.4*t,0,3.95),zoom=1.12) if t<1.0 else EC.frame(clamp(.2+.8*(t-1.),0,3.95),zoom=1.28,cx=.5,cy=.95)
    def ov(c):
        velo(c); cab(c,"AHORA SÍ",t+1,350,170,GREEN) if t>ta else cab(c,"ANTES DE SOLDAR",t+1,350,112)
        for i,(s,w) in enumerate((("METAL LIMPIO","limpio"),("ELECTRODO SECO","seco"),("ARCO CORTO","corto"))): pill(c,"✓ "+s if False else s,W/2,1165+122*i,66,GREEN,DARK,pop(t,cuando(P,w)-.35))
    return im,ov
R=(("QUITA","radial, sin puntos"),("BUSCA","la causa"),("LIMPIA","metal y electrodo"),("SUELDA","arco corto"))
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"UN PORO NO SE TAPA",t+1,300,96,YEL)
        for i,(a,b) in enumerate(R): fila(c,i+1,355+168*i,158,a,b,eo((t-.05-.08*i)/.25),False,t,(26,120,70))
        if t<t3: pill(c,"MÁNDASELO AL QUE LO TAPA",430,1105,46,YEL,DARK,pop(t,.35)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿LO QUITAS O LO TAPAS?",400,1230,48,DARK,WHITE,pop(t,t2+.1)); sticker(c,"negar" if t<t2 else "pensar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,1)
    return oscuro(CO.frame(clamp(.6+.3*t,0,1.8),zoom=1.1,cy=.42),.34),ov
M=Montaje(D,dict(hook=hook,dentro=dentro,quita=quita,cuanto=cuanto,medio=medio,causa=causa,bien=bien,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round(z*30) for z in(wd("hook","sueldas")-.15,f2("hook")-.05,wd("quita","quita")-.15,T0["bien"]+1.0)]
if __name__=="__main__":
    tq=wd("quita","quita")-.15
    ev=[("golpe_metal_seco",.05,.5),("whoosh_metal",wd("hook","sueldas")-.2,.35),("impacto_grave",f2("hook")-.02,.9),("golpe_metal_seco",T0["dentro"]+.35,.5),("golpe_metal_seco",f2("dentro")+.55,.6),("impacto_grave",wd("dentro","aguanta")-.1,.5),("golpe_metal_seco",T0["quita"]+.45,.6),("radial_corte",tq,.40,1.5),("radial_corte",tq+1.75,.40,1.5),("clic_contador",wd("cuanto","suelto")-.1,.7),("golpe_metal_seco",wd("cuanto","fuera")-.1,.6),("impacto_grave",wd("medio","vuelve")-.2,.7)]+[("clic_contador",wd("causa",s)-.12,.8) for s in("óxido","electrodo","arco")]+[("ding_acierto",wd("bien",s)-.3,.35) for s in("limpio","seco","corto")]+[("clic_contador",T0["cierre"]+.08*i,.4) for i in range(4)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",wd("hook","sueldas"),f2("hook"),.12),("arco_soldadura_loop",T0["medio"],T0["causa"],.10),("arco_soldadura_loop",T0["bien"]+1.0,T0["cierre"],.11)])
