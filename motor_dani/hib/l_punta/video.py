import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/l_punta"; CO,OX,SG,GA,GR,AP=[Clip(x) for x in("v_corta","v_oxida","t_sin_gas","t_dentro","t_grosor","t_aporte")]
def an(c,t,P,C,ct,kw):
    if C is CO: x,y=CO.punto(ct,(-1.45,-.3,1.0),**kw)[:2]; k=1. if ct<1.3 else max(0,1-(ct-1.3)/.15); k>.02 and anillo(c,x,y,150,k,t)
PL=dict(
a=plano([(0,CO,0,.72,1.04,.015,.5,.5),("#1",AP,.2,.8,1.30,.02,.5,.6)],[(0,"CORTA ESTO",YEL),("#1","ENSUCIA TU CORDÓN",WHITE)],[],an),
b=plano([(0,OX,.02,.34,1.06,.02,.5,.5),("#1",OX,.85,.72,1.12,.02,.45,.5)],[(0,"SALE AL ROJO",ORANGE),("fuera","FUERA DEL GAS",WHITE)],[("oxida","SE OXIDA",1390,"r")]),
c=plano([(0,AP,.05,.60,1.35,.03,.52,.6),("costra",SG,2.5,.40,1.35,.03,.34,.62)],[(0,"EN EL SIGUIENTE TOQUE…",WHITE),("directa","AL CHARCO",RED)],[]),
d=plano([(0,CO,.55,.80,1.08,.02,.5,.5)],[(0,"UN CORTE",GREEN)],[("limpio","METAL LIMPIO",1400,"v")]),
e=plano([(0,AP,.6,.8,1.15,.02,.52,.55),("retírala",GA,.05,.80,1.05,.02,.5,.5)],[(0,"¿Y MIENTRAS SUELDAS?",YEL),("retírala","SOLO UN POCO",WHITE),("gas","SIN SALIR DEL GAS",GREEN)],[]),
f=plano([(0,GR,.2,.62,1.10,.02,.5,.5)],[(0,"PÁSALE UN TRAPO",GREEN)],[("grasa","LA GRASA TAMBIÉN ENTRA",1400,"r")]),
h=cierre(CO,2.2,.25,"¿TÚ LA CORTAS?"))
hacer(D,PL,lambda T,Q:[("golpe_metal_seco",T["a"]+1.88,.9),("golpe_metal_seco",T["d"]+1.0,.9)],lambda T,Q:[("gas_siseo_loop",T["b"],T["b"]+1.,.16),("gas_siseo_loop",T["e"],T["f"],.16)],125)
