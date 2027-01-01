import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/finagruesa"; DE,FL,CU=Clip("t_derrite"),Clip("t_flota"),Clip("c_cobre")
lab=lambda c,C,ct,kw,t,a=.2,b=.5,h=99:rot(c,C,ct,kw,[("FINA",(-1.1,1.05,.17),"r",a),("GRUESA",(.35,-.66,.0),"n",b)],t,h)
PL=dict(
a=plano([(0,DE,2.1,.45,1.06,.02,.5,.5)],[(0,"SE HA DERRETIDO",RED)],[],lambda c,t,P,C,ct,kw:lab(c,C,ct,kw,t,.25,cu(P,"gruesa"))),
b=plano([(0,DE,.0,.85,1.10,.02,.5,.5)],[(0,"ARCO EN MEDIO",WHITE)],[("encoge","SE ENCOGE",1400,"o"),("separa","Y SE SEPARA",1400,"r")]),
c=plano([(0,FL,.0,.5,1.06,.01,.5,.5)],[(0,"APUNTA A LA GRUESA",YEL),("toque","TOQUE A LA FINA",WHITE),("#1","8 Y 2",YEL)],[("ida","IDA Y VUELTA",1400,"v"),("#1+.1","DE CADA 10 SEGUNDOS",1400,"n")],lambda c,t,P,C,ct,kw:reparto(c,560,t,cu(P,"ocho"),8,"GRUESA","FINA")),
d=plano([(0,FL,1.2,.5,1.22,.02,.55,.55)],[(0,"¿Y LOS AMPERIOS?",YEL)],[("gruesa","LOS DE LA GRUESA",1400,"v")]),
e=plano([(0,DE,.5,.35,1.25,.02,.55,.55),("varilla+-.4",FL,2.2,.7,1.15,.02,.55,.55)],[(0,"¿SE PONE ROJA?",RED),("varilla+-.4","MÁS VARILLA",GREEN)],[("enfría","ENFRÍA EL BAÑO",1400,"v")]),
f=plano([(0,CU,.2,.6,1.04,.02,.5,.5)],[(0,"COBRE DEBAJO",YEL)],[("calor","SE LLEVA EL CALOR",1400,"v"),("pega","NO SE PEGA",1400,"v")]),
fin=plano([(0,FL,2.,.15,1.1,.01,.5,.5)],[(0,"¿QUÉ TE PASA?",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("SI PASA ESTO","HAZ ESTO"),(("La fina se abre","más a la gruesa"),("No agarra abajo","más amperios"),("La fina, roja","más varilla"),("Se agujerea","cobre debajo")),(320,790),h=140),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)]+[("impacto_grave",T["a"]+.3,.6)],lambda T,Q:[("arco_soldadura_loop",0,T["fin"],.15)],144)
