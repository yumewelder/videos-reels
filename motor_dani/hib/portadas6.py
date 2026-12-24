import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
def base(n,dy=0,z=1.,cx=540,cy=960):
    im=cv2.imread(f"/home/claude/video/b3d/bib/t_k_{n}/p000.jpg"); im=cv2.warpAffine(im,np.float32([[z,0,540-z*cx],[0,z,960-z*cy+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a,s,c=lienzo(im); velo(c,0,760,235); velo(c,1920,1500,225); return a,s,c
def fin(a,c,n): pill(c,"TIPS DANI",W/2,1735,40,ORANGE,DARK); cv2.imwrite(f"/home/claude/video/hib/{n}/portada.jpg",a[...,:3],[1,93])
a,s,c=base("feo2",10); tx(c,"¿CUÁL ES",W/2,360,150,WHITE); tx(c,"EL TUYO?",W/2,510,160,YEL); fin(a,c,"feo2")
a,s,c=base("todos",40); tx(c,"5 COSAS QUE",W/2,360,128,WHITE); tx(c,"HACEMOS TODOS",W/2,500,104,YEL); sticker(c,"nervioso",.6,245,1590,1.15); pill(c,"¿QUEMARÁ?",690,1500,84,WHITE,DARK); fin(a,c,"todos")
