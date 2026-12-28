import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/culata"; CU,AB,AC,HO,TI,RE,FR,BU,LI=[Clip("rc_"+x) for x in("culata","abre","aceite","horno","tigalu","regla","fresa","burb","lista")]
PL=dict(
a=plano([(0,CU,.0,.85,1.03,.012,.5,.5),("#1",CU,3.0,.12,1.12,.02,.48,.5),("prueba",BU,.3,1.,1.05,.01,.5,.5)],[(0,"SE HA RAJADO",WHITE),("#1","¿SE SALVA?",YEL),("prueba","LA PRUEBA FINAL",RED)],[("válvulas","ENTRE LAS VÁLVULAS",1400,"r"),("aluminio","ES ALUMINIO",1400,"n")]),
b=plano([(0,AB,.1,.76,1.04,.012,.5,.5)],[(0,"FUERA LA GRIETA",YEL)],[("asientos","SIN LOS ASIENTOS",1400,"n"),("rastro","ENTERA",1400,"v")]),
c=plano([(0,HO,.2,1.,1.05,.02,.5,.5)],[(0,"AL HORNO",YEL)],[("entera","LA PIEZA ENTERA",1400,"n")]),
d=plano([(0,AC,.0,.78,1.04,.015,.5,.5)],[(0,"MIRA ESTO",WHITE),("suda","SUDA ACEITE",RED)],[("limpiarla","A LIMPIAR OTRA VEZ",1400,"n")]),
e=plano([(0,TI,.05,.78,1.04,.012,.5,.5)],[(0,"AHORA SÍ",YEL)],[("tig","TIG",1400,"n"),("alterna","EN ALTERNA",1400,"v")]),
f=plano([(0,TI,3.62,.12,1.08,.02,.45,.5),("#1",RE,.2,1.,1.03,.01,.5,.5)],[(0,"TODAVÍA NO SIRVE",RED),("#1","SE HA DOBLADO",WHITE)],[("asienta","PASA LA LUZ",1400,"r")]),
g=plano([(0,FR,.35,1.25,1.03,.01,.5,.5)],[(0,"SE FRESA",YEL)],[("plana","PLANA",1400,"v")]),
i=plano([(0,BU,.0,1.,1.03,.012,.5,.5),("ninguna+-.3",LI,1.4,.9,1.05,.012,.5,.5)],[(0,"LA PRUEBA",YEL),("ninguna+-.3","SE HA SALVADO",GREEN)],[("presión","AIRE A PRESIÓN",1400,"n"),("burbujas","SIGUE RAJADA",1400,"r"),("ninguna+-.3","SIN BURBUJAS",1400,"v")]),
h=cierre(LI,.2,.22,"¿SOLDAR O CAMBIAR?"))
hacer(D,PL,lambda T,Q:[("impacto_grave",T["a"]+cu(Q["a"],"rajado"),.6)],lambda T,Q:[("radial_corte",T["b"]+.2,T["c"]-.6,.10),("arco_soldadura_loop",T["e"]+.1,T["f"],.13),("radial_corte",T["g"],T["i"]-.2,.08)],132)
