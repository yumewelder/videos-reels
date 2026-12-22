import json,numpy as np,soundfile as sf,math,post
from scipy.signal import resample_poly,butter,sosfilt
from post import TL,CUT,END
SR=48000; TOT=post.TOT/30; N=int(TOT*SR); m=np.zeros(N+SR*4); D="/home/claude/videos-reels/sfx/"
def ld(n): a,s=sf.read(D+n+".wav"); a=a if a.ndim==1 else a.mean(1); return resample_poly(a,SR//100,s//100)
def add(x,t,g): i=int(max(0,t)*SR); m[i:i+len(x)]+=x[:len(m)-i]*g
hp=lambda x,f:sosfilt(butter(2,f,"high",fs=SR,output="sos"),x)
arc=ld("arco_soldadura_loop"); arc=np.tile(arc,12)[:N]; e=np.zeros(END)
for f in range(END):
    I=post.IN[f]; a=I["arcs"]; e[f]=min(1.,sum(v[3] for v in a.values())*(.5 if I["shot"]=="hook" else .92 if I["shot"]=="c120" else .8))
m[:N]+=arc*np.interp(np.arange(N)/SR,np.arange(END)/30,e,right=0)*.34
rng=np.random.default_rng(2); cr=np.zeros(N); A,c0,B,F=[TL[k]["t0"] for k in("a45","c120","b80","ficha")]
for t in rng.uniform(c0,c0+4.25,150): i=int(t*SR); n=int(rng.uniform(.004,.02)*SR); cr[i:i+n]+=rng.normal(size=n)*np.exp(-np.arange(n)/n*4)*rng.uniform(.2,.9)
m[:N]+=hp(cr,2500)*.10
add(ld("arco_encendido_zap"),0,.5)
for q in CUT[1:-1]: add(ld("whoosh_metal"),q/30-.12,.42)
for q in(A,c0,B):
    for d,g in((.03,.7),(.13,.6),(.23,.8)): add(ld("clic_contador"),q+d,g)
add(ld("golpe_metal_seco"),A+2.98,.7); add(ld("impacto_grave"),A+3.70,.8)
for t in(A+4.06,A+4.76): add(ld("chapa_cae_clang"),t-.01,.75)
s=ld("radial_corte"); s=s[:int(.75*SR)]*np.linspace(1,0,int(.75*SR))**.6
for t in(A+5.30,c0+4.30): add(s,t,.16)
add(ld("impacto_grave"),c0+2.56,.5); add(ld("golpe_metal_seco"),c0+5.84,.45); add(ld("golpe_metal_seco"),A+7.4,.45)
pk=ld("picar_escoria")[:int(.42*SR)]
for t in(B+4.28,B+4.76): add(pk,t-.02,.95); add(ld("golpe_metal_seco"),t-.01,.5)
add(ld("ding_acierto"),B+5.10,.6); add(ld("ding_acierto"),F+1.45,.32); add(ld("whoosh_metal"),F+1.25,.35)
for i in range(3): add(ld("clic_contador"),F+.05+.09*i,.5); add(ld("clic_contador"),F+1.65+.12*i,.5)
v,s0=sf.read("voz.wav"); v=resample_poly(v,2,1)[:N]; v=np.pad(v,(0,N-len(v)))
sf.write("sfx.wav",np.clip(m[:N],-1,1).astype(np.float32),SR); sf.write("voz48.wav",v.astype(np.float32),SR); print(TOT,abs(m).max(),abs(v).max())
# Mención fija de la guía en la cola de la tabla (el rótulo sale en ficha+5.9)
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/voces/kokoro-v1.0.onnx","/home/claude/voces/voices-v1.0.bin"); st=.5*k.get_voice_style("am_adam")+.5*k.get_voice_style("em_alex")
g,_=k.create("Tienes la guía gratis en mi perfil.",voice=st,speed=1.12,lang="es"); q=np.where(abs(g)>.006)[0]; g=g[max(0,q[0]-800):q[-1]+1200]; g=resample_poly(g,2,1)
rms=lambda x:np.sqrt(np.mean(x[abs(x)>.02]**2)); g*=rms(v)/rms(g); i=int((F+5.88)*SR); print("guia",len(g)/SR,"fin",i/SR+len(g)/SR); n=min(len(g),N-i); v[i:i+n]+=g[:n]; sf.write("voz48.wav",np.clip(v,-1,1).astype(np.float32),SR)
