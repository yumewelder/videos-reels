import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/empalme"; BU,EN,ES,RE,UN,CR=[Clip(x) for x in("e_bulto","e_encima","e_escoria","e_reinicio","e_unido","v_crater")]
PL=dict(
a=plano([(0,BU,.5,.55,1.06,.02,.5,.5)],[(0,"MIRA EL EMPALME",WHITE),("bulto","UN BULTO",RED)],[]),
b=plano([(0,EN,.0,.50,1.04,.02,.5,.5)],[(0,"ENCIENDE ENCIMA",WHITE)],[("frío","METAL FRÍO",1400,"n"),("amontona","SE AMONTONA",1400,"r")]),
c=plano([(0,ES,.55,.75,1.04,.02,.5,.5)],[(0,"1. LIMPIA",YEL)],[("escoria","FUERA LA ESCORIA",1400,"v")]),
d=plano([(0,RE,.05,.52,1.06,.01,.5,.5)],[(0,"2. POR DELANTE",YEL),("vuelve","3. VUELVE ATRÁS",YEL),("brille","4. SIGUE",GREEN)],[("centímetro","A 1 cm (3/8\")",1400,"n"),("rodea","RODEA EL HOYO",1400,"o"),("brille","QUE BRILLE ENTERO",1400,"v")]),
e=plano([(0,RE,2.3,.55,1.10,.02,.5,.5),("empalme+-.25",UN,.8,.7,1.06,.02,.5,.5)],[(0,"PASAS POR ENCIMA",WHITE),("empalme+-.25","NO SE NOTA",GREEN)],[("borras","SE BORRA LA MARCA",1400,"v")]),
f=plano([(0,CR,2.0,.4,1.06,.02,.5,.5)],[(0,"¿QUEDA UN HOYO?",RED)],[("pronto","ESPERA A LLENARLO",1400,"v")]),
fin=plano([(0,UN,2.2,.15,1.08,.01,.5,.5)],[(0,"¿CÓMO TE QUEDA?",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("EMPALME","HAZ ESTO"),(("Un bulto","más adelante"),("Un hoyo","espera más"),("Poros","arco corto"),("Escoria","pica antes")),(290,750),h=140),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)]+[("picar_escoria",T["c"]+.15,.6),("impacto_grave",T["a"]+.4,.5)],lambda T,Q:[("arco_soldadura_loop",T["b"],T["c"],.20),("arco_soldadura_loop",T["d"],T["f"],.20)],146)
