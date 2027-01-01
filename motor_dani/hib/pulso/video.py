import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/pulso"; PU,AG=Clip("t_pulso"),Clip("t_agujero")
on=lambda y=450:(lambda c,t,P,C,ct,kw:onda(c,ct,y,k=eo((t-.15)/.3)))
def dx(c,t,P,C,ct,kw):
    b,d=cu(P,"#1"),cu(P,"#2"); ficha(c,430,"PULSOS","1 por segundo",t,.15); ficha(c,622,"TIEMPO ARRIBA","30 %",t,b+.1); ficha(c,814,"AMPERIOS ABAJO","una cuarta parte",t,d+.2); onda(c,ct,1090,150,eo((t-.3)/.3),arr=.36)
PL=dict(
a=plano([(0,PU,.0,.74,1.02,.02,.5,.5)],[(0,"SUBE Y BAJA SOLO",YEL),("#1","ES EL PULSADO",WHITE)],[("agujereado","SIN AGUJEROS",1400,"v")],on()),
b=plano([(0,PU,.05,.14,1.12,.02,.5,.5),("abajo",PU,1.43,.20,1.16,.02,.5,.5)],[("arriba","ARRIBA FUNDE",ORANGE),("abajo","ABAJO SE ENFRÍA",AZ)],[("varilla","ENTRA LA VARILLA",1400,"o"),("abajo","BAJA EL CALOR",1400,"k"),("apaga","EL ARCO NO SE APAGA",1400,"n")],on()),
c=plano([(0,AG,.35,.42,1.04,.02,.5,.5),("abre+-.15",AG,1.85,.8,1.10,.02,.5,.5)],[(0,"CORRIENTE FIJA",WHITE),("abre","SE ABRE",RED)],[("acumula","EL CALOR SE ACUMULA",1400,"o"),("hunde","EL BAÑO SE HUNDE",1400,"r"),("abre","AGUJERO",1400,"r")]),
d=plano([(0,PU,.0,.36,1.2,.01,.5,.5)],[(0,"PARA EMPEZAR",YEL)],[("ochenta","ARRIBA 80 A",1400,"o"),("abajo@1","ABAJO 20 A",1400,"n")],dx,osc=.45),
e=plano([(0,PU,1.0,.5,1.06,.02,.5,.5)],[(0,"OJO",YEL)],[("tres","ENTRE 3 Y 30 POR SEGUNDO",1400,"n"),("parpadeo","EL PARPADEO MOLESTA",1400,"r")]),
f=plano([(0,PU,.0,.95,1.20,.02,.5,.52)],[(0,"CUANDO SUBE",ORANGE)],[("pulso","1 PULSO, 1 MONEDA",1400,"v")],on()),
fin=plano([(0,PU,2.,.15,1.1,.01,.5,.5)],[(0,"COPIA ESTO",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("AJUSTE","PARA EMPEZAR"),(("Pulsos","1 por segundo"),("Tiempo arriba","30 %"),("Amperios abajo","1/4 de arriba"),("Ejemplo","80 A y 20 A")),(330,790),h=140),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)]+[("impacto_grave",T["c"]+cu(Q["c"],"abre"),.7)],lambda T,Q:[("arco_soldadura_loop",0,T["fin"],.14)],142)
