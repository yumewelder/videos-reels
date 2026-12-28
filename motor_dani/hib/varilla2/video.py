import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/varilla2"; OX,MR,IM,GO,PA,TA=[Clip(x) for x in("r_oxida","r_mar","r_iman","r_gota","r_parejas","t_aporte")]
def et(c,t,C,ct,kw,L):
    for w0,s,p,B,G,z in L:
        if t>=w0: x,y=C.punto(ct,p,**kw)[:2]; pill(c,s,x,y,z,B,G,pop(t,w0))
def im(c,t,P,C,ct,kw): et(c,t,C,ct,kw,[(cu(P,"cuatro"),"304",(-1.45,-2.0,.2),WHITE,DARK,62),(cu(P,"dieciséis"),"316",(1.45,-2.0,.2),WHITE,DARK,62)])
def go(c,t,P,C,ct,kw): et(c,t,C,ct,kw,[(cu(P,"oscurece")+.5,"304",(-1.45,-2.0,.2),WHITE,DARK,62),(cu(P,"oscurece")+.2,"316",(1.45,-2.0,.2),YEL,DARK,62)])
def pa(c,t,P,C,ct,kw): et(c,t,C,ct,kw,[(P["fr"][i]["t"]+.95,s,(2.25,3.5-3.75*i,0),YEL if i==1 else WHITE,DARK,84) for i,s in enumerate(("308L","316L","309L"))]+[(P["fr"][i]["t"]+.3,s,(2.25,5.1-3.75*i,0),DARK,WHITE,50) for i,s in enumerate(("INOX 304","INOX 316","INOX + HIERRO"))])
PL=dict(
a=plano([(0,OX,.75,.86,1.04,.015,.5,.5),("#1",MR,.1,.95,1.02,.02,.5,.5)],[(0,"QUEDÓ PERFECTO",WHITE),("meses","SE HA OXIDADO",RED),("#1","SOLO EL CORDÓN",YEL)],[]),
b=plano([(0,TA,.3,.8,1.15,.02,.52,.55)],[(0,"¿QUÉ VARILLA?",WHITE)],[(.9,"AL FINAL TE LO DIGO",1400,"o")]),
c=plano([(0,IM,0,.0,1.08,.012,.5,.46),("#1",IM,.1,1.05,1.06,.0,.5,.47)],[(0,"¿CUÁL ES CUÁL?",YEL),("#1","¿Y EL IMÁN?",WHITE),("pega","NO SE PEGA",RED)],[],im),
d=plano([(0,MR,2.6,.35,1.06,.02,.5,.5),("#1",OX,3.2,.25,1.12,.02,.5,.55)],[(0,"MOLIBDENO",YEL),("#1","LA CHAPA, SÍ",GREEN),("varilla","LA VARILLA, NO",RED)],[("protege","PROTEGE DE LA SAL",1400,"v"),("#1","CON MOLIBDENO",1400,"v"),("varilla","SIN MOLIBDENO",1400,"r")]),
e=plano([(0,GO,0,1.0,1.08,.012,.5,.47)],[(0,"¿CUÁL TIENES TÚ?",YEL),("#1","UNA GOTA",WHITE),("lleva","OSCURO: ES 316",YEL)],[],go),
f=plano([(0,PA,.0,.29,1.0,.0,.5,.5)],[(0,"GUÁRDATE ESTO",YEL)],[],pa,y=290),
h=cierre(OX,3.2,.06,"¿TÚ CUÁL GASTAS?"))
hacer(D,PL,lambda T,Q:[("impacto_grave",T["a"]+cu(Q["a"],"oxidado"),.6)]+[("golpe_metal_seco",T["f"]+cu(Q["f"],f"#{i}")+(1.2 if i else .3),.7) for i in(0,1,2)],lambda T,Q:[("gas_siseo_loop",T["b"],T["c"],.16)],130)
