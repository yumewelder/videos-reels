import cv2,numpy as np,sys
N=1080; rng=np.random.default_rng(5); yy,xx=np.mgrid[0:N,0:N].astype(np.float32); cx=cy=N/2; rr=np.hypot(xx-cx,yy-cy)/(N/2)
def carga(p): a=cv2.imread(p,-1).astype(np.float32)/255; return cv2.resize(a,(N,N),interpolation=cv2.INTER_AREA)
def grad(c0,c1,x=cx,y=cy,k=1.): d=np.clip(np.hypot(xx-x,yy-y)/(N*.72)*k,0,1)[...,None]; d=d*d*(3-2*d); return (np.array(c0,np.float32)*(1-d)+np.array(c1,np.float32)*d)/255
def pon(bg,im,som=.45): 
    a=im[...,3:4]; sh=cv2.GaussianBlur(np.roll(im[...,3],(14,10),(0,1)),(0,0),26)[...,None]*som; o=bg*(1-sh); rgb=im[...,:3]; return o*(1-a)+rgb*1.0
def aro(o,col,w=.052): m=np.clip((rr-(1-w))/.006,0,1)[...,None]; return o*(1-m)+np.array(col,np.float32)/255*m
def chispas(o,x,y,n,L,a0,a1,g=1.):
    lay=np.zeros((N,N,3),np.uint8)
    for i in range(n):
        a=np.radians(rng.uniform(a0,a1)); d=rng.uniform(.12,1)*L; l=rng.uniform(14,60); p=(x+d*np.cos(a),y-d*np.sin(a)); q=(p[0]+l*np.cos(a),p[1]-l*np.sin(a)); cv2.line(lay,tuple(int(v) for v in p),tuple(int(v) for v in q),(90,190,255),int(rng.integers(2,6)),cv2.LINE_AA)
    f=lay.astype(np.float32)/255; return np.clip(o+f+cv2.GaussianBlur(f,(0,0),12)*1.1*g,0,1)
def halo(o,x,y,s,col,k): d=np.exp(-((xx-x)**2+(yy-y)**2)/(2*s*s))[...,None]; return np.clip(o+d*np.array(col,np.float32)/255*k,0,1)
A=carga("a.png"); B=carga("b.png"); g=lambda n,o: cv2.imwrite(n,(np.clip(o,0,1)*255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,4])
b1=grad((60,165,255),(0,84,232),cx,cy*.8); g("1_naranja.png",pon(b1,A))
b2=grad((112,66,30),(26,14,8),cx,cy*.85); b2=halo(b2,cx,cy*.9,300,(150,90,30),.45); b2=chispas(b2,cx,cy+250,150,560,10,170,.9); g("2_taller.png",aro(pon(b2,A,.3),(22,122,255)))
b3=grad((60,165,255),(0,84,232),cx,cy*.8); o=pon(b3,B); 
import json; vx,vy=json.load(open("arco.json")); f=np.zeros((N,N),np.float32)
for an in range(0,180,45): L=150 if an%90==0 else 78; c,s=np.cos(np.radians(an+8)),np.sin(np.radians(an+8)); u=(xx-vx)*c+(yy-vy)*s; w=-(xx-vx)*s+(yy-vy)*c; f=np.maximum(f,np.exp(-np.abs(u)/(L*.33))*np.exp(-(w/ (3.2+0*u))**2))
o=np.clip(o+f[...,None]*np.array([1,.97,.88],np.float32),0,1); o=halo(o,vx,vy,30,(255,250,235),1.); o=halo(o,vx,vy,105,(255,190,110),.55); g("3_careta.png",o)
