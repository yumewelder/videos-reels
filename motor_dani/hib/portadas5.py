import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra3 import *
def base(n,dy=0,z=1.,cx=540,cy=960):
    im=cv2.imread(f"/home/claude/video/b3d/bib/t_k_{n}/p000.jpg"); im=cv2.warpAffine(im,np.float32([[z,0,540-z*cx],[0,z,960-z*cy+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a,s,c=lienzo(im); velo(c,0,760,235); velo(c,1920,1450,225); return a,s,c
def fin(a,c,n): pill(c,"TIPS DANI",W/2,1735,40,ORANGE,DARK); cv2.imwrite(f"/home/claude/video/hib/{n}/portada.jpg",a[...,:3],[1,93])
a,s,c=base("e7018",60,1.18,600,960); tx(c,"QUEDÓ PERFECTO",W/2,390,104,WHITE); tx(c,"Y SE RAJÓ SOLO",W/2,530,120,YEL); tarj(c,110,1380,970,1610,1.,borde=ORANGE,r=50); ts(c,"7018",330,1530,150,DARK); ts(c,"¿por qué?",720,1522,88,(200,60,20)); c.restore(); fin(a,c,"e7018")
a,s,c=base("ultra",40); tx(c,"¿QUÉ HAY DENTRO",W/2,390,104,WHITE); tx(c,"DEL CORDÓN?",W/2,540,136,YEL); anillo(c,748,1310,130,1,0,RED); pill(c,"SIN CORTARLO",W/2,1590,92,CY,DARK); fin(a,c,"ultra")
a,s,c=base("yugo",20); tx(c,"LA GRIETA",W/2,370,150,WHITE); tx(c,"QUE NO SE VE",W/2,510,130,(110,255,70)); fin(a,c,"yugo")
a,s,c=base("tintes",-60); tx(c,"3 BOTES",W/2,390,170,YEL); tx(c,"Y SALE LA GRIETA",W/2,530,108,WHITE)
for i,(col,n) in enumerate((((206,22,34),"ROJO"),((36,104,206),"LIMPIA"),((232,234,238),"BLANCO"))): bote(c,270+270*i,1470,col,n,1.0,0)
fin(a,c,"tintes")
a,s,c=base("torio",0); tx(c,"¿TUNGSTENO ROJO?",W/2,390,92,WHITE); tx(c,"NO LO RESPIRES",W/2,530,118,YEL); polvo(c,640,1080,2.3,110,.8); tung(c,540,1420,860,(214,30,34),1.,-3,44); fin(a,c,"torio")
a,s,c=base("alu",110); tx(c,"ALUMINIO",W/2,380,180,YEL); tx(c,"¿CONTINUA O ALTERNA?",W/2,500,76,WHITE)
for x,t,l in((290,"DC","CONTINUA"),(790,"AC","ALTERNA")): tarj(c,x-215,1440,x+215,1650,1.,borde=ORANGE); ts(c,t,x,1560,120,DARK); ts(c,l,x,1622,50,(80,88,110)); c.restore()
fin(a,c,"alu")
a,s,c=base("argon",130,1.12,540,960); tx(c,"MÁS ARGÓN",W/2,370,150,WHITE); tx(c,"NO ES MEJOR",W/2,510,134,YEL); fin(a,c,"argon")
