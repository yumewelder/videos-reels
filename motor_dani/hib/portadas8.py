import sys; src=open("/home/claude/video/hib/portadas7.py").read().split('a,s,c=base("tonelada"')[0]; exec(src)
# purga: fuera / dentro
A=cv2.imread("/home/claude/video/b3d/bib/t_k_fuera/p000.jpg"); B=cv2.imread("/home/claude/video/b3d/bib/t_k_azucar/p000.jpg"); im=np.zeros((H,W,3),np.uint8)
def pega(S,cx,cy,z,y0,y1):
    h=y1-y0; im[y0:y1]=cv2.warpAffine(S,np.float32([[z,0,540-z*cx],[0,z,h/2-z*cy]]),(W,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
pega(A,540,960,1.05,0,1060); pega(B,*(float(v) for v in(sys.argv[1:4] or (640,620,1.35))),1060,1920)
a,s,c=lienzo(im); velo(c,0,680,250); velo(c,1920,1560,225); c.drawRect(skia.Rect(0,1052,1080,1068),PT(WHITE)); tx(c,"TU TUBO DE INOX",W/2,375,118,WHITE); tx(c,"¿LO HAS MIRADO POR DENTRO?",W/2,480,66,YEL); pill(c,"POR FUERA",215,970,58,GREEN,DARK); pill(c,"POR DENTRO",235,1150,58,RED,WHITE); fin(a,c,"purga")
a,s,c=base("sinvar",120); tx(c,"¿TIG SIN",W/2,375,150,WHITE); tx(c,"VARILLA?",W/2,535,168,YEL)
c.save(); c.translate(540,1560); c.rotate(-9); rr(c,-380,-13,380,17,14,(0,0,0),.5); p=PT(WHITE); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-14),skia.Point(0,14)],[skia.Color(244,226,190),skia.Color(140,112,70)])); c.drawRoundRect(skia.Rect(-380,-14,380,14),14,14,p); c.restore(); stamp(c,0,W/2,1560,1.25); fin(a,c,"sinvar")
a,s,c=base("notas",70); tx(c,"¿QUÉ NOTA SACA",W/2,365,106,WHITE); tx(c,"TU INOX?",W/2,520,170,YEL)
for n,x,y,col in(("10",905,740,(30,150,80)),("4",925,1090,(220,100,30)),("0",930,1450,(210,40,36))): c.drawCircle(x,y+8,96,PT((0,0,0),.5,blur=14)); c.drawCircle(x,y,94,PT(WHITE)); c.drawCircle(x,y,82,PT(col)); ts(c,n,x,y+40,112,WHITE)
fin(a,c,"notas")
