src=open("/home/claude/video/hib/portadas7.py").read().split('a,s,c=base("tonelada"')[0]; exec(src)
a,s,c=base("mar",40,1.12,530,980,150); tx(c,"SE HA OXIDADO",W/2,350,112,WHITE); tx(c,"SOLO EL CORDÓN",W/2,480,112,YEL); pill(c,"¿POR QUÉ?",W/2,1600,92,WHITE,DARK); fin(a,c,"varilla2")
_v=velo; velo=lambda c,a_,b_,q:_v(c,a_,b_,q) if a_==0 else _v(c,1920,1660,200); a,s,c=base("cual",21,1.0,540,960,150); tx(c,"¿CON CUÁL",W/2,300,128,WHITE); tx(c,"LO SUELDAS?",W/2,435,134,YEL); fin(a,c,"cual2")
cv2.imwrite("/tmp/p19.jpg",np.hstack([cv2.resize(cv2.imread(f"/home/claude/video/hib/{n}/portada.jpg"),(540,960),interpolation=cv2.INTER_AREA) for n in("varilla2","cual2")]))
