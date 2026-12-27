import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_sol"; JU=Clip("s_junto"); SO=Clip("s_sol"); CO=Clip("s_columnas"); MI=Clip("s_mini")
def num(n): return f"{n:,}".replace(",",".")
def a(t,P):
    im=JU.frame(clamp(.05+.80*t,0,3.95),zoom=1.02+.03*t)
    def ov(c): velo(c); T1(c,"MÁS CALIENTE",t,310,120); T1(c,"QUE EL SOL",t,446,146,YEL)
    return im,ov
def b(t,P):
    q=cuando(P,"cinco")-.15; im=SO.frame(clamp(.05+.80*t,0,3.95),zoom=1.02+.02*t); n=int(round(5500*eo(clamp((t-q)/.7))/100)*100)
    def ov(c): velo(c); T1(c,"EL SOL, POR FUERA",t,330,112); k=pop(t,q); pill(c,num(n)+" °C",W/2,1390,130,YEL,DARK,k)
    return im,ov
_x0,_x1,_y0,_y1=int(W/2*.16),int(W-W/2*.16),int(1500*.16),int(1500+(H-1500)*.84); _m=np.zeros((H,W),np.uint8); _m[_y0+22:_y1-22,_x0+22:_x1-22]=255; _m=cv2.cvtColor(cv2.GaussianBlur(_m,(0,0),9),cv2.COLOR_GRAY2BGR)
def borde(im): b=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H)); return cv2.add(cv2.multiply(im,_m,scale=1/255.),cv2.multiply(b,255-_m,scale=1/255.))
def cc(t,P):
    ct=clamp(.05+.84*t,0,3.95); kw=dict(zoom=1.0); im=CO.frame(ct,**kw); K,Y0=.84,1500; im=cv2.warpAffine(im,np.float32([[K,0,W/2*(1-K)],[0,K,Y0*(1-K)]]),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); im=borde(im); pj=lambda p:(lambda v:(W/2+(v[0]-W/2)*K,Y0+(v[1]-Y0)*K))(CO.punto(ct,p,**kw)[:2]); q=cuando(P,"casi")-.1; ss_=lambda x,a,b:(lambda u:u*u*(3-2*u))(clamp((x-a)/(b-a)))
    def ov(c):
        velo(c,0,430); T1(c,"CASI EL DOBLE" if t>q else "EL ARCO TIG",t-q if t>q else t,320,124,GREEN if t>q else WHITE)
        for x,h,t0,t1,l,col in((-1.62,1500,.1,.7,"ACERO LÍQUIDO",ORANGE),(0,5500,.45,1.3,"EL SOL",YEL),(1.62,10000,.95,2.5,"EL ARCO",(120,190,255))):
            z=h*6.0/10000*ss_(ct,t0,t1); X,Y=pj((x,-.3,.22+z)); X=min(max(X,165),915); k=pop(ct,t0+.05); pill(c,num(int(round(h*ss_(ct,t0,t1)/100)*100))+" °C",X,max(Y-70,500),58,col,DARK,k); Xb,Yb=pj((x,-.8,-.05))
            if k>.02: pill(c,l,min(max(Xb,190),900),min(Yb+90,1410),42 if x>-1 else 33,WHITE,DARK,k)
    return im,ov
def d(t,P):
    q=P["fr"][1]["t"]-.05; im=MI.frame(clamp(.1+.80*t,0,3.95),zoom=1.04+.03*t)
    def ov(c): velo(c); T1(c,"Y MIDE ESTO",t,330,132); pill(c,"UNOS MILÍMETROS",W/2,1260,84,WHITE,DARK,pop(t,cuando(P,"mil")-.15)); pill(c,"¿LO SABÍAS?",W/2,1400,96,YEL,DARK,pop(t,q))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("impacto_grave",.15,.6),("ding_acierto",T["b"]+cuando(Q["b"],"cinco")+.5,.45),("clic_contador",T["c"]+.1,.6),("clic_contador",T["c"]+.55,.6),("clic_contador",T["c"]+1.1,.6),("impacto_grave",T["c"]+2.9,.6),("clic_contador",T["d"]+cuando(Q["d"],"mil")-.15,.7)],lambda T,Q:[("arco_soldadura_loop",0,T["b"],.12),("gas_siseo_loop",0,T["b"],.10),("arco_soldadura_loop",T["d"],T["d"]+Q["d"]["dur"],.12)],117)
