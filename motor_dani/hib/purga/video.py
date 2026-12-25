import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/purga"
UA=Clip("u_azucar"); UD=Clip("u_dentro"); UF=Clip("u_final"); UP=Clip("u_peinado"); BG=desenfoque(UF.frame(1.),.42)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; x=t-t2; im=UF.frame(clamp(.2+.8*t,0,3.95),zoom=1.05+.02*t) if t<t2 else UA.frame(clamp(2.1+.55*x,0,3.95),zoom=1.12+.10*eo(x/1.5),cx=.72,cy=.36)
    def ov(c):
        velo(c); cab(c,"POR FUERA, PERFECTO" if t<t2 else "Y POR DENTRO…",t+1 if t<t2 else x+1,340,104 if t<t2 else 130,WHITE if t<t2 else YEL)
        if t<t2: stamp(c,1,W/2,1360,pop(t,.3)*1.1)
        else: pill(c,"ASÍ",W/2,1395,120,RED,WHITE,pop(x,.45))
    return im,ov
def que(t,P):
    im=UA.frame(clamp(.5+.55*t,0,3.95),zoom=1.30+.02*t,cx=.68,cy=.55)
    def ov(c): velo(c); cab(c,"COSTRA NEGRA",t+1,340,132); pill(c,"METAL CALIENTE + AIRE",W/2,1395,74,RED,WHITE,pop(t,cuando(P,"caliente")-.12))
    return im,ov
def porque(t,P):
    t2=P["fr"][1]["t"]-.05; im=UP.frame(clamp(.3+.75*t,0,3.95),zoom=1.04+.02*t) if t<t2 else UA.frame(clamp(.2+.7*(t-t2),0,3.95),zoom=1.05+.02*t)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"LA ANTORCHA PROTEGE",t+1,310,96); cab(c,"SOLO POR FUERA",t+1,425,112,YEL)
        else: cab(c,"POR DETRÁS",t-t2+1,310,130); cab(c,"NO HAY GAS",t-t2+1,440,130,RED)
    return im,ov
def riesgo(t,P):
    t2=P["fr"][1]["t"]-.05; im=UA.frame(clamp(2.5+.22*t,0,3.95),zoom=1.38+.03*t,cx=.55,cy=.25)
    def ov(c): velo(c); cab(c,"Y NO ES SOLO FEO",t+1,340,112,YEL); pill(c,"AHÍ SE PEGA LA SUCIEDAD",W/2,1265,70,ORANGE,DARK,pop(t,cuando(P,"suciedad")-.5)); pill(c,"Y SE OXIDA",W/2,1395,88,RED,WHITE,pop(t,cuando(P,"oxida")-.12))
    return im,ov
def tubo2(c,t,q,xy=880,sal=1.):
    """tubo cortado a lo largo que se llena de argón"""
    x0,x1,h=120,960,190; y=xy; rr(c,x0-10,y-h-44,x1+10,y+h+60,20,(0,0,0),.4); c.drawRect(skia.Rect(x0,y-h,x1,y+h),PT((22,28,46)))
    c.save(); c.clipRect(skia.Rect(x0,y-h,x1,y+h)); lv=x0+(x1-x0)*q; c.drawRect(skia.Rect(x0,y-h,lv,y+h),PT((60,150,220),.45)); c.drawRect(skia.Rect(lv-70,y-h,lv+40,y+h),PT((110,205,255),.35,blur=30))
    for i in range(70):
        h_=lambda n:(math.sin(i*91.7+n*37.3)*43758.5453)%1; u=(t*(.25+.3*h_(1))+h_(2))%1; X=x0+(x1-x0)*u; Y=y-h+2*h*h_(3)+14*math.sin(t*3+i); a=X<lv
        if a: c.drawCircle(X,Y,8,PT((190,235,255),.8))
        elif i%2: c.drawCircle(X,Y,20,PT(RED,.8)); ts(c,"O₂",X,Y+9,22,WHITE)
    c.restore()
    for yy in(y-h-34,y+h): p=skia.Path(); p.addRect(skia.Rect(x0,yy,x1,yy+34)); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,yy),skia.Point(0,yy+34)],[skia.Color(222,226,234),skia.Color(120,128,146)])))
    [rr(c,x-26,y-h-34,x+26,y+h+34,10,ORANGE) for x in(x0,x1)]; c.drawCircle(x1,y-h+44,15,PT((10,14,26))); rr(c,x0-110,y+70,x0-10,y+106,10,(40,120,226))
    if q>.55: [c.drawCircle(x1+30+80*((t*1.2+i/6)%1),y-h+44-60*((t*1.2+i/6)%1),9,PT(RED,.8*(1-((t*1.2+i/6)%1)))) for i in range(6)]
def sol(t,P):
    t2=P["fr"][1]["t"]-.05; q=ss(t,.6,5.2)*.96
    def ov(c): cab(c,"LLÉNALO DE ARGÓN",t+1,340,110,GREEN); tubo2(c,t,q); pill(c,"ARGÓN",240,1210,54,CY,DARK,pop(t,.5)); pill(c,"TAPAS",W/2,530,66,ORANGE,DARK,pop(t,cuando(P,"tapas")-.1)); pill(c,"AGUJERO DE SALIDA",745,1330,56,WHITE,DARK,pop(t,cuando(P,"agujerito")-.12)); k=pop(t,cuando(P,"agujerito")); k>.1 and arrow(c,900,1285,955,765,(t-cuando(P,"agujerito"))/.35,WHITE)
    return BG,ov
def trucos(t,P):
    t2=P["fr"][1]["t"]-.05; q=min(1,.72+.10*t)
    def ov(c):
        cab(c,"ANTES DE ENCENDER" if t<t2 else "POCO CAUDAL",t+1 if t<t2 else t-t2+1,340,108 if t<t2 else 130,YEL); tubo2(c,t if t<t2 else t*1.5,q); pill(c,"ESPERA A QUE SALGA EL AIRE",W/2,1330,64,GREEN,DARK,pop(t,.5)) if t<t2 else pill(c,"SI ENTRA FUERTE, EMPUJA EL BAÑO",W/2,1330,56,RED,WHITE,pop(t,cuando(P,"fuerte")-.4))
    return BG,ov
def bien(t,P):
    im=UD.frame(clamp(2.35+.55*t,0,3.95),zoom=1.32+.03*t,cx=.70,cy=.30)
    def ov(c): velo(c); cab(c,"Y QUEDA ASÍ",t+1,340,150,GREEN); stamp(c,1,W/2,1370,pop(t,.35)*1.15)
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"PURGA EN 4 PASOS",t+1,300,112,YEL); [fila(c,i+1,370+160*i,150,a,b,eo((t-.05-.07*i)/.25),False,t,(20,110,60)) for i,(a,b) in enumerate((("TAPA","los dos lados"),("LLENA","argón flojito"),("ESPERA","que salga el aire"),("SUELDA","sin quitar el gas")))]
        pill(c,"GUÁRDALO",250,1120,62,YEL,DARK,pop(t,.5)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"¿MIRAS POR DENTRO?",390,1250,52,DARK,WHITE,pop(t,t2+.1)); sticker(c,"asentir",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1); abanico(c,t,t3,0)
    return oscuro(UD.frame(clamp(2.2+.2*t,0,3.95)),.4),ov
M=Montaje(D,dict(hook=hook,que=que,porque=porque,riesgo=riesgo,sol=sol,trucos=trucos,bien=bien,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2(i)-.05)*30) for i in("hook","porque")]
if __name__=="__main__":
    ev=[("ding_acierto",.3,.45),("impacto_grave",f2("hook")+.4,.9),("golpe_metal_seco",wd("que","caliente")-.1,.55),("impacto_grave",f2("porque"),.5),("golpe_metal_seco",wd("riesgo","suciedad")-.4,.5),("golpe_metal_seco",wd("riesgo","oxida")-.1,.6),("clic_contador",wd("sol","tapas")-.1,.7),("clic_contador",wd("sol","agujerito")-.1,.7),("clic_contador",T0["trucos"]+.5,.6),("golpe_metal_seco",wd("trucos","fuerte")-.35,.55),("ding_acierto",T0["bien"]+.3,.6)]+[("clic_contador",T0["cierre"]+.05+.07*i,.4) for i in range(4)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",T0["que"],T0["riesgo"],.09),("gas_siseo_loop",T0["sol"]+.4,T0["bien"],.14)])
