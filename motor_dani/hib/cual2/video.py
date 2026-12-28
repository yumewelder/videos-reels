import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/cual2"; CA,MA,RE,SU,TO,OX,GR,NI=[Clip(x) for x in("c_caja","c_marca","c_reja","v_sube","w_tonelada","c_oxido","c_grieta","c_niquel")]
def ta(c,t,P,C,ct,kw):
    for i,(w,s) in enumerate((("chapa","CHAPA FINA"),("estructura","ESTRUCTURA"),("óxido","CON ÓXIDO"),("fundición","FUNDICIÓN"))):
        w0=cu(P,w)
        if t>=w0: x,y=C.punto(ct,(1.7,3.15-2.1*i,.88),**kw)[:2]; pill(c,s,x,y,56,YEL if i==3 else WHITE,DARK,pop(t,w0))
PL=dict(
a=plano([(0,CA,.12,.72,1.03,.012,.5,.5),("#1",CA,2.8,.22,1.22,.02,.45,.55),("último",GR,.2,.7,1.05,.02,.5,.5)],[(0,"SE HAN MEZCLADO",WHITE),("#1","¿CUÁL ES CUÁL?",YEL),("último","EL ÚLTIMO, ESTO",RED)],[]),
b=plano([(0,MA,.1,.8,1.05,.03,.45,.5)],[(0,"MIRA EL NÚMERO",YEL)],[]),
c=plano([(0,RE,.1,.85,1.06,.02,.5,.55)],[(0,"6013",YEL)],[("arranca","ARRANCA FÁCIL",1400,"n"),("chapa","CHAPA FINA Y TUBO",1400,"v")]),
d=plano([(0,SU,.3,.8,1.08,.02,.5,.55),("vigas",TO,1.2,.8,1.05,.0,.5,.5)],[(0,"7018",YEL)],[("peso","AGUANTA PESO",1400,"v"),("#1","SIEMPRE SECO",1400,"r")]),
e=plano([(0,OX,.1,.58,1.06,.02,.5,.55)],[(0,"6010",YEL)],[("fondo","ENTRA A FONDO",1400,"v"),("#1","MIRA TU MÁQUINA",1400,"r")]),
f=plano([(0,GR,1.8,.4,1.10,.02,.5,.55),("#2",NI,.2,1.05,1.05,.01,.5,.55)],[(0,"FUNDICIÓN RAJADA",WHITE),("#1","NINGUNO DE LOS 3",RED),("#2","NÍQUEL: ENi-CI",YEL)],[("cortos","CORDONES CORTOS",1400,"v"),("enfriar","DEJA ENFRIAR",1400,"n")]),
g=plano([(0,MA,1.2,.5,1.0,.0,.5,.5)],[(0,"GUÁRDATE ESTO",YEL)],[],ta,y=290),
h=cierre(CA,3.0,.1,"¿CUÁL GASTAS TÚ?"))
hacer(D,PL,lambda T,Q:[("golpe_metal_seco",T["a"]+x,.6) for x in(.75,1.0,1.3)]+[("clic_contador",T["g"]+cu(Q["g"],w),.6) for w in("chapa","estructura","óxido","fundición")],lambda T,Q:[("arco_soldadura_loop",T["c"],T["d"]+cu(Q["d"],"vigas"),.12),("arco_soldadura_loop",T["e"],T["f"],.14),("arco_soldadura_loop",T["f"]+cu(Q["f"],"#2"),T["g"],.12)],131)
