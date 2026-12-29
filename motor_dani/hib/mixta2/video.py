import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import *
D="/home/claude/video/hib/mixta2"; RJ,VA,JM,J2=[Clip("j_"+x) for x in("raja","varillas","mixta","mixta2")]
def lad(c,t,P,C,ct,kw):
    if t>cu(P,"rajó"): return
    for s,y,w,col in(("INOX",-1.05,0,(226,232,242)),("HIERRO",1.0,.7,(206,104,48))): p=C.punto(ct,(.1,y,.05),**kw); pill(c,s,min(max(p[0],230),850),p[1],70,col,DARK if s=="INOX" else WHITE,pop(t,w))
def barras(c,t,P,C,ct,kw):
    for i,(n,p,a,b,m) in enumerate((("CROMO","cromo",20,23,26),("NÍQUEL","níquel",10,13,26))):
        q=eo((t-cu(P,p))/.5); y=560+300*i
        if q<=0: continue
        ts(c,n,75,y,72,WHITE,al="l",a=q)
        for j,(s,v,col) in enumerate((("308L",a,(130,140,164)),("309L",b,GREEN))): yy=y+28+98*j; rr(c,75,yy,1005,yy+82,20,(34,42,66)); rr(c,75,yy,75+930*v/m*q,yy+82,20,col); ts(c,s,100,yy+59,52,DARK,al="l"); ts(c,"%d %%"%v,55+930*v/m*q,yy+59,52,DARK,al="r")
    tx(c,"valores aproximados",W/2,1200,40,(205,214,232),eo((t-1.6)/.3))
def fx(c,t,P,C,ct,kw):
    t2=P["fr"][1]["t"]; tabla(c,t+.2,430,("SI UNES…","VARILLA"),(("Inox 304 + 304","308L"),("Inox 316 + 316","316L"),("Hierro + hierro","ER70S"),("INOX + HIERRO","309L")),(350,810),h=140,hl=3)
    if t>t2: pill(c,"Chuleta gratis en mi perfil",400,1290,52,ORANGE,DARK,pop(t,t2+.4)); pill(c,"SÍGUEME",400,1400,60,WHITE,DARK,pop(t,cu(P,"sígueme"))); sticker(c,"asentir",t,905,1475+560*(1-eo((t-t2-.1)/.4)),.62,face=-1)
PL=dict(
a=plano([(0,RJ,.0,.15,1.02,.02,.5,.5),("rajó+-.05",RJ,.50,.85,1.10,.02,.5,.5)],[(0,"INOX CON HIERRO",WHITE),("rajó","SE HA RAJADO",RED),("#1","ES LA VARILLA",YEL)],[],lad),
b=plano([(0,J2,.2,.7,1.05,.03,.5,.55),("#1",RJ,1.3,.6,1.38,.02,.5,.48)],[(0,"SE MEZCLAN",YEL),("#1","MALA VARILLA",WHITE)],[("cordón","LOS DOS METALES",1400,"o"),("dura","SALE DURA",1400,"r"),("parte","Y SE PARTE",1400,"r")]),
c=plano([(0,VA,.45,.85,1.0,.0,.5,.5),("#1",VA,1.72,.03,1.0,.008,.5,.5),("no",VA,1.88,.8,1.02,.0,.5,.5),("#2",VA,2.55,.55,1.0,.0,.5,.5)],[(0,"LA DEL HIERRO",WHITE),("#1","LA 308L",WHITE),("#2","LA 309L",GREEN)],[("fuera","FUERA",1400,"r"),("siempre","LA DEL INOX DE SIEMPRE",1400,"n"),("aguanta","A VECES AGUANTA",1400,"a"),("no","A VECES NO",1400,"r"),("trescientos","ESTA SÍ",1400,"v")]),
d=plano([(0,VA,3.4,.12,1.5,.02,.5,.45)],[(0,"LLEVA MÁS",GREEN)],[("aguanta","AGUANTA LA MEZCLA",1400,"v")],barras,osc=.35),
e=plano([(0,J2,1.4,.5,1.12,.02,.5,.55)],[(0,"POCO CALOR",YEL)],[("#1","MÁS HIERRO FUNDIDO, PEOR",1400,"r")]),
f=plano([(0,JM,.4,.4,1.5,.03,.5,.36)],[(0,"SE OXIDA IGUAL",WHITE),("#1","AL TERMINAR",YEL)],[("límpialo","LIMPIA",1270,"n"),("píntalo","Y PINTA",1400,"v")]),
fin=plano([(0,JM,1.,.2,1.05,.01,.5,.5)],[(0,"QUÉ VARILLA VA",YEL),("#1","MÁNDASELO",WHITE)],[],fx,osc=.38))
hacer(D,PL,lambda T,Q:[("golpe_metal_seco",T["a"]+cu(Q["a"],"rajó")+h,.75) for h in(.0,.68,1.40)]+[("whoosh_metal",T["c"]+.6,.5),("whoosh_metal",T["c"]+cu(Q["c"],"no"),.5)]+[("clic_contador",T["d"]+cu(Q["d"],p),.6) for p in("cromo","níquel")]+[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)],lambda T,Q:[("arco_soldadura_loop",T["b"],T["b"]+cu(Q["b"],"#1"),.11),("arco_soldadura_loop",T["e"],T["f"],.11)],139)
