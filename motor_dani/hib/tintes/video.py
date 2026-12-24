import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/tintes"; XT=Clip("x_tintes"); BG=desenfoque(XT.frame(1.85),.45); RO=(206,22,34); AZ=(36,104,206); BL=(232,234,238)
def paso(c,n,s,t,col=WHITE): badge(c,n,130,300,pop(t,-.15),66); z=min(110,780*110/F(110).measureText(s)); tx(c,s,225,300+z*.36,z,col,min(1,(t+.03)/.1),al="l")
def trapo(c,x,y,t,k=1.,man=None):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(5*math.sin(t*5)); p=skia.Path()
    for i in range(41):
        a=i/40*2*math.pi; r=150+16*math.sin(a*5+t*3)+9*math.sin(a*9); X,Y=r*1.25*math.cos(a),r*.8*math.sin(a); p.moveTo(X,Y) if i==0 else p.lineTo(X,Y)
    p.close(); c.save(); c.translate(6,14); c.drawPath(p,PT((0,0,0),.5,blur=10)); c.restore(); c.drawPath(p,PT((236,232,222))); [c.drawArc(skia.Rect(-130+30*i,-70+18*i,90+22*i,80),200,110,False,PT((188,182,168),1,stroke=7)) for i in range(3)]
    if man: c.drawOval(skia.Rect(-88,-50,96,58),PT(man,.8,blur=6))
    c.restore()
def hook(t,P):
    t2=P["fr"][1]["t"]-.05
    if t<t2: im=XT.frame(clamp(.0+.05*t,0,.13),zoom=1.12+.05*t,cx=.55,cy=.5)
    else: im=XT.frame(clamp(2.45+1.05*(t-t2),0,3.95),zoom=1.08+.03*(t-t2),cx=.5,cy=.5)
    def ov(c):
        tit(c,t,"¿VES LA GRIETA?","SALE CON 3 BOTES",108,112)
        if t<t2: x=XT.punto(.05,(lerp(-1.6,1.4,(t*.45)%1),-.05,.3),zoom=1.12+.05*t,cx=.55,cy=.5); anillo(c,*x,150,1,t); pill(c,"YO TAMPOCO" if 0 else "¿DÓNDE ESTÁ?",W/2,1390,88,DARK,WHITE,pop(t,.15))
        else: pill(c,"¡AHÍ!",W/2,1390,110,RED,WHITE,pop(t,t2+.45))
    return im,ov
def limpiar(t,P):
    im=XT.frame(.13*clamp(t/P["dur"]),zoom=1.15+.03*t,cx=.5,cy=.5)
    def ov(c): velo(c); paso(c,1,"LIMPIA LA PIEZA",t); trapo(c,540+300*math.sin(t*3.2),960+70*math.cos(t*6.4),t,pop(t,.05)*1.1); pill(c,"LA GRASA TAPA LA GRIETA",W/2,1390,66,ORANGE,DARK,pop(t,cuando(P,"grasa")-.1))
    return im,ov
def rojo(t,P):
    t2=P["fr"][1]["t"]-.05; tm=cuando(P,"esperas")-.1
    if t<t2: im=XT.frame(clamp(.12+.72*t,0,1.02),zoom=1.05+.02*t,cx=.5,cy=.5)
    else: im=BG
    def ov(c):
        paso(c,2,"EL ROJO",t,(255,90,80)) if t<t2 else paso(c,2,"SE CUELA DENTRO",t,(255,90,80))
        if t<t2:
            bote(c,lerp(330,860,ss(t,.1,1.3)),640,RO,"ROJO",pop(t,-.1)*.9,t,1.*(t<1.35),-65)
            if t>tm:
                k=pop(t,tm); c.save(); c.translate(540,1270); c.scale(k,k); c.drawCircle(0,0,150,PT((0,0,0),.5,blur=12)); c.drawCircle(0,0,142,PT(WHITE)); c.drawCircle(0,0,126,PT(DARK)); q=clamp((t-tm)/1.6); c.drawArc(skia.Rect(-108,-108,108,108),-90,360*q,True,PT(ORANGE)); ts(c,str(int(round(10*q))),0,36,130,WHITE); ts(c,"min",0,84,44,WHITE); c.restore()
        else:
            x=t-t2; pieza(c,60,820,1020,1260); h=ss(x,.2,1.3); p=skia.Path(); G=lambda y:20*math.sin(y*.021)+9*math.sin(y*.05)
            Y=[820+i*12 for i in range(30)]; w_=lambda y:lerp(30,3,(y-820)/350); p.moveTo(540+G(Y[0])-w_(Y[0]),Y[0]); [p.lineTo(540+G(y)-w_(y),y) for y in Y]; [p.lineTo(540+G(y)+w_(y),y) for y in reversed(Y)]; p.close(); c.drawPath(p,PT((8,10,16))); c.save(); c.clipRect(skia.Rect(0,800,W,822+360*h)); c.drawPath(p,PT(RO)); c.restore(); q=skia.Path(); q.moveTo(60,822); q.lineTo(60,776); [q.lineTo(60+48*i,772+7*math.sin(i*.9+t*4)) for i in range(21)]; q.lineTo(1020,822); q.close(); c.drawPath(q,PT(RO)); arrow(c,700,880,610,1080,(x-.3)/.5); ts(c,"GRIETA",735,900,60,WHITE,al="l")
    return im,ov
def trapoP(t,P):
    t2,t3=P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05
    if t<t2: im=XT.frame(clamp(1.08+.30*t,0,1.8),zoom=1.08+.02*t,cx=.5,cy=.5)
    else: im=BG
    def ov(c):
        paso(c,3,"QUITA EL ROJO",t)
        if t<t2: trapo(c,lerp(250,860,ss(t,.2,t2)),900+90*math.sin(t*6),t,1.15,RO); pill(c,"AQUÍ SE FALLA",W/2,1390,84,RED,WHITE,pop(t,cuando(P,"falla")-.1))
        elif t<t3: k=pop(t,t2); bote(c,820,760,AZ,"LIMPIA",k,t,1,0); trapo(c,370,560+30*math.sin(t*2)+40,t,k*1.1); stamp(c,1,540,1090,pop(t,t2+.45)); pill(c,"EN EL TRAPO",W/2,1320,96,GREEN,DARK,pop(t,cuando(P,"trapo")-.1))
        else: k=pop(t,t3); pieza(c,60,960,1020,1120); rr(c,530,960,552,1090,8,(8,10,16)); bote(c,820,760,AZ,"LIMPIA",k,t,1,-38); polvo(c,560,980,t,40,.9,.6,RO); stamp(c,0,250,720,pop(t,t3+.3)); pill(c,"DIRECTO, NO",W/2,1320,96,RED,WHITE,pop(t,t3+.35))
    return im,ov
def blanco(t,P):
    t2=P["fr"][1]["t"]-.05
    im=XT.frame(clamp(1.88+.45*t,0,2.52) if t<t2 else clamp(2.52+.55*(t-t2),0,3.95),zoom=1.05+.03*t,cx=.5,cy=.5)
    def ov(c):
        velo(c); paso(c,4,"EL BLANCO",t) if t<t2 else paso(c,4,"SALE LA GRIETA",t,(255,90,80))
        if t<t2: bote(c,lerp(330,860,ss(t,.1,1.5)),640,BL,"BLANCO",pop(t,-.1)*.9,t,1.*(t<1.6),-65)
        else: pill(c,"CHUPA EL ROJO",W/2,1390,88,RED,WHITE,pop(t,t2+.1))
    return im,ov
def limite(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        if t<t2:
            cab(c,"¿DÓNDE SIRVE?",t,320,120,YEL)
            for i,(s,p) in enumerate((("ACERO","acero"),("INOX","inox"),("ALUMINIO","aluminio"))):
                k=pop(t,cuando(P,p)-.12); y=600+250*i
                if tarj(c,120,y-100,960,y+100,k): stamp(c,1,250,y,.86); ts(c,s,390,y+36,104,DARK,al="l",mx=520); c.restore()
        else:
            cab(c,"SOLO LO QUE SALE ARRIBA",t,320,104,YEL); pieza(c,60,700,1020,1180); p=skia.Path(); p.moveTo(282,700); p.lineTo(312,820); p.lineTo(298,900); p.lineTo(322,980); p.lineTo(332,890); p.lineTo(330,800); p.lineTo(320,700); p.close(); c.drawPath(p,PT(RO)); c.drawOval(skia.Rect(690,890,860,990),PT((8,10,16))); stamp(c,1,300,1290,pop(t,t2+.25)); stamp(c,0,775,1290,pop(t,cuando(P,"salen")-.1)); ts(c,"ABIERTA",300,660,60,WHITE); ts(c,"POR DENTRO",775,660,60,WHITE)
    return BG,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"LÍQUIDOS PENETRANTES",t,300,96,YEL); [fila(c,i+1,350+140*i,136,a,b,eo((t-.1-.08*i)/.25),False,t) for i,(a,b) in enumerate((("LIMPIA","sin grasa"),("ROJO","unos 10 min"),("TRAPO","nunca directo"),("BLANCO","y espera")))]; tx(c,"los tiempos exactos, en el bote",W/2,975,46,(205,214,232),eo((t-.8)/.3)); pie(c,t,P,"¿LO HAS PROBADO?",t2,t3,y=1270)
    return oscuro(XT.frame(clamp(2.8+.2*t,0,3.95),zoom=1.08+.012*t,cx=.5,cy=.5),.42),ov
M=Montaje(D,dict(hook=hook,limpiar=limpiar,rojo=rojo,trapo=trapoP,blanco=blanco,limite=limite,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round(z*30) for z in(f2("hook")-.05,f2("rojo")-.05,f2("trapo")-.05,f2("trapo",2)-.05,f2("limite")-.05)]
if __name__=="__main__":
    ev=[("impacto_grave",f2("hook")+.4,.8),("clic_contador",w("limpiar","grasa")-.1,.6),("clic_contador",w("rojo","esperas")-.1,.8),("golpe_metal_seco",w("trapo","falla")-.1,.7),("ding_acierto",f2("trapo")+.4,.45),("golpe_metal_seco",f2("trapo",2)+.25,.8),("impacto_grave",f2("blanco")+.1,.6)]+[("ding_acierto",w("limite",p)-.1,.3) for p in("acero","inox","aluminio")]+[("golpe_metal_seco",w("limite","salen")-.1,.6)]+[("clic_contador",T0["cierre"]+.1+.08*i,.45) for i in range(4)]
    g=[("gas_siseo_loop",T0["rojo"]+.05,T0["rojo"]+1.35,.35),("gas_siseo_loop",f2("trapo"),T0["trapo"]+Q["trapo"]["dur"],.12),("gas_siseo_loop",T0["blanco"]+.05,T0["blanco"]+1.6,.35)]; cli(M,Q,T0,D,ev,g)
