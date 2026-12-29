import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *; from extra4 import tabla
D="/home/claude/video/hib/maquina"; CO,PA,VE,PL_,DO=[Clip("mq_"+x) for x in("corta","para","vent","placa","dos")]
def mins(c,n,y,t,k,col=ORANGE):
    """diez minutos: n soldando, el resto parada"""
    for i in range(10):
        q=pop(t,k+.05*i)
        if q<=.01: continue
        x=W/2+(i-4.5)*92; c.save(); c.translate(x,y); c.scale(q,q); rr(c,-40,-46,40,50,16,(0,0,0),.5); rr(c,-40,-50,40,46,16,col if i<n else (74,130,214)); f=F(48); s=str(i+1); c.drawString(s,-f.measureText(s)/2,15,f,PT(DARK if i<n else WHITE)); c.restore()
def dx(c,t,P,C,ct,kw):
    a,b=cu(P,"seis"),cu(P,"#2")
    if t<b: mins(c,6,1284,t,a)
    else: mins(c,10,1284,t,b+.3)
def ex(c,t,P,C,ct,kw):
    b=cu(P,"#1")
    if t>b: pill(c,"60 %",300,620,84,GREEN,DARK,pop(t,b)); pill(c,"20 %",800,690,84,RED,WHITE,pop(t,cu(P,"veinte"))); mins(c,2,1284,t,cu(P,"dos@2"),RED)
def fx(c,t,P,C,ct,kw):
    t2=P["fr"][1]["t"]
    tabla(c,t+.2,430,("PONE","SUELDAS","PARADA"),(("20 %","2 min","8 min"),("40 %","4 min","6 min"),("60 %","6 min","4 min"),("100 %","sin parar","-")),(230,540,850),h=128,hl=-1)
    tx(c,"de cada 10 minutos, a esos amperios",W/2,1150,40,(214,222,240))
    if t>t2: pill(c,"Chuleta gratis en mi perfil",400,1290,52,ORANGE,DARK,pop(t,t2+.4)); pill(c,"SÍGUEME",400,1400,60,WHITE,DARK,pop(t,cu(P,"sígueme"))); sticker(c,"asentir",t,905,1475+560*(1-eo((t-t2-.1)/.4)),.62,face=-1)
PL=dict(
a=plano([(0,CO,.45,.62,1.02,.02,.5,.5),("#1",PA,.0,.35,1.06,.03,.5,.5)],[(0,"SE CORTA EL ARCO",WHITE),("#1","Y SIGUE ENCENDIDA",YEL)],[]),
b=plano([(0,PA,.55,.72,1.10,.02,.5,.5)],[(0,"MIRA EL PILOTO",YEL)],[("caliente","DEMASIADO CALIENTE",1400,"r")]),
c=plano([(0,VE,.0,.7,1.04,.012,.5,.5)],[(0,"NO LA APAGUES",YEL),("#1","SE ENFRÍA SOLA",WHITE)],[("vuelve","VUELVE SOLA",1400,"v")]),
d=plano([(0,PL_,.0,.75,1.0,.0,.5,.5),("#1",PL_,1.7,.05,1.06,.012,.5,.5),("#2",PL_,2.0,1.1,1.06,.012,.5,.5)],[(0,"¿CUÁNTO AGUANTA?",WHITE),("#1","6 DE CADA 10",YEL),("#2","SIN PARAR",GREEN)],[("seis","6 SOLDANDO, 4 PARADA",1400,"o"),("#2+.3","10 DE CADA 10",1400,"v")],dx),
e=plano([(0,DO,.0,.33,1.0,.0,.5,.5),("#1",DO,1.15,.55,1.03,.012,.5,.5)],[(0,"OJO AL COMPRAR",YEL),("#1","NO SON IGUALES",RED)],[("dos@2","2 SOLDANDO, 8 PARADA",1400,"r")],ex),
fin=plano([(0,PA,3.0,.1,1.05,.01,.5,.5)],[(0,"MIRA LA TUYA",YEL),("#1","MÁNDASELO",WHITE)],[],fx,osc=.42))
hacer(D,PL,lambda T,Q:[("impacto_grave",T["a"]+.80,.7),("clic_contador",T["b"]+.2,.8)]+[("clic_contador",T["d"]+cu(Q["d"],"seis")+.05*i,.35) for i in range(0,10,2)]+[("clic_contador",T["fin"]+.1*i,.4) for i in range(4)],lambda T,Q:[("arco_soldadura_loop",0,.80,.26),("gas_siseo_loop",T["c"],T["d"],.10)],138)
