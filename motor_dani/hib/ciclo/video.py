import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra2d import *
D="/home/claude/video/hib/ciclo"; MA=Clip("m_arco"); CO=Clip("e_corto"); PP=Clip("p_pasadas"); HL=Clip("m_hilo_largo")
BG=desenfoque(MA.frame(1.),.42); BGF=cv2.convertScaleAbs(cv2.cvtColor(cv2.cvtColor(BG,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),alpha=.9); BGF[...,0]=cv2.add(BGF[...,0],34)
def maq(c,x,y,k,t,on=True,amp="200",luz=0.,s=1.):
    """frontal de máquina con pantalla, piloto térmico y rejilla"""
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k*s,k*s); rr(c,-300,-230,306,262,44,(0,0,0),.5); p=skia.Path(); p.addRoundRect(skia.Rect(-300,-240,300,240),40,40); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-240),skia.Point(0,240)],[skia.Color(255,150,50),skia.Color(190,84,14)]))); c.drawPath(p,PT((8,11,20),.95,stroke=8)); rr(c,-90,-286,90,-262,12,(30,36,52)); rr(c,-90,-286,-66,-236,6,(30,36,52)); rr(c,66,-286,90,-236,6,(30,36,52)); rr(c,-250,-190,60,10,20,(14,18,30)); ts(c,amp if on else "- -",-95,-50,150,(90,240,150) if on else (120,50,50)); ts(c,"A",20,-20,54,(90,240,150) if on else (120,50,50))
    c.drawCircle(165,-90,72,PT((30,36,52))); a=math.radians(200); c.drawLine(165,-90,165+52*math.cos(a),-90+52*math.sin(a),PT(WHITE,1,stroke=10))
    for i in range(5): rr(c,-250,60+30*i,60,76+30*i,8,(110,46,6))
    b=luz*(.6+.4*math.sin(t*14)); 
    if b>0: c.drawCircle(165,95,70,PT((255,200,40),.7*b,blur=26))
    c.drawCircle(165,95,34,PT((255,214,60) if b>.3 else (90,70,30))); c.drawCircle(165,95,34,PT((8,11,20),.9,stroke=6)); ts(c,"!",165,113,54,DARK); ts(c,"TEMP",165,190,42,WHITE); c.restore()
def hook(t,P):
    tp=cuando(P,"para")-.12; t2=P["fr"][1]["t"]; ap=ss(t,tp,tp+.10); im=MA.frame(clamp(.2+.8*min(t,tp)+.10*max(0,t-tp),0,3.95),zoom=1.08+.02*t,cx=.48,cy=.58)
    if ap>0: g=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),3),cv2.COLOR_BGR2GRAY); g=cv2.convertScaleAbs(cv2.min(g,120),alpha=.42); im=cv2.addWeighted(im,1-ap,cv2.merge([cv2.add(g,10),g,g]),ap,0)
    def ov(c):
        tit(c,t,"LA MÁQUINA","SE PARA SOLA",110,122)
        if t>tp: maq(c,W/2,960,pop(t,tp)*1.18,t,False,luz=1.); 
        if t>t2: pill(c,"NO ESTÁ ROTA",W/2,1400,96,GREEN,(8,30,16),pop(t,t2+.05))
    return im,ov
def placa(t,P):
    ta=cuando(P,"doscientos")-.12; ts_=cuando(P,"sesenta")-.12
    def ov(c):
        tx(c,"MIRA SU PLACA",W/2,320,112,WHITE,min(1,t/.1)); z=(1+.02*t)*pop(t,.05); c.save(); c.translate(W/2,880); c.scale(z,z); c.rotate(-1.5+.8*math.sin(t*1.7)); rr(c,-440,-350,448,372,34,(0,0,0),.5); p=skia.Path(); p.addRoundRect(skia.Rect(-440,-360,440,360),30,30); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(-440,-360),skia.Point(440,360)],[skia.Color(222,226,234),skia.Color(168,176,192),skia.Color(212,218,228)]))); c.drawPath(p,PT((8,11,20),.95,stroke=7)); [c.drawCircle(x,y,16,PT((90,98,116))) for x in(-400,400) for y in(-320,320)]
        ts(c,"SOLDADORA INVERTER",0,-250,56,(40,46,62)); 
        for y,l,v,t0 in((-190,"CORRIENTE","200 A",ta),(70,"CICLO","60 %",ts_)):
            k=ss(t,t0,t0+.15); rr(c,-390,y,390,y+226,24,(255,214,60) if k>.5 else (240,242,246)); rr(c,-390,y,390,y+226,24,(40,46,62),.8,6); ts(c,l,-360,y+136,54,(40,46,62),al="l",mx=300); ts(c,v,365,y+158,142+10*k,DARK,al="r",mx=420)
        c.restore()
    return BG,ov
def bloques(c,x,y,n,k,t,on=99,r=84,sep=182,nc=5,col=(255,120,40)):
    """diez minutos: n soldando (llama) y el resto enfriando"""
    for i in range(10):
        q=pop(t,k+.035*i,.2)
        if q<=.01: continue
        X=x+(i%nc-(nc-1)/2)*sep; Y=y+(i//nc)*sep; a=i<n and i<on; c.save(); c.translate(X,Y); c.scale(q,q); rr(c,-r+3,-r+9,r+3,r+11,26,(0,0,0),.45); f=(i<n) and a; b=(i>=n) and i<on; rr(c,-r,-r,r,r,26,col if f else (70,150,230) if b else (40,48,70)); ts(c,str(i+1),0,r*.40,r*1.08,DARK if f else WHITE,a=1 if(f or b) else .5); c.restore()
def reloj(t,P):
    t2=P["fr"][1]["t"]-.05; ts_=cuando(P,"soldar")-.6; on=clamp((t-ts_)/.13,0,6) if t<t2 else 6+clamp((t-t2-.2)/.18,0,4); fr=ss(t,t2,t2+.3); im=cv2.convertScaleAbs(MA.frame(clamp(.3+.7*t,0,3.95),zoom=1.1),alpha=.50) if fr<.01 else cv2.addWeighted(cv2.convertScaleAbs(MA.frame(clamp(.3+.7*t,0,3.95),zoom=1.1),alpha=.50),1-fr,BGF,fr,0)
    def ov(c):
        velo(c,0,500,190); tx(c,"DE CADA 10 MINUTOS",W/2,310,88,WHITE,min(1,t/.1)); bloques(c,W/2,640,6,.10,t,int(on)); 
        pill(c,"6 SOLDANDO",W/2,1050,96,ORANGE,DARK,pop(t,ts_+.55)); pill(c,"4 ENFRIANDO",W/2,1250,96,(70,150,230),WHITE,pop(t,t2+.35))
    return im,ov
def baja(t,P):
    t2=P["fr"][1]["t"]; tc=cuando(P,"ciento")-.1; tp=cuando(P,"sin")-.15; n=6 if t<t2 else 6+4*ss(t,tc,tp+.2); im=cv2.convertScaleAbs(CO.frame(clamp(.2+.55*t,0,3.95),zoom=1.08+.01*t),alpha=.55); a=lerp(200,150,ss(t,.3,1.6) if t<t2 else 1.)
    def ov(c):
        velo(c,0,500,190); tx(c,"BAJA AMPERIOS",W/2,310,112,WHITE,min(1,t/.1)); maq(c,W/2,680,pop(t,.05)*.92,t,True,str(int(round(a/5)*5)) if a>150.1 else "150"); bloques(c,W/2,1090,int(n+.001),.25,t,int(n+.001) if n>6 else 10,70,150)
        if t>tp: pill(c,"SIN PARAR",W/2,1405,88,GREEN,(8,30,16),pop(t,tp))
    return im,ov
def trampa(t,P):
    t2=P["fr"][1]["t"]; t3=P["fr"][2]["t"]; tv=cuando(P,"veinte")-.1; im=cv2.convertScaleAbs(HL.frame(clamp(.1+.38*t,0,3.95),zoom=1.08),alpha=.42)
    def ov(c):
        velo(c,0,520,200); tx(c,"LA TRAMPA",W/2,300,130,RED,min(1,t/.1)); tx(c,"AL COMPRAR",W/2,410,96,WHITE,min(1,t/.1))
        for y,t0,n,pc,ok,tk in((480,.25,6,"60 %",1,.35),(960,t2,2,"20 %",0,tv)):
            if tarj(c,50,y,1030,y+440,pop(t,t0),(24,30,48),borde=GREEN if ok else RED if t>tv else (90,100,126)):
                ts(c,"200 A",100,y+150,128,WHITE,al="l",mx=430); k=pop(t,tk); 
                if k>.01: c.save(); c.translate(800,y+108); c.scale(k,k); ts(c,pc,0,42,138,GREEN if ok else RED,mx=400); c.restore()
                r=40
                for i in range(10):
                    q=pop(t,(tk+.1 if ok else t3-.05)+.035*i,.2); X=112+i*95; f=i<n; 
                    if q>.01: c.save(); c.translate(X,y+262); c.scale(q,q); rr(c,-r,-r,r,r,14,ORANGE if f else (60,90,130)); ts(c,str(i+1),0,18,48,DARK if f else (150,170,200)); c.restore()
                ts(c,f"{n} MIN DE CADA 10",540,y+392,62,WHITE,a=ss(t,(tk+.3 if ok else t3+.3),(tk+.5 if ok else t3+.5))); c.restore()
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]; im=cv2.convertScaleAbs(MA.frame(clamp(.2+.5*t,0,3.95),zoom=1.05+.012*t),alpha=.42)
    def ov(c): tx(c,"CICLO DE TRABAJO",W/2,310,96,YEL,min(1,t/.1)); tabla(c,t,420,("PONE","SUELDAS","PARAS"),(("20 %","2 min","8 min"),("40 %","4 min","6 min"),("60 %","6 min","4 min"),("100 %","sin parar","–")),(200,530,850),h=124); tx(c,"De cada 10 min, a esos amperios",W/2,1095,44,(205,214,232),eo((t-.8)/.3)); pie(c,t,P,"¿QUÉ % TIENE LA TUYA?",t2,t3,y=1310)
    return im,ov
M=Montaje(D,dict(hook=hook,placa=placa,reloj=reloj,baja=baja,trampa=trampa,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
if __name__=="__main__":
    tp=w("hook","para")-.12
    ev=[("impacto_grave",tp,.9),("clic_contador",tp+.05,.9),("ding_acierto",f2("hook")+.1,.45),("clic_contador",w("placa","doscientos")-.1,.8),("clic_contador",w("placa","sesenta")-.1,.8)]+[("clic_contador",w("reloj","soldar")-.6+.13*i,.55) for i in range(6)]+[("golpe_metal_seco",f2("reloj")+.15+.18*i,.25) for i in range(4)]+[("clic_contador",T0["baja"]+.4+.25*i,.5) for i in range(5)]+[("ding_acierto",w("baja","sin")-.1,.6),("impacto_grave",T0["trampa"]+.1,.5),("clic_contador",f2("trampa"),.6),("golpe_metal_seco",w("trampa","veinte")-.1,.7)]+[("clic_contador",f2("trampa",2)+.05+.035*i,.35) for i in range(0,10,2)]+[("clic_contador",T0["cierre"]+.2+.1*i,.5) for i in range(4)]
    g=[("arco_mig_fritura",0,tp,.22),("arco_mig_fritura",T0["reloj"],f2("reloj"),.10),("arco_soldadura_loop",T0["baja"],T0["trampa"],.10)]; cli(M,Q,T0,D,ev,g)
