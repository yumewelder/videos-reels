"""Usar los clips 3D en un vídeo nuevo sin renderizar.
c=Clip("t_aporte"); im=c.frame(t,vel=1,espejo=False,zoom=1.0,cx=.5,cy=.6,tono=None)  -> BGR 1080x1920
c.punto(t,(x,y,z),...) -> posición en pantalla de un punto 3D, para anclar rótulos (arco: c.arco(t))
vel<1 cámara lenta; al terminar el clip se queda en el último fotograma. tono=(b,g,r) multiplica el color."""
import cv2,json,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1920
class Clip:
    def __init__(s,id):
        v=cv2.VideoCapture(f"{D}/{id}.mp4"); s.F=[]
        while True:
            ok,im=v.read()
            if not ok: break
            s.F.append(cv2.imencode(".jpg",im,[1,96])[1])
        s.J=json.load(open(f"{D}/{id}.cam.json")); s.dur=len(s.F)/30; s._fl={}; s._dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    def _img(s,k):
        """fotograma k (puede ser fraccionario): a cámara lenta crea los intermedios por flujo óptico, sin repetir"""
        i=int(k); a=k-i
        if a<.04 or i>=len(s.F)-1: return cv2.imdecode(s.F[i],1)
        if a>.96: return cv2.imdecode(s.F[i+1],1)
        A,B=cv2.imdecode(s.F[i],1),cv2.imdecode(s.F[i+1],1)
        if i not in s._fl:
            g=[cv2.resize(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(W//2,H//2),interpolation=cv2.INTER_AREA) for x in (A,B)]
            s._fl={i:[cv2.resize(s._dis.calc(p,q,None),(W,H))*2 for p,q in (g,g[::-1])]}   # solo el último par: cada uno ocupa 33 MB
        X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
        def w(im,fl,m): return cv2.remap(im,X-fl[...,0]*m,Y-fl[...,1]*m,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        a1,b1=w(A,s._fl[i][0],a),w(B,s._fl[i][1],1-a); o=cv2.addWeighted(a1,1-a,b1,a,0)
        # donde las dos versiones no coinciden (destellos, chispas) el flujo inventa fantasmas: ahí fundido simple
        d=cv2.resize(cv2.cvtColor(cv2.absdiff(a1,b1),cv2.COLOR_BGR2GRAY),(W//4,H//4),interpolation=cv2.INTER_AREA)
        m=cv2.resize(cv2.GaussianBlur(cv2.dilate(cv2.threshold(d,14,255,cv2.THRESH_BINARY)[1],None,iterations=3),(0,0),4),(W,H))
        m=cv2.merge([m,m,m]); l=cv2.addWeighted(A,1-a,B,a,0)
        return cv2.add(cv2.multiply(o,255-m,scale=1/255),cv2.multiply(l,m,scale=1/255))
    def _k(s,t,vel): return min(max(0,t*vel*30),len(s.F)-1)
    def _M(s,zoom,cx,cy,espejo):
        M=np.array([[zoom,0,W/2-zoom*cx*W],[0,zoom,H/2-zoom*cy*H]],np.float32); M[0,2]=min(0,max(W-zoom*W,M[0,2])); M[1,2]=min(0,max(H-zoom*H,M[1,2]))
        if espejo: M[0]=[-M[0,0],0,W-M[0,2]]
        return M
    def frame(s,t,vel=1.,espejo=False,zoom=1.,cx=.5,cy=.6,tono=None):
        im=s._img(s._k(t,vel))
        if zoom!=1 or espejo: im=cv2.warpAffine(im,s._M(zoom,cx,cy,espejo),(W,H),flags=cv2.INTER_CUBIC)
        if tono: im=cv2.merge([cv2.convertScaleAbs(c,alpha=a) for c,a in zip(cv2.split(im),tono)])
        return im
    def punto(s,t,p,vel=1.,espejo=False,zoom=1.,cx=.5,cy=.6):
        f=s._k(t,vel); i0=int(f); a=f-i0; I,I2=s.J[i0],s.J[min(i0+1,len(s.J)-1)]; v=(1-a)*np.array(I["view"])+a*np.array(I2["view"]); x,y,z=[v[i][0]*p[0]+v[i][1]*p[1]+v[i][2]*p[2]+v[i][3] for i in range(3)]; k=H/2*((1-a)*I["lens"]+a*I2["lens"])/18/max(1e-3,-z); X,Y=W/2+x*k,H/2-y*k
        M=s._M(zoom,cx,cy,espejo); return M[0,0]*X+M[0,2],M[1,1]*Y+M[1,2]
    def arco(s,t,vel=1.,**k):
        a=s.J[int(round(s._k(t,vel)))]["arcs"]; return s.punto(t,list(a.values())[0][:3],vel,**k) if a else None
