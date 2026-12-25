import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/tonelada"; WT=Clip("w_tonelada"); FR=Clip("m_frio"); PE=Clip("x_corte_penetracion"); BG=desenfoque(WT.frame(3.6),.5)
def hook(t,P):
    ct=clamp(.05+.26*t,0,1.); kw=dict(zoom=1.04+.012*t,cx=.5,cy=.45); im=WT.frame(ct,**kw)
    def ov(c):
        velo(c,0,640,235); cab(c,"¿CUÁNTO PESO AGUANTA",t+1,310,92); cab(c,"1 CENTÍMETRO?",t+1,430,128,YEL); a=WT.punto(ct,(-.55,-.28,4.34),**kw); b=WT.punto(ct,(.53,-.28,4.34),**kw); k=eo((t-.15)/.3)
        if k>0:
            m=((a[0]+b[0])/2,(a[1]+b[1])/2); 
            for w_,col in((22,(6,9,18)),(11,YEL)):
                for p in(a,b): e=(m[0]+(p[0]-m[0])*k,m[1]+(p[1]-m[1])*k); c.drawLine(*m,*e,PT(col,1,stroke=w_)); c.drawLine(e[0],e[1]-34,e[0],e[1]+34,PT(col,1,stroke=w_))
            pill(c,"1 cm",m[0],m[1]+88,74,YEL,DARK,pop(t,.3))
    return im,ov
def opc(t,P):
    im=WT.frame(clamp(.95+.14*t,0,3.95),zoom=1.10+.02*t,cx=.5,cy=.5)
    def ov(c):
        velo(c,0,640,235); cab(c,"¿TÚ QUÉ DICES?",t+1,340,122,YEL)
        for i,(s,p) in enumerate((("100 kg","cien"),("500 kg","quinientos"),("MÁS","más"))): pill(c,s,W/2,1060+168*i,100,WHITE,DARK,pop(t,cuando(P,p)-.12))
    return im,ov
def dato(t,P):
    t2=P["fr"][1]["t"]-.05; ct=clamp(1.35+.95*t if t<t2 else 1.35+.95*t2+.12*(t-t2),0,3.95); im=WT.frame(ct,zoom=1.04+.01*t)
    def ov(c):
        velo(c,0,560,235); ta=cuando(P,"tonelada")-.12; p=WT.punto(ct,(0,-1.98,-3.1),zoom=1.04+.01*t)
        if t<ta: cab(c,"BIEN HECHA…",t+1,340,124)
        else: cab(c,"CASI UNA TONELADA",t-ta+.02,340,108,YEL); pill(c,"950 kg",p[0],p[1],78,YEL,DARK,pop(t,ta)*(t<=t2))
        if t>t2: coche(c,300,1335,pop(t,cuando(P,"coche")-.15)*1.05); tx(c,"=",560,1360,130,WHITE,min(1,(t-t2)/.2)); pill(c,"1 cm",800,1325,110,ORANGE,DARK,pop(t,cuando(P,"centímetro")-.15))
    return im,ov
def margen(t,P):
    t2=P["fr"][1]["t"]-.05
    def ov(c):
        cab(c,"Y YA LLEVA MARGEN",t+1,320,108); x0,x1=90,990; L=lambda k:x0+(x1-x0)*k
        for y,n,v,k,col,t0 in((560,"LO QUE CALCULA LA NORMA","950 kg",.62,GREEN,.25),(860,"LO QUE HACE FALTA PARA ROMPERLA","MÁS",.94,ORANGE,t2+.1)):
            q=eo((t-t0)/.7); ts(c,n,x0,y-28,46,WHITE,al="l",mx=900,a=min(1,max(0,(t-t0+.1)/.2))); rr(c,x0,y,x1,y+120,26,(34,42,66)); q>0 and rr(c,x0,y,L(k*q),y+120,26,col); q>.5 and ts(c,v,L(k*q)-30,y+84,76,DARK,al="r")
        q=eo((t-.9)/.3); q>0 and [c.drawLine(L(.62),566+22*i,L(.62),577+22*i,PT(WHITE,q,stroke=6)) for i in range(20)]; tx(c,"garganta 4 mm · acero S275 · Eurocódigo 3",W/2,1110,40,(205,214,232),eo((t-.5)/.3)); sticker(c,"explicar",t,900,1490,.62,face=-1)
    return BG,ov
def pero(t,P):
    t2=P["fr"][1]["t"]-.05
    if t<t2: im=PE.frame(PE.dur*clamp(.12+.24*t,0,.97),zoom=1.10+.02*t,cx=.5,cy=.55)
    else: x=t-t2; im=FR.frame(clamp(1.75+.62*x,0,3.95),zoom=1.08+.02*x,cx=.5,cy=.55)
    def ov(c):
        velo(c)
        if t<t2: cab(c,"CON UNA CONDICIÓN",t+1,340,112,YEL); pill(c,"QUE ENTRE EN LAS DOS",W/2,1395,78,GREEN,DARK,pop(t,cuando(P,"entre")-.12))
        else: cab(c,"SI SE QUEDA ENCIMA",t-t2+1,340,108); pill(c,"SE SUELTA DE UN GOLPE",W/2,1395,74,RED,WHITE,pop(t,cuando(P,"suelta")-.12))
    return im,ov
def ojo(t,P):
    t2=P["fr"][1]["t"]-.05; tg=cuando(P,"golpe")-.1; s=0 if t<t2 else 16*math.sin((t-t2)*9)*math.exp(-(t-t2)*.7); y=0 if t<tg else 26*math.exp(-(t-tg)*4)*math.sin((t-tg)*34); im=WT.frame(clamp(2.6+.22*t,0,3.95),zoom=1.12+.01*t,cx=.5,cy=.5); im=cv2.warpAffine(im,np.float32([[1,0,s],[0,1,y]]),(W,H),borderMode=cv2.BORDER_REFLECT_101)
    def ov(c):
        velo(c,0,620,240)
        if t<t2: cab(c,"NO CUELGUES NADA",t+1,320,112,RED); cab(c,"SIN CALCULARLO",t+1,435,112)
        else: cab(c,"TIRÓN O GOLPE",t-t2+1,340,122,YEL); pill(c,"MULTIPLICAN LA CARGA",W/2,1395,76,RED,WHITE,pop(t,cuando(P,"multiplicar")-.15))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        velo(c,0,620,220); cab(c,"¿CUÁNTO HABÍAS DICHO?",t+1,310,96,YEL)
        for i,(a,b,col) in enumerate((("100 kg","te quedaste corto",(200,60,20)),("500 kg","casi el doble",(200,110,10)),("950 kg","¡acertaste!",(20,130,60)))):
            k=eo((t-.1-.12*i)/.25); y=420+190*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,60,y+10,1020,y+168,34,(0,0,0),.45); rr(c,60,y,1020,y+158,34,(255,236,200) if i==2 else (240,243,249)); ts(c,a,110,y+106,86,DARK,al="l"); ts(c,b,975,y+100,56,col,al="r",mx=500); c.restore()
        if t>t2: pill(c,"MÁNDASELO",310,1150,72,ORANGE,DARK,pop(t,t2+.1))
        if t>t3: pill(c,"Guía gratis en mi perfil",370,1290,48,DARK,WHITE,pop(t,t3+.1))
        sticker(c,"pensar" if t<t2 else "senalar",t,915,1480+560*(1-eo((t-.6)/.4)),.62,face=-1)
    return oscuro(WT.frame(clamp(3.0+.12*t,0,3.95),zoom=1.05+.008*t),.42),ov
M=Montaje(D,dict(hook=hook,opc=opc,dato=dato,margen=margen,pero=pero,ojo=ojo,cierre=cierre)); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2("pero")-.05)*30)]
if __name__=="__main__":
    ev=[("clic_contador",.3,.7)]+[("clic_contador",w("opc",p)-.1,.8) for p in("cien","quinientos","más")]+[("impacto_grave",w("dato","tonelada")-.12,1.),("clic_contador",w("dato","coche")-.15,.6),("clic_contador",w("dato","centímetro")-.15,.6),("clic_contador",T0["margen"]+.3,.5),("clic_contador",f2("margen")+.1,.5),("ding_acierto",w("pero","entre")-.1,.5),("martillo_yunque",f2("pero")-.05+.97,.8),("chapa_cae_clang",f2("pero")+1.8,.45),("impacto_grave",T0["ojo"]+.05,.6),("golpe_metal_seco",w("ojo","golpe")-.1,.8)]+[("clic_contador",T0["cierre"]+.1+.12*i,.5) for i in range(3)]
    cli(M,Q,T0,D,ev,[("arco_soldadura_loop",T0["pero"],f2("pero"),.14)])
