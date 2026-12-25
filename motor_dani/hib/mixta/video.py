import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/mixta"
JM=Clip("j_mixta"); J2=Clip("j_mixta2"); VG=Clip("v_grieta"); BG=desenfoque(JM.frame(2.),.45)
def lad(c,ct,kw,k1,k2):
    for s,y,x,k,col in(("INOX",-1.05,.0,k1,(226,232,242)),("HIERRO",1.0,.0,k2,(206,104,48))): p=JM.punto(ct,(x,y,.05),**kw); pill(c,s,min(max(p[0],230),850),p[1],70,col,DARK if s=="INOX" else WHITE,k)
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.2+.75*t,0,3.95); kw=dict(zoom=1.05+.015*t,cx=.5,cy=.5); im=JM.frame(ct,**kw)
    def ov(c):
        velo(c); lad(c,ct,kw,pop(t,cuando(P,"otro")-.1),pop(t,.15))
        if t<t2: cab(c,"UNO SE OXIDA",t+1,310,122); cab(c,"Y EL OTRO NO",t+1,430,122,YEL)
        else: cab(c,"¿SE PUEDEN",t-t2+1,310,130); cab(c,"SOLDAR JUNTOS?",t-t2+1,435,118,YEL)
    return im,ov
def si(t,P):
    im=JM.frame(clamp(3.6-.45*t,0,3.95),zoom=1.22+.02*t,cx=.5,cy=.5)
    def ov(c): velo(c); cab(c,"SÍ, SE PUEDE",t+1,340,136,GREEN); [pill(c,s,W/2,1130+132*i,78,WHITE,DARK,pop(t,cuando(P,p)-.12)) for i,(s,p) in enumerate((("ESCAPES","escapes"),("BARANDILLAS","barandillas"),("PATAS DE MÁQUINAS","patas")))]
    return im,ov
def trampa(t,P):
    a,b=P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05
    if t<b: im=J2.frame(clamp(.2+.62*t,0,3.95),zoom=1.05+.03*t if t<a else 1.30+.03*(t-a),cx=.5,cy=.55)
    else: x=t-b; im=VG.frame(clamp(.15+.60*x,0,3.95),zoom=1.08+.02*x,cx=.5,cy=.55)
    def ov(c):
        velo(c)
        if t<a: cab(c,"EL PROBLEMA",t+1,320,126); cab(c,"NO SE VE",t+1,450,146,YEL)
        elif t<b: cab(c,"SE MEZCLAN",t-a+1,340,150,YEL); pill(c,"LOS DOS METALES",W/2,1395,80,ORANGE,DARK,pop(t,cuando(P,"mezclan")-.12))
        else: cab(c,"MALA VARILLA",t-b+1,340,128); pill(c,"SALE DURA",W/2,1265,84,RED,WHITE,pop(t,cuando(P,"dura")-.12)); pill(c,"Y SE RAJA",W/2,1395,84,RED,WHITE,pop(t,cuando(P,"rajar")-.2))
    return im,ov
def var(c,y,nom,sub,col,ok,k,ks,t,h=300):
    if k<=.01: return
    c.save(); c.translate(-1000*(1-k),0); rr(c,60,y+10,1020,y+h+8,38,(0,0,0),.5); rr(c,60,y,1020,y+h,38,(240,243,249)); ts(c,nom,105,y+h*.36,92,DARK,al="l",mx=640); ts(c,sub,107,y+h*.56,46,(96,104,126),al="l",mx=640); r=17; p=skia.Path(); p.addRoundRect(skia.Rect(105,y+h*.74-r,790,y+h*.74+r),r,r); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y+h*.74-r),skia.Point(0,y+h*.74+r)],[skia.Color(*[min(255,int(q*1.25)) for q in col]),skia.Color(*[int(q*.6) for q in col])]))); c.restore(); stamp(c,ok,905,y+h/2,ks*.95)
def mal(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c): cab(c,"¿QUÉ VARILLA?",t+1,320,130,YEL); var(c,470,"La del hierro","ER70S",(196,108,58),0,eo(t/.25),pop(t,cuando(P,"mala")-.12),t); var(c,860,"308L","la del inox de siempre",(176,184,198),0,eo((t-t2)/.25),pop(t,cuando(P,"tampoco")-.12),t); sticker(c,"negar",t,540,1500,.55)
    return BG,ov
def buena(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        cab(c,"LA BUENA",t+1,320,150,GREEN); var(c,440,"309L","inox con hierro",(190,198,212),1,eo((t-.1)/.25),pop(t,cuando(P,"trescientos")-.1),t,300)
        for i,(n,p,a,b,m) in enumerate((("CROMO","cromo",20,23,26),("NÍQUEL","níquel",10,13,26))):
            q=eo((t-cuando(P,p)+.15)/.5); y=860+260*i
            if q<=0: continue
            ts(c,n,75,y,60,WHITE,al="l",a=q)
            for j,(s,v,col) in enumerate((("308L",a,(130,140,164)),("309L",b,GREEN))): yy=y+24+88*j; rr(c,75,yy,1005,yy+72,18,(34,42,66)); rr(c,75,yy,75+930*v/m*q,yy+72,18,col); ts(c,s,100,yy+53,48,DARK,al="l"); ts(c,"%d %%"%v,55+930*v/m*q,yy+53,48,DARK,al="r")
        tx(c,"valores aproximados",W/2,1440,38,(205,214,232),eo((t-t2-.6)/.3))
    return BG,ov
def calor(t,P):
    t2=P["fr"][1]["t"]-.05; im=J2.frame(clamp(1.4+.6*t,0,3.95),zoom=1.12+.02*t,cx=.5,cy=.55)
    def ov(c): velo(c); cab(c,"POCO CALOR",t+1,340,142,YEL); dial(c,220,620,lerp(.72,.30,eo((t-.2)/.7)),t,pop(t,.05),150); pill(c,"MÁS HIERRO FUNDIDO, MÁS MEZCLA",W/2,1395,56,ORANGE,DARK,pop(t,t2+.15))
    return im,ov
def oxido(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(.4+.4*t,0,3.95); kw=dict(zoom=1.55+.03*t,cx=.5,cy=.36); im=JM.frame(ct,**kw)
    def ov(c):
        velo(c); cab(c,"EL HIERRO SE OXIDA IGUAL",t+1,340,88) if t<t2 else cab(c,"AL TERMINAR",t-t2+1,340,130,YEL)
        if t>=t2: pill(c,"LIMPIA",W/2,1265,88,WHITE,DARK,pop(t,cuando(P,"límpialo")-.12)); pill(c,"Y PINTA",W/2,1395,88,GREEN,DARK,pop(t,cuando(P,"píntalo")-.12))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"QUÉ VARILLA VA",t+1,300,116,YEL); tabla(c,t+.2,370,("SI UNES…","VARILLA"),(("Inox 304 + 304","308L"),("Inox 316 + 316","316L"),("Hierro + hierro","ER70S"),("INOX + HIERRO","309L")),(350,810),h=150,hl=3); pie(c,t,P,"¿LOS HAS SOLDADO?",t2,t3,y=1320)
    return oscuro(JM.frame(clamp(1.+.3*t,0,3.95)),.38),ov
M=Montaje(D,dict(hook=hook,si=si,trampa=trampa,mal=mal,buena=buena,calor=calor,oxido=oxido,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("trampa",i)-.05)*30) for i in(1,2)]
if __name__=="__main__":
    ev=[("impacto_grave",f2("hook"),.5)]+[("clic_contador",w("si",p)-.1,.7) for p in("escapes","barandillas","patas")]+[("impacto_grave",w("trampa","mezclan")-.1,.55)]+[("golpe_metal_seco",f2("trampa",2)-.05+(h-.15)/.60,.7) for h in(.5,1.1,1.7)]+[("golpe_metal_seco",w("mal","mala")-.1,.6),("golpe_metal_seco",w("mal","tampoco")-.1,.6),("ding_acierto",w("buena","trescientos")-.05,.6),("clic_contador",w("buena","cromo")-.15,.6),("clic_contador",w("buena","níquel")-.15,.6),("clic_contador",f2("calor")+.15,.6),("clic_contador",w("oxido","límpialo")-.1,.6),("ding_acierto",w("oxido","píntalo")-.1,.45)]+[("clic_contador",T0["cierre"]+.08*i,.4) for i in range(5)]
    cli(M,Q,T0,D,ev,[("gas_siseo_loop",T0["trampa"],f2("trampa",2),.10),("arco_soldadura_loop",T0["trampa"],f2("trampa",2),.09),("arco_soldadura_loop",T0["calor"],T0["oxido"],.10)])
