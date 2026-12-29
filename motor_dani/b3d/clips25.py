"""Inox con hierro: el cordón se raja, y las tres varillas (29/12/2026). bl/bin/python clips25.py <pct> <spp> <ids> [frames]"""
_s7=open("/home/claude/video/b3d/clips7.py").read(); _a7,_b7=_s7.rsplit('if __name__=="__main__":',1); exec(_a7)
attrmix(PMX.me.materials[0],"rj",(.003,.003,.003),1.,0.,0.); PMX.me.attributes.new("rj","FLOAT","POINT")
_jm=j_mixta
def j_raja(t,T):
    """unión de inox y hierro terminada: el cordón se raja a tirones por el centro (0,55 / 1,1 / 1,7 s)"""
    _jm(t,T); k=CX(t); c=gco(PMX.me); X,Y=c[:,0],c[:,1]; L=1.1*ss(t,.50,.60)+1.0*ss(t,1.1,1.2)+1.5*ss(t,1.7,1.84); tipx=1.25-L; w=.060*np.clip((X-tipx)/.7,0,1)**.6*(.55+.45*ss(t,.5,2.6))*(t>.5); y=Y-crk(X)
    g=np.where(w>1e-4,np.exp(-(y/np.maximum(w,1e-4))**4),0); c[:,2]-=.26*g; sco(PMX.me,c); sa(PMX.me,"rj",np.where(w>1e-4,np.clip(2*np.exp(-(y/np.maximum(w*1.4,1e-4))**8),0,1),0)); sh=sum(math.exp(-(t-h)*16)*.035 for h in(.52,1.12,1.74) if t>=h)
    camset((lerp(2.6,-1.2,k),lerp(-4.9,-4.2,k),lerp(5.6,4.7,k)),(lerp(.55,-.25,k)+sh*nz(T*30,1),.05,sh*.6),lerp(56,60,k),5,(lerp(.5,-.2,k),0,.1))
def lisa(t,T): _jm(t,T); sa(PMX.me,"rj",np.zeros(len(PMX.me.vertices)))
_vm=[mat("vr0",(.62,.25,.11),1,.25,bump=.04,scale=30),mat("vr1",(.52,.54,.58),1,.27,bump=.04,scale=30),mat("vr2",(.62,.62,.62),1,.20,bump=.03,scale=30)]
VR3=[cyl(.13,4.6,(0,0,0),m,(0,R(90),0),None,.012,40) for m in _vm]; [setattr(o,"rotation_mode","YXZ") for o in VR3]; YV=(-3.85,-3.10,-2.35)
def j_varillas(t,T):
    """la unión y tres varillas delante: la cobriza (1,0 s) y la segunda (1,9 s) ruedan fuera; la tercera se acerca al cordón (2,6-3,4 s)"""
    lisa(t,T); show(*VR3); k=CX(t); a=ss(t,1.0,1.7)**1.3; b=ss(t,1.9,2.6)**1.3; q=ss(t,2.6,3.4)
    P_=[(-.0,YV[0]-6*a),(0,YV[1]-6*b),(0,lerp(YV[2],-1.05,q))]
    for o,(x,y),y0,i in zip(VR3,P_,YV,range(3)): z=ZV+(.0 if i<2 else lerp(0,-ZV+.13,ss(t,2.6,3.0))); o.location=(x,y,z); o.rotation_euler=((y-y0)/.13,R(90),0)
    camset((lerp(-1.0,.8,k),lerp(-7.4,-5.8,q),lerp(10.6,9.0,q)),(0,lerp(-1.75,-.7,q),-.1),lerp(50,54,k),8,(0,-1.2,0))
ZV=-.88+.135
C=dict(j_raja=j_raja,j_varillas=j_varillas); FAST=dict(j_varillas=[(1.0,3.4)],j_raja=[(.5,.6),(1.1,1.2),(1.7,1.85)]); PASO={}
if __name__=="__main__": exec(_b7.replace("\n    ","\n").lstrip())
