import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
D="/home/claude/video/hib/argon"; SG=Clip("t_sin_gas"); CA=Clip("g_caudal"); CT=Clip("t_corte"); BG=desenfoque(CT.frame(1.),.38)
def hook(t,P):
    t1=cuando(P,"abres")-.12; t2=P["fr"][1]["t"]-.05
    if t<t1: im=SG.frame(clamp(2.0+.8*t,0,3.95),zoom=1.12+.02*t,cx=.45,cy=.62)
    elif t<t2: im=CA.frame(clamp(.5+1.0*(t-t1),0,3.95),zoom=1.05)
    else: im=SG.frame(clamp(2.7+.7*(t-t2),0,3.95),zoom=1.35+.03*(t-t2),cx=.40,cy=.66)
    def ov(c):
        tit(c,t,"¿SALE NEGRO?","NO ABRAS MÁS",112,124)
        if t<t1: pill(c,"CORDÓN NEGRO",W/2,1390,80,DARK,WHITE,pop(t,.1))
        elif t<t2: pill(c,"MÁS ARGÓN…",W/2,1390,88,CY,DARK,pop(t,t1))
        else: slam(c,"¡PEOR!",t,cuando(P,"peor")-.2,1390,RED,190)
    return im,ov
def flujo(m,a,b,col):
    def f(t,P):
        def ov(c):
            chorro(c,t,m); cab(c,a,t,310,124,YEL); pill(c,b(P)[0],W/2,1400,84,col,WHITE,pop(t,b(P)[1]))
        return BG,ov
    return f
def cuanto(t,P):
    q=[P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05]; im=oscuro(CA.frame(clamp(.4+.5*t,0,3.95),zoom=1.05+.01*t),.5)
    def ov(c):
        cab(c,"MIRA EL NÚMERO",t,310,112); cab(c,"DE TU TOBERA",t,430,112,YEL)
        if t<q[0]: k=pop(t,cuando(P,"número")-.1); badge(c,"6",W/2,880,k,190+6*math.sin(t*6)); tx(c,"?",850,960,220,WHITE,min(1,k)) if k>.1 else 0
        for i,(n,l) in enumerate((("6","6–8"),("8","8–11"))):
            y=740+370*i; k=pop(t,q[i]) if i or t>=q[0] else 0
            if tarj(c,70,y-150,1010,y+150,k,borde=ORANGE if sum(t>=z for z in q)-1==i else None): badge(c,n,230,y,1,104); ts(c,l,650,y+36,170,DARK,mx=440); ts(c,"litros por minuto",650,y+112,52,(80,88,110)); c.restore()
    return im,ov
def sigue(t,P):
    t2=P["fr"][1]["t"]; im=oscuro(SG.frame(clamp(2.4+.35*t,0,3.95),zoom=1.12+.02*t,cx=.45,cy=.6),.6)
    def ov(c):
        cab(c,"¿SIGUE NEGRO?",t,320,124,YEL)
        if t<t2: pill(c,"NO SUBAS MÁS",W/2,860,104,RED,WHITE,pop(t,cuando(P,"no")-.1))
        for i,(s,p) in enumerate((("CORRIENTE DE AIRE","corriente"),("FUGA EN LA MANGUERA","fuga"))):
            k=pop(t,cuando(P,p)-.12); y=700+330*i
            if tarj(c,60,y-120,1020,y+120,k): badge(c,i+1,180,y,1,72); ts(c,s,280,y+28,80,DARK,al="l",mx=700); c.restore()
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c): cab(c,"LITROS SEGÚN TU TOBERA",t,300,96,YEL); tabla(c,t,370,("TOBERA","LITROS / MIN"),(("nº 4","4–6"),("nº 5","5–7"),("nº 6","6–8"),("nº 7","7–10"),("nº 8","8–11")),(290,740),h=116); tx(c,"orientativo, en taller y sin corriente",W/2,1095,42,(205,214,232),eo((t-.8)/.3)); pie(c,t,P,"¿CUÁNTOS LITROS USAS?",t2,t3,y=1320)
    return oscuro(CT.frame(clamp(.2+.5*t,0,3.95),zoom=1.05+.012*t),.4),ov
M=Montaje(D,dict(hook=hook,poco=flujo(0,"CON POCO GAS",lambda P:("ENTRA AIRE",cuando(P,"aire")-.1),RED),mucho=flujo(2,"CON DEMASIADO",lambda P:("REMOLINOS QUE METEN AIRE",cuando(P,"remolinos")-.1),RED),cuanto=cuanto,siguenegro=sigue,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((w("hook","abres")-.12)*30),round((f2("hook")-.05)*30)]
if __name__=="__main__":
    ev=[("clic_contador",w("hook","abres"),.7),("impacto_grave",w("hook","peor")-.2,.8),("impacto_grave",w("poco","aire")-.1,.5),("impacto_grave",w("mucho","remolinos")-.1,.6),("clic_contador",f2("cuanto"),.8),("clic_contador",f2("cuanto",2),.8),("golpe_metal_seco",w("siguenegro","no")-.1,.7),("clic_contador",w("siguenegro","corriente")-.1,.7),("clic_contador",w("siguenegro","fuga")-.1,.7)]+[("clic_contador",T0["cierre"]+.2+.1*i,.45) for i in range(5)]
    g=[("gas_siseo_loop",w("hook","abres"),f2("hook"),.22),("gas_siseo_loop",T0["poco"],T0["poco"]+Q["poco"]["dur"],.07),("gas_siseo_loop",T0["mucho"],T0["mucho"]+Q["mucho"]["dur"],.24)]; cli(M,Q,T0,D,ev,g)
