import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import coche
D="/home/claude/video/hib/tonelada2"; WT,FR,PEN=[Clip(x) for x in("w_tonelada","m_frio","x_corte_penetracion")]
def uno(c,t,P,C,ct,kw):
    a=WT.punto(ct,(-.55,-.28,4.34),**kw); b=WT.punto(ct,(.53,-.28,4.34),**kw); k=eo((t-.15)/.3)
    if k>0:
        m=((a[0]+b[0])/2,(a[1]+b[1])/2)
        for w_,col in((22,(6,9,18)),(11,YEL)):
            for p in(a,b): e=(m[0]+(p[0]-m[0])*k,m[1]+(p[1]-m[1])*k); c.drawLine(*m,*e,PT(col,1,stroke=w_)); c.drawLine(e[0],e[1]-34,e[0],e[1]+34,PT(col,1,stroke=w_))
        pill(c,"1 cm",m[0],m[1]+88,74,YEL,DARK,pop(t,.3))
def kg(n0,n1,w,d=.7):
    def f(c,t,P,C,ct,kw): q=eo(clamp((t-cu(P,w))/d)); v=int(round((n0+(n1-n0)*q)/10)*10); k=pop(t,.05); s=f"{v} kg"; c.save(); c.translate(W/2,1290); c.scale(k,k); rr(c,-300,-112,300,122,44,(0,0,0),.5); rr(c,-300,-120,300,112,44,YEL); ts(c,s,0,50,sz(s,150,520),DARK); c.restore()
    return f
K3=kg(500,950,"casi",1.0)
def fin(c,t,P,C,ct,kw):
    K3(c,t,P,C,ct,kw) if t<P["fr"][1]["t"] else (coche(c,300,1290,pop(t,cu(P,"coche"))*1.05),tx(c,"=",560,1315,130,WHITE,1),pill(c,"1 cm",800,1280,110,ORANGE,DARK,pop(t,cu(P,"centímetro"))))
PL=dict(
a=plano([(0,WT,.05,.12,1.04,.012,.5,.45)],[(0,"COLGAMOS PESO",WHITE),("#1","¿CUÁNTO AGUANTA?",YEL)],[("número","DI UN NÚMERO",1400,"n")],uno),
b=plano([(0,WT,.85,.10,1.15,.03,.5,.45)],[(0,"100 KILOS",WHITE),("entera","NI SE ENTERA",GREEN)],[],kg(0,100,"cien",.4)),
c=plano([(0,WT,1.25,.14,1.10,.02,.5,.5)],[(0,"UN CABALLO",WHITE),("sigue","AHÍ SIGUE",GREEN)],[],kg(100,500,"quinientos",.8)),
d=plano([(0,PEN,.12,.25,1.10,.02,.5,.55)],[(0,"PERO OJO",YEL)],[("entrado","QUE ENTRE EN LAS DOS",1400,"v")]),
e=plano([(0,FR,1.75,.62,1.08,.02,.5,.55)],[(0,"SI SE QUEDA ENCIMA",WHITE),("suelta","SE SUELTA",RED)],[]),
f=plano([(0,WT,1.7,.75,1.04,.01,.5,.5)],[(0,"¿Y LA BIEN HECHA?",WHITE),("casi","CASI UNA TONELADA",YEL)],[],fin),
g=plano([(0,WT,3.0,.12,1.12,.01,.5,.5)],[(0,"Y YA LLEVA MARGEN",GREEN),("cuelgues","NO CUELGUES NADA",RED)],[("calcularlo","SIN CALCULARLO",1260,"r"),("tirón","UN TIRÓN MULTIPLICA",1400,"n")]),
h=cierre(WT,3.2,.1,"¿HABÍAS ACERTADO?",mandar="MÁNDASELO",chu="Guía gratis en mi perfil"))
hacer(D,PL,lambda T,Q:[("golpe_metal_seco",T["b"]+cu(Q["b"],"cien")+.3,.7),("golpe_metal_seco",T["c"]+cu(Q["c"],"quinientos")+.6,.8),("martillo_yunque",T["e"]+.97,.8),("chapa_cae_clang",T["e"]+1.85,.45),("impacto_grave",T["f"]+cu(Q["f"],"casi")+.9,1.),("impacto_grave",T["e"]+cu(Q["e"],"suelta"),.6)],lambda T,Q:[("arco_soldadura_loop",T["d"],T["e"],.14)],126)
