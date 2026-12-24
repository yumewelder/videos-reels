import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_trapo"; TR=Clip("s_trapo"); RA=Clip("r_radial")
def a(t,P):
    im=TR.frame(clamp(.42+.25*t,0,3.95),zoom=1.12+.03*t,cx=.5,cy=.66)
    def ov(c): velo(c); T1(c,"UNA SOLA CHISPA",t,340,118,YEL)
    return im,ov
def b(t,P):
    im=TR.frame(clamp(1.25+.24*t,0,3.95),zoom=1.38+.03*t,cx=.5,cy=.66); t2=P["fr"][1]["t"]
    def ov(c): velo(c); T1(c,"NO VES LLAMA",t,340,128); pill(c,"SE COME POR EL BORDE",W/2,1400,78,ORANGE,DARK,pop(t,t2+.2))
    return im,ov
def cc(t,P):
    im=TR.frame(clamp(2.3+.54*t,0,3.95),zoom=1.12+.02*t,cx=.5,cy=.6)
    def ov(c): velo(c); T1(c,"YA TE HAS IDO…",t,340,120); slam(c,"Y ARDE",t,cuando(P,"arde")-.1,1400,RED,190)
    return im,ov
def reloj(c,x,y,r,u,k):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,8,r+10,PT((0,0,0),.5,blur=14)); c.drawCircle(0,0,r,PT(WHITE)); p=skia.Path(); p.moveTo(0,0); p.arcTo(skia.Rect(-r+18,-r+18,r-18,r-18),-90,max(1,180*u),False); p.close(); c.drawPath(p,PT(ORANGE)); [c.drawLine(math.cos(q*math.pi/6)*(r-34),math.sin(q*math.pi/6)*(r-34),math.cos(q*math.pi/6)*(r-14),math.sin(q*math.pi/6)*(r-14),PT(DARK,1,stroke=9)) for q in range(12)]; g=-math.pi/2+math.pi*u; c.drawLine(0,0,math.cos(g)*(r-46),math.sin(g)*(r-46),PT(DARK,1,stroke=15)); c.drawCircle(0,0,17,PT(DARK)); c.restore()
def d(t,P):
    im=RA.frame(clamp(.15+.62*t,0,3.95),zoom=1.08+.02*t); t1=cuando(P,"vigilando")-.35; t2=P["fr"][1]["t"]-.05; im=oscuro(im,lerp(1,.55,ss(t,t1,t1+.3)))
    def ov(c):
        velo(c); T1(c,"APARTA LO QUE ARDA" if t<t1 else "VIGILA MEDIA HORA",t if t<t1 else t-t1,340,112,YEL); reloj(c,W/2,900,210,eo((t-t1-.25)/1.3),pop(t,t1)); pill(c,"¿TÚ LO HACES?",W/2,1390,96,YEL,DARK,pop(t,t2))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("impacto_grave",T["c"]+cuando(Q["c"],"arde")-.1,.9),("clic_contador",T["d"]+cuando(Q["d"],"vigilando")-.35,.7),("ding_acierto",T["d"]+cuando(Q["d"],"vigilando")+1.1,.4)],lambda T,Q:[("chispas",0,T["b"],.35),("gas_siseo_loop",T["b"],T["c"],.12),("radial_corte",T["d"],T["d"]+cuando(Q["d"],"vigilando")-.3,.14)],96)
