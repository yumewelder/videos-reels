import math
src=open("/home/claude/video/hib/portadas7.py").read().split('a,s,c=base("tonelada"')[0]; exec(src)
im=cv2.imread("/home/claude/video/b3d/bib/t_k_entera/p000.jpg"); im=cv2.warpAffine(im,np.float32([[1,0,0],[0,1,50]]),(W,H),borderMode=cv2.BORDER_REPLICATE); g=cv2.imread("/home/claude/video/b3d/bib/t_k_grieta/p000.jpg"); g=cv2.convertScaleAbs(g,alpha=1.06,beta=4)
x,y,r=748,1415,285; qx,qy=530,900; k=1.12; ov=cv2.warpAffine(g,np.float32([[k,0,x-k*545],[0,k,y-k*978]]),(W,H)); m=np.zeros((H,W),np.uint8); cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
d=math.hypot(x-qx,y-qy); ux,uy=(x-qx)/d,(y-qy)/d; O=(40,140,255); cv2.circle(im,(qx,qy),56,(255,255,255),14,cv2.LINE_AA); cv2.circle(im,(qx,qy),56,O,9,cv2.LINE_AA); cv2.line(im,(int(qx+60*ux),int(qy+60*uy)),(int(x-r*ux),int(y-r*uy)),O,10,cv2.LINE_AA)
al=(m/255.)[...,None]; im=(im*(1-al)+ov*al).astype(np.uint8); cv2.circle(im,(x,y),r+5,(255,255,255),20,cv2.LINE_AA); cv2.circle(im,(x,y),r+5,O,12,cv2.LINE_AA)
a,s,c=lienzo(im); velo(c,0,760,170); tx(c,"CULATA RAJADA",W/2,340,118,WHITE); tx(c,"¿SE SALVA?",W/2,480,140,YEL); fin(a,c,"culata")
