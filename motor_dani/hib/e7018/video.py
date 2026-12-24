import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/e7018"; ES=Clip("e_escoria"); GR=Clip("d_grieta"); CO=Clip("e_corto"); BG=desenfoque(CO.frame(1.5),.42)
def gota(c,x,y,r,a=1.): 
    p=skia.Path(); p.moveTo(x,y-r*1.7); p.cubicTo(x+r*.5,y-r*.8,x+r,y-r*.2,x+r,y+r*.2); p.arcTo(skia.Rect(x-r,y-r*.8,x+r,y+r*1.2),0,180,False); p.cubicTo(x-r,y-r*.2,x-r*.5,y-r*.8,x,y-r*1.7); c.drawPath(p,PT((8,30,60),a*.8,stroke=7)); c.drawPath(p,PT((90,190,255),a)); c.drawCircle(x-r*.35,y+r*.2,r*.22,PT(WHITE,a*.9))
def vari(c,y,r,h=0.,x0=90,x1=990):
    g=lambda a,b:skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y-r),skia.Point(0,y+r)],[skia.Color(*map(int,a)),skia.Color(*map(int,b))])); rr(c,x0,y-r+14,x1,y+r+16,12,(0,0,0),.5); c.drawRect(skia.Rect(x0,y-r*.5,x1,y+r*.5),g((222,226,234),(110,116,130))); p=skia.Path(); p.addRoundRect(skia.Rect(x0+190,y-r,x1-14,y+r),12,12); c.drawPath(p,g((200-70*h,204-50*h,206-10*h),(120-40*h,124-26*h,128-6*h))); ts(c,"E7018",(x0+x1)/2+90,y+r*.34,r*.9,(40,44,56),a=.75)
def hook(t,P):
    t2=P["fr"][1]["t"]+.25
    if t<t2: im=ES.frame(clamp(2.55+.7*t,0,ES.dur-.05),zoom=1.10+.02*t,cx=.5,cy=.6)
    else: x=t-t2; im=GR.frame(clamp(.80+1.0*x,0,GR.dur-.05),zoom=1.12+.03*x,cx=.5,cy=.55)
    def ov(c): tit(c,t,"QUEDÓ PERFECTO","Y SE RAJÓ SOLO",104,118); pill(c,"DÍA 1",W/2,1390,88,GREEN,DARK,pop(t,.12)) if t<t2 else pill(c,"DÍAS DESPUÉS",W/2,1390,88,RED,WHITE,pop(t,t2))
    return im,ov
def promesa(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c): velo(c); cab(c,"A VECES NO ES",t); cab(c,"TU MANO",t,430,130,YEL); (sticker(c,"confusion",t,540,1330,1.05) if t<t2 else (gota(c,W/2,960,190*pop(t,t2)+6*math.sin(t*5)),pill(c,"ES LA HUMEDAD",W/2,1360,92,CY,DARK,pop(t,t2+.1))))
    return oscuro(CO.frame(clamp(.3+.6*t,0,3.95),zoom=1.1+.02*t),.6),ov
def causa(t,P):
    t2,t3=P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05
    if t<t2: im=BG
    elif t<t3: x=t-t2; im=CO.frame(clamp(.6+.6*x,0,3.95),zoom=1.18+.02*x,cx=.5,cy=.6)
    else: x=t-t3; im=GR.frame(clamp(.75+.75*x,0,GR.dur-.05),zoom=1.25+.03*x,cx=.5,cy=.52)
    def ov(c):
        if t<t2:
            cab(c,"ABSORBE AGUA DEL AIRE",t); vari(c,900,92,ss(t,.6,t2))
            for i in range(16):
                h=lambda q:(math.sin(i*51.7+q*37.3)*43758.5453)%1; u=(t*.42+h(1))%1; up=i%2; X=330+600*h(2)+30*math.sin(t+i); Y=lerp(520 if up else 1300,820 if up else 990,u*u); gota(c,X,Y,22+16*h(3),min(1,u*5)*(1-ss(u,.85,1)))
            pill(c,"HUMEDAD",W/2,1390,80,CY,DARK,pop(t,.3))
        elif t<t3:
            velo(c); cab(c,"AGUA + ARCO = HIDRÓGENO",t)
            a=CO.arco(clamp(.6+.6*(t-t2),0,3.95),zoom=1.18+.02*(t-t2),cx=.5,cy=.6) or (540,1000)
            for i in range(14):
                h=lambda q:(math.sin(i*61.7+q*37.3)*43758.5453)%1; u=((t-t2)*.55+i*.273)%1; X=a[0]+((i*.618)%1-.5)*560*u-40; Y=a[1]+20+(150+130*((i*.37)%1))*u; al=math.sin(math.pi*u); c.drawCircle(X,Y,30,PT((6,9,18),al*.8)); c.drawCircle(X,Y,25,PT(CY,al)); ts(c,"H",X,Y+13,36,DARK,a=al)
            pill(c,"SE METE EN EL ACERO",W/2,1400,70,DARK,WHITE,pop(t,cuando(P,"mete")-.1))
        else: velo(c); cab(c,"EMPUJA POR DENTRO",t); pill(c,"Y LO ABRE",W/2,1390,96,RED,WHITE,pop(t,cuando(P,"abre")-.25))
    return im,ov
def ojo(t,P):
    def ov(c):
        cab(c,"¿CUÁL ESTÁ HÚMEDO?",t,320,104,YEL); vari(c,680,84); vari(c,1000,84); k=pop(t,cuando(P,"parece")-.1); pill(c,"NO SE NOTA",W/2,1300,96,RED,WHITE,k)
        if t<cuando(P,"parece")-.1: [tx(c,"?",W/2+(i-1)*230,1330,170,WHITE,pop(t,.2+.15*i)) for i in range(3)]
    return BG,ov
R=(("CAJA SELLADA","tal cual"),("CAJA ABIERTA","estufa 120 °C"),("FUERA","4 horas máx."),("TE PASAS","secar 1 vez"),("SE MOJA","a la basura"))
def reglas(t,P):
    q=[f["t"]-.05 for f in P["fr"]]; act=sum(t>=x for x in q)-1
    def ov(c): cab(c,"CÓMO GUARDAR EL 7018",t,300,92,YEL); [fila(c,i+1,400+208*i,200,a,b,eo((t-q[i])/.3),i==act,t) for i,(a,b) in enumerate(R)]
    x=t/P["dur"]; return oscuro(ES.frame(clamp(.2+3.5*x,0,ES.dur-.05),zoom=1.12+.10*x,cx=.5,cy=.6),.42),ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"7018: CÓMO GUARDARLO",t,300,88,YEL); [fila(c,i+1,350+128*i,124,a,b,eo((t-.1-.08*i)/.25),False,t) for i,(a,b) in enumerate(R)]; tx(c,"Código AWS D1.1 · manda tu fabricante",W/2,1055,42,(205,214,232),eo((t-.8)/.3)); pie(c,t,P,"¿DÓNDE LOS GUARDAS?",t2,t3,y=1310)
    return oscuro(CO.frame(clamp(.3+.45*t,0,3.95),zoom=1.05+.012*t),.4),ov
M=Montaje(D,dict(hook=hook,promesa=promesa,causa=causa,ojo=ojo,reglas=reglas,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round(z*30) for z in(f2("hook")+.25,f2("causa")-.05,f2("causa",2)-.05)]
if __name__=="__main__":
    ev=[("ding_acierto",.12,.35),("golpe_metal_seco",f2("hook")+.40,.9),("golpe_metal_seco",f2("hook")+1.05,.8),("impacto_grave",f2("promesa"),.6),("golpe_metal_seco",f2("causa",2)+.2,.7),("impacto_grave",w("causa","abre")-.2,.6),("impacto_grave",w("ojo","parece")-.1,.5)]+[("clic_contador",f2("reglas",i),.7) for i in range(4)]+[("impacto_grave",f2("reglas",4),.5)]+[("clic_contador",T0["cierre"]+.1+.08*i,.4) for i in range(5)]
    g=[("arco_soldadura_loop",T0["promesa"],f2("promesa"),.12),("arco_soldadura_loop",f2("causa"),f2("causa",2),.18)]; cli(M,Q,T0,D,ev,g)
