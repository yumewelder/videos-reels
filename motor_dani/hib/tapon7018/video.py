import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla; from ex26 import *
D="/home/claude/video/hib/tapon7018"; TO,CO,GO,CE,TR=[Clip(x) for x in("n_toca","n_corte","n_golpe","e_cebar","n_tres")]
def cx_(c,t,P,C,ct,kw):
    q=lambda *p:C.punto(ct,p,**kw)
    for s,p3,tp,w,dx in(("ALAMBRE",(0,-.2,1.15),"n","alambre",-255),("ESCORIA",(0,-.1,.36),"r","escoria",270)):
        p=q(*p3); k=eo((t-cu(P,w))/.3)
        if k<=.01: continue
        x=p[0]+dx; c.drawLine(p[0],p[1],x,p[1],PT((6,9,18),k,stroke=18)); c.drawLine(p[0],p[1],x,p[1],PT(YEL,k,stroke=9)); c.drawCircle(p[0],p[1],15,PT(YEL,k)); B,G=TP[tp]; pill(c,s,min(max(x,200),880),p[1],56,B,G,pop(t,cu(P,w)))
PL=dict(
a=plano([(0,TO,.1,.78,1.05,.02,.5,.5)],[(0,"7018",YEL),("nada","NO ENCIENDE",RED)],[("toca","TOCA Y NADA",1400,"n")]),
b=plano([(0,CO,.1,.5,1.22,.01,.5,.59)],[(0,"LA PUNTA, POR DENTRO",WHITE),("#1","NO PASA CORRIENTE",RED)],[],cx_),
c=plano([(0,GO,.0,.82,1.04,.01,.5,.5)],[(0,"FRÓTALA",YEL),("vuelves","METAL A LA VISTA",GREEN)],[("lima","CON UNA LIMA",1400,"n"),("salta","SALTA EL TAPÓN",1400,"v")]),
d=plano([(0,CE,.45,.75,1.04,.01,.5,.5)],[(0,"COMO UNA CERILLA",YEL),("enciende","ENCIENDE",GREEN)],[]),
e=plano([(0,TO,1.15,.55,1.10,.02,.5,.5)],[(0,"¿SIN LIMA?",WHITE)],[("golpe","GOLPE SECO EN CEMENTO",1400,"o"),("pasarte","SIN PASARTE",1400,"r")]),
f=plano([(0,TR,.3,.5,1.10,.02,.45,.45)],[(0,"REVESTIMIENTO ROTO",RED)],[("sin","SUELDA SIN PROTECCIÓN",1400,"r")]),
fin=plano([(0,TR,2.4,.15,1.05,.01,.5,.5)],[(0,"¿CÓMO ESTÁ?",YEL),("#1","MÁNDASELO",WHITE)],[],fint(("LA PUNTA","QUÉ HACES"),(("Tapada","lima o golpe"),("Metal a la vista","a soldar"),("Rota de un lado","en un recorte"),("Se pega siempre","sube amperios")),(300,755),h=140),osc=.38))
hacer(D,PL,lambda T,Q:[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)]+[("golpe_metal_seco",T["a"]+(h-.1)/.78,.5) for h in(.55,1.55,2.55) if (h-.1)/.78<Q["a"]["dur"]-.1]+[("arco_encendido_zap",T["d"]+.95,.6)],lambda T,Q:[("arco_soldadura_loop",T["d"]+1.0,T["e"],.20)],148)
