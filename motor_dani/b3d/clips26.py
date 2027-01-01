"""Tanda de enero 2027: monedas, movimientos 6013, pulsado, arco largo, fina con gruesa y mandos MIG. bl/bin/python clips26.py <pct> <spp> <ids> [frames]"""
_s26=open("/home/claude/video/b3d/clips22.py").read(); _p26,_q26=_s26.split("C=dict(t_agujero=t_agujero)",1); exec(_p26)
def esc(c,X,Y,hw,pos,amp,cur=.8,vol=None,anc=None,liso=None):
    """escalones de moneda: pos = posiciones de cada toque; devuelve indice y fraccion"""
    ix=np.interp(X+(np.clip(np.abs(Y)/hw,0,1.3))**2*hw*cur,pos,np.arange(len(pos))); fr=ix%1.; i=np.clip(ix.astype(int),0,len(pos)-1); u=np.clip(np.abs(Y)/hw,0,1); pr=np.clip(1-u**3,0,1)
    z=amp*((1-fr)**.9-.42)*pr
    if liso is not None: z*=liso
    return i,fr,z
REG=np.arange(-3.2,3.4,.24)
def _mon(v,hd,pos,t,amp=.075,heat=1.,cool=None,vol=None,anc=None,tint=1.):
    RIP[0]=0.; c=v.pose(hd,dep=.05 if cool is None else 0,tint=tint,decay=.30,heat=heat,cool=cool); RIP[0]=1.; X,Y=c[:,0].copy(),c[:,1].copy(); b=ga(v.me,"bead"); d=hd-X; lis=np.clip((d-.50)/.22,0,1)*b; hw=P["O"]["hw"]; i,fr,z=esc(c,X,Y,hw,pos,amp,liso=lis)
    if vol is not None:
        gx=np.interp(X,pos,np.arange(len(pos))); ce=np.arange(len(pos)); xx=np.linspace(-3.4,4,900); gg=np.interp(xx,pos,ce); kk=np.exp(-np.linspace(-2.2,2.2,31)**2); kk/=kk.sum(); sm_=lambda q:np.interp(X,xx,np.convolve(np.pad(np.interp(gg,ce+.5,q[ce%len(q)]),15,mode="edge"),kk,"valid")); sv=sm_(vol); sw=sm_(anc); g=np.clip((d-.2)/.5,0,1); c[:,2]*=1+(sv-1)*b*g; w=1+(sw-1)*g; a=np.abs(Y); c[:,1]=np.sign(Y)*np.where(a<hw,a*w,np.where(a<.9,hw*w+(a-hw)*(.9-hw*w)/(.9-hw),a))
    c[:,2]+=z; sco(v.me,c); sa(v.me,"pore",np.zeros(len(c))); tn=ga(v.me,"haz"); u=np.clip(np.abs(Y)/hw,0,1); sa(v.me,"haz",np.clip(np.where(b>.5,(.20+.13*fr-.05*u)*tint*np.clip((d-.6)/1.0,0,1)*np.clip(1-ga(v.me,"heat")*1.6,0,1),tn),0,1)); return c,X,Y,d
def t_compas(t,T):
    """TIG: toca, avanza y para, un toque cada 0,8 s; el cordón sale en monedas iguales"""
    place(None); tiglight(); per=.80; u=t/per; n=int(u); c=u-n; s=.24; hd=.02+s*(n+ss(c,.48,.80)); dab=ss(c,.06,.24)*(1-ss(c,.36,.52)); k=CX(t); _mon(PO,hd,REG+.02-.40,t); px=hd-.34
    TG.pose((px,0,.40)); tarc((px,0,.40),.05,T); filler((px+lerp(.98,.30,dab),-.05,lerp(.30,.10,dab)),hot=.35+.65*dab); g=clamp((c-.20)/.10); FD.hide_render=not(.18<c<.40); FD.scale=[.095*(1-g*.7)]*3; FD.location=(px+.36-.10*g,-.05,.12-.05*g)
    camset((lerp(-2.6,-1.7,k),lerp(-6.4,-6.1,k),lerp(4.6,4.2,k)),(px*.45-.25,0,.42),lerp(66,72,k),3.4,(px-.3,-.2,.15)); INFO["rate"]=0
_rc=random.Random(7); EVC=[(.10,.12),(.45,.44),(1.15,.10),(1.42,.52),(2.25,.12),(2.50,.40),(3.25,.14),(3.55,.34)]; _pc=[.0]; 
for _ in range(16): _pc.append(_pc[-1]-_rc.choice([.11,.14,.38,.50,.20]))
_acc=0.; PCH=[.02-.40+q for q in _pc[::-1]]
for _,s_ in EVC: _acc+=s_; PCH.append(.02-.40+_acc)
PCH=np.array(PCH+[PCH[-1]+.3*i for i in range(1,8)]); VOL=np.array([1.,1.7,.7,1.5,.75,1.85,.6,1.3,.8,1.6,.7]); ANC=np.array([1.,1.24,.80,1.14,.84,1.30,.76,1.08,.84,1.20,.80])
def t_churro(t,T):
    """TIG sin compás: toques a destiempo y de distinto tamaño; el cordón sale a bultos"""
    place(None); tiglight(); k=CX(t); hd=.02; dab=0.; big=0
    for i,(a,s) in enumerate(EVC): hd+=s*ss(t,a+.10,a+.34); q=ss(t,a-.06,a+.06)*(1-ss(t,a+.10,a+.24)); big=(.07+.05*(i%2)) if q>dab else big; dab=max(dab,q)
    _mon(PO,hd,PCH,t,amp=.07,vol=VOL,anc=ANC); px=hd-.34; w=.05*(nz(T*3,1)-.5); TG.pose((px,w,.44+.10*nz(T*2,5)),-15+5*(nz(T*1.7,2)-.5)); tarc((px,w,.46),.05,T,1,0,1.1); filler((px+lerp(.95,.28,dab),-.05,lerp(.34,.10,dab)),hot=.35+.65*dab); FD.hide_render=dab<.5; FD.scale=[big]*3; FD.location=(px+.30,-.05,.12)
    camset((lerp(-2.6,-1.7,k),lerp(-6.4,-6.1,k),lerp(4.6,4.2,k)),(px*.45-.25,0,.42),lerp(66,72,k),3.4,(px-.3,-.2,.15)); INFO["rate"]=0
PO2=Fine("O",attrmix(inoxmat(),"pore",(.010,.0095,.009),.97,.0,.03),110); PO3=Fine("O",attrmix(inoxmat(),"pore",(.010,.0095,.009),.97,.0,.03),110)
def _mueve(v,y): v.p.g.o.location=(0,y,0); v.p.b.location=(0,y,-TH/2-.05)
def _frio(): key.data.color=(1,.97,.93); rim.data.color=(1,.9,.8); fill.data.color=(.8,.88,1)
def t_par(t,T):
    """dos cordones TIG terminados: delante monedas iguales, detrás uno a bultos"""
    place(None); _frio(); k=ss(t,0,4); _mon(PO2,9,REG,t); _mon(PO3,9,PCH,t,amp=.07,vol=VOL,anc=ANC); _mueve(PO2,-1.55); _mueve(PO3,1.55); INFO["rate"]=0
    camset((lerp(-3.0,2.2,k),lerp(-7.2,-7.0,k),lerp(6.2,5.6,k)),(lerp(-.45,.35,k),-.10,0),lerp(56,58,k),5,(0,-.6,.1)); aim(key,(lerp(-6,6,k),2.5,7),(0,0,0)); key.data.energy=1150; rim.data.energy=700; aim(rim,(lerp(5,-5,k),6,4),(0,0,0)); fill.data.energy=430
# ---------- electrodo: movimientos
P["W"]=dict(hw=.42,h=.24,pen=.2,und=0,ex=(2.4,.8),rf=13,ra=.0,wob=.02); W3=[Fine("W",attrmix(hmat(),"pore",(.030,.016,.010),.62),190) for _ in range(3)]
def _mov(v,hd,A,hw,h,paso,t=None,ty=0.,frio=False,mal=0.):
    P["W"].update(hw=hw,h=h,wob=.02+.05*mal); c=v.pose(hd,dep=0,decay=.5,cool=(lambda X:0*X) if frio else None); X,Y=c[:,0].copy(),c[:,1].copy(); b=ga(v.me,"bead"); d=hd-X; lis=np.clip((d-.45)/.3,0,1)*b
    pos=np.arange(-3.4,3.6,paso); i,fr,z=esc(c,X,Y,hw,pos,.020+.045*min(1,A/.3),cur=.55 if A<.4 else .35,liso=lis); c[:,2]+=z; u=np.abs(Y)/hw
    if A>.1: c[:,2]+=b*h*(-.22*np.exp(-(u/.45)**2)+.06*np.exp(-((u-.8)/.15)**2))*lis
    po=np.zeros(len(c))
    if mal:
        for y0,ph in((-.42,0.),(.30,2.1)):
            yc=hw*(y0+.07*np.sin(X*4+ph)+.04*np.sin(X*11+ph)); wd=.055*np.clip(.55+.8*np.sin(X*2.6+ph)+.5*np.sin(X*6.1+ph),0,1.2); g=np.exp(-((Y-yc)/np.maximum(wd,1e-3))**4)*(wd>.008)*np.clip((d-.8)/.3,0,1); c[:,2]-=.06*g; po=np.maximum(po,g)
        po=np.maximum(po,np.clip((u-.90)/.06,0,1)*np.clip((1.10-u)/.06,0,1)*np.clip(.5+np.sin(X*5)+.6*np.sin(X*13),0,1)*.85*np.clip((d-.5)/.3,0,1))
    sco(v.me,c); sa(v.me,"pore",po)
    if not frio:
        px=hd-min(hw,.5)*.60; r=np.hypot(X-px,Y-ty); H=b*np.clip(np.exp(-np.maximum(0,r-.26)/.20)+.62*np.exp(-np.maximum(0,d-.25)/.42)*(d>0),0,1); sa(v.me,"heat",H*(d>-.05)); return px
def _elec(x,y,T,r=22): RD["B"].show(True); RD["B"].pose((x,y,.38),13,5.0); rodred("B",3,0); arcset("B",1,(x-.03,y,.25),T,.27); INFO["rate"]=r
def _camw(t,px): k=CX(t); camset((lerp(-3.0,-2.2,k),lerp(-6.2,-5.9,k),lerp(5.6,5.1,k)),(px*.5-.20,0,.42),lerp(58,62,k),3.8,(px-.2,-.1,.2)); key.data.energy=1400
def e_recto(t,T):
    """electrodo en línea recta: cordón estrecho y parejo"""
    place(None); px=_mov(W3[0],-.10+.36*t,0,.42,.24,.085); _elec(px+.03,0,T); _camw(t,px)
def _osc(t,per): s=math.sin(2*math.pi*t/per); return math.copysign(abs(s)**.55,s)
def e_luna(t,T):
    """electrodo en media luna corta: abre un poco y para en los lados"""
    place(None); y=.26*_osc(t,1.0); px=_mov(W3[0],-.05+.24*t,.26,.60,.24,.12,t,y); _elec(px+.03-.06*abs(y)/.26,y,T); _camw(t,px)
def e_ancho(t,T):
    """electrodo de lado a lado, demasiado: cordón enorme con escoria por medio"""
    place(None); y=.66*math.sin(2*math.pi*t/1.35); px=_mov(W3[0],-.05+.24*t,.66,.92,.21,.17,t,y,mal=1.); _elec(px+.03,y,T,40); _camw(t,px)
def e_tres(t,T):
    """tres cordones terminados: recto, media luna y demasiado ancho"""
    place(None); k=ss(t,0,4); _frio(); _mov(W3[0],9,0,.42,.24,.085,frio=True); _mov(W3[1],9,.26,.60,.24,.12,frio=True); _mov(W3[2],9,.66,.92,.21,.17,frio=True,mal=1.); [_mueve(v,y) for v,y in zip(W3,(-4.3,-1.24,1.82))]; INFO["rate"]=0
    camset((lerp(-2.0,1.5,k),lerp(-9.9,-9.5,k),lerp(12.0,11.4,k)),(lerp(-.25,.2,k),-1.35,0),lerp(50,53,k),8,(0,-1.2,0)); aim(key,(lerp(-7,7,k),3,8),(0,0,0)); key.data.energy=1900; rim.data.energy=900; aim(rim,(lerp(6,-6,k),7,5),(0,0,0)); fill.data.energy=560
# ---------- TIG pulsado en chapa fina
THN=bx(0,0,-.115,5.2,3.0,.13,PI,0); PAT=[bx(x,0,-.62,.5,3.0,.90,MP,.03) for x in(-2.35,2.35)]
def _pk(t): c=t%1.; return ss(c,.02,.07)*(1-ss(c,.34,.42))
def t_pulso(t,T):
    """TIG pulsado, un pulso por segundo (arriba de 0,02 a 0,38 de cada segundo); varilla en cada pulso, chapa fina"""
    place(None); tiglight(); n=int(t); c=t-n; pk=_pk(t); s=.27; hd=.05+s*(n+ss(c,.45,.80)); k=CX(t); _mon(PO,hd,np.arange(-3.3,3.5,s)+.05-.40,t,amp=.07,heat=.50+.50*pk); PO.p.b.hide_render=True; show(THN,*PAT); px=hd-.34
    TG.pose((px,0,.40),hot=.55+.45*pk); tarc((px,0,.40),.05,T,.30+.70*pk,0,.50+.85*pk); LP["T"].data.energy*=.35+1.05*pk; dab=ss(c,.14,.24)*(1-ss(c,.34,.46)); filler((px+lerp(.95,.30,dab),-.05,lerp(.30,.10,dab)),hot=.3+.7*dab); FD.hide_render=True
    key.data.energy=650; camset((lerp(-2.0,-1.1,k),lerp(-7.2,-6.8,k),lerp(3.8,3.3,k)),(px*.5-.05,0,.48),lerp(66,70,k),3.6,(px,-.2,.2)); INFO["rate"]=0
# ---------- arco largo
V4=.32
def _alt(t): return 1.15*ss(t,.45,2.6)
def t_sube(t,T):
    """la antorcha se separa de 0,45 a 2,6 s: el arco se abre, el cordón se ensancha, se aplana y se apaga el color"""
    place(None); tiglight(); k=CX(t); hd=-.10+V4*t; f=_alt(t)/1.15; c=PO.pose(hd,dep=.05*(1-f),tint=1.,decay=.30+.15*f); X,Y=c[:,0].copy(),c[:,1].copy(); d=hd-X; tx=np.clip((X+.10+.25)/V4,0,4); q=np.clip((tx-.45)/2.15,0,1); q=q*q*(3-2*q); hw=P["O"]["hw"]; a=np.abs(Y); w=1+1.0*q
    c[:,1]=np.sign(Y)*np.where(a<hw,a*w,np.where(a<1.3,hw*w+(a-hw)*(1.3-hw*w)/(1.3-hw),a)); b=ga(PO.me,"bead"); c[:,2]*=1-.55*q*b; c[:,2]+=b*q*.012*np.sin(X*17+Y*9); sco(PO.me,c); sa(PO.me,"pore",np.clip(q*.80*np.clip((d-.55)/.5,0,1)*(b*.75+.45*np.exp(-np.clip(a-hw,0,9)/.18)*(1-b)),0,.8))
    px=hd-.34; tz=.32+_alt(t); TG.pose((px,0,tz)); wx=.25*f*(nz(T*4,7)-.5); tarc((px,0,tz),.04,T,1. if f<.6 or nz(T*9,2)>.2 else .55,wx,1+1.05*f); INFO["rate"]=0; INFO["gas"]=dict(o=[px,0,tz],tilt=-15,ri=.62,rc=.30,z1=.9,z0=.46,k=float(1-.75*f),wind=float(.5*f),sec=0.)
    camset((lerp(-2.4,-1.9,k),lerp(-7.8,-7.6,k),lerp(4.2,4.9,k)),(px*.45-.10,0,lerp(.58,.72,f)),lerp(62,63,k),4,(px-.2,-.2,.3))
def t_justo(t,T):
    """de cerca y de lado: la punta a la distancia de su propio grosor"""
    place(None); tiglight(); k=CX(t); hd=.02+.20*t; PO.pose(hd,dep=.06,tint=1.,decay=.28); sa(PO.me,"pore",np.zeros(len(PO.me.vertices))); px=hd-.34; TG.pose((px,0,.34)); tarc((px,0,.34),.03,T,1,0,.85); INFO["rate"]=0
    camset((lerp(-.7,-.2,k)+px,lerp(-5.0,-4.5,k),lerp(1.25,1.05,k)),(px+.03,0,.52),lerp(70,76,k),3.6,(px,-.15,.35)); key.data.energy=700
# ---------- fina con gruesa (solape)
LX=np.linspace(-2.6,2.6,360); LY=np.concatenate([np.linspace(-1.5,-.85,8),np.linspace(-.82,.82,230),np.linspace(.85,1.5,8)]); LG=Grid("lg",360,246,attrmix(hmat(),"fina",(.52,.55,.60),.30),("heat","bead","haz","fina")); own(LG.o); LB=bx(0,0,-.56,5.2,3.0,1.10,MP,.0); TF=.17
def _lap(t,T,bien):
    place(None); tiglight(); X,Y=np.meshgrid(LX,LY,indexing="ij"); v=.34; ax=-.55+v*t; d=ax+.18-X; n=.30*np.sin(X*3.1)+.42*np.sqrt(np.sin(X*4.6+1)**2+.06)+.08*np.sin(X*11)
    if bien:
        c=t%1.; fl=ss(c,.70,.78)*(1-ss(c,.90,.98)); ay=-.27+.34*fl; ed=np.zeros_like(X); z=TF/(1+np.exp(-np.clip((Y-ed)/.008,-50,50))); yc=-.10; hw=.34; capx=np.sqrt(np.clip(1-np.clip((.34-d)/.34,0,1)**2,0,1))*(d>0); u=np.abs(Y-yc)/np.maximum(hw*capx,1e-3); b=np.clip((1.02-u)/.08,0,1)*(capx>.05); ix=(X+(u.clip(0,1))**2*hw*.8)/.15; fr=ix%1.; zz=(.10+.16*np.clip((Y+.45)/.5,0,1))*np.clip(1-u**2.6,0,1)**.55*capx+.030*((1-fr)**.9-.42)*np.clip(1-u**3,0,1)*np.clip((d-.45)/.3,0,1); z=np.where(b>0,np.maximum(z*(Y>yc),0)*(1-b)+np.maximum(zz,z*np.clip((Y-.10)/.1,0,1))*b,z)
        H=b*np.exp(-np.maximum(0,d-.48)/.30)+.45*np.exp(-np.hypot(X-ax,Y-ay)/.25)*(1-b); hz=(1-b)*np.exp(-np.maximum(0,np.abs(Y-yc)-hw)/.22)*np.clip(d/.4,0,1); on=1.; wd=1.
    else:
        ay=.06; rec=ss(t,.15,.7); back=np.clip((d-.02)/.30,0,1)*np.clip((X+.95)/.25,0,1); ed=back*(.40+.16*n)*rec; lip=np.exp(-((Y-ed-.085)/.085)**2)*back; z=TF/(1+np.exp(-np.clip((Y-ed-.02)/(.008+.018*back),-50,50)))+.13*lip*(1+.5*n); u=np.hypot((X+1.35)/.28,(Y+.12)/.22); b=lip.clip(0,1)
        for q in range(7): x0=-.9+.27*q+.09*math.sin(q*7); rr=.065+.05*h1(q*5); r=np.hypot((X-x0)/rr/1.3,(Y+.13+.11*math.sin(q*3))/rr); g=np.clip(1-r**2,0,1)**.5*(ax-x0>.15); z=np.maximum(z,.9*rr*g); b=np.maximum(b,g>0)
        r=np.hypot(X-ax,Y-ed-.02); H=np.maximum(b*np.exp(-np.maximum(0,d-.15)/.42),np.exp(-(r/.26)**2)*(Y>ed-.05)); hz=np.exp(-np.maximum(0,Y-ed)/.42)*(Y>ed-.05)*np.clip((d+.25)/.4,0,1)*(1-b); on=1.; wd=1.15
    Z=z.copy(); Z[:,0]=Z[:,-1]=-.14; Z[0,:]=Z[-1,:]=-.14; show(LG.o,LB); LG.set(X,Y,Z,heat=np.clip(H,0,1),bead=np.clip(b,0,1).astype(float),haz=np.clip(hz,0,1),fina=np.where(Y>=ed,1.,0.)*(1-np.clip(b,0,1))*(1-.55*np.clip(hz,0,1))); k=CX(t); TG.pose((ax,ay,.44),-15); tarc((ax,ay,.44),.06 if bien else .12,T,on,0,wd); INFO["rate"]=0
    if bien: db=ss(t%1.,.25,.38)*(1-ss(t%1.,.50,.64)); filler((ax+lerp(.95,.30,db),-.16,lerp(.32,.12,db)),hot=.35+.65*db)
    camset((lerp(-2.6,-1.8,k),lerp(-6.4,-6.0,k),lerp(4.9,4.4,k)),(ax*.5-.05,.02,.36),lerp(62,66,k),4,(ax-.15,-.1,.15)); key.data.energy=1150; fill.data.energy=420
def t_derrite(t,T):
    """solape: la chapa fina se derrite y se retira del arco; la gruesa casi no se entera"""
    _lap(t,T,False)
def t_flota(t,T):
    """solape: el arco está en la gruesa y cada segundo da un toque rápido a la fina (0,70-0,98)"""
    _lap(t,T,True)
# ---------- MIG: mandos
def _mig(t,hd,hw,h,mal,plano_=False):
    P["M"].update(hw=hw,h=h,wob=.03+.12*mal); PM.pose(hd,dep=.05,decay=.45); P["M"].update(hw=.55,h=.24,wob=.03); o=PM.g.me; c=gco(o); X,Y=c[:,0],c[:,1]; b=ga(o,"bead"); lu=mal*(.17*np.sin(X*5.3)+.11*np.sin(X*9.7+1)); c[:,2]*=1+b*lu; a=np.abs(Y); c[:,1]=np.where(a<.9,np.sign(Y)*np.where(a<hw,a*(1+.7*lu),hw*(1+.7*lu)+(a-hw)*(.9-hw*(1+.7*lu))/(.9-hw)),Y); sco(o,c)
def m_golpea(t,T):
    """demasiado hilo para ese voltaje: el hilo golpea la chapa, empuja la pistola y el arco salta"""
    place(None); k=CX(t); hd=-.20+.34*t; _mig(t,hd,.37,.31,1.); px=hd-.24; c=(T*3.6)%1; go=max(0,math.sin(c*math.pi))**3; on=1. if c>.50 and nz(T*17,3)>.18 else 0.; r=.16*go; MG.pose((px+.05*go,0,.10+r),-14-4*go); MG.w.scale=(1,1,1+r*.45); MG.w.location=(0,0,-r); heatz(MG.w,lambda z:.9*np.exp(-z/.35)+.25*np.exp(-z/1.2))
    arcset("M",on*.9,(px,-.05,.26),T,.26,1.1); LP["M"].location=(px,-.32,.35); FD.hide_render=True; INFO["rate"]=150*on+14; INFO["spread"]=1.35; camset((lerp(3.2,2.5,k),lerp(-9.0,-8.6,k),lerp(2.5,2.8,k)),(px*.6+.02+.03*go*nz(T*30,1),0,1.02),lerp(56,60,k),3.8,(px,-.3,.4)); key.data.energy=1500; fill.data.energy=420
def m_funde(t,T):
    """demasiado voltaje para tan poco hilo: arco largo, el hilo se funde casi en la boquilla y el cordón queda ancho y plano"""
    place(None); k=CX(t); hd=-.20+.34*t; _mig(t,hd,.80,.11,.25); px=hd-.36; L=.92+.10*math.sin(T*3)+.06*nz(T*6,2); MG.pose((px,0,.22),-12)
    for o in MG.all: o.location=(0,0,.10)
    MG.w.location=(0,0,L+.10); MG.w.scale=(1,1,max(.2,(2.1-L)/2.1)); heatz(MG.w,lambda z:np.exp(-z/.45)+.35*np.exp(-z/1.5)); a=R(12); on=1. if nz(T*8,4)>.15 else .5; tp=(px+math.sin(-a)*L,-.03,.24+math.cos(a)*L); tarc(tp,.10,T,on,px-tp[0]+.02,1.9); ARC["M"].hide_render=True; INFO.setdefault("arcs",{}).pop("M",None); INFO["arcs"]["M"]=[px,-.05,.24,on]; LP["M"].location=(px,-.40,.55)
    ph=(T*1.7)%1; FD.hide_render=False; FD.scale=(.10,.10,.12); q=ph**1.7; FD.location=(px+math.sin(-a)*L*(1-q),-.06,lerp(.22+L,.16,q)); INFO["rate"]=55; INFO["spread"]=1.2
    camset((lerp(3.2,2.5,k),lerp(-9.4,-9.0,k),lerp(2.6,2.9,k)),(px*.6+.02,0,1.10),lerp(56,60,k),3.8,(px,-.3,.6)); key.data.energy=1400; fill.data.energy=420
def m_tres(t,T):
    """tres cordones terminados: alto y estrecho, bueno, ancho y plano"""
    place(None); k=ss(t,0,4); _frio()
    for v,y,(hw,h,m) in zip(W3,(-4.3,-1.24,1.82),((.32,.38,1.),(.55,.24,0.),(.84,.10,.2))):
        P["W"].update(hw=hw,h=h,wob=.03+.12*m); c=v.pose(9,cool=lambda X:0*X); X=c[:,0]; b=ga(v.me,"bead"); Y=c[:,1].copy(); lu=m*(.17*np.sin(X*5.3)+.11*np.sin(X*9.7+1))*(hw<.5); c[:,2]*=1+b*lu; c[:,2]+=esc(c,X,Y,hw,np.arange(-3.4,3.6,.10),.018,cur=.6,liso=b)[2]; a=np.abs(Y); c[:,1]=np.where(a<.9,np.sign(Y)*np.where(a<hw,a*(1+.7*lu),hw*(1+.7*lu)+(a-hw)*(.9-hw*(1+.7*lu))/(.9-hw)),Y); sco(v.me,c); sa(v.me,"pore",np.zeros(len(c))); _mueve(v,y)
    INFO["rate"]=0; camset((lerp(2.0,-1.5,k),lerp(-10.4,-10.0,k),lerp(11.0,10.4,k)),(lerp(.25,-.2,k),-1.35,0),lerp(50,53,k),8,(0,-1.2,0)); aim(key,(lerp(-7,7,k),3,7),(0,0,0)); key.data.energy=1900; rim.data.energy=900; aim(rim,(lerp(6,-6,k),7,4),(0,0,0)); fill.data.energy=560
def t_liso(t,T):
    """cordón TIG de inox terminado, liso y sin monedas, cámara a lo largo"""
    place(None); _frio(); k=ss(t,0,4); RIP[0]=0.; c=PO2.pose(9,dep=0,tint=1.); RIP[0]=1.; X=c[:,0]; b=ga(PO2.me,"bead"); c[:,2]+=b*.0009*np.sin((X+(c[:,1]/.42)**2*.24)*60); sco(PO2.me,c); sa(PO2.me,"pore",np.zeros(len(c))); tn=ga(PO2.me,"haz"); sa(PO2.me,"haz",np.where(b>.5,.24,tn)); INFO["rate"]=0
    camset((lerp(-4.2,1.6,k),lerp(-4.8,-5.0,k),lerp(4.2,3.9,k)),(lerp(-.8,.5,k),0,.02),58,3.8,(0,-.1,.1)); aim(key,(lerp(-6,6,k),2.5,7),(0,0,0)); key.data.energy=1000; rim.data.energy=600; aim(rim,(lerp(5,-5,k),6,4),(0,0,0)); fill.data.energy=420
PO4=Fine("O",attrmix(inoxmat(),"pore",(.13,.13,.135),.78,.75),110)
def t_abierto(t,T):
    """cordón TIG terminado que pasa de estrecho y dorado a ancho, aplastado y gris (arco cada vez más largo)"""
    place(None); _frio(); k=ss(t,0,4); c=PO4.pose(9,dep=0,tint=1.); X,Y=c[:,0].copy(),c[:,1].copy(); q=np.clip((X+.75)/1.5,0,1); q=q*q*(3-2*q); hw=P["O"]["hw"]; a=np.abs(Y); w=1+1.0*q
    c[:,1]=np.sign(Y)*np.where(a<hw,a*w,np.where(a<1.3,hw*w+(a-hw)*(1.3-hw*w)/(1.3-hw),a)); b=ga(PO4.me,"bead"); c[:,2]*=1-.55*q*b; c[:,2]+=b*q*(.014*np.sin(X*17+Y*9)+.008*np.sin(X*41-Y*23)); sco(PO4.me,c); sa(PO4.me,"pore",np.clip(q*1.25*(b*(.85+.10*np.sin(X*9+Y*5))+.45*np.exp(-np.clip(a-hw,0,9)/.18)*(1-b)),0,.97)); INFO["rate"]=0
    camset((lerp(-3.6,.4,k),lerp(-5.6,-5.9,k),lerp(4.8,4.6,k)),(lerp(-.55,.55,k),0,.02),lerp(56,54,k),3.8,(0,-.1,.1)); aim(key,(lerp(-6,6,k),2.5,7),(0,0,0)); key.data.energy=1150; rim.data.energy=700; aim(rim,(lerp(5,-5,k),6,4),(0,0,0)); fill.data.energy=460
C=dict(t_abierto=t_abierto,t_liso=t_liso,t_compas=t_compas,t_churro=t_churro,t_par=t_par,e_recto=e_recto,e_luna=e_luna,e_ancho=e_ancho,e_tres=e_tres,t_pulso=t_pulso,t_sube=t_sube,t_justo=t_justo,t_derrite=t_derrite,t_flota=t_flota,m_golpea=m_golpea,m_funde=m_funde,m_tres=m_tres)
FAST=dict(t_compas=[(.8*i+.02,.8*i+.66) for i in range(5)],t_churro=[(a-.06,a+.34) for a,_ in EVC],t_pulso=[(i,i+.48) for i in range(4)],t_flota=[(i+.2,i+1.) for i in range(4)],m_golpea=[(0,2.6)],m_funde=[(0,3.2)])
_r0=_q26.split("\n",2)[2]
_r0=_r0.replace('RD["B"].show(False);','RD["B"].show(False); _rz();',1)
def _rz():
    for v in(PO2,PO3,*W3): _mueve(v,0)
    MG.w.location=(0,0,0)
exec(_r0)
