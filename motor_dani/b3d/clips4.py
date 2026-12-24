"""Cuarta tanda (24/12/2026): ensayos y aluminio. bl/bin/python clips4.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
exec(open("/home/claude/video/b3d/clips3.py").read().rsplit('if __name__=="__main__":',1)[0])
_am=attrmix
def attrmix(M,*a,**k):
    N_,L=_n(M); i=N_["Principled BSDF"].inputs["Base Color"]
    if not i.links: r=N_.new("ShaderNodeRGB"); r.outputs[0].default_value=tuple(i.default_value); L.new(r.outputs[0],i)
    return _am(M,*a,**k)
BANCO=bx(0,.4,-2.35,16,11,.5,mat("bnc",(.05,.058,.075),.6,.42,bump=.15,scale=3,var=.25),.05); FONDO=bx(0,9,2,40,.3,16,mat("fnd",(.012,.02,.04),0,.7),0)
def sala(): 
    for o in BEN: o.hide_render=True
    show(BANCO,FONDO)
def luz(k=1.,f=1.,r=1.): aim(key,(-5,-8,8),(0,0,0)); key.data.energy=2100*k; key.data.color=(1,.97,.93); aim(fill,(7,-8,3),(0,0,0)); fill.data.energy=700*f; fill.data.color=(.8,.88,1); aim(rim,(5,6,6),(0,0,0)); rim.data.energy=1100*r; rim.data.color=(1,.72,.46)
# ---------- x_ultra: pieza cortada con la sonda encima
def extr(name,pr,y0,y1,M,sm_=False):
    n=len(pr); V=[(x,y0,z) for x,z in pr]+[(x,y1,z) for x,z in pr]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; return own(mesh(name,V,F,M,sm_))
HU=2.0; CARA=mat("cru",(.40,.415,.44),.6,.36,bump=.10,scale=5,stretch=(1,1,14),var=.12); CARW=mat("cwu",(.60,.605,.62),.55,.30,bump=.16,scale=22,var=.14)
UB=bx(0,.75,-HU/2,9.6,3.1,HU,CARA,.02); _y0=-.80
_c=[(x,.24*(1-(abs(x)/1.12)**2.4)**.75) for x in np.linspace(-1.12,1.12,31)]; UW=extr("uw",[(-.20,-HU-.09),(-.32,-HU+.2),(-.95,-.02)]+_c[::1]+[(.95,-.02),(.32,-HU+.2),(.20,-HU-.09)],_y0-.012,2.3,CARW,False)
UC=[extr("uc%d"%i,[(x,z) for x,z in zip(np.linspace(-a,a,21),b-.10*(1-(np.linspace(-1,1,21))**2))]+[(x,z-.022) for x,z in zip(np.linspace(a,-a,21),b-.10*(1-(np.linspace(1,-1,21))**2))],_y0-.016,_y0-.010,mat("ucl%d"%i,(.24,.245,.26),.5,.45)) for i,(a,b) in enumerate(((.40,-1.42),(.60,-.92),(.80,-.44)))]
_an=np.linspace(0,2*np.pi,40,endpoint=False); UD=extr("ud",[(.16+(.30+.05*math.sin(3*a+1)+.03*math.sin(7*a))*math.cos(a),-1.16+(.105+.02*math.sin(5*a))*math.sin(a)) for a in _an],_y0-.024,_y0-.004,mat("udm",(.006,.006,.008),0,.95))
PRB=emp("prb"); _yl=mat("prb1",(.86,.50,.05),0,.38,coat=.4); _cl=mat("prb2",(.16,.10,.05),0,.22,coat=.8)
_w=extr("pw",[(-.55,0),(.55,0),(.55,.30),(-.55,.62)],-.42,.42,_cl); _w.parent=PRB; _b=own(box(0,0,0,.92,.70,.52,_yl,.08)); _b.parent=PRB; _b.location=(-.06,0,.76); _b.rotation_euler=(0,R(17),0); _k=cyl(.12,.5,(-.30,0,1.18),BRS,(0,R(-20),0),PRB); PRP=[_w,_b,_k]
for i in range(16):
    a=i/15; p0=Vector((-.38-1.5*a**1.2,0,1.35+1.5*math.sin(a*1.9))); c_=cyl(.085,.30,p0,BLK,(0,R(-20-70*a),0),PRB,.0,20); PRP.append(c_)
GEL=own(box(0,0,0,1.5,1.02,.05,mat("gel",(.25,.62,.80),0,.08,coat=1.),.02))
def x_ultra(t,T):
    """pieza cortada: la sonda llega (0,1-1,2 s) y barre despacio; dentro del cordón hay un defecto oscuro en (.16,-.82,-1.16)"""
    place(None); sala(); luz(1.,1.1,.8); k=CX(t); show(UB,UW,UD,GEL,*UC,*PRP); a=eo((t-.1)/1.1); x=lerp(-4.6,-2.35,a)+.32*math.sin((t-1.2)*1.9)*ss(t,1.2,1.7); PRB.location=(x,-.30,.045+.9*(1-ss(t,.1,.75))); GEL.location=(-2.35,-.30,.018); GEL.scale=(1.25,1,1); INFO["sonda"]=[x+.1,-.82,0.]
    camset((lerp(-2.2,-.2,k),-13.6,lerp(3.1,2.4,k)),(lerp(-1.25,-1.0,k),0,lerp(-.05,-.15,k)),lerp(45,50,k),9,(0,-.8,-.8)); aim(key,(-4,-11,5),(0,0,-.8))
# ---------- pieza con grieta fina en el cordón
def crk2(x): return .06*np.sin(x*2.3+.5)+.045*np.sin(x*6.3+1)+.028*np.sin(x*17)+.014*np.sin(x*41)
def franja(X,Y,w,x0=-1.35,x1=1.15): ww=w*np.clip((X-x0)/.5,0,1)**.5*np.clip((x1-X)/.4,0,1)**.5*(X>x0)*(X<x1); return np.where(ww>1e-4,np.clip(1.6*np.exp(-((Y-crk2(X))/np.maximum(ww,1e-4))**4),0,1),0.)
def hmatc(): return attrmix(hmat(),"pore",(.02,.018,.018),1.,0.,0.)
def glowmat():
    M=hmatc(); N_,L=_n(M); b=N_["Principled BSDF"]
    for q in("Emission Color","Emission Strength"):
        for l in list(b.inputs[q].links): L.remove(l)
    b.inputs["Emission Color"].default_value=(.16,1.,.05,1); a=N_.new("ShaderNodeAttribute"); a.attribute_name="heat"; m=N_.new("ShaderNodeMath"); m.operation="MULTIPLY"; m.inputs[1].default_value=9.; L.new(a.outputs["Fac"],m.inputs[0]); L.new(m.outputs[0],b.inputs["Emission Strength"]); return M
YP=Fine("G",glowmat(),300); YK=emp("yk"); _yb=mat("ykb",(.80,.09,.03),0,.40,coat=.4); YO=[bx(0,sg*1.22,.62,.62,.34,1.25,mat("ykl%d"%(sg>0),(.55,.56,.60),1,.28),.04,par=YK) for sg in(-1,1)]+[bx(0,sg*1.22,1.48,.78,.50,.62,_yb,.10,par=YK) for sg in(-1,1)]+[bx(0,0,2.05,.86,3.0,.72,_yb,.22,par=YK),bx(0,0,2.62,.60,1.5,.50,BLK,.20,par=YK)]
UVL=area((-3.6,-5.0,6.2),(0,0,0),0,2.2,(.30,.10,1.)); 
def x_yugo(t,T):
    """el yugo se apoya a los dos lados del cordón (0,1-0,8 s), se apaga la luz y la grieta aparece en verde (1,6-3 s)"""
    place(None); sala(); k=CX(t); uv=ss(t,1.05,1.55); luz(lerp(1.,.035,uv),lerp(1.,.03,uv),lerp(1.,.05,uv)); UVL.data.energy=1500*uv; c=YP.pose(9); X,Y=c[:,0],c[:,1]; g=franja(X,Y,.020); sco(YP.me,c); sa(YP.me,"pore",g*.8)
    q=ss(t,1.6,3.0); gr=.5+.5*np.sin(X*63+Y*41)*np.sin(X*97-Y*77); hx=np.clip((q*3.2-np.abs(X+.1)*1.2),0,1); glow=franja(X,Y,.020+.045*q)*hx*(.65+.5*gr)+.05*uv*(gr>.86)*np.exp(-((Y-crk2(X))/.30)**2)*hx; sa(YP.me,"heat",np.clip(glow,0,1.2)); show(*YO); YK.location=(-1.75,0,2.4*(1-eo((t-.1)/.7))); YP.p.b.hide_render=False
    camset((lerp(4.6,2.9,k),lerp(-7.2,-5.6,k),lerp(5.6,5.0,k)),(lerp(-.55,-.05,k),0,lerp(.55,.15,k)),lerp(50,56,k),5,(0,-.1,.2))
# ---------- x_tintes
TMT=attrmix(attrmix(attrmix(hmatc(),"red",(.50,.004,.010),.16,0.,.6),"white",(.80,.80,.78),.95,0.,.1),"bleed",(.62,.004,.012),.55,0.,.3); TP=Fine("G",TMT,300); [TP.me.attributes.new(n,"FLOAT","POINT") for n in("red","white","bleed")]
def x_tintes(t,T):
    """tinte rojo (0,15-0,95 s), se limpia (1,15-1,75 s), revelador blanco (1,95-2,55 s) y la grieta sangra en rojo (2,6-4 s)"""
    place(None); sala(); luz(1.05,1.,.7); k=CX(t); show(TP.p.b); c=TP.pose(9); X,Y=c[:,0],c[:,1]; g=franja(X,Y,.018); sco(TP.me,c); n=.10*np.sin(Y*7+1)+.07*np.sin(Y*17)+.05*np.sin(X*23+Y*31); fr=lambda t0,t1:np.clip((lerp(-3.1,3.1,ss(t,t0,t1))-(X+n))/.10,0,1)
    red=fr(.15,.95); cl=fr(1.15,1.75); wh=fr(1.95,2.55); stain=.10*np.exp(-((np.abs(Y)-.60)/.05)**2); sa(TP.me,"red",np.clip(red*(1-cl)+cl*(g*.9+stain),0,1)); sa(TP.me,"white",wh*(.93+.07*np.sin(X*71)*np.sin(Y*83))); q=np.clip((t-2.55)/1.4,0,1)**.6; bl=franja(X,Y,.018+.085*q*(1+.35*np.sin(X*9)+.25*np.sin(X*23)))*wh*(q>0); sa(TP.me,"bleed",np.clip(bl,0,1)); sa(TP.me,"pore",g*(1-red)*.8+g*cl*(1-wh)*.3); sa(TP.me,"heat",np.zeros(len(X)))
    TP.p.b.hide_render=False; camset((lerp(-3.6,-1.4,k),lerp(-7.4,-5.4,k),lerp(6.2,5.6,k)),(lerp(-.1,-.05,k),0,.0),lerp(50,56,k),6,(0,-.1,.2)); INFO["frente"]=[float(lerp(-3.1,3.1,ss(t,a,b))) for a,b in((.15,.95),(1.15,1.75),(1.95,2.55))]
# ---------- aluminio
def alum(mal):
    M=heatmat("alu%d"%mal,(.40,.42,.45) if not mal else (.30,.31,.33),1,.42,1.,.10,14); attrmix(M,"haz",(.80,.81,.83) if not mal else (.035,.033,.032),.62 if not mal else .9,.55 if not mal else .1); return attrmix(M,"bead",(.80,.81,.84) if not mal else (.17,.165,.16),.34 if not mal else .72,1. if not mal else .5)
PA=[Pl("T",alum(i),mat("alb%d"%i,(.36,.38,.41),1,.42,bump=.10,scale=5,stretch=(1,10,10),var=.12)) for i in(0,1)]
def _alu(t,T,mal):
    global PT; o=PT; PT=PA[mal]; q=dict(P["T"]); P["T"].update(ra=.060,rf=7.2,h=.17,hw=.46) if not mal else P["T"].update(ra=.012,rf=17,h=.20,hw=.40,wob=.16); s=np.sin
    try:
        t_aporte(t,T); me=PT.g.me; X,Y=gco(me)[:,0],gco(me)[:,1]; r=np.abs(Y); hd=X.max(); b=ga(me,"bead"); per=.80; n=int(t/per); h=.10+.30*per*(n+ss((t/per)%1,.45,1.))-.1; d=h-X; w=.30 if not mal else .26
        e=np.clip((P["T"]["hw"]+w+.03*s(X*7)+.02*s(X*19)-r)/.05,0,1)*np.clip((d+.42)/.12,0,1); sa(me,"haz",e*(1-b)*(1 if not mal else np.clip(.55+.5*s(X*13+Y*9)*s(X*31),0,1)))
        if mal: c=gco(me); c[:,2]+=b*(.030*s(X*17+Y*23)+.022*s(X*39-Y*31))*np.clip(d/.6,0,1); sco(me,c)
    finally: PT=o; P["T"].update(q)
    k=CX(t); camset((lerp(-2.4,-1.3,k),lerp(-7.6,-7.2,k),lerp(5.4,4.8,k)),(lerp(-.25,.10,k),0,.62),lerp(62,68,k),3.8,(0,-.3,.2)); key.data.energy=1250; fill.data.energy=420
def t_alu(t,T):
    """aluminio en alterna: cordón brillante y franja blanca limpia a los lados"""
    _alu(t,T,0)
def t_alu_mal(t,T):
    """aluminio en continua: el óxido no se rompe, cordón gris y sucio"""
    _alu(t,T,1)
C=dict(x_ultra=x_ultra,x_yugo=x_yugo,x_tintes=x_tintes,t_alu=t_alu,t_alu_mal=t_alu_mal); FAST=dict(x_tintes=[(0,2.7)])
_rh4=hideall
def hideall(): _rh4(); UVL.data.energy=0
if __name__=="__main__":
    import traceback
    B="/home/claude/video/b3d/bib"; ids=list(C) if _a[3]=="all" else _a[3].split(","); fr=[int(x) for x in _a[4].split(",")] if len(_a)>4 else None
    for c in ids:
        out=f"{B}/{'t_' if fr else ''}{c}"; os.makedirs(out,exist_ok=True)
        for f in fr or need(c):
            p=f"{out}/{f:05d}.png"
            if os.path.exists(p) and not fr: continue
            t0=time.time()
            try: render(c,f,p); print("OK",c,f,round(time.time()-t0,1),flush=True)
            except Exception: traceback.print_exc(); break
