import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/historia"
CB=Clip("h_carbon"); VA=Clip("h_varilla"); FR=Clip("h_fragua"); AS=Clip("h_ascuas"); BT=Clip("h_baterias"); DN=Clip("h_desnudo"); PS=Clip("h_pasta"); VP=Clip("v_poros"); CO=Clip("p_corte"); EC=Clip("e_corto"); R2=(255,104,78); PAP=(240,222,186); TIN=(58,36,18); AZ=(110,205,255)
_S=np.array([[.62,.30,.10],[.22,.66,.14],[.16,.42,.42]],np.float32)
def ep(im,k=.42):
    """grano cálido de época"""
    a=cv2.transform(im[...,:3],_S*k+np.eye(3,dtype=np.float32)*(1-k)); return a if im.shape[2]==3 else np.dstack([a,im[...,3]])
ANOS=(("SIEMPRE",0),("1881",1),("1890",2),("1907",3),("HOY",4))
def linea(c,act,t,y=1385,k=1.):
    """línea del tiempo de abajo; se rellena hasta la época actual"""
    if k<=0: return
    xs=[130+205*i for i in range(5)]; p=act-1+eo(t/.45) if act else 0; rr(c,40,y-66,1040,y+82,34,(12,10,12),.78*k); c.drawLine(xs[0],y-12,xs[4],y-12,PT((110,92,70),k,stroke=9)); c.drawLine(xs[0],y-12,xs[0]+205*p,y-12,PT(ORANGE,k,stroke=11))
    for i,(s,_) in enumerate(ANOS): on=i<=p+.02; a=i==act; r=(24+5*math.sin(t*6)) if a else 16; c.drawCircle(xs[i],y-12,r+6,PT((12,10,12),k)); c.drawCircle(xs[i],y-12,r,PT(YEL if a else ORANGE if on else (110,92,70),k)); ts(c,s,xs[i],y+58,46 if a else 36,WHITE if a else (176,158,132),mx=190)
def ficha(c,s,sub,t,y=350):
    """cartel de papel antiguo con el año"""
    k=eo(t/.25)
    if k<=0: return
    c.save(); c.translate(W/2,y); c.rotate(-1.5); c.scale(.7+.3*k,.7+.3*k); rr(c,-390,-128,390,112,14,(0,0,0),.5); rr(c,-390,-136,390,100,14,PAP); rr(c,-374,-120,374,84,8,TIN,1,5); ts(c,s,0,16,150,TIN,mx=700); ts(c,sub,0,72,50,(140,74,24),mx=700); c.restore()
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=ep(CB.frame(clamp(.05+.62*t,0,3.95),zoom=1.08+.012*t,cx=.42,cy=.72)); tc=cuando(P,"carbón")-.15
    def ov(c):
        velo(c,0,620,220)
        if t<t2:
            cab(c,"ESTO NO SE FUNDE" if t<tc else "ES DE CARBÓN",t+1 if t<tc else t-tc+1,350,112 if t<tc else 140,WHITE if t<tc else YEL)
            if t>tc: x,y=CB.punto(clamp(.05+.62*t,0,3.95),(-.95+.30*clamp(.05+.62*t,0,3.95)+.42,0,2.2),zoom=1.08+.012*t,cx=.42,cy=.72); flecha(c,x+300,y+190,x+70,y+30,eo((t-tc)/.3))
        else: cab(c,"ASÍ SE SOLDABA",t-t2+1,320,118); cab(c,"HACE 140 AÑOS",t-t2+1,450,130,YEL)
    return im,ov
def flecha(c,x0,y0,x1,y1,k):
    if k<=0: return
    x,y=x0+(x1-x0)*k,y0+(y1-y0)*k; a=math.atan2(y1-y0,x1-x0)
    for w,cl in((46,(6,9,18)),(28,YEL)): p=skia.Path(); p.moveTo(x0,y0); p.lineTo(x,y); p.moveTo(x-66*math.cos(a-.6),y-66*math.sin(a-.6)); p.lineTo(x,y); p.lineTo(x-66*math.cos(a+.6),y-66*math.sin(a+.6)); c.drawPath(p,PT(cl,1,stroke=w))
GO=(.75,1.85,2.95)
def fragua(t,P):
    t2=P["fr"][1]["t"]-.05; tm=cuando(P,"pegarlos")-.62; im=ep(AS.frame(clamp(.1+.80*t,0,3.95),zoom=1.05),.25) if t<tm else ep(FR.frame(clamp(.12+1.*(t-tm),0,3.95),zoom=1.08,cx=.5,cy=.55),.25)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"SOLO UNA MANERA",t+1,350,116)
        elif t<tm: cab(c,"FUEGO…",t-t2+1,350,180,(255,150,60))
        else: cab(c,"…Y MARTILLO",t-tm+1,350,150,YEL)
        linea(c,0,t,k=eo((t-.2)/.3)); pill(c,"MILES DE AÑOS ASÍ",W/2,1235,76,WHITE,DARK,pop(t,cuando(P,"miles")-.15))
    return im,ov
def benardos(t,P):
    t2=P["fr"][1]["t"]-.05; ta=cuando(P,"arco")-1.0; tn=cuando(P,"cambió")-.1
    im=ep(CB.frame(clamp(2.0+.35*t,0,3.95),zoom=1.12,cx=.5,cy=.7)) if t<t2 else ep(BT.frame(clamp(.6+.85*(t-t2),0,3.95),zoom=1.05))
    def ov(c):
        velo(c,0,640,215)
        if t<tn: ficha(c,"1881","NIKOLÁI BENARDOS",t-.05)
        elif t<t2: cab(c,"DEL FUEGO…",t-tn+1,320,130,(255,150,60)); t>cuando(P,"electricidad")-.25 and cab(c,"A LA ELECTRICIDAD",t-cuando(P,"electricidad")+1.2,450,104,AZ)
        else: cab(c,"CON BATERÍAS",t-t2+1,350,140,YEL)
        linea(c,1,t); pill(c,"¡SIN ENCHUFE!",W/2,1235,80,WHITE,DARK,pop(t,t2+.9)*(t>t2))
    return im,ov
def varilla(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.05+.56*t,0,3.95); im=ep(VA.frame(ct,zoom=1.10,cx=.5,cy=.72))
    def ov(c):
        velo(c); tv=cuando(P,"varilla")-.15
        if t<tv: cab(c,"NO APORTA METAL",t+1,350,116)
        elif t<t2: cab(c,"VARILLA APARTE",t-tv+1,350,126,YEL)
        else:
            cab(c,"¿TE SUENA?",t-t2+1,350,160,WHITE); pill(c,"COMO EL TIG DE HOY",W/2,1235,86,GREEN,DARK,pop(t,cuando(P,"misma")-.1))
        linea(c,1,9.)
        if tv<t<t2: x,y=VA.punto(ct,(-.75+.26*ct+1.6,-.10,.62),zoom=1.10,cx=.5,cy=.72); flecha(c,x+20,y+300,x,y+46,eo((t-tv)/.3))
    return im,ov
def desnudo(t,P):
    im=ep(DN.frame(clamp(.1+.70*t,0,3.95),zoom=1.08,cx=.5,cy=.7)); tf=cuando(P,"funde")-.25
    def ov(c): velo(c); (ficha(c,"HACIA 1890","VARILLA DE HIERRO",t-.05) if t<tf else cab(c,"SE FUNDE SOLA",t-tf+1,350,136,YEL)); linea(c,2,t)
    return im,ov
def medio(t,P):
    tr=cuando(P,"cordón")-.35; im=ep(DN.frame(clamp(3.2+.3*t,0,3.95),zoom=1.12,cx=.45,cy=.7)) if t<tr else ep(CO.frame(clamp(1.75+.95*(t-tr),0,3.95),zoom=1.16,cy=.42),.3)
    def ov(c): velo(c); cab(c,"PARECÍA PERFECTO…",t+1,350,104,GREEN) if t<tr else cab(c,"SE ROMPÍA",t-tr+1,350,180,R2); linea(c,2,9.)
    return im,ov
def aire(t,P):
    tp=cuando(P,"poros")-.15; ct=clamp(.4+.75*t,0,3.95); im=ep(DN.frame(ct,zoom=1.12,cx=.5,cy=.7)) if t<tp else ep(VP.frame(clamp(2.5+.8*(t-tp),0,3.95),zoom=1.12),.3)
    def ov(c):
        velo(c); cab(c,"EL CULPABLE: EL AIRE" if t<tp else "LLENO DE POROS",t+1 if t<tp else t-tp+1,350,96 if t<tp else 128,AZ if t<tp else R2)
        x,y=DN.punto(ct,(-1.0+1.75*(.05+.30*ct),0,.2),zoom=1.12,cx=.5,cy=.7)
        for i in range(16):
            u=(t*.8+nz(i*3.1+.5,4))%1; a=math.radians(195+150*nz(i*2.3+.5,6)); r=560*(1-u)+60; px,py=x+r*math.cos(a),y+r*math.sin(a)*.85; al=math.sin(math.pi*u)*(t<tp); c.drawCircle(px,py,17,PT(AZ,.80*al)); c.drawCircle(px+20,py+7,17,PT(AZ,.80*al)); c.drawCircle(px-5,py-6,5,PT(WHITE,al))
        linea(c,2,9.)
    return im,ov
def pasta(t,P):
    t2=P["fr"][1]["t"]-.05; ts0=cuando(P,"sueco")-.3
    im=ep(PS.frame(clamp(.05+(.42*t if t<ts0 else .42*ts0+.93*(t-ts0)),0,3.95),zoom=1.06,cx=.5,cy=.5),.3) if t<t2 else EC.frame(clamp(.3+.8*(t-t2),0,3.95),zoom=1.12,cy=.6)
    def ov(c):
        velo(c); tw=cuando(P,"mojó")-.1
        if t<tw: ficha(c,"1907","OSCAR KJELLBERG",t-.05)
        elif t<t2: cab(c,"MOJADA EN PASTA",t-tw+1,350,116,YEL)
        else: cab(c,"LA CAPA PROTEGE",t-t2+1,350,118,GREEN)
        linea(c,3,t); pill(c,"HACE GAS Y ESCORIA",W/2,1235,78,GREEN,DARK,pop(t,cuando(P,"protege")-.3))
    return im,ov
def hoy(t,P):
    im=EC.frame(clamp(2.0+.6*t,0,3.95),zoom=1.12+.02*t,cy=.6)
    def ov(c): velo(c); cab(c,"EL MISMO INVENTO",t+1,320,110); cab(c,"QUE USAS HOY",t+1,445,136,YEL); linea(c,4,t)
    return im,ov
F_=(("CARBÓN","1881",0,0),("VARILLA DESNUDA","hacia 1890",1,0),("REVESTIDO","1907 y hoy",1,1))
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"¿QUÉ LE FALTABA?",t+1,285,96,YEL); [ts(c,s,x,368,34,WHITE,mx=172) for s,x in(("DA METAL",738),("PROTEGE",930))]
        for i,(a,b,m1,m2) in enumerate(F_):
            k=eo((t-.05-.09*i)/.26); y=392+225*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+8,1030,y+213,32,(0,0,0),.45); rr(c,50,y,1030,y+205,32,PAP if i<2 else (240,243,249)); ts(c,a,85,y+100,66,TIN if i<2 else DARK,al="l",mx=560); ts(c,b,85,y+168,54,(150,84,30) if i<2 else (24,120,70),al="l",mx=560); c.restore()
            for m,x,d in((m1,738,.0),(m2,930,.12)): stamp(c,m,x,y+103,pop(t,.35+.09*i+d)*.85)
        if t<t3: pill(c,"MÁNDASELO AL QUE SE QUEJA",430,1130,42,YEL,DARK,pop(t,.5)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿CON CUÁL TE ATREVES?",400,1245,46,DARK,WHITE,pop(t,t2+.1)); sticker(c,"encogerse" if t<t2 else "pensar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
        abanico(c,t,t3,1)
    return oscuro(ep(FR.frame(clamp(3.2+.1*t,0,3.95),zoom=1.1)),.34),ov
M=Montaje(D,dict(hook=hook,fragua=fragua,benardos=benardos,varilla=varilla,desnudo=desnudo,medio=medio,aire=aire,pasta=pasta,hoy=hoy,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n); TM=wd("fragua","pegarlos")-.62
M.cortes+=[round(z*30) for z in(TM,f2("benardos")-.05,wd("medio","cordón")-.35,f2("pasta")-.05)]
if __name__=="__main__":
    fb=f2("benardos")-.05; g=lambda x:fb+(x-.6)/.85
    ev=[("impacto_grave",wd("hook","carbón")-.15,.6),("impacto_grave",f2("hook")-.02,.7)]+[("martillo_yunque",TM+q-.12,.75) for q in GO if TM+q-.12<T0["benardos"]-.1]+[("golpe_metal_seco",T0["benardos"]+.08,.6),("clic_contador",wd("benardos","electricidad")-.2,.7)]+[("arco_encendido_zap",g(q),.6) for q in(2.,2.5,3.1)]+[("clic_contador",wd("varilla","varilla")-.1,.7),("golpe_metal_seco",f2("varilla"),.5),("ding_acierto",wd("varilla","misma")-.1,.4),("golpe_metal_seco",T0["desnudo"]+.08,.6),("clic_contador",wd("desnudo","funde")-.2,.7),("impacto_grave",wd("medio","cordón")-.33,1.),("golpe_metal_seco",wd("medio","rompía")-.1,.7),("whoosh_metal",T0["aire"]+.05,.4),("golpe_metal_seco",wd("aire","poros")-.1,.5),("golpe_metal_seco",T0["pasta"]+.08,.6),("whoosh_metal",wd("pasta","mojó")-.1,.4),("ding_acierto",f2("pasta"),.4),("impacto_grave",T0["hoy"]+.05,.5)]+[("clic_contador",T0["cierre"]+.09*i,.4) for i in range(4)]+[("golpe_metal_seco",T0["cierre"]+.40+.09*i,.3) for i in range(3)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,T0["fragua"],.12),("arco_soldadura_loop",T0["benardos"],fb,.09),("arco_soldadura_loop",T0["varilla"],T0["desnudo"],.10),("arco_mig_irregular",T0["desnudo"],T0["medio"]+.8,.09),("arco_soldadura_loop",T0["aire"],T0["pasta"],.10),("arco_soldadura_loop",f2("pasta"),T0["cierre"],.09)])
