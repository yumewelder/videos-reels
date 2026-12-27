src=open("/home/claude/video/hib/portadas7.py").read().split('a,s,c=base("tonelada"')[0]; exec(src)
def fl(c,x0,y0,x1,y1,col,w=16,q=0):
    """flecha de dos puntas curvada"""
    p=skia.Path(); p.moveTo(x0,y0); p.quadTo((x0+x1)/2,(y0+y1)/2-q,x1,y1)
    for cc,ww in(((6,9,18),w+14),(col,w)): c.drawPath(p,skia.Paint(Color=skia.Color(*cc),Style=skia.Paint.kStroke_Style,StrokeWidth=ww,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap))
    for (x,y,s) in((x0,y0,-1),(x1,y1,1)):
        an=math.atan2(y-((y0+y1)/2-q),x-(x0+x1)/2)
        for cc,r in(((6,9,18),50),(col,38)):
            h=skia.Path(); h.moveTo(x+r*math.cos(an),y+r*math.sin(an)); [h.lineTo(x+r*math.cos(an+d),y+r*math.sin(an+d)) for d in(2.4,-2.4)]; h.close(); c.drawPath(h,skia.Paint(Color=skia.Color(*cc),AntiAlias=True))
a,s,c=base("sol",150,1.0,540,900,200); tx(c,"MÁS CALIENTE",W/2,340,118,WHITE); tx(c,"QUE EL SOL",W/2,490,160,YEL); pill(c,"¿Y NO SE DERRITE?",W/2,1590,84,WHITE,DARK); fin(a,c,"l_sol")
a,s,c=base("baila",170,.98,560,930); tx(c,"¿POR QUÉ",W/2,340,124,WHITE); tx(c,"BAILA?",W/2,500,176,YEL); fl(c,250,760,850,760,YEL,18,150); pill(c,"NO ES MAL PULSO",W/2,1590,86,WHITE,DARK); fin(a,c,"l_baila")
a,s,c=base("llueve",120,1.12,560,960); tx(c,"LLUEVE",W/2,350,150,WHITE); tx(c,"METAL",W/2,505,176,YEL); pill(c,"LA CULPA ES DE LA VARILLA",W/2,1590,66,RED,WHITE); fin(a,c,"l_llueve")
a,s,c=base("punta",80,1.10,470,900); tx(c,"CORTA ESTO",W/2,350,146,YEL); tx(c,"ANTES DE SOLDAR",W/2,470,92,WHITE); pill(c,"ENSUCIA TU CORDÓN",W/2,1590,82,RED,WHITE); fin(a,c,"l_punta")
# varilla: tres momentos del mismo charco
bg=cv2.imread("/home/claude/video/b3d/bib/t_k_ch1/p000.jpg"); bg=(cv2.GaussianBlur(cv2.resize(bg,(270,480)),(0,0),14)*.32).astype(np.uint8); bg=cv2.resize(bg,(W,H),interpolation=cv2.INTER_CUBIC)
for i in range(3):
    im=cv2.imread(f"/home/claude/video/b3d/bib/t_k_ch{i+1}/p000.jpg"); z=1.0; ph=290; y=600+i*312; cy=960; cr=im[cy-ph//2-10:cy+ph//2-10,60:1020]; m=np.zeros((ph,960),np.uint8); cv2.rectangle(m,(34,0),(925,ph),255,-1); cv2.rectangle(m,(0,34),(960,ph-35),255,-1); [cv2.circle(m,p,34,255,-1,cv2.LINE_AA) for p in((34,34),(925,34),(34,ph-35),(925,ph-35))]
    r=bg[y:y+ph,60:1020]; mm=(m/255.)[...,None]; bg[y:y+ph,60:1020]=(cr*mm+r*(1-mm)).astype(np.uint8)
a,s,c=lienzo(bg); velo(c,0,580,150); tx(c,"¿CUÁNDO METES",W/2,340,112,WHITE); tx(c,"LA VARILLA?",W/2,490,146,YEL)
for i in range(3):
    y=600+i*312; rr(c,60,y,1020,y+290,34,(255,255,255),.85,6); c.drawCircle(150,y+80,58,skia.Paint(Color=skia.Color(6,9,18),AntiAlias=True)); ts(c,str(i+1),150,y+110,84,WHITE)
pill(c,"¿1, 2 O 3?",W/2,1610,84,ORANGE,DARK); fin(a,c,"l_charco")
ims=[cv2.resize(cv2.imread(f"/home/claude/video/hib/{n}/portada.jpg"),(405,720),interpolation=cv2.INTER_AREA) for n in("l_sol","l_baila","l_llueve","l_charco","l_punta")]; cv2.imwrite("/tmp/p16.jpg",np.hstack(ims))
