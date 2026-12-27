import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
exec(open("/home/claude/video/hib/k_sol/video.py").read().split('def d(t,P)')[0].split("cortos3 import *",1)[1])
D="/home/claude/video/hib/l_sol"; PB,BU,TC,AZ,AP=[Clip(x) for x in("p_bola","p_buena","t_corte","tt_azul","t_aporte")]; T7=Clip("t_charco")
def pct(c,t,P,C,ct,kw):
    k=pop(t,cu(P,"setenta"))
    for s,n,x,y,cl in(("70 %","A LA PIEZA",760,1290,ORANGE),("30 %","A LA PUNTA",300,1290,(120,190,255))): pill(c,s,x,y,104 if s[0]=="7" else 74,cl,DARK,k); pill(c,n,x,y+(125 if s[0]=="7" else 105),44,WHITE,DARK,k)
PL=dict(
a=plano([(0,JU,.05,.62,1.02,.02,.5,.5)],[(0,"MÁS QUE EL SOL",YEL),("#1","¿Y NO SE DERRITE?",WHITE)],[("verás","EL PORQUÉ, AL FINAL",1400,"n")]),
b=b,c=cc,
d=plano([(0,MI,.1,.75,1.10,.03,.5,.5)],[(0,"¿POR QUÉ NO SE FUNDE?",YEL)],[]),
e=plano([(0,AZ,.6,.62,1.05,.02,.5,.5)],[(0,"1. ES EL QUE MÁS AGUANTA",WHITE)],[("tres","3.400 °C",1390,"a")]),
f=plano([(0,T7,2.0,.35,1.02,.015,.5,.5)],[(0,"2. AL NEGATIVO",GREEN)],[],pct),
g=plano([(0,PB,.1,.80,1.05,.03,.5,.5)],[(0,"¿Y AL POSITIVO?",WHITE),("bola","SE HACE UNA BOLA",RED)],[("bola+0.5","EL CABLE, AL REVÉS",1400,"n")]),
h=cierre(MI,.6,.4,"¿LO SABÍAS?"))
for q in(PL["b"],PL["c"]): q.segs,q.pills,q.tits=(),(),()
hacer(D,PL,lambda T,Q:[("ding_acierto",T["b"]+cuando(Q["b"],"cinco")+.5,.45),("clic_contador",T["c"]+.1,.6),("clic_contador",T["c"]+.55,.6),("impacto_grave",T["c"]+2.7,.6),("clic_contador",T["f"]+cu(Q["f"],"setenta"),.7),("impacto_grave",T["g"]+cu(Q["g"],"bola"),.6)],lambda T,Q:[("arco_soldadura_loop",0,T["b"],.12),("arco_soldadura_loop",T["d"],T["e"],.12),("arco_soldadura_loop",T["f"],T["g"],.12)],123)
