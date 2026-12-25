import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/coste"
JE=Clip("j_esquina"); MO=Clip("n_monedas"); EC=Clip("e_corto"); RA=Clip("r_radial"); UM=Clip("u_montaje"); ES=Clip("e_escoria"); SU=Clip("v_sube"); BG=desenfoque(EC.frame(1.5),.42); EUR=(26,120,70)
def reloj(c,x,y,r,q,k,s=None):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,12,r+16,PT((0,0,0),.5,blur=16)); c.drawCircle(0,0,r+14,PT(ORANGE)); c.drawCircle(0,0,r,PT((246,247,250))); p=skia.Path(); p.moveTo(0,0); p.arcTo(skia.Rect(-r+14,-r+14,r-14,r-14),-90,min(359.9,360*q),False); p.close(); c.drawPath(p,PT(ORANGE,.45))
    for i in range(12): a=math.radians(30*i); c.drawLine((r-34)*math.sin(a),-(r-34)*math.cos(a),(r-14)*math.sin(a),-(r-14)*math.cos(a),PT(DARK,1,stroke=9))
    a=math.radians(360*q); c.drawLine(0,0,(r-48)*math.sin(a),-(r-48)*math.cos(a),PT(DARK,1,stroke=15)); c.drawCircle(0,0,19,PT(DARK)); c.restore()
def billete(c,x,y,a,k,s="€"):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); rr(c,-120,-60,120,68,14,(0,0,0),.4); rr(c,-120,-64,120,64,14,(96,190,130)); rr(c,-104,-48,104,48,10,(210,240,220),1,5); ts(c,s,0,30,86,(20,90,54)); c.restore()
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=JE.frame(clamp(.2+.6*t,0,3.95),zoom=1.04+.02*t)
    def ov(c):
        velo(c,0,620,235); cab(c,"1 METRO DE CORDÓN",t+1,320,100); cab(c,"¿CUÁNTO CUESTA?",t+1,440,116,YEL)
        if t>t2: x=t-t2; [billete(c,(150+197*i+40*math.sin(x*3+i))%1080,560+((i*271)%500)+(330*x*(.7+.13*(i%4)))%900,18*math.sin(x*3+i*2),.9) for i in range(6)]; pill(c,"PIERDES DINERO",W/2,1395,92,RED,WHITE,pop(t,cuando(P,"perdiendo")-.12))
    return im,ov
def caso(t,P):
    im=EC.frame(clamp(.2+.6*t,0,3.95),zoom=1.06+.02*t)
    def ov(c): velo(c); cab(c,"LA CUENTA",t+1,330,140,YEL); pill(c,"1 METRO",W/2,1240,84,WHITE,DARK,pop(t,cuando(P,"metro")-.1)); pill(c,"ELECTRODO DE 3,2",W/2,1395,84,ORANGE,DARK,pop(t,cuando(P,"electrodo")-.1))
    return im,ov
XS=(-1.95,0,1.95)
def mon(t0,v,zx,zz,zy,j,lab,val,col,tv):
    def f(t,P):
        ct=clamp(t0+v*t,0,3.95); kw=dict(zoom=zz+.03*t,cx=zx,cy=zy); im=MO.frame(ct,**kw)
        def ov(c): velo(c); cab(c,lab,t+1,330,130); pill(c,val,W/2,1320,130,col,DARK if col!=RED else WHITE,pop(t,tv))
        return im,ov
    return f
def arco(t,P):
    im=EC.frame(clamp(1.4+.6*t,0,3.95),zoom=1.12+.02*t,espejo=True)
    def ov(c): velo(c); cab(c,"ARCO ENCENDIDO",t+1,330,112); reloj(c,W/2,720,185,.133*ss(t,.2,1.9),pop(t,.05)); pill(c,"8 MINUTOS",W/2,1395,104,YEL,DARK,pop(t,cuando(P,"ocho")-.15))
    return im,ov
def pero(t,P):
    t2,t3=P["fr"][1]["t"]-.05,P["fr"][2]["t"]-.05; a,b=cuando(P,"puntear")-.25,cuando(P,"cepillar")-.2
    S=[(0,RA,.6,"LIMPIAR"),(a,UM,1.1,"PUNTEAR"),(t2,ES,.55,"PICAR"),(b,ES,2.3,"CEPILLAR Y REPASAR")]; i=sum(t>=s[0] for s in S)-1; q=S[i]; x=t-q[0]
    im=q[1].frame(clamp(q[2]+.85*x,0,q[1].dur-.05),zoom=1.05+.03*x) if t<t3 else BG
    def ov(c):
        if t<t3: velo(c); cab(c,q[3],x+.02,330,128,YEL); reloj(c,870,1230,120,lerp(.133,.40,clamp(t/t3)),1.)
        else: cab(c,"EN TOTAL",t-t3+1,330,130); reloj(c,W/2,860,290,lerp(.40,.50,ss(t,t3,t3+.6)),pop(t,t3)); pill(c,"MEDIA HORA",W/2,1370,120,RED,WHITE,pop(t,cuando(P,"media")-.12))
    return im,ov
def total(t,P):
    t2=P["fr"][1]["t"]-.05; te=cuando(P,"eres")-.12; ct=clamp(1.0+1.05*t,0,3.95); kw=dict(zoom=1.0,cx=.5,cy=.5); im=MO.frame(ct,**kw)
    def ov(c):
        velo(c); cab(c,"TU TIEMPO: 15 €" if t<t2 else "LO CARO…",t+1 if t<t2 else t-t2+1,330,120,YEL)
        if t>=t2:
            for j,(s,y0) in enumerate((("LUZ",.25),("MATERIAL",.75),("TÚ",3.4))): x,y=MO.punto(ct,(XS[j],-.2,y0),**kw); pill(c,s,x,y-60,52 if j<2 else 84,WHITE if j<2 else YEL,DARK,pop(t,t2+.25+.25*j if j<2 else te))
        t>te and slam(c,"ERES TÚ",t,te,1390,YEL,170)
    return im,ov
def gordo(t,P):
    t2=P["fr"][1]["t"]-.05; m=eo((t-t2)/.5)
    def tri(c,x,y,a,col,al=1.): p=skia.Path(); p.moveTo(x,y); p.lineTo(x+a,y); p.lineTo(x,y-a); p.close(); c.drawPath(p,PT(col,al)); c.drawPath(p,PT((6,9,18),.9*al,stroke=7))
    def ov(c):
        cab(c,"¿EL DOBLE DE GORDO?" if t<t2 else "4 VECES MÁS METAL",t+1 if t<t2 else t-t2+1,330,100,WHITE if t<t2 else RED)
        for x0,a,k in((95,150,1.),(500,300,eo((t-.6)/.4))):
            if k<=0: continue
            y0=1010; rr(c,x0-40,y0+4,x0+430 if a>200 else x0+290,y0+62,8,(140,148,166),k); rr(c,x0-44,y0-420,x0,y0+62,8,(166,174,190),k)
            if a<200: tri(c,x0+2,y0+2,a,ORANGE)
            elif t<t2: tri(c,x0+2,y0+2,a*k,ORANGE)
            else:
                b=150; pc=((ORANGE),(255,190,70),(255,96,60),(255,160,110)); g=14*m; X,Y=x0+2,y0+2
                for i,(pts,col) in enumerate((((0,0),(b,0),(0,-b)),((b,0),(2*b,0),(b,-b)),((0,-b),(b,-b),(0,-2*b)),((b,0),(b,-b),(0,-b))) and zip((((0,0),(b,0),(0,-b)),((b,0),(2*b,0),(b,-b)),((0,-b),(b,-b),(0,-2*b)),((b,0),(b,-b),(0,-b))),pc)):
                    ox,oy=((0,0),(g*2,0),(0,-g*2),(g,-g))[i]; p=skia.Path(); p.moveTo(X+pts[0][0]+ox,Y+pts[0][1]+oy); [p.lineTo(X+u+ox,Y+v+oy) for u,v in pts[1:]]; p.close(); c.drawPath(p,PT(col)); c.drawPath(p,PT((6,9,18),.9,stroke=6)); mx=X+sum(q[0] for q in pts)/3+ox; my=Y+sum(q[1] for q in pts)/3+oy; ts(c,str(i+1),mx,my+20,58,DARK,a=m)
        pill(c,"1",190,1180,90,WHITE,DARK,1.); pill(c,"DOBLE" if t<t2 else "×4",690,1180,90,YEL if t<t2 else RED,DARK if t<t2 else WHITE,pop(t,.7) if t<t2 else pop(t,t2+.1)); pill(c,"4× METAL · MÁS TIEMPO",W/2,1390,66,RED,WHITE,pop(t,t2+.5))
    return BG,ov
def consejo(t,P):
    t2=cuando(P,"cobra",0)-.1; t2=max(t2,P["fr"][0]["w"][-3][1]-.1)
    def ov(c):
        cab(c,"CÓBRALO BIEN",t+1,340,130,YEL)
        for i,(s,o,t0) in enumerate((("POR ELECTRODOS",0,.1),("POR HORAS",1,t2))): k=pop(t,t0); y=560+360*i; tarj(c,70,y,1010,y+290,k) and (ts(c,s,130,y+178,100,DARK,al="l",mx=620),stamp(c,o,870,y+145,1.05),c.restore())
    return BG,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"1 METRO DE CORDÓN",t+1,300,104,YEL)
        for i,(a,b) in enumerate((("Luz","céntimos"),("Electrodos","1–2 €"),("Tu media hora","15 €"),("TOTAL","unos 17 €"))):
            k=eo((t-.05-.07*i)/.25); y=350+162*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+9,1030,y+150,30,(0,0,0),.45); rr(c,50,y,1030,y+142,30,(255,226,150) if i==3 else (240,243,249)); ts(c,a,100,y+95,70,DARK,al="l",mx=520); ts(c,b,985,y+95,74,RED if i==3 else EUR,al="r",mx=400); c.restore()
        tx(c,"Ejemplo a 30 €/hora, garganta de 4 mm, sin contar la chapa",W/2,1040,34,(205,214,232),eo((t-.7)/.3)); pie(c,t,P,"¿A CUÁNTO COBRAS TÚ?",t2,t3,y=1310)
    return oscuro(JE.frame(clamp(1.+.4*t,0,3.95)),.4),ov
M=Montaje(D,dict(hook=hook,caso=caso,luz=mon(.205,.0,.17,1.55,.62,0,"LA LUZ","CÉNTIMOS",GREEN,.35),elec=mon(.70,.03,.5,1.42,.62,1,"ELECTRODOS","1–2 €",GREEN,.9),arco=arco,pero=pero,total=total,gordo=gordo,consejo=consejo,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; wd=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("pero",2)-.05)*30),round((T0["pero"]+cuando(Q["pero"],"puntear")-.25)*30),round((f2("pero")-.05)*30)]
if __name__=="__main__":
    ev=[("impacto_grave",wd("hook","perdiendo")-.1,.8),("clic_contador",wd("caso","metro")-.1,.6),("clic_contador",wd("caso","electrodo")-.1,.6),("ding_acierto",T0["luz"]+.3,.4),("ding_acierto",T0["elec"]+.45,.4),("ding_acierto",T0["elec"]+.9,.4),("clic_contador",wd("arco","ocho")-.1,.7),("radial_corte",T0["pero"]+.05,.35,.9),("arco_encendido_zap",wd("pero","puntear")-.1,.5),("picar_escoria",f2("pero"),.5),("cepillo_alambre",wd("pero","cepillar")-.1,.4,1.2),("impacto_grave",wd("pero","media")-.1,.8)]+[("clic_contador",T0["total"]+.12*i,.5) for i in range(14)]+[("impacto_grave",wd("total","eres")-.1,1.),("golpe_metal_seco",f2("gordo")+.1,.7),("golpe_metal_seco",T0["consejo"]+.2,.5),("ding_acierto",T0["consejo"]+Q["consejo"]["fr"][0]["w"][-3][1],.5)]+[("clic_contador",T0["cierre"]+.07*i,.4) for i in range(4)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",0,f2("hook"),.12),("arco_soldadura_loop",T0["caso"],T0["luz"],.12),("arco_soldadura_loop",T0["arco"],T0["pero"],.12)])
