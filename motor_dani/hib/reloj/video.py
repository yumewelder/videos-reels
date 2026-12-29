import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/reloj"; BA,VA,GA,DO,ME=[Clip("g_"+x) for x in("bares","vacia","gatillo","dos","medidor")]
def tf(c,t,P,C,ct,kw):
    for x,w,a,b,B in((-1.18,"bares","BAR","LO QUE QUEDA",WHITE),(1.18,"litros","L/min","LO QUE SALE",YEL)):
        w0=cu(P,w); t>=w0 and (lambda p:(pill(c,a,p[0],p[1]-265,58,DARK,WHITE,pop(t,w0)),pill(c,b,p[0],p[1]+300,52,B,DARK,pop(t,w0+.25))))(C.punto(ct,(x,-.3,2.55),**kw))
    t2=P["fr"][1]["t"]
    if t>t2: pill(c,"Chuleta gratis en mi perfil",400,1290,52,ORANGE,DARK,pop(t,t2+.4)); pill(c,"SÍGUEME",400,1400,60,WHITE,DARK,pop(t,cu(P,"sígueme"))); sticker(c,"asentir",t,905,1475+560*(1-eo((t-t2-.1)/.4)),.62,face=-1)
PL=dict(
a=plano([(0,BA,.0,1.1,1.0,.0,.5,.5),("#1",BA,3.3,.2,1.10,.03,.5,.48)],[(0,"NO SON LITROS",YEL),("#1","SON 20 BARES",RED)],[("veinte","MARCA 20",1400,"n"),("poca","CASI VACÍA",1400,"r")]),
b=plano([(0,VA,.0,.62,1.04,.012,.5,.5)],[(0,"LO QUE HAY DENTRO",WHITE)],[("doscientos","LLENA: 200 bar",1400,"v"),("quedas","SIN GAS",1400,"r")]),
c=plano([(0,GA,.2,.24,1.04,.012,.5,.5),("#1",GA,1.30,1.,1.08,.02,.5,.5)],[(0,"ESTOS SON LOS LITROS",YEL),("cerrada","SIN GAS, NO MARCA",RED),("#1","ABRE EL GAS",WHITE)],[("sale","8 LITROS",1400,"v")]),
d=plano([(0,GA,3.0,.2,1.20,.03,.5,.48)],[(0,"MARCA 8",WHITE),("seguro","¿Y LLEGAN 8?",YEL)],[]),
e=plano([(0,ME,.5,1.0,1.10,.015,.5,.5),("#1",ME,.0,1.0,1.02,.02,.5,.55)],[(0,"LLEGAN 5",RED),("#1","EN LA BOQUILLA",YEL)],[("fuga","BUSCA LA FUGA",1400,"r")]),
f=plano([(0,BA,3.4,.12,1.30,.03,.5,.5)],[(0,"¿BAR Y BAR?",YEL)],[("tuyo","NO MIDE LITROS",1400,"r")]),
fin=plano([(0,DO,.2,.5,1.0,.0,.5,.5)],[(0,"GUÁRDATE ESTO",YEL),("#1","MÁNDASELO",WHITE)],[],tf))
hacer(D,PL,lambda T,Q:[("golpe_metal_seco",T["a"]+cu(Q["a"],"veinte"),.6),("clic_contador",T["fin"]+cu(Q["fin"],"bares"),.6),("clic_contador",T["fin"]+cu(Q["fin"],"litros"),.6)],lambda T,Q:[("gas_siseo_loop",T["c"]+cu(Q["c"],"#1")+.2,T["f"],.16)],137)
