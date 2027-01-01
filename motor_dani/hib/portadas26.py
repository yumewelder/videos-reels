src=open("/home/claude/video/hib/portadas7.py").read().split('a,s,c=base("tonelada"')[0]; exec(src)
a,s,c=base("monedas",150); tx(c,"¿MONEDAS",W/2,340,136,WHITE); tx(c,"O BULTOS?",W/2,480,136,YEL); fin(a,c,"monedas")
a,s,c=base("mover",330,1.04); tx(c,"¿RECTO O",W/2,340,130,WHITE); tx(c,"MOVIENDO?",W/2,478,136,YEL); fin(a,c,"mover6013")
a,s,c=base("pulso",120,1.0); tx(c,"¿QUÉ HACE",W/2,340,130,WHITE); tx(c,"EL PULSADO?",W/2,475,130,YEL)
import math
p=skia.Path(); x0,y0=60,1610
for i in range(481):
    x=60+2*i; u=(i/120)%1; y=1400 if .05<u<.42 else 1560; (p.moveTo if i==0 else p.lineTo)(x,y)
rr(c,30,1330,1050,1630,40,(8,12,26),.86); c.drawPath(p,PT((6,9,18),1,stroke=30)); c.drawPath(p,PT(YEL,1,stroke=18)); fin(a,c,"pulso")
a,s,c=base("arco",300,1.04,540,960,170); tx(c,"¿A QUÉ",W/2,330,124,WHITE); tx(c,"DISTANCIA?",W/2,465,132,YEL); fin(a,c,"arcolargo")
a,s,c=base("fina",170,1.0); tx(c,"FINA + GRUESA",W/2,335,118,WHITE); tx(c,"¿DÓNDE APUNTAS?",W/2,465,96,YEL); pill(c,"GRUESA",255,1390,58,WHITE,DARK); pill(c,"FINA",815,1010,58,WHITE,DARK); fin(a,c,"finagruesa")
a,s,c=base("mando",130,1.08); tx(c,"¿VOLTAJE",W/2,335,130,WHITE); tx(c,"O HILO?",W/2,472,136,YEL); pill(c,"VOLTIOS",265,1172,50,WHITE,DARK); pill(c,"HILO",760,1160,50,WHITE,DARK); fin(a,c,"migvolt")
