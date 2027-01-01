import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/migvolt"; GO,FU,AR,TR=[Clip("m_"+x) for x in("golpea","funde","arco","tres")]
def ex(c,t,P,C,ct,kw):
    t0,t1,t2=cu(P,"baja"),cu(P,"súbelo"),cu(P,"quédate"); v=.5
    v=lerp(.5,.12,eo((t-t0)/1.2)); v=lerp(v,.88,eo((t-t1)/1.4)) if t>t1 else v; v=lerp(v,.5,eo((t-t2)/.7)) if t>t2 else v
    barra(c,590,v,eo(t/.25),"MENOS VOLTAJE","MÁS")
PL=dict(
a=plano([(0,GO,.0,.52,1.20,.02,.5,.58)],[(0,"EL HILO GOLPEA",RED),("#1","NO ES LA MANO",WHITE)],[("empuja","EMPUJA LA PISTOLA",1400,"n"),("sobra","SOBRA HILO",1400,"r")]),
b=plano([(0,FU,.0,.55,1.20,.02,.5,.58)],[(0,"AL REVÉS",YEL)],[("funde","SE FUNDE ANTES",1400,"o"),("plano","ANCHO Y PLANO",1400,"n"),("#1+.1","SOBRA VOLTAJE",1400,"r")]),
c=plano([(0,AR,.3,.6,1.20,.02,.5,.58)],[(0,"IGUALADOS",GREEN)],[("corto","ARCO CORTO",1400,"v"),("parejo","SONIDO PAREJO",1400,"v")]),
d=plano([(0,TR,.3,.45,1.02,.015,.5,.5)],[(0,"MÍRALOS JUNTOS",YEL)],[],lambda c,t,P,C,ct,kw:rot(c,C,ct,kw,[("SOBRA HILO",(0,-5.25,.0),"r",cu(P,"alto")),("BIEN",(0,-2.2,.0),"v",cu(P,"#1")),("SOBRA VOLTAJE",(0,.75,.0),"r",cu(P,"plano"))],t)),
e=plano([(0,GO,.8,.55,1.20,.01,.5,.58),("súbelo",FU,.6,.7,1.20,.01,.5,.58),("quédate",AR,1.5,.6,1.20,.01,.5,.58)],[(0,"BAJA EL VOLTAJE",WHITE),("súbelo","AHORA SÚBELO",WHITE),("quédate","EN MEDIO",GREEN)],[("empuje","EL HILO EMPUJA",1400,"r"),("súbelo","POCO A POCO",1400,"n"),("alargue","EL ARCO SE ALARGA",1400,"r"),("quédate+.1","AQUÍ",1400,"v")],ex),
fin=plano([(0,TR,2.,.15,1.08,.01,.5,.5)],[(0,"EMPIEZA POR AQUÍ",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("CHAPA","VOLTIOS","HILO m/min"),(('1-2 mm (1/16")',"15-17","3-4"),('3 mm (1/8")',"17-19","4-6"),('5-6 mm (1/4")',"18-21","6,5-7,5")),(265,620,880),nota='hilo de 0,8 mm (.030"), argón y CO₂',h=150),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(3)],lambda T,Q:[("arco_soldadura_loop",0,T["fin"],.17)],145)
