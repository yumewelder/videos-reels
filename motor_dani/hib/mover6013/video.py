import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/mover6013"; TR,RE,LU,AN=[Clip("e_"+x) for x in("tres","recto","luna","ancho")]
PL=dict(
a=plano([(0,TR,.3,.45,1.02,.015,.5,.5),("#1",TR,2.4,.3,1.35,.05,.5,.30)],[(0,"SOLO CAMBIA LA MANO",WHITE),("#1","ESCORIA DENTRO",RED)],[],lambda c,t,P,C,ct,kw:rot(c,C,ct,kw,[("RECTO",(0,-5.25,.0),"n",.25),("MEDIA LUNA",(0,-2.2,.0),"n",.45),("DEMASIADO ANCHO",(0,.75,.0),"r",.65)],t,cu(P,"#1"))),
b=plano([(0,RE,.0,.62,1.04,.02,.5,.5)],[(0,"EN LÍNEA RECTA",YEL),("#1","CASI SIEMPRE BASTA",WHITE)],[("estrecho","ESTRECHO Y PAREJO",1400,"n"),("seis",'HASTA 6 mm (1/4")',1400,"v")]),
c=plano([(0,LU,.0,.78,1.04,.02,.5,.5)],[(0,"¿MÁS ANCHO?",YEL),("media","EN MEDIA LUNA",WHITE)],[("instante","PARA EN CADA LADO",1400,"v")]),
d=plano([(0,AN,.0,.48,1.04,.02,.5,.5)],[(0,"¿CUÁNDO SE ESTROPEA?",WHITE),("#1","DEMASIADO",RED)],[("enfría","UN LADO SE ENFRÍA",1400,"n"),("atrapada","ESCORIA ATRAPADA",1400,"r")]),
e=plano([(0,LU,.8,.5,1.22,.02,.52,.55),("#1",RE,1.5,.6,1.12,.02,.5,.5)],[(0,"EL LÍMITE: EL DOBLE",YEL),("#1","¿NECESITAS MÁS?",WHITE)],[("dos","2 × EL ALAMBRE",1400,"o"),("cinco","DE 2,5 mm, HASTA 5 mm",1400,"v"),("otro","OTRO CORDÓN AL LADO",1400,"v")]),
fin=plano([(0,TR,2.,.15,1.08,.01,.5,.5)],[(0,"TU MÁXIMO",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("ELECTRODO","ANCHO MÁXIMO"),(('2 mm (5/64")','4 mm'),('2,5 mm (3/32")','5 mm'),('3,25 mm (1/8")','6,5 mm'),('4 mm (5/32")','8 mm')),(330,800),h=140),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)]+[("impacto_grave",T["a"]+cu(Q["a"],"#1"),.6)],lambda T,Q:[("arco_soldadura_loop",T["b"],T["fin"],.20)],141)
