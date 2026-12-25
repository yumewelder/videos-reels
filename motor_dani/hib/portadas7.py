import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
def base(n,dy=0,z=1.,cx=540,cy=960,v0=235):
    im=cv2.imread(f"/home/claude/video/b3d/bib/t_k_{n}/p000.jpg"); im=cv2.warpAffine(im,np.float32([[z,0,540-z*cx],[0,z,960-z*cy+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a,s,c=lienzo(im); velo(c,0,760,v0); velo(c,1920,1500,225); return a,s,c
def fin(a,c,n): pill(c,"TIPS DANI",W/2,1735,40,ORANGE,DARK); cv2.imwrite(f"/home/claude/video/hib/{n}/portada.jpg",a[...,:3],[1,93])
a,s,c=base("tonelada",190,1.0,540,960,150); pill(c,"¿CUÁNTO AGUANTA",W/2,375,88,DARK,WHITE); tx(c,"1 CENTÍMETRO?",W/2,535,122,YEL); arrow(c,810,650,625,648,1,YEL); pill(c,"1 cm",880,650,64,YEL,DARK); tx(c,"¿? kg",W/2,1625,140,WHITE); fin(a,c,"tonelada")
a,s,c=base("grosor",60); tx(c,"TIG: ¿CUÁNTOS",W/2,380,122,WHITE); tx(c,"AMPERIOS?",W/2,530,158,YEL); [pill(c,t,x,y,66,WHITE,DARK) for t,x,y in(("1 mm",175,1370),("2 mm",500,1405),("3 mm",860,1440))]; fin(a,c,"grosor")
a,s,c=base("puntas",60); tx(c,"TU TUNGSTENO",W/2,370,124,WHITE); tx(c,"TE DELATA",W/2,520,156,YEL); pill(c,"¿CUÁL ES LA TUYA?",W/2,1600,84,YEL,DARK); fin(a,c,"puntas")
a,s,c=base("mixta",60,1.0); tx(c,"¿INOX",W/2-190,390,150,WHITE); tx(c,"CON HIERRO?",W/2,545,142,YEL); pill(c,"HIERRO",250,935,60,(206,104,48),WHITE); pill(c,"INOX",830,1295,60,(226,232,242),DARK); tx(c,"¿QUÉ VARILLA?",W/2,1580,108,WHITE); fin(a,c,"mixta")
a,s,c=base("posic",180); tx(c,"¿HASTA QUÉ NÚMERO",W/2,360,92,WHITE); tx(c,"SUELDAS TÚ?",W/2,500,138,YEL); [badge(c,i+1,150+156*i,1560,1.,66) for i in range(6)]; fin(a,c,"posic")
BG=desenfoque(cv2.imread("/home/claude/video/b3d/bib/t_k_grosor/p000.jpg"),.55); a,s,c=lienzo(BG.copy()); velo(c,0,760,200); tx(c,"¿TUS CABLES",W/2,370,136,WHITE); tx(c,"ESTÁN AL REVÉS?",W/2,515,112,YEL); inversor(c,W/2,1060,1.25,0,0); fin(a,c,"cables")
