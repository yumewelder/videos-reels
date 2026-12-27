import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/l_charco"; CH_,PE,AP=[Clip(x) for x in("t_charco","t_pegada","t_aporte")]
def di(c,t,P,C,ct,kw): v=lerp(.5,.08,eo((t-cu(P,"tarda"))/.4)) if t<cu(P,"golpe") else lerp(.08,.95,eo((t-cu(P,"golpe"))/.4)); dial(c,W/2,1130,v,t,pop(t,.1),190)
PL=dict(
a=plano([(0,CH_,.05,.20,1.04,.02,.5,.5)],[(0,"¿CUÁNDO LA METES?",YEL)],[("avisa","AVISA CUANDO TOQUE",1400,"n")]),
b=plano([(0,CH_,.62,.10,1.12,.03,.5,.55)],[(0,"AQUÍ NO",RED)],[("rojo","AL ROJO, PERO SÓLIDA",1400,"n")]),
c=plano([(0,PE,.25,.85,1.12,.02,.56,.6)],[(0,"SI TE ADELANTAS…",WHITE),("pegada","SE QUEDA PEGADA",RED)],[]),
d=plano([(0,CH_,1.30,.18,1.15,.03,.5,.55)],[(0,"AQUÍ TAMPOCO",RED)],[("pequeño","CHARCO PEQUEÑO",1400,"n")]),
e=plano([(0,CH_,2.2,.55,1.25,.05,.48,.58)],[(0,"AHORA SÍ",GREEN)],[("brilla","BRILLA",1260,"v"),("ancho","Y ES ANCHO",1400,"v")]),
f=plano([(0,CH_,.5,.42,1.05,.01,.5,.5)],[(0,"¿TARDA MUCHO?",WHITE),("golpe","¿SE ABRE DE GOLPE?",WHITE)],[("faltan","FALTAN AMPERIOS",1400,"n"),("sobran","SOBRAN AMPERIOS",1400,"r")],di,.62),
g=plano([(0,AP,.02,.80,1.25,.02,.52,.6)],[(0,"CADA TOQUE LO ENFRÍA",WHITE),("espera","ESPERA AL BRILLO",GREEN)],[]),
h=cierre(AP,.8,.55,"¿HABÍAS ESPERADO?"))
hacer(D,PL,lambda T,Q:[("golpe_metal_seco",T["c"]+.8,.45)],lambda T,Q:[("gas_siseo_loop",0,T["h"],.13),("arco_soldadura_loop",0,T["h"],.09)],124)
