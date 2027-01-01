import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
import os; D="/home/claude/video/hib/arcolargo"; SU,JU,CN,TI=[Clip("t_"+x) for x in("sube","justo","contam","tiembla")]
def cx_(c,t,P,C,ct,kw):
    px=-.32+.20*ct; k=eo((t-cu(P,"distancia"))/.3); q=lambda *p:C.punto(ct,p,**kw)
    cota(c,q(px+.27,-.2,.05),q(px+.27,-.2,.36),k,"DISTANCIA",YEL,sx=-70,sy=-185); k2=eo((t-cu(P,"grosor"))/.3); z=.68; a=.155; cota(c,q(px-a-.16,-.17,z),q(px+a-.16,-.17,z+.08),k2,"GROSOR",AZ,sx=-225,sy=40)
AB=Clip("t_abierto") if os.path.exists("/home/claude/videos-reels/clips3d/t_abierto.mp4") else SU
PL=dict(
a=plano([(0,AB,.6,1.1,1.04,.02,.5,.5),("#1",SU,.3,1.15,1.04,.01,.5,.5)],[(0,"CORDÓN ESTROPEADO",RED),("#1","HA SUBIDO LA MANO",YEL)],[("nadie","MISMOS AMPERIOS",1400,"n")]),
b=plano([(0,SU,.9,.5,1.10,.01,.5,.55),("#1",AB,2.2,.6,1.06,.02,.5,.5)],[(0,"ARCO LARGO",WHITE),("#1","EL GAS, LEJOS",WHITE)],[("ancho","MÁS ANCHO",1400,"o"),("penetra","PENETRA MENOS",1400,"r"),("#1+.1","PROTEGE MENOS",1400,"o"),("gris","SE PONE GRIS",1400,"r")]),
c=plano([(0,JU,.0,.55,1.22,.01,.5,.590)],[(0,"¿A QUÉ DISTANCIA?",YEL),("grosor","LO MISMO QUE MIDE",WHITE)],[("#1",'DE 2,4 mm (3/32")',1400,"n"),("dos@1","A UNOS 2,5 mm",1400,"v")],cx_),
d=plano([(0,CN,.75,.62,1.05,.02,.5,.5)],[(0,"NO TE PEGUES",YEL)],[("ensucia","PUNTA SUCIA",1400,"r"),("afilar","TOCA AFILAR",1400,"r")]),
e=plano([(0,TI,.4,.5,1.04,.02,.5,.5),("apóyala+-.1",JU,1.6,.5,1.0,.01,.5,.5)],[(0,"EL CABLE TIRA",WHITE),("apóyala","APOYA LA MANO",GREEN)],[("mira","MIRA LA PUNTA",1400,"v")]),
fin=plano([(0,JU,2.,.15,1.1,.01,.5,.5)],[(0,"TU DISTANCIA",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("TUNGSTENO","DISTANCIA"),(('1,6 mm (1/16")','1,5 a 2,5 mm'),('2,4 mm (3/32")','2,5 a 3,5 mm'),('3,2 mm (1/8")','3 a 5 mm')),(330,790),nota="para empezar: de 1 a 1,5 veces su grosor",h=150),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(3)]+[("arco_encendido_zap",T["d"]+.6,.5)],lambda T,Q:[("arco_soldadura_loop",0,T["fin"],.14)],143)
