import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/huecogrande"; UE,JH,UT,ES,TI=[Clip(x) for x in("h_une","j_hueco","h_unta","e_escoria","h_tira")]
PL=dict(
a=plano([(0,UE,.2,.55,1.06,.02,.5,.5)],[(0,"SE HA CERRADO",GREEN)],[("ancho","MÁS ANCHO QUE EL ELECTRODO",1400,"n")]),
b=plano([(0,JH,.1,1.,1.04,.01,.5,.5)],[(0,"POR EL MEDIO, NO",RED)],[("agarrarse","NO TIENE DÓNDE AGARRAR",1400,"n"),("cae","SE CAE",1400,"r")]),
c=plano([(0,UT,.0,.62,1.06,.01,.5,.5)],[(0,"POR LOS BORDES",YEL),("#1","CADA VEZ MÁS ESTRECHO",WHITE)],[("borde","PRIMERO UN LADO",1400,"o"),("luego","LUEGO EL OTRO",1400,"o")]),
d=plano([(0,ES,.55,.75,1.04,.02,.5,.5)],[(0,"ENTRE PASADAS",YEL)],[("pica","PICA LA ESCORIA",1400,"n"),("enfríe","DEJA ENFRIAR",1400,"v")]),
e=plano([(0,UT,3.55,.2,1.15,.02,.5,.5),("hueco+-.3",UE,1.6,.6,1.12,.02,.5,.5)],[(0,"¿Y POR EL MEDIO?",WHITE),("hueco+-.3","AHORA SÍ",GREEN)],[("alambre","COMO EL ALAMBRE",1400,"v")]),
f=plano([(0,TI,.2,.5,1.05,.02,.5,.5)],[(0,"¿TE CABE EL DEDO?",RED),("tira","UNA TIRA DE CHAPA",GREEN),("#1","¿AGUANTA PESO?",RED)],[("lados","POR LOS DOS LADOS",1400,"v"),("#1+.1","ESCALERAS, VIGAS, ENGANCHES",1400,"n"),("repite","REPITE LA PIEZA",1400,"r")]),
fin=plano([(0,UE,2.8,.15,1.08,.01,.5,.5)],[(0,"SEGÚN EL HUECO",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("EL HUECO","QUÉ HACES"),(("Como el alambre","un cordón"),("Más ancho","los bordes"),("Cabe un dedo","tira de chapa"),("Aguanta peso","repetir la pieza")),(310,770),h=140),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)]+[("picar_escoria",T["d"]+.15,.6)],lambda T,Q:[("arco_soldadura_loop",0,T["d"],.19),("arco_soldadura_loop",T["e"],T["f"],.19)],147)
