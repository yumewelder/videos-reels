import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/monedas"; PA,CO,CH,LI=[Clip("t_"+x) for x in("par","compas","churro","liso")]
PL=dict(
a=plano([(0,PA,.3,.42,1.04,.02,.5,.5)],[(0,"¿QUÉ HA CAMBIADO?",YEL),("#1","MISMA MÁQUINA",WHITE)],[],lambda c,t,P,C,ct,kw:rot(c,C,ct,kw,[("A BULTOS",(.15,2.45,.05),"r",.3),("EN MONEDAS",(.35,-.62,.05),"v",cu(P,"monedas"))],t)),
b=plano([(0,CO,.0,.62,1.04,.02,.5,.5)],[(0,"MIRA LA MANO",YEL),("#1","CADA PARADA",WHITE)],[("toca","TOCA",1400,"o"),("avanza","AVANZA",1400,"n"),("para","PARA",1400,"v"),("toca@1","TOCA",1400,"o"),("avanza@1","AVANZA",1400,"n"),("para@1","PARA",1400,"v"),("#1+.1","UNA MONEDA",1400,"a")]),
c=plano([(0,CH,.0,.72,1.04,.02,.5,.5)],[(0,"SIN RITMO",RED)],[("corre","CORRE",1400,"n"),("tarda","TARDA",1400,"o"),("cada","CADA UNA DE UN TAMAÑO",1400,"r")]),
d=plano([(0,CO,1.55,.5,1.25,.02,.55,.5)],[(0,"SIEMPRE IGUAL",GREEN)],[(.3,"MISMA CANTIDAD",1400,"v"),("paso","MISMO PASO",1400,"v"),("punta","LA PUNTA, EN EL GAS",1400,"v")]),
e=plano([(0,PA,1.5,.4,1.35,.02,.5,.62),("liso+-.5",LI,.9,.8,1.25,.02,.5,.5)],[(0,"¿AGUANTA MÁS?",YEL),("liso+-.5","UN CORDÓN LISO",WHITE)],[("no","NO POR SER BONITO",1400,"r"),("mismo","PUEDE AGUANTAR LO MISMO",1400,"a"),("fundido","SI HA FUNDIDO BIEN",1400,"v")]),
fin=plano([(0,PA,2.,.15,1.1,.01,.5,.55)],[(0,"BUSCA EL TUYO",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("TUS MONEDAS","QUÉ PASA"),(("Separadas","avanzas mucho"),("Apiñadas","avanzas poco"),("Desiguales","falta ritmo"),("Grises","calor o gas")),(330,800),h=140),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)],lambda T,Q:[("arco_soldadura_loop",T["b"],T["e"],.16)],140)
