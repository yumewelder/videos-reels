"""texturas del ojo: sano y rojo. filas = ángulo desde la pupila (0..pi), columnas = giro"""
import numpy as np,cv2
W,H=2048,2048; r=np.random.default_rng(7); th=np.linspace(0,np.pi,H)[:,None]*np.ones((1,W)); ph=np.linspace(0,2*np.pi,W,endpoint=False)[None]*np.ones((H,1))
def ns(sx,sy,s): a=np.random.default_rng(s).normal(size=(H,W)).astype(np.float32); a=np.hstack([a,a,a]); a=cv2.GaussianBlur(a,(0,0),sigmaX=sx,sigmaY=sy)[:,W:2*W]; return a/a.std()
P,I=.17,.46; fib=ns(3,60,1)*.5+ns(9,120,2)*.5; crip=ns(22,22,3); q=np.clip((th-P)/(I-P),0,1)
c1=np.array([.80,.52,.16]); c2=np.array([.10,.34,.52]); c3=np.array([.04,.14,.28]); k=np.clip((q-.05+.06*fib)/.38,0,1)[...,None]; iris=c1*(1-k)+c2*k; k2=np.clip((q-.62)/.38,0,1)[...,None]; iris=iris*(1-k2)+c3*k2; iris=iris*(1+.32*fib+.14*crip)[...,None]; iris*=(1-.85*np.clip((q-.90)/.10,0,1))[...,None]
def ven(n,wmax,seed,off):
    L=np.zeros((H,W*3),np.uint8); g=np.random.default_rng(seed)
    def rama(x,y,a,w,d):
        for _ in range(400):
            if y<(I+off)*H/np.pi or w<.6: return
            a+=g.normal(0,.20); a=np.clip(a,-1.15,1.15)*.97; x2=x+math_s(a)*9*(1/max(.35,np.sin(y/H*np.pi))); y2=y-np.cos(a)*9; cv2.line(L,(int(x*8),int(y*8)),(int(x2*8),int(y2*8)),255,max(1,int(round(w))),cv2.LINE_AA,3); x,y=x2,y2; w*=.990
            if d<4 and g.random()<.045: rama(x,y,a+g.choice([-1,1])*g.uniform(.4,.9),w*.68,d+1)
    math_s=np.sin
    for _ in range(n): rama(W+g.uniform(0,W),g.uniform(.52,.66)*H,g.normal(0,.2),g.uniform(.5,1)*wmax,0)
    a=np.maximum(np.maximum(L[:,:W],L[:,W:2*W]),L[:,2*W:]).astype(np.float32)/255; return cv2.GaussianBlur(a,(0,0),1.1)
def ojo(n,w,rojo):
    s=np.array([.86,.83,.80])*np.ones((H,W,3)); s*=(1+.012*crip)[...,None]; ros=np.clip((.30 if rojo else .05)+(.10*ns(60,60,9) if rojo else 0)+(.28*np.exp(-((th-I)/.16)**2) if rojo else 0),0,.72)[...,None]; s=s*(1-ros)+np.array([.80,.20,.17])*ros; v=ven(n,w,5,.02 if rojo else .30); v2=cv2.GaussianBlur(v,(0,0),5); s=s*(1-.35*np.clip(v2*1.8,0,1))[...,None]+np.array([.7,.10,.08])*(.35*np.clip(v2*1.8,0,1))[...,None]; v=(v*(.95 if rojo else .55))[...,None]; s=s*(1-v)+np.array([.56,.03,.035])*v
    e=np.clip((th-I+.02)/.05,0,1)[...,None]; C=iris*(1-e)+s*e; lm=np.exp(-((th-I)/.035)**2)[...,None]; C=C*(1-.55*lm); p=np.clip((th-P+.004*fib)/.02,0,1)[...,None]; C=C*p+.004; return (np.clip(C,0,1)[...,::-1]*255).astype(np.uint8)
cv2.imwrite("ojo_sano.png",ojo(14,2.8,0)); cv2.imwrite("ojo_rojo.png",ojo(34,4.6,1)); print("ok")
