import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra2d import *; import importlib.util
def base(n,dy=0,z=1.,cx=540,cy=960):
    im=cv2.imread(f"/home/claude/video/b3d/bib/t_k_{n}/p000.jpg"); im=cv2.warpAffine(im,np.float32([[z,0,540-z*cx],[0,z,960-z*cy+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a,s,c=lienzo(im); velo(c,0,760,240); velo(c,1920,1400,235); return a,s,c
def fin(a,c,n): pill(c,"TIPS DANI",W/2,1735,40,ORANGE,DARK); cv2.imwrite(f"/home/claude/video/hib/{n}/portada.jpg",a[...,:3],[1,93])
def mod(n): 
    sp=importlib.util.spec_from_file_location(n,f"/home/claude/video/hib/{n}/video.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
a,s,c=base("tobera",0); tx(c,"TOBERA TIG",W/2,390,150,WHITE); tx(c,"¿CUÁNTOS LITROS?",W/2,540,94,YEL)
for i,(n,l) in enumerate(((5,"5–7"),(6,"6–8"),(8,"8–11"))): y=1000+185*i; x=800; tarj(c,600,y-76,1040,y+76,1.); badge(c,n,690,y,1,60); ts(c,l,900,y+20,86,DARK); ts(c,"L/min",900,y+60,34,DARK); c.restore()
fin(a,c,"tobera")
a,s,c=base("amperios",-190); tx(c,"¿CUÁNTOS",W/2,380,140,WHITE); tx(c,"AMPERIOS?",W/2,550,168,YEL); dial(c,840,900,.55,0,1,190); tarj(c,90,1370,990,1640,1.,borde=ORANGE,r=50); ts(c,"mm × 30 = A",540,1548,130,DARK,mx=820); c.restore(); fin(a,c,"amperios")
a,s,c=base("ciclo",-40); m=mod("ciclo"); tx(c,"TU MÁQUINA",W/2,380,140,WHITE); tx(c,"SE PARA SOLA",W/2,540,136,YEL); m.maq(c,W/2,1130,1.25,.11,False,luz=1.); pill(c,"¿POR QUÉ?",W/2,1575,96,RED,WHITE); fin(a,c,"ciclo")
