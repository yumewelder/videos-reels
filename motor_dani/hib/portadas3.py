import sys; sys.path.insert(0,"/home/claude/video/hib"); from hib_lib import *
def base(c_,dy=0,top=.92): 
    im=cv2.imread(f"/home/claude/video/b3d/bib/t_k_{c_}/p000.jpg"); im=cv2.warpAffine(im,np.float32([[1,0,0],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE); a,s,c=lienzo(im); g=lambda y0,y1,a0,a1:c.drawRect(skia.Rect(0,min(y0,y1),W,max(y0,y1)),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[skia.Color(4,7,16,a0),skia.Color(4,7,16,a1)]))); g(0,760,int(255*top),0); g(1450,1920,0,240); return a,s,c
def fin(a,c,n): pill(c,"TIPS DANI",W/2,1735,40,ORANGE,DARK); cv2.imwrite(f"/home/claude/video/hib/{n}/portada.jpg",a[...,:3],[1,93])
a,s,c=base("tuberia"); tx(c,"SOLDAR UN TUBO",W/2,395,116,WHITE); tx(c,"CON TIG",W/2,560,180,YEL); 
for i,(n,x) in enumerate((("BISEL",165),("RAÍZ",420),("RELLENO",675),("PEINADO",930))): rr(c,x-122,1500,x+122,1640,28,(0,0,0),.45); rr(c,x-122,1494,x+122,1632,28,(246,247,250)); badge(c,i+1,x,1494,1,36); f=F(46); c.drawString(n,x-f.measureText(n)/2,1590,f,PT(DARK))
fin(a,c,"tuberia")
a,s,c=base("chapa"); tx(c,"¿SE TE AGUJEREA",W/2,395,108,WHITE); tx(c,"LA CHAPA?",W/2,560,176,YEL); c.drawOval(skia.Rect(300,930,800,1260),PT((6,9,18),.8,stroke=26)); c.drawOval(skia.Rect(300,930,800,1260),PT(RED,1,stroke=14)); stamp(c,False,800,1250,1.1); pill(c,"DEMASIADO CALOR",W/2,1500,84,RED,WHITE); fin(a,c,"chapa")
a,s,c=base("pasadas"); tx(c,"¿CUÁNTAS",W/2,390,130,WHITE); tx(c,"PASADAS?",W/2,560,180,YEL)
for i,n in enumerate("135"): x=W/2+(i-1)*270; rr(c,x-105,1380,x+105,1610,40,(0,0,0),.5); rr(c,x-105,1370,x+105,1600,40,(246,247,250)); rr(c,x-105,1370,x+105,1600,40,ORANGE,1,12); f=F(190); c.drawString(n,x-f.measureText(n)/2,1552,f,PT(DARK))
fin(a,c,"pasadas")
