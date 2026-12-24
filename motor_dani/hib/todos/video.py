import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/todos"; CE=Clip("e_cebar"); DF=Clip("d_deforma"); RJ=Clip("x_al_rojo"); AG=Clip("e_agujero"); RA=Clip("r_radial"); AB=Clip("x_corte_abombado"); BG=desenfoque(CE.frame(2.4),.5)
def cuentas(c,t,n,t0=0.):
    """marcador personal: cinco casillas"""
    rr(c,150,205,930,318,56,(8,12,24),.82)
    for i in range(5):
        x=250+145*i; on=i<n; k=1+(.35*math.exp(-6*(t-t0))*(t>t0) if i==n-1 else 0); c.save(); c.translate(x,261); c.scale(k,k); c.drawCircle(0,0,44,PT(YEL if on else (52,62,92))); ts(c,str(i+1),0,20,56,DARK if on else (150,160,190)); c.restore()
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=CE.frame(clamp(.75+.55*t,0,3.95),zoom=1.08+.02*t,cx=.5,cy=.55)
    def ov(c):
        tit(c,t,"5 COSAS QUE HACEMOS","TODOS",92,190); 
        if t>cuando(P,"nadie")-.15 and t<t2: slam(c,"Y NADIE ADMITE",t,cuando(P,"nadie")-.15,1390,ORANGE,130)
        if t>=t2: pill(c,"¿CUÁNTAS HACES TÚ?",W/2,1390,82,YEL,DARK,pop(t,t2))
        sticker(c,"nervioso" if t<t2 else "senalar",t,870,1290,.8,face=-1)
    return im,ov
def cosa(n,frase,clip1,clip2,remate,col,gesto,sx=880):
    def f(t,P):
        t2=P["fr"][1]["t"]-.05; im=clip1(t) if t<t2 else clip2(t-t2)
        def ov(c):
            velo(c,0,720,240); cuentas(c,t,n,.12); [cab(c,s,t+1,430+118*i,104,YEL if i==len(frase)-1 else WHITE) for i,s in enumerate(frase)]
            if t>t2: pill(c,remate,W/2,1395,80,col,WHITE if col==RED else DARK,pop(t,t2+.25)); sticker(c,gesto,t,sx,1330+600*(1-eo((t-t2)/.3)),.78,face=-1 if sx>540 else 1)
        return im,ov
    return f
fr=lambda C_,a,v,z=1.08,cx=.5,cy=.55:(lambda x:C_.frame(clamp(a+v*x,0,C_.dur-.05),zoom=z+.02*x,cx=cx,cy=cy))
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; R=("Puntito sin careta","Tocar a ver si quema","Apurar hasta la pinza","«Eso se rellena»","«Con la radial, perfecto»")
    def ov(c):
        cab(c,"¿CUÁNTAS HACES TÚ?",t+1,300,104,YEL)
        for i,s in enumerate(R):
            k=eo((t-.05-.07*i)/.25); y=350+128*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+8,1030,y+116,28,(0,0,0),.45); rr(c,50,y,1030,y+108,28,(240,243,249)); badge(c,i+1,125,y+54,1,44); ts(c,s,200,y+74,58,DARK,al="l",mx=790); c.restore()
        pill(c,"DIME TU NÚMERO",320,1130,60,YEL,DARK,pop(t,.55)*(1+.03*math.sin(t*6)))
        if t>t2: pill(c,"MÁNDASELO AL DE LAS 5",410,1262,54,ORANGE,DARK,pop(t,t2+.1))
        if t>t3: pill(c,"Guía gratis en mi perfil",360,1392,46,DARK,WHITE,pop(t,t3+.1))
        sticker(c,"verguenza" if t<t2 else "senalar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1)
    return oscuro(CE.frame(clamp(1.6+.3*t,0,3.95),zoom=1.05+.01*t),.4),ov
M=Montaje(D,dict(hook=hook,uno=cosa(1,("UN PUNTITO","SIN CARETA"),fr(CE,.85,.75),fr(CE,2.6,.4,1.25),"ARENA EN LOS OJOS",RED,"llorar"),
 dos=cosa(2,("TOCAR A VER","SI QUEMA"),fr(DF,.1,.6),fr(DF,1.5,.6,1.15),"QUEMABA",RED,"sorpresa"),
 tres=cosa(3,("APURAR HASTA","LA PINZA"),fr(RJ,.6,.9),fr(RJ,2.6,.5,1.15),"5 cm Y A LA BASURA",ORANGE,"negar",195),
 cuatro=cosa(4,("«ESO SE","RELLENA»"),fr(AG,.5,.55),fr(AG,1.6,.9,1.1),"AGUJERO MÁS GRANDE",RED,"facepalm"),
 cinco=cosa(5,("«CON LA RADIAL,","PERFECTO»"),fr(RA,.3,1.1),fr(AB,1.2,.7,1.2,.45,.55),"POR DENTRO, IGUAL",RED,"encogerse"),cierre=cierre))
T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; N5=("uno","dos","tres","cuatro","cinco")
M.cortes+=[round((f2(i)-.05)*30) for i in N5]
if __name__=="__main__":
    ev=[("impacto_grave",T0["hook"]+cuando(Q["hook"],"nadie")-.15,.7),("clic_contador",f2("hook"),.6)]+[("clic_contador",T0[i]+.12,.9) for i in N5]+[("golpe_metal_seco",f2(i)+.25,.65) for i in N5]+[("arco_encendido_zap",T0["uno"]+.45,.5)]+[("clic_contador",T0["cierre"]+.05+.07*i,.45) for i in range(5)]
    g=[("arco_soldadura_loop",.35,T0["uno"],.10),("arco_soldadura_loop",T0["uno"]+.45,f2("uno"),.15),("arco_soldadura_loop",T0["tres"],T0["cuatro"],.13),("arco_soldadura_loop",T0["cuatro"],f2("cuatro"),.13),("radial_corte",T0["cinco"],f2("cinco"),.14)]; cli(M,Q,T0,D,ev,g)
