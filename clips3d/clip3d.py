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
        s.J=json.load(open(f"{D}/{id}.cam.json")); s.dur=len(s.F)/30
    def _k(s,t,vel): return min(max(0,t*vel*30),len(s.F)-1)
    def _M(s,zoom,cx,cy,espejo):
        M=np.array([[zoom,0,W/2-zoom*cx*W],[0,zoom,H/2-zoom*cy*H]],np.float32); M[0,2]=min(0,max(W-zoom*W,M[0,2])); M[1,2]=min(0,max(H-zoom*H,M[1,2]))
        if espejo: M[0]=[-M[0,0],0,W-M[0,2]]
        return M
    def frame(s,t,vel=1.,espejo=False,zoom=1.,cx=.5,cy=.6,tono=None):
        im=cv2.imdecode(s.F[int(round(s._k(t,vel)))],1)
        if zoom!=1 or espejo: im=cv2.warpAffine(im,s._M(zoom,cx,cy,espejo),(W,H),flags=cv2.INTER_CUBIC)
        if tono: im=cv2.merge([cv2.convertScaleAbs(c,alpha=a) for c,a in zip(cv2.split(im),tono)])
        return im
    def punto(s,t,p,vel=1.,espejo=False,zoom=1.,cx=.5,cy=.6):
        I=s.J[int(round(s._k(t,vel)))]; v=I["view"]; x,y,z=[v[i][0]*p[0]+v[i][1]*p[1]+v[i][2]*p[2]+v[i][3] for i in range(3)]; k=H/2*I["lens"]/18/max(1e-3,-z); X,Y=W/2+x*k,H/2-y*k
        M=s._M(zoom,cx,cy,espejo); return M[0,0]*X+M[0,2],M[1,1]*Y+M[1,2]
    def arco(s,t,vel=1.,**k):
        a=s.J[int(round(s._k(t,vel)))]["arcs"]; return s.punto(t,list(a.values())[0][:3],vel,**k) if a else None
