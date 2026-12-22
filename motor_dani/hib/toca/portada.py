import sys; sys.path.insert(0,"/home/claude/video/hib"); sys.argv=["x","n"]; exec(open("/home/claude/video/hib/toca/video.py").read())
im=cv2.imread("/home/claude/video/b3d/bib/t_cov/p000.jpg"); im=cv2.warpAffine(im,np.float32([[1,0,0],[0,1,-230]]),(W,H),borderMode=cv2.BORDER_REPLICATE); a,s,c=lienzo(im)
p=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,700)],[skia.Color(4,7,16,235),skia.Color(4,7,16,0)])); c.drawRect(skia.Rect(0,0,W,700),p)
c.drawRect(skia.Rect(0,1420,W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,1420),skia.Point(0,1685)],[skia.Color(8,10,20,0),skia.Color(8,10,20,255)])))
tx(c,"SI TOCAS EL BAÑO",W/2,400,108,WHITE); tx(c,"PARA",W/2,560,190,YEL)
for i,(ok,y) in enumerate(((False,1180),(True,1180))):
    x=270 if i==0 else 810; c.save(); c.translate(x,1400); R_=190; c.drawCircle(0,10,R_+10,PT((0,0,0),.6,blur=16)); c.drawCircle(0,0,R_,PT((24,30,48))); q=skia.Path(); q.addCircle(0,0,R_); c.save(); c.clipPath(q,True); c.rotate(0)
    if ok: tung(c,140,0,62,-300,250,6,"largo",1)
    else:
        tung(c,60,0,62,-300,120,30); g=skia.Path()
        for k in range(60):
            th=k/60*2*math.pi; r=78*(1+.07*math.sin(th*3+1)+.05*math.sin(th*5)); (g.moveTo if k==0 else g.lineTo)(82+r*math.cos(th),r*math.sin(th))
        g.close(); c.drawPath(g,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(60,-34),115,[skia.Color(168,158,152),skia.Color(90,84,84),skia.Color(34,32,38)],[0,.45,1]))); c.drawPath(g,PT((8,11,20),.9,stroke=4))
    c.restore(); c.drawCircle(0,0,R_,PT(GREEN if ok else RED,1,stroke=14)); c.restore(); stamp(c,ok,x+150,1400-140,.75); pill(c,"REAFILADA" if ok else "SUCIA",x,1400+R_+10,52,GREEN if ok else RED,(10,30,18) if ok else WHITE)
pill(c,"TIPS DANI",W/2,1735,40,ORANGE,DARK); cv2.imwrite("/home/claude/video/hib/toca/portada.jpg",a[...,:3],[1,93])
