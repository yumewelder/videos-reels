"""Decimotercera tanda (26/12/2026): amperios o velocidad, poro tapado y electrodo tumbado. bl/bin/python clips13.py <pct> <spp> <id[,id]|all> [frames]"""
import sys
_GPS13=None
exec(open("/home/claude/video/b3d/clips12.py").read().rsplit('if __name__=="__main__":',1)[0])
for k,hw,h in(("a",.70,.125),("l",.70,.135),("c",.66,.36),("t",.50,.24)): P[k]=dict(hw=hw,h=h,pen=.2,und=0,ex=(2.4,.9),rf=11.5,ra=.020,wob=.02)
V13={k:Fine(k,mv(),200) for k in "alct"}; [v.me.attributes.new("esc","FLOAT","POINT") for v in V13.values()]
def pz(k,hd=9.,cool=0.,**q):
    v=V13[k]; c=v.pose(hd,cool=(lambda X:cool*np.exp(-np.abs(X-hd+.3)/1.5)),**q) if cool>=0 else v.pose(hd,**q); show(v.p.g.o,v.p.b); sa(v.me,"esc",np.zeros(len(c))); sa(v.me,"pore",np.zeros(len(c))); return v,c,c[:,0].copy(),c[:,1].copy()
def zanjas(v,c,X,Y,hd,m,hw=.70,dep=.17):
    """mordedura irregular en los dos bordes; m 0-1 por vértice"""
    g=np.zeros(len(c))
    for s_,p in((-1,0.),(1,2.3)):
        e=s_*(hw+.045+.025*np.sin(X*6+p)); a=np.clip((hd-X-.35)/.3,0,1)*m*np.clip(.72+.45*np.sin(X*4.3+p)+.25*np.sin(X*11+p*2),0,1); g=np.maximum(g,a*np.exp(-((Y-e)/.085)**4))
    c[:,2]-=dep*g; sco(v.me,c); sa(v.me,"pore",np.clip(1.1*g-.12,0,.93))
# bolitas de proyecciones pegadas a la chapa
SPL=[]; _r13=random.Random(21); _sm=[heatmat("spl%d"%i,(.30,.29,.28),.8,.42,1.,.25,8) for i in range(4)]
for i in range(130):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=16,ring_count=10); o=own(bpy.context.object); o.data.materials.append(_sm[i%4]); [setattr(q,"use_smooth",True) for q in o.data.polygons]
    for v in o.data.vertices: v.co*=1+.06*math.sin(v.co.x*4+i)*math.sin(v.co.z*3+i*2)
    o.data.attributes.new("heat","FLOAT","POINT"); s_=1 if i%2 else -1; SPL.append((o,_r13.uniform(-2.45,2.45),s_*(.80+abs(_r13.gauss(0,.30))) ,_r13.uniform(.024,.058)*(1.35 if i%9==0 else 1)))
def bolas(t,x0,v0,y=0.,z=0.,ok=lambda x:True,frio=False,ex=1.):
    """aparecen cuando pasa el arco: x0+v0*t es la posición del arco"""
    for i,(o,x,yy,r) in enumerate(SPL):
        a=9. if frio else t-(x-x0)/v0-.10*h1(i*3)
        if abs(yy)>1.42 or not ok(x) or a<0: continue
        f=clamp(1-a/.16); o.hide_render=False; o.location=(x*1.-.0,y+yy*(1-.6*f),z+r*.45+.9*f*(1-f)*2); o.scale=(r*ex*(1.12),r*ex,r*ex*.82); sa(o.data,"heat",np.full(len(o.data.vertices),math.exp(-a/.7)*.95))
def d_dos(t,T):
    """dos cordones anchos y planos, casi iguales: delante con salpicaduras y zanjas, detrás limpio"""
    place(None); sala(); luz(1.25,1.1,.9); k=CX(t); INFO["rate"]=0
    v,c,X,Y=pz("a"); zanjas(v,c,X,Y,9,1.); w=V13["a"]; w.p.g.o.location=(0,-1.8,0); w.p.b.location=(0,-1.8,-TH/2-.05); bolas(t,0,1,-1.8,0,frio=True)
    v,c,X,Y=pz("l"); v.p.g.o.location=(0,1.8,0); v.p.b.location=(0,1.8,-TH/2-.05)
    BANCO.location=(0,0,-1.13); camset((lerp(2.4,-1.8,k),lerp(-11.2,-10.6,k),lerp(10.2,10.8,k)),(lerp(.10,-.05,k),.05,0),lerp(55,58,k),9,(0,-1.4,.2)); aim(key,(lerp(6,-6,k),1.5,8.5),(0,0,0)); key.data.energy=3300; fill.data.energy=950; rim.data.energy=1500
def d_bolas(t,T):
    """amperios de más: el arco avanza rociando y las bolitas se quedan pegadas alrededor"""
    place(None); luz5(); x0,v0=-1.15,.62; hd=x0+v0*t+.32; v,c,X,Y=pz("a",hd,-1,dep=.05,decay=.8); zanjas(v,c,X,Y,hd,1.,dep=.13); bolas(t,x0-.12,v0,ex=1.1); vara(hd-.32,T); rodred("B",4.5,.10); INFO["rate"]=150; INFO["spread"]=1.3
    cam5(t,(-2.7,-7.0,4.9),(-1.6,-6.2,5.1),(-.35,0,.55),(-.05,0,.35),56,58)
def d_zanja(t,T):
    """de cerca y a ras: la zanja oscura junto al cordón"""
    place(None); luz5(); v,c,X,Y=pz("a"); zanjas(v,c,X,Y,9,1.,dep=.21); bolas(t,0,1,frio=True); k=CX(t); camset((lerp(-3.0,.6,k),lerp(-4.9,-4.5,k),lerp(2.7,2.5,k)),(lerp(-.75,.45,k),-.45,.05),62,3.6,(lerp(-.75,.45,k),-.75,0)); aim(key,(lerp(-4,2,k),3.8,5.5),(0,-.5,0)); key.data.energy=1700; fill.data.energy=420; INFO["rate"]=0
def d_rapido(t,T):
    """va lento y sale ancho; desde 1,3 s avanza más rápido y el cordón se estrecha"""
    place(None); luz5(); hd=-1.05+.22*t+.70*max(0,t-1.3)-.0; hd=-1.05+.22*min(t,1.3)+.80*max(0,t-1.3); xc=-1.05+.22*1.3-.25; v,c,X,Y=pz("l",hd,-1,dep=.03,decay=.8); s_=1.12-.50*np.clip((X-xc)/.55,0,1)**2*(3-2*np.clip((X-xc)/.55,0,1)); c[:,1]=Y+(s_-1)*Y*np.exp(-(Y/1.05)**6); c[:,2]*=1+.55*np.clip((X-xc)/.55,0,1); sco(v.me,c); vara(hd-.32,T); INFO["rate"]=26
    cam5(t,(-2.5,-6.8,5.6),(-1.0,-6.4,5.9),(-.55,0,.45),(-.05,0,.25),56,57)
# ---------- poro tapado
def p_tapa(t,T):
    """un cordón nuevo pasa por encima del cordón con poros y lo deja bonito"""
    place(None); luz5(); hd=-1.35+.72*t; f_poros(); v0_=V5["1"]; c0=gco(v0_.me).copy(); po=ga(v0_.me,"pore").copy(); b0=ga(v0_.me,"bead").copy(); hz=ga(v0_.me,"haz").copy(); v0_.p.g.o.hide_render=v0_.p.b.hide_render=True
    v,c,X,Y=pz("c",hd,-1,dep=.04,decay=.7); b=ga(v.me,"bead").copy(); H=ga(v.me,"heat").copy(); m=np.clip(b*1.4,0,1); c[:,2]=np.maximum(c0[:,2],c[:,2]); sco(v.me,c); sa(v.me,"pore",po*(1-m)); sa(v.me,"bead",np.maximum(b0,b)); sa(v.me,"haz",np.maximum(hz,ga(v.me,"haz"))*(1-np.maximum(b,b0))); sa(v.me,"heat",H)
    vara(hd-.32,T,up=.12); cam5(t,(-2.6,-6.7,4.6),(-1.2,-5.8,4.7),(-.30,0,.50),(.05,0,.30),57,60)
P["h"]=dict(hw=.66,h=.36,pen=.46,und=0,ex=(2.3,.85),rf=11.5,ra=.022,wob=.0); P["i"]=dict(hw=.62,h=.26,pen=.40,und=0,ex=(2.4,.85),rf=11.5,ra=.022,wob=.0)
SE13={k:Station(k,(0,0,0),MW,MS,MP) for k in "hi"}; [own(o) for s in SE13.values() for o in(s.g.o,s.g2.o,s.sl.o,s.sl2.o,s.face,*s.b)]
_neg=mat("neg13",(.006,.006,.008),0,.85,bump=.7,scale=9); _bor=mat("bor13",(.26,.25,.24),.7,.5,bump=.3,scale=20); _esc=mat("esc13",(.030,.031,.036),0,.55,bump=1.,scale=7,var=.5)
RUG=.035
def _hue(y,z,a,b,M,seed,x=.006):
    n=72; V=[(x,y,z)]; W_=[]
    for i in range(n):
        q=2*math.pi*i/n; r=1+RUG*math.sin(q*3+seed)+.5*RUG*math.sin(q*5+seed*2); V.append((x,y+a*r*math.cos(q),z+b*r*math.sin(q)))
    return own(mesh("hue",V,[(0,1+i,1+(i+1)%n) for i in range(n)],M,False))
HU13=[]; 
for j,(y,z,a) in enumerate(((-.27,.045,.085),(-.03,-.06,.125),(.24,.03,.10),(.05,.115,.055),(-.40,-.05,.05),(.42,-.03,.055))): HU13+=[_hue(y,z,a*1.16,a*1.13,_bor,j,.0045),_hue(y,z,a,a*.96,_neg,j,.0075)]
GRI=own(mesh("gri13",[(0,0,0)]*80,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(39)],_neg,False)); RUG=.10; ESC13=[_hue(-.20,-.03,.24,.055,_esc,1.3,.0075),_hue(-.20,-.03,.262,.074,_neg,1.3,.0045),_hue(.27,-.10,.13,.045,_esc,2.9,.0075),_hue(.27,-.10,.15,.060,_neg,2.9,.0045)]
def _sec13(kk,t,z0=-.02,l0=88,l1=96):
    place(None); sala(); BANCO.location=(0,0,-1.13); s=SE13[kk]; s.root.location=(0,0,0); s.pose(9,heat=0,slag=False,cut=0.); s.g2.o.hide_render=s.b[1].hide_render=s.sl2.o.hide_render=True; k=CX(t); INFO["rate"]=0
    camset((lerp(7.3,6.8,k),lerp(-3.2,-1.1,k),lerp(2.5,2.0,k)),(0,0,z0),lerp(l0,l1,k),7,(0,0,0)); aim(key,(7,-5,5),(0,0,0)); key.data.energy=1900; key.data.color=(1,.97,.93); fill.data.energy=650; aim(rim,(-7,1.5,4.5),(-.5,0,.1)); rim.data.energy=160; rim.data.color=(1,.84,.70)
def p_corte(t,T):
    """el cordón cortado: por fuera bonito, dentro los huecos; una grieta sale de un hueco y sube (1,9-3,3 s)"""
    _sec13("h",t); show(*HU13); g=ss(t,1.9,3.3)
    if g>.01:
        a=np.linspace(0,1,40)*g; y=.27-.05*a+.022*np.sin(a*11)+.010*np.sin(a*27); z=.10+.215*a; w=(.026*(1-a/g*.75))*(1 if g>.1 else g*10); V=np.zeros((80,3)); V[:,0]=.008; V[0::2,1]=y-w; V[1::2,1]=y+w; V[0::2,2]=V[1::2,2]=z; sco(GRI.data,V); show(GRI)
def a_corte(t,T):
    """corte de un cordón con escoria atrapada dentro"""
    _sec13("i",t); show(*ESC13)
def p_radial(t,T):
    """radial sobre los poros: primera pasada (0-1,8 s) quedan puntos negros; segunda (2,1-3,9 s) y no queda ninguno"""
    place(None); k=CX(t); f_poros(); v=V5["1"]; c=gco(v.me).copy(); X,Y=c[:,0].copy(),c[:,1].copy(); p0=ga(v.me,"pore").copy(); two=t>1.95; u=clamp(t/1.8) if not two else clamp((t-2.1)/1.8); xg=lerp(-1.9,1.55,u)+.02*math.sin(T*2.3); up=1.5*math.sin(clamp((t-1.8)/.32)*math.pi) if 1.8<t<2.12 else 0
    if 1.8<t<2.12: xg=lerp(1.55,-1.9,ss(t,1.84,2.08))
    ed=xg+.02-.10*(np.abs(Y)/.5)**2; m=np.clip((ed-X)/.05,0,1) if not two else np.ones(len(c)); m=m if t<1.8 else np.ones(len(c)); m2=np.clip((ed-X)/.05,0,1) if t>2.08 else np.zeros(len(c))
    zf=.012+.004*np.sin(X*60+Y*8); zg=-.075*np.exp(-(Y/.50)**4)+.005*np.sin(X*60+Y*8); dots=np.zeros(len(c))
    for x,y,r in PO5: dots=np.maximum(dots,np.clip((.80-np.hypot(X-x,Y-y)/r)/.16,0,1))
    z=c[:,2]; z=np.where((np.abs(Y)<.62),z*(1-m)+(zf-.09*dots)*m,z); z=np.where(np.abs(Y)<.75,z*(1-m2)+np.minimum(zg,z)*m2,z); c[:,2]=z; sco(v.me,c); sa(v.me,"pore",np.where(m>.5,dots*(1-m2),p0)); sa(v.me,"bead",np.maximum(ga(v.me,"bead"),0)*(1-m)+m*np.clip((.66-np.abs(Y))/.08,0,1)); sa(v.me,"haz",ga(v.me,"haz")*(1-m)); sa(v.me,"heat",.45*np.exp(-np.clip(np.hypot(X-xg,Y),0,9)/.12)*(up<.05))
    show(*GPS); a=R(17); b=.03-.05*two+.012*nz(T*25,3)+up; GD.location=(xg+.02,1.15*math.cos(a)-.10,b+1.15*math.sin(a)); GD.rotation_euler=(a,0,0); GA.rotation_euler=(0,0,t*47); INFO.setdefault("arcs",{})["S"]=[xg-.05,-.08,.10,1. if up<.05 and u<1 else 0.]; INFO["rate"]=430 if up<.05 and u<1 else 0; INFO["dir"]=[-7.5,-.9,1.5,.9]; INFO["spread"]=1.; INFO["sl"]=.8
    camset((lerp(-3.2,-2.4,k),lerp(-7.4,-6.8,k),lerp(4.3,4.3,k)),(xg*.35-.10,.10,.40),lerp(56,59,k),4.5,(xg*.5,-.1,.2)); key.data.energy=1400; fill.data.energy=380; rim.data.energy=1000
# ---------- electrodo tumbado
TIL=lambda t:lerp(8,60,ss(t,.35,3.5)); X13,VE13=-1.55,.62
def _bad(X,x0=X13,v=VE13): return np.clip((np.array([TIL(q) for q in np.linspace(0,4,81)])[np.clip(((X-x0)/v*20).astype(int),0,80)]-24)/16,0,1)
def _tcam(t,a=0.): k=CX(t); camset((lerp(-1.0,-.5,k),lerp(-11.6,-11.2,k),lerp(3.1,2.9,k)),(lerp(.25,.75,k)+a,0,1.42),lerp(50,51,k),6,(0,-.3,.4)); key.data.energy=1700; fill.data.energy=560
def _rodt(tip,til,T,on=1.,gap=.2,red=0.):
    """electrodo inclinado til grados hacia +x (arrastrando) con el arco soplado hacia atrás"""
    RD["B"].show(True); RD["B"].pose(tip,til,4.7); rodred("B",2.8,red); s=math.sin(R(til)); arcset("B",on,(tip[0]-.05-s*gap*.8,tip[1],tip[2]-gap*.62),T,.26+gap*.7,1.); ARC["B"].rotation_euler=(0,R(til*.9),0)
def a_tumba(t,T):
    """el electrodo se va tumbando de 8 a 60 grados; desde unos 25 salpica y el cordón se estropea"""
    place(None); hd=X13+VE13*t+.30; til=TIL(t); q=clamp((til-24)/16); v,c,X,Y=pz("t",hd,-1,dep=.05,decay=.8); b_=_bad(X); b=ga(v.me,"bead"); c[:,2]*=1+b_*b*(.55*np.sin(X*9.5+Y*2)+.30*np.sin(X*21+Y*7)-.15); c[:,1]+=b*b_*.10*np.sin(X*7); sco(v.me,c); zanjas(v,c,X,Y,hd,b_,.52,.15)
    bolas(t,X13,VE13,ok=lambda x:_bad(np.array([x]))[0]>.12*(1+3*h1(int(x*100))),ex=1.25); w=.05*q*(nz(T*7,2)-.5); _rodt((X13+VE13*t+w,0,.42+.16*q),til,T,1. if q<.5 or nz(T*9,4)>.2 else .4,.18+.34*q); INFO["rate"]=18+230*q; INFO["spread"]=1+.5*q; INFO["dir"]=None; _tcam(t)
def a_bien(t,T):
    """a 10 grados: baño limpio y la escoria se queda detrás"""
    place("B"); hd=-.75+.30*t; weld("B",hd,T,tilt=10,L=4.7); rodred("B",2.8,0); INFO["rate"]=16; _tcam(t,-.35)
def a_mal(t,T):
    """a 48 grados, de cerca: arco largo, gotas y salpicaduras que salen hacia atrás"""
    place(None); x0,v0=-.75,.34; hd=x0+v0*t+.30; v,c,X,Y=pz("t",hd,-1,dep=.09,decay=.9); b=ga(v.me,"bead"); c[:,2]*=1+b*(.50*np.sin(X*9.5+Y*2)+.30*np.sin(X*21+Y*7)-.1); sco(v.me,c); zanjas(v,c,X,Y,hd,1.,.52,.15); bolas(t+2.5,x0,v0,ex=1.1); w=.06*(nz(T*7,2)-.5); tip=(x0+v0*t+w,0,.58); _rodt(tip,48,T,1. if nz(T*9,4)>.2 else .4,.50); INFO["rate"]=260; INFO["spread"]=1.5
    for i,o in enumerate(DR[:3]): ph=(T*2.2+i/3)%1; o.hide_render=False; o.scale=(1.2,)*3; o.location=(tip[0]-.10-1.5*ph*(.6+.5*h1(i)),-.15-.5*ph*(i-1),tip[2]-.10+1.1*ph-2.0*ph*ph)
    k=CX(t); camset((lerp(-2.8,-2.0,k),lerp(-8.6,-8.0,k),lerp(3.5,3.3,k)),(.10,0,.85),lerp(58,62,k),4.5,(-.2,-.3,.3)); key.data.energy=1500
LEN=Grid("len13",120,70,MS,("heat",)); own(LEN.o)
def a_empuja(t,T):
    """inclinado al revés: empuja la escoria líquida por delante del baño y le suelda encima"""
    place(None); x0,v0=-.95,.34; hd=x0+v0*t+.30; v,c,X,Y=pz("t",hd,-1,dep=.03,decay=.8); b=ga(v.me,"bead"); c[:,2]*=1-.25*b; sco(v.me,c); L=.55+.50*ss(t,0,2.6); xs=np.linspace(hd-.42,hd+L,120); ys=np.linspace(-.66,.66,70); A,B_=np.meshgrid(xs,ys,indexing="ij"); u=(A-(hd-.42))/(L+.42); w=.56*np.sqrt(np.clip(1-np.clip((u-.62)/.38,0,1)**2,0,1))*(1+.08*np.sin(A*9+T)+.05*np.sin(A*21))*np.clip(.55+u*2,0,1); e=np.clip(1-(np.abs(B_)/np.maximum(w,.02))**2.6,0,1); Z=.15*e**.6*np.clip(u/.15,0,1)*(1+.10*np.sin(A*13+T*3)*np.sin(B_*9))-.02
    LEN.o.hide_render=False; LEN.set(A,B_,Z,heat=np.clip(.85*np.exp(-np.abs(A-hd)/.38)+.10*np.sin(A*17+B_*13),0,1)); _rodt((x0+v0*t,0,.44),-36,T,1. if nz(T*8,3)>.15 else .5,.20); INFO["rate"]=60; k=CX(t); camset((lerp(1.6,1.0,k),lerp(-9.6,-9.0,k),lerp(4.6,4.3,k)),(lerp(-.45,-.25,k),0,1.15),lerp(54,57,k),5,(hd,-.3,.3)); key.data.energy=1600; fill.data.energy=560
C=dict(d_dos=d_dos,d_bolas=d_bolas,d_zanja=d_zanja,d_rapido=d_rapido,p_tapa=p_tapa,p_corte=p_corte,a_corte=a_corte,p_radial=p_radial,a_tumba=a_tumba,a_bien=a_bien,a_mal=a_mal,a_empuja=a_empuja); FAST=dict(p_radial=[(1.75,2.2)],a_mal=[(0,4)],d_bolas=[(0,4)])
def need(c): return [f for f in range(N) if f%(4 if c in("d_dos","d_zanja","a_corte") else 2)==0 or f==N-1 or any(a<=f/30<=b for a,b in FAST.get(c,[]))]
_rh13=hideall
def hideall():
    _rh13(); INFO["dir"]=None; INFO["sl"]=1; INFO["spread"]=1.; INFO["arcs"]={}
    for v in V13.values(): v.p.g.o.location=(0,0,0); v.p.b.location=(0,0,-TH/2-.05)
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
