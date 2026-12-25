import sys; sys.path.insert(0,"/home/claude/video/hib"); from extra4 import *
D="/home/claude/video/hib/puntas"
K={k:Clip("p_"+k) for k in("todas","bola","azul","pegote","rayas","buena")}; TS=Clip("t_posgas"); AF=Clip("t_afilar"); SG=Clip("t_sin_gas"); TK=Clip("t_contam")
def hook(t,P):
    t2=P["fr"][1]["t"]-.05; im=K["todas"].frame(clamp(.2+.8*t,0,3.95),zoom=1.02+.015*t,cx=.5,cy=.42)
    def ov(c): velo(c); cab(c,"MIRA LA PUNTA" if t<t2 else "ALGO HACES MAL",t+1 if t<t2 else t-t2+1,320,122); cab(c,"DE TU TUNGSTENO" if t<t2 else "Y TE LO DICE ELLA",t+1 if t<t2 else t-t2+1,440,106,YEL); pill(c,"¿CUÁL ES LA TUYA?",W/2,1395,88,YEL,DARK,pop(t,t2+.35))
    return im,ov
def punta(k,nom,causa,sol,fix,v=.42,nom2=None):
    """se ve grande, por qué pasa, cómo se arregla"""
    def f(t,P):
        a=P["fr"][1]["t"]-.05; b=P["fr"][2]["t"]-.05 if len(P["fr"])>2 else 99; im=K[k].frame(clamp(.2+v*t,0,3.95),zoom=1.04+.02*t,cx=.5,cy=.42) if t<b or not fix else fix(t-b)
        def ov(c):
            velo(c); cab(c,nom if t<b or not nom2 else nom2,t+1,340,150,WHITE if t<b else GREEN)
            if a<t<b: [pill(c,s,W/2,1395-128*(len(causa)-1-i),78,RED,WHITE,pop(t,cuando(P,p)-.12)) for i,(s,p) in enumerate(causa)]
            if t>=b or b==99: [pill(c,s,W/2,1395-128*(len(sol)-1-i),78,GREEN,DARK,pop(t,cuando(P,p)-.12)) for i,(s,p) in enumerate(sol)]
        return im,ov
    return f
fgas=lambda x:TS.frame(clamp(.1+.95*x,0,3.95),zoom=1.08+.02*x); faf=lambda x:AF.frame(clamp(.5+1.0*x,0,3.95),zoom=1.05+.02*x); faf2=lambda x:AF.frame(clamp(1.8+.8*x,0,3.95),zoom=1.22+.02*x,cx=.55,cy=.5)
def bola(t,P):
    im=K["bola"].frame(clamp(.2+.5*t,0,3.95),zoom=1.04+.02*t,cx=.5,cy=.42)
    def ov(c): velo(c); cab(c,"UNA BOLA",t+1,340,150); pill(c,"DEMASIADOS AMPERIOS",W/2,1265,74,RED,WHITE,pop(t,cuando(P,"demasiados")-.12)); pill(c,"O CABLES AL REVÉS",W/2,1395,74,RED,WHITE,pop(t,cuando(P,"cables")-.3))
    return im,ov
def buena(t,P):
    im=K["buena"].frame(clamp(.3+.8*t,0,3.95),zoom=1.06+.03*t,cx=.5,cy=.42)
    def ov(c): velo(c); cab(c,"ASÍ, SÍ",t+1,340,170,GREEN); stamp(c,1,235,760,pop(t,.2)*1.1); pill(c,"LIMPIA",W/2,1265,84,WHITE,DARK,pop(t,cuando(P,"limpia")-.12)); pill(c,"Y PUNTA FINA",W/2,1395,84,WHITE,DARK,pop(t,cuando(P,"punta")-.12))
    return im,ov
def cierre(t,P):
    t2,t3=P["fr"][1]["t"],P["fr"][2]["t"]
    def ov(c):
        cab(c,"¿CÓMO ESTÁ LA TUYA?",t+1,300,98,YEL)
        for i,(a,b) in enumerate((("BOLA","baja amperios"),("NEGRA","más tiempo de gas"),("PEGOTE","corta y afila"),("RAYAS","afila a lo largo"))):
            k=eo((t-.05-.07*i)/.25); y=360+160*i
            if k<=0: continue
            c.save(); c.translate(-1000*(1-k),0); rr(c,50,y+8,1030,y+148,30,(0,0,0),.45); rr(c,50,y,1030,y+140,30,(240,243,249)); ts(c,a,95,y+94,70,DARK,al="l",mx=360); ts(c,b,990,y+92,58,(20,120,60),al="r",mx=500); c.restore()
        pill(c,"DÍMELO ABAJO",290,1110,60,YEL,DARK,pop(t,.55)*(1+.03*math.sin(t*6))); t>t2 and pill(c,"MÁNDASELO AL QUE NO AFILA",410,1245,50,ORANGE,DARK,pop(t,t2+.1)); sticker(c,"pensar" if t<t2 else "senalar",t,925,1475+560*(1-eo((t-.7)/.4)),.56,face=-1); abanico(c,t,t3,0)
    return oscuro(K["todas"].frame(clamp(.8+.3*t,0,3.95),zoom=1.1),.38),ov
M=Montaje(D,dict(hook=hook,bola=bola,azul=punta("azul","AZUL Y NEGRA",(("QUITASTE EL GAS PRONTO","quitaste"),),(("ESPERA QUIETO","espera"),("HASTA QUE PARE EL GAS","pare")),fgas,nom2="NO TE VAYAS AÚN"),pegote=punta("pegote","UN PEGOTE",(("TOCÓ EL BAÑO","baño"),("O LA VARILLA","varilla")),(("CORTA ESE TROZO","corta"),("Y AFÍLALA","afílala")),faf,nom2="CÓMO SE ARREGLA"),rayas=punta("rayas","PARECE BUENA",(("RAYAS ALREDEDOR","alrededor"),("EL ARCO BAILA","baila")),(("AFILA A LO LARGO","afílala"),),faf2,nom2="LA BUENA FORMA"),buena=buena,cierre=cierre))
T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; f2=lambda i,n=1:T0[i]+Q[i]["fr"][n]["t"]; w=lambda i,s,n=0:T0[i]+cuando(Q[i],s,n)
M.cortes+=[round((f2(i,2)-.05)*30) for i in("azul","pegote","rayas")]
if __name__=="__main__":
    ev=[("clic_contador",f2("hook")+.35,.7)]+[("impacto_grave",T0[i]+.05,.45) for i in("bola","azul","pegote","rayas")]+[("golpe_metal_seco",f2(i)+.1,.55) for i in("bola","azul","pegote","rayas")]+[("ding_acierto",f2(i,2)+.1,.38) for i in("azul","pegote","rayas")]+[("ding_acierto",T0["buena"]+.2,.6)]+[("clic_contador",T0["cierre"]+.05+.07*i,.4) for i in range(4)]+[("whoosh_metal",f2("cierre",2)-.05,.5)]
    cli(M,Q,T0,D,ev,[("gas_siseo_loop",f2("azul",2),T0["pegote"],.18),("radial_corte",f2("pegote",2),T0["rayas"],.13),("radial_corte",f2("rayas",2),T0["buena"],.13)])
