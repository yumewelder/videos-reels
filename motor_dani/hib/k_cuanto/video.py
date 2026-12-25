import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_cuanto"
CO=Clip("e_corto"); RJ=Clip("x_al_rojo"); BG=desenfoque(CO.frame(1.2),.42)
def a(t,P):
    tc=P["dur"]-2.45; im=CO.frame(clamp(.1+.6*t,0,3.95),zoom=1.08+.02*t)
    def ov(c):
        velo(c); T1(c,"¿CUÁNTO CORDÓN SALE",t,320,96); T1(c,"DE UN ELECTRODO?",t,435,108,YEL)
        for i,s in enumerate(("10 cm","25 cm","50 cm")): pill(c,s,215+325*i,1400,72,WHITE,DARK,pop(t,.9+.18*i))
        cuenta3(c,t,tc,540,1180,120,.8)
    return im,ov
def tira(n,y0,y1): return skia.Image.fromarray(cv2.cvtColor(cv2.resize(np.hstack([cv2.imread(f"/home/claude/chuleta/{n}.jpg")[y0:y1,30:538]]*2),None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGBA))
TI=dict(bien=tira("c_bien",60,215),fino=tira("c_frio",60,215),ancho=tira("c_caliente",40,235))
def chapa(c,y,L,gr,col,k,rot=None):
    """cordón 3D visto desde arriba, que crece hasta L cm (0-40)"""
    X=lambda u:90+u*22.5; I=TI["bien" if gr==40 else "fino" if gr<40 else "ancho"]; h=95 if gr<=40 else 118
    rr(c,60,y-h-5,1020,y+h+10,18,(0,0,0),.5); c.save(); r_=skia.Path(); r_.addRoundRect(skia.Rect(60,y-h,1020,y+h),18,18); c.clipPath(r_,True); c.drawRect(skia.Rect(60,y-h,1020,y+h),PT((44,47,56))); hi=I.height(); sc=2*h/hi
    if L>.2:
        q=skia.Path(); q.addRoundRect(skia.Rect(X(0)-60,y-h,X(L),y+h),h*.75,h*.95); c.save(); c.clipPath(q,True); c.translate(60,y-h); c.scale(sc,sc); c.drawImage(I,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
    c.restore(); return X(L)-20
def b(t,P):
    q=eo((t-.15)/(P["dur"]-1.2)); L=25*q; t1=cuando(P,"veinte")-.15
    def ov(c):
        T1(c,"UNO DE 3,2 ENTERO",t,320,108); f=35-29*q; y=640; x0=140; e=x0+f*22.8
        rr(c,x0-90,y-17,x0+8,y+17,6,(170,176,192)); p=skia.Path(); p.addRoundRect(skia.Rect(x0,y-32,e,y+32),8,8); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y-32),skia.Point(0,y+32)],[skia.Color(232,212,170),skia.Color(150,128,94)])))
        c.drawCircle(e+4,y,62,PT((255,170,70),.55+.2*math.sin(t*30),blur=20)); c.drawCircle(e+2,y,20,PT((255,246,214)))
        x=chapa(c,900,L,40,ORANGE,1); c.drawCircle(x,900,60,PT((150,195,255),.7*(q<.995),blur=16)); c.drawCircle(x,900,24*(q<.995),PT(WHITE))
        rr(c,60,1010,1020,1092,12,YEL); [c.drawLine(90+i*22.5,1010,90+i*22.5,1010+(50 if i%5==0 else 26),PT(DARK,1,stroke=5 if i%5==0 else 3)) for i in range(41)]; [ts(c,str(i),90+i*22.5,1088,32,DARK) for i in range(0,41,10)]
        if t>=t1: pill(c,"DE 20 A 30 cm",W/2,1330,112,GREEN,DARK,pop(t,t1))
        else: pill(c,"%d cm"%round(L),W/2,1330,112,DARK,WHITE,1)
    return BG,ov
def cc(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        T1(c,"¿Y SI TE SALE…",t,310,104)
        for i,(y,L,g,n,r,q) in enumerate(((620,38,15,"EL DOBLE","VAS MUY RÁPIDO",.1),(1060,12,68,"LA MITAD","VAS MUY LENTO",t2))):
            k=eo((t-q)/.7)
            if k<=0: continue
            c.save(); c.translate(-1000*(1-eo((t-q)/.25)),0); ts(c,n,90,y-125,76,YEL,al="l"); chapa(c,y,L*k,g,ORANGE,1); c.restore(); pill(c,r,W/2,y+180,80,RED,WHITE,pop(t,cuando(P,"rápido" if i==0 else "lento")-.25))
    return BG,ov
def d(t,P):
    im=RJ.frame(clamp(.5+.5*t,0,RJ.dur-.05),zoom=1.08+.02*t,cx=.55,cy=.55)
    def ov(c): velo(c); T1(c,"MÍDELO EN EL PRÓXIMO",t,340,102,YEL); pill(c,"¿CUÁNTO TE SALE?",W/2,1390,92,YEL,DARK,pop(t,cuando(P,"dime")-.1))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("clic_contador",.9+.18*i,.6) for i in range(3)]+[("clic_contador",Q["a"]["dur"]-2.45+.8*i,.8) for i in range(3)]+[("ding_acierto",T["b"]+cuando(Q["b"],"veinte")-.1,.6),("golpe_metal_seco",T["c"]+cuando(Q["c"],"rápido")-.2,.6),("golpe_metal_seco",T["c"]+cuando(Q["c"],"lento")-.2,.6)],lambda T,Q:[("arco_soldadura_loop",0,T["b"]+Q["b"]["dur"]-1,.15),("arco_soldadura_loop",T["d"],T["d"]+Q["d"]["dur"],.12)],102)
