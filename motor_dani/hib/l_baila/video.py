import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/l_baila"; CA,AR,FI,RA,PE,AP,GR,MO=[Clip(x) for x in("w_camina","w_arriba","u_final","u_raiz","u_peinado","t_aporte","t_grosor","u_montaje")]
PL=dict(
a=plano([(0,CA,.05,.80,1.05,.02,.52,.36)],[(0,"MIRA CÓMO BAILA",YEL)],[("#1","AL FINAL: CUÁNDO NO",1400,"n")]),
b=plano([(0,CA,.2,.72,1.32,.03,.52,.36)],[(0,"VA APOYADA",WHITE),("rueda","Y RUEDA",YEL)],[("bidón","COMO UN BIDÓN",1400,"o")]),
c=plano([(0,AR,.1,.80,1.04,.02,.5,.5)],[(0,"AVANZA POCO A POCO",WHITE)],[("bordes","CALIENTA LOS DOS BORDES",1400,"n")]),
d=plano([(0,RA,.1,.85,1.10,.02,.5,.5)],[(0,"LA VARILLA, QUIETA",WHITE)],[("apoyada","APOYADA EN LA JUNTA",1400,"n")]),
e=plano([(0,MO,.0,.7,1.05,.02,.5,.5)],[(0,"NO SALE EL PRIMER DÍA",YEL)],[("practica","PRACTICA EN FRÍO",1260,"v"),("apagada","MÁQUINA APAGADA",1400,"n")]),
f=plano([(0,PE,.5,.65,1.05,.02,.5,.5),("cordón",FI,.4,.75,1.05,.02,.5,.5)],[(0,"LA MANO DESCANSA",GREEN),("cordón","SIEMPRE IGUAL",GREEN)],[]),
g=plano([(0,AP,.1,.75,1.12,.02,.52,.55)],[(0,"¿CUÁNDO NO?",YEL),("pulso","AHÍ, A PULSO",WHITE)],[("pequeño","TUBO PEQUEÑO ✗",1110,"r"),("chapa","CHAPA FINA ✗",1255,"r"),("aluminio","ALUMINIO ✗",1400,"r")]),
h=cierre(FI,.8,.4,"¿LO HAS PROBADO?"))
hacer(D,PL,None,lambda T,Q:[("gas_siseo_loop",0,T["d"],.12),("arco_soldadura_loop",0,T["e"],.10),("arco_soldadura_loop",T["f"],T["h"],.10)],121)
