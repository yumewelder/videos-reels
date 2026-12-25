import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/careta"
A1=Clip("e_corto"); A2=Clip("t_aporte"); BG=desenfoque(A1.frame(1.5),.40); VX0,VY0,VX1,VY1=60,540,1020,1230
def _marco():
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(0); c.saveLayer(); c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(540,880),1150,[skia.Color(34,38,50),skia.Color(7,9,15)])))
    for i in range(9): c.drawRoundRect(skia.Rect(VX0-34-i*52,VY0-34-i*46,VX1+34+i*52,VY1+34+i*46),70+i*14,70+i*14,PT((90,100,124),.16-.012*i,stroke=3))
    rr(c,VX0-34,VY0-34,VX1+34,VY1+34,58,(16,18,26)); rr(c,VX0-34,VY0-34,VX1+34,VY1+34,58,(96,104,124),.8,4); c.drawRoundRect(skia.Rect(VX0,VY0,VX1,VY1),34,34,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)); c.restore(); return s.makeImageSnapshot()
MK=_marco()
def visor(im,n):
    """lo que se ve con el número n"""
    g=np.interp(n,[7.5,8,9,10,11,12,13,14],[3.6,3.0,1.75,1.05,.62,.34,.17,.09]); s=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA); o=cv2.merge([cv2.convertScaleAbs(q,alpha=g*a) for q,a in zip(cv2.split(im),(.72,1.06,.62))])
    if g>1.1: b=cv2.GaussianBlur(cv2.convertScaleAbs(s,alpha=g*.9,beta=-60*g),(0,0),38); o=cv2.add(o,cv2.convertScaleAbs(cv2.resize(b,(W,H)),alpha=min(1.,(g-1)*.55)))
    return o
def cas(c): c.drawImage(MK,0,0)
def num(c,n,k,col=WHITE,y=395):
    if k>.02: c.save(); c.translate(W/2,y); c.scale(k,k); tx(c,"Nº %d"%round(n),0,0,200,col); c.restore()
ARCO=lambda t,k=1.:A1.frame(clamp(.2+.7*t,0,3.95),zoom=1.25+.02*t,cx=.52,cy=.60)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; n=8 if t<t2 else 13; im=visor(ARCO(t),n)
    def ov(c): cas(c); num(c,n,.88+.12*back((t+.1)/.25) if t<t2 else pop(t,t2-.05),YEL); pill(c,"TE CIEGA" if t<t2 else "NO VES NADA",W/2,1385,84,RED,WHITE,pop(t,.9 if t<t2 else t2+.55))
    return im,ov
def que(t,P):
    n=lerp(13,10,ss(t,.3,1.5)); im=visor(ARCO(t+3.),n)
    def ov(c): cas(c); num(c,n,1,YEL); pill(c,"EL MISMO ARCO",W/2,1385,80,WHITE,DARK,pop(t,.15))
    return im,ov
def mal(t,P):
    t2=P["fr"][1]["t"]-.05; n=8.4 if t<t2 else 13; im=visor(A2.frame(clamp(.3+.6*(t if t<t2 else t-t2),0,3.95),zoom=1.12,cx=.5,cy=.66),n)
    def ov(c): cas(c); cab(c,"TE QUEDAS CORTO" if t<t2 else "TE PASAS",t+1 if t<t2 else t-t2+1,400,112 if t<t2 else 150,YEL); pill(c,"VISTA CANSADA",W/2,1385,82,RED,WHITE,pop(t,cuando(P,"vista")-.3)) if t<t2 else pill(c,"SUELDAS A CIEGAS",W/2,1385,82,RED,WHITE,pop(t,cuando(P,"sueldas")-.15))
    return im,ov
def regla(t,P):
    def ov(c): cab(c,"MIRA TUS AMPERIOS",t+1,360,104,YEL); dial(c,W/2,880,.25+.45*ss(t,.4,1.9),t,pop(t,.02),300); 
    return BG,ov
RE=((9,"60 a 100 A"),(10,"100 a 150 A"),(11,"150 a 200 A")); RT=((9,"30 a 70 A"),(10,"70 a 125 A"),(11,"125 a 200 A"))
def lis(R,tit_,of,clip):
    def f(t,P):
        q=[P["fr"][i+of]["t"]-.05 for i in range(3)]; act=sum(t>=x for x in q)-1; im=visor(clip.frame(clamp(.3+.35*t,0,3.95),zoom=1.1),12.)
        def ov(c):
            velo(c,0,H,150); cab(c,tit_,t+1,390,170,YEL); 
            for i,(n,a) in enumerate(R):
                k=eo((t-q[i])/.3)
                if k<=.01: continue
                y=520+262*i; c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+10,1030,y+236,36,(0,0,0),.45); rr(c,50,y,1030,y+226,36,(255,236,200) if i==act else (240,243,249)); i==act and rr(c,50,y,1030,y+226,36,ORANGE,1,10); c.drawCircle(185,y+113,88,PT(ORANGE)); ts(c,str(n),185,y+154,118,DARK,mx=140); ts(c,a,310,y+145,92,DARK,al="l",mx=680); c.restore()
        return im,ov
    return f
def truco(t,P):
    t2=P["fr"][1]["t"]-.05; n=lerp(13,10,ss(t,.9,3.2)); im=visor(A2.frame(clamp(.2+.7*t,0,3.95),zoom=1.12,cx=.5,cy=.66),n)
    def ov(c): cas(c); num(c,n,1,GREEN if n<10.5 else YEL); pill(c,"EMPIEZA OSCURO Y BAJA" if t<t2 else "NUNCA MENOS QUE LA TABLA",W/2,1385,70,GREEN if t<t2 else RED,DARK if t<t2 else WHITE,pop(t,.2 if t<t2 else t2))
    return im,ov
def ojo(t,P):
    def ov(c):
        cab(c,"¿VES MANCHAS DE LUZ?",t+1,360,94,YEL); sticker(c,"mareado",t,540,1310,1.10); [c.drawCircle(540+380*math.sin(i*2.4+t*.5),760+250*math.cos(i*1.7+t*.4),46+16*math.sin(i*3+t*3),PT(((190,255,120),(255,170,240),(150,220,255))[i%3],.55,blur=9)) for i in range(7)]; pill(c,"SUBE UN NÚMERO",W/2,1400,90,GREEN,DARK,pop(t,cuando(P,"sube")-.12))
    return BG,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"¿QUÉ NÚMERO PONGO?",t+1,290,96,YEL); tabla(c,t+.3,345,("CRISTAL","ELECTRODO (A)","TIG (A)"),[("9","60–100","30–70"),("10","100–150","70–125"),("11","150–200","125–200"),("12","200–300","200–300")],(190,505,835),dt=.07,h=132); tx(c,"Orientativo, según la norma EN 169",W/2,1085,40,(205,214,232),eo((t-.7)/.3)); pie(c,t,P,"¿QUÉ NÚMERO LLEVAS TÚ?",t2,t3,y=1310)
    return oscuro(visor(ARCO(t*.4),11),.45),ov
M=Montaje(D,dict(hook=hook,que=que,mal=mal,regla=regla,elec=lis(RE,"ELECTRODO",0,A1),tig=lis(RT,"TIG",1,A2),truco=truco,ojo=ojo,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2(i)-.05)*30) for i in("hook","mal")]
if __name__=="__main__":
    ev=[("arco_encendido_zap",.05,.5),("impacto_grave",.9,.6),("impacto_grave",f2("hook")+.5,.7),("clic_contador",T0["que"]+.6,.6),("clic_contador",T0["que"]+1.1,.6),("golpe_metal_seco",wd("mal","vista")-.2,.5),("golpe_metal_seco",wd("mal","sueldas")-.1,.6)]+[("clic_contador",f2("elec",i),.8) for i in range(3)]+[("clic_contador",f2("tig",i),.8) for i in(1,2,3)]+[("clic_contador",T0["truco"]+q,.5) for q in(1.4,2.05,2.7)]+[("golpe_metal_seco",f2("truco"),.5),("ding_acierto",wd("ojo","sube")-.1,.45)]+[("clic_contador",T0["cierre"]+.07*i,.4) for i in range(5)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,T0["regla"],.12),("arco_soldadura_loop",T0["truco"],T0["ojo"],.10)])
