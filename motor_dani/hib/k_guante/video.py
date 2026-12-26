import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_guante"; MO=Clip("g_mojado"); SE=Clip("g_seco"); CHA=Clip("g_charco")
def rayo(c,pts,t,k=1.,w=1.):
    if k<=.02 or nz(t*13,3)<.22: return
    n=int(t*18); r=lambda i:((math.sin((n*57.3+i*13.7))*43758.5453)%1-.5)*2; P_=[]
    for i in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; L=math.hypot(x1-x0,y1-y0); m=max(2,int(L/55)); nx,ny=-(y1-y0)/max(L,1),(x1-x0)/max(L,1)
        for j in range(m): q=j/m; e=r(i*31+j)*26*w*(0 if j==0 and i==0 else 1); P_.append((x0+(x1-x0)*q+nx*e,y0+(y1-y0)*q+ny*e))
    P_.append(pts[-1]); P_=P_[:max(2,int(len(P_)*k)+1)]; p=skia.Path(); p.moveTo(*P_[0]); [p.lineTo(*q) for q in P_[1:]]
    c.drawPath(p,PT((60,150,255),.55,stroke=46*w,blur=22)); c.drawPath(p,PT((130,205,255),.95,stroke=15*w,blur=3)); c.drawPath(p,PT((255,255,255),1,stroke=7*w))
def a(t,P):
    im=MO.frame(clamp(.05+.95*t,0,3.95),zoom=1.03+.02*t)
    def ov(c): velo(c); T1(c,"¿LO HARÍAS?",t,330,140,YEL); pill(c,"SÍ O NO",W/2,1400,96,WHITE,DARK,pop(t,1.9))
    return im,ov
def b(t,P):
    q=cuando(P,"pinza")-.6; z=1.30+.02*t; ct=clamp(.3+.62*t,0,3.95); kw=dict(zoom=z,cx=.52,cy=.50); im=MO.frame(ct,**kw)
    def ov(c):
        if t>q: A=[MO.punto(ct,p,**kw)[:2] for p in((-2.7,-.45,-.42),(-1.6,-.55,-.22),(-.7,-1.0,.10),(.2,-1.0,.20),(.35,-.6,-1.1),(.45,-.4,-2.9))]; rayo(c,A,t,min(1,(t-q)/.35),.8)
        velo(c); T1(c,"EMPAPADO" if t<q else "SIGUE CON TENSIÓN",t if t<q else t-q,330,124,WHITE if t<q else RED); pill(c,"YA NO TE PROTEGE",W/2,1400,84,RED,WHITE,pop(t,cuando(P,"protege")-.35))
    return im,ov
def cc(t,P):
    q=cuando(P,"calambre")-.15; ct=clamp(.1+.85*t,0,3.95); kw=dict(zoom=1.04+.02*t); im=CHA.frame(ct,**kw)
    def ov(c):
        if t>q:
            for x,y in((-.95,-.6),(.95,-.9)): rayo(c,[CHA.punto(ct,p,**kw)[:2] for p in((x*.9,.2,5.6),(x*.95,.1,3.2),(x,-.2,1.5),(x,y-.5,.5),(x*1.3,y-1.6,.05))],t+x,min(1,(t-q)/.3),1.)
        velo(c); T1(c,"Y PISAS UN CHARCO" if t<q else "TE CRUZA ENTERO",t if t<q else t-q,330,116,WHITE if t<q else RED)
    return im,ov
def d(t,P):
    q=P["fr"][1]["t"]-.05; im=SE.frame(clamp(.05+.70*t,0,3.95),zoom=1.05+.015*t)
    def ov(c):
        velo(c); T1(c,"PONTE UNOS SECOS",t,330,116,GREEN); pill(c,"APAGA PRIMERO",W/2,1260,82,WHITE,DARK,pop(t,cuando(P,"apaga")+.05)); pill(c,"¿TE HA DADO CALAMBRE?",W/2,1400,78,YEL,DARK,pop(t,q))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",1.9,.7),("impacto_grave",T["b"]+cuando(Q["b"],"protege")-.35,.6),("arco_encendido_zap",T["b"]+cuando(Q["b"],"pinza")-.6,.55),("arco_encendido_zap",T["c"]+cuando(Q["c"],"calambre")-.15,.6),("impacto_grave",T["c"]+cuando(Q["c"],"calambre")-.1,.6),("ding_acierto",T["d"]+.05,.5),("clic_contador",T["d"]+cuando(Q["d"],"apaga")+.05,.7)],lambda T,Q:[("arco_mig_irregular",T["b"]+cuando(Q["b"],"pinza")-.5,T["c"],.10),("arco_mig_irregular",T["c"]+cuando(Q["c"],"calambre"),T["d"],.13)],113)
