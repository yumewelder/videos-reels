from tig import *
c=SURF.getCanvas(); im=cv2.imread("/home/claude/video/b3d/bib/t_L_mini/p000.jpg"); im2(c,im,R(0,0,LW,LH)); g=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(1250,0)],[col((6,9,18),.86),col((6,9,18),0)])); c.drawRect(R(0,0,1300,LH),g)
text(c,"TIG",80,370,font("black",400),ORANGE,1,stroke=54); text(c,"DESDE CERO",88,590,font("black",170),WHITE,1,stroke=36); nota(c,"TU PRIMER CORDÓN",470,770,1.,YEL,DARK,76)
a=SURF.toarray()[...,:3]; cv2.imwrite(L+"miniatura.jpg",cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
