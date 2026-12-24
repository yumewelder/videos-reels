import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_escoria"; ES=Clip("e_escoria"); HIT=(.75,1.30,1.85)
V1,X1,V2,X2=.62,.60,.36,.66
def pica(t,v,x0,z,esp,cx): x=x0+v*t; sh=sum(math.exp(-(x-h)*14)*(x>=h) for h in HIT); return ES.frame(clamp(x,0,ES.dur-.05),espejo=esp,zoom=z+.06*sh,cx=cx+.012*sh*math.sin(t*70),cy=.6)
def a(t,P):
    def ov(c): velo(c); T1(c,"SUBE EL VOLUMEN",t,340,116,YEL)
    return pica(t,V1,X1,1.12,False,.5),ov
def b(t,P):
    def ov(c): velo(c); T1(c,"PROTEGÍA EL CORDÓN",t,340,104)
    return pica(t,V2,X2,1.55,True,.46),ov
def g(t,P):
    def ov(c):
        velo(c); T1(c,"ANTES DE PICAR",t,340,120,YEL)
        for i,(s,p) in enumerate((("ESPERA UN POCO","espera"),("PONTE GAFAS","gafas"))): pill(c,s,W/2,1255+140*i,80,WHITE,DARK,pop(t,cuando(P,p)-.12))
    return pica(t,.60,.95,1.25,False,.5),ov
def c_(t,P):
    def ov(c): velo(c); T1(c,"LIMPIO",t,340,170,WHITE)
    return ES.frame(clamp(3.05+.20*t,0,ES.dur-.05),zoom=1.5-.06*t,cx=.55-.03*t,cy=.60),ov
cliC(D,dict(a=a,b=b,g=g,c=c_),lambda T,Q:[("golpe_metal_seco",T[p]+(h-x)/v,g) for p,v,x,g in(("a",V1,X1,1.0),("b",V2,X2,.7),("g",.60,.95,.6)) for h in HIT if 0<(h-x)/v<Q[p]["dur"]]+[("picar_escoria",T["a"]+(.75-X1)/V1,.8),("ding_acierto",T["c"]+.1,.35)],lambda T,Q:[],94)
