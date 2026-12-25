import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/feo3"; CI=Clip("v_cinco"); K={k:Clip("v_"+k) for k in("poros","crater","lado","esc","grieta")}; BU=Clip("e_escoria"); RAD=Clip("r_radial"); BG=desenfoque(CI.frame(2.),.55)
YP5=[6.2-3.1*i for i in range(5)]
SH,YH=.86,330
class _S:
    def punto(s,*a,**k): x,y=CI.punto(*a,**k); return 540+(x-540)*SH,YH+(y-YH)*SH
CS_=_S()
def nums(c,ct,kw,t,act=None,t0=.0,d=.0):
    for i,y in enumerate(YP5):
        a=CS_.punto(ct,(-2.6,y,-1.5),**kw); k=pop(t,t0+d*i) if d else 1.
        badge(c,i+1,a[0]-85,a[1],k*(1.18+.06*math.sin(t*8) if act==i else .95),58)
def hook(t,P):
    t2=P["fr"][1]["t"]-.1; ct=clamp(.1+.85*t,0,3.95); kw=dict(zoom=1.06,cx=.5,cy=.5); im=cv2.warpAffine(CI.frame(ct,**kw),np.float32([[SH,0,540*(1-SH)],[0,SH,YH*(1-SH)]]),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)
    def ov(c):
        velo(c,1920,1580,255); velo(c,1920,1580,255)
        tit(c,t,"¿TU CORDÓN SALE ASÍ?","BUSCA TU NÚMERO",88,116); act=int((t-t2)/.38) if t>t2 else None; nums(c,ct,kw,t+.3,act if act is not None and act<5 else None)
        if act is not None and act<5: a=CS_.punto(ct,(0,YP5[act],-1.5),**kw); w=200; c.drawRoundRect(skia.Rect(a[0]-w,a[1]-62,a[0]+w,a[1]+62),30,30,PT((6,9,18),.8,stroke=18)); c.drawRoundRect(skia.Rect(a[0]-w,a[1]-62,a[0]+w,a[1]+62),30,30,PT(YEL,1,stroke=10))
    return im,ov
def fallo(n,clip,nom,causa,sol,t0c,vel,pt,fix,z=1.08):
    """tres pasos: se ve, por qué, cómo se arregla"""
    def f(t,P):
        a,b=P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05
        if t<b: ct=clamp(t0c+vel*t,0,3.95); kw=dict(zoom=z+.02*t,cx=.5,cy=.55); im=clip.frame(ct,**kw)
        else: im=fix(t-b)
        def ov(c):
            velo(c,0,620,235); badge(c,n,125,300,pop(t,-.18),74); zz=min(112,780*112/F(112).measureText(nom)); tx(c,nom,225,300+zz*.36,zz,WHITE,1,al="l")
            if t<b and pt: 
                p=clip.punto(ct,pt,**kw)
                if .35<t: anillo(c,p[0],p[1],pt[3] if len(pt)>3 else 130,pop(t,.35),t,RED)
            if a<t<b:
                for i,(s,w_) in enumerate(causa): pill(c,s,W/2,1395-118*(len(causa)-1-i),70 if len(causa)>1 else 84,RED,WHITE,pop(t,cuando(P,w_)-.12))
            if t>=b:
                for i,(s,w_) in enumerate(sol): pill(c,s,W/2,1395-128*(len(sol)-1-i),76,GREEN,DARK,pop(t,cuando(P,w_,1 if w_=="electrodo" and n==3 else 0)-.12))
        return im,ov
    return f
def fbien(x): return BU.frame(clamp(2.5+.6*x,0,BU.dur-.05),zoom=1.12+.03*x,cx=.5,cy=.6)
def fesc(x): return BU.frame(clamp(.65+.75*x,0,BU.dur-.05),zoom=1.08+.02*x,cx=.5,cy=.6)
def frad(x): return RAD.frame(clamp(.3+1.0*x,0,RAD.dur-.05),zoom=1.05+.02*x)
CR=K["crater"]; CB=Clip("e_corto"); PE=Clip("p_pasadas")
def fcor(x): return CB.frame(clamp(.4+.8*x,0,3.95),zoom=1.10+.02*x,cx=.5,cy=.6)
def fvuel(x): return CB.frame(clamp(1.9-1.0*x if x<.8 else 1.1+.7*(x-.8),0,3.95),zoom=1.22+.02*x,cx=.5,cy=.62)
def frec(x): return CB.frame(clamp(1.2+.7*x,0,3.95),espejo=True,zoom=1.16+.02*x,cx=.5,cy=.6)
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; R=(("AGUJERITOS","seco y limpio"),("FINAL HUNDIDO","rellena al final"),("A UN LADO","ponlo recto"),("MANCHAS","pica y cepilla"),("RAJA","quita y repite"))
    def ov(c):
        cab(c,"¿CUÁL ES EL TUYO?",t+1,300,104,YEL); [fila(c,i+1,350+128*i,124,a,b,eo((t-.05-.07*i)/.25),False,t) for i,(a,b) in enumerate(R)]
        pill(c,"COMENTA TU NÚMERO",350,1130,54,YEL,DARK,pop(t,.55)*(1+.03*math.sin(t*6)))
        if t>t2: pill(c,"MÁNDASELO",300,1262,62,ORANGE,DARK,pop(t,t2+.1))
        if t>t3: pill(c,"Chuleta gratis en mi perfil",380,1392,46,DARK,WHITE,pop(t,t3+.1))
        sticker(c,"pensar" if t<t2 else "senalar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1); abanico(c,t,t3,2)
    return oscuro(CI.frame(clamp(.3+.35*t,0,3.95),zoom=1.05+.01*t),.38),ov
M=Montaje(D,dict(hook=hook,poros=fallo(1,K["poros"],"AGUJERITOS",(("HUMEDAD","humedad"),("SUCIEDAD","suciedad"),("ARCO LARGO","arco")),(("ELECTRODO SECO","electrodo"),("CHAPA LIMPIA","chapa")),.9,.7,(.15,-.1,.2,150),fcor),
 crater=fallo(2,CR,"FINAL HUNDIDO",(("CORTASTE DE GOLPE","cortado"),),(("VUELVE ATRÁS","vuelve"),("RELLENA","rellena")),1.0,.75,None,fvuel),
 lado=fallo(3,K["lado"],"A UN LADO",(("ELECTRODO TUMBADO","tumbado"),),(("PONLO RECTO","ponlo"),("REPARTE IGUAL","reparte")),.35,.95,None,frec),
 escoria=fallo(4,K["esc"],"MANCHAS OSCURAS",(("ESCORIA ATRAPADA","escoria"),),(("PICA","pica"),("Y CEPILLA","cepilla")),.2,.75,(.2,-.38,.12,140),fesc),
 grieta=fallo(5,K["grieta"],"RAJA EN EL CENTRO",(("NO LA TAPES","tapa"),),(("QUÍTALA","quítala"),("Y REPITE","vuelve")),.1,.95,None,frad),cierre=cierre))
T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; FS=("poros","crater","lado","escoria","grieta")
M.cortes+=[round((f2(i,2)-.05)*30) for i in FS]
if __name__=="__main__":
    ev=[("clic_contador",f2("hook")-.1+.38*i,.8) for i in range(5)]+[("impacto_grave",T0[i]+.05,.45) for i in FS]+[("golpe_metal_seco",f2(i)+.1,.6) for i in FS]+[("ding_acierto",f2(i,2)+.1,.38) for i in FS]+[("golpe_metal_seco",T0["grieta"]+.45,.7),("golpe_metal_seco",T0["grieta"]+1.1,.6)]+[("clic_contador",T0["cierre"]+.05+.07*i,.45) for i in range(5)]
    g=[("arco_soldadura_loop",T0["poros"],T0["poros"]+1.0,.16)]+[("arco_soldadura_loop",f2(i,2),T0[i]+Q[i]["dur"],.13) for i in("poros","crater","lado")]+[("arco_soldadura_loop",T0["lado"],T0["lado"]+1.6,.16),("radial_corte",f2("grieta",2),T0["cierre"],.12),("picar_escoria",f2("escoria",2),T0["grieta"],.35)]; cli(M,Q,T0,D,ev,g)
