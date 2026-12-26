import sys; sys.path.insert(0,"/home/claude/video/hib"); from cortos3 import *
D="/home/claude/video/hib/k_punta"; CO=Clip("v_corta"); OX=Clip("v_oxida"); SG=Clip("t_sin_gas"); GA=Clip("t_dentro")
def a(t,P):
    ct=clamp(.80*t,0,3.95); kw=dict(zoom=1.04+.015*t); im=CO.frame(ct,**kw)
    def ov(c):
        velo(c); T1(c,"CORTA ESTO",t,330,146,YEL); x,y=CO.punto(ct,(-1.45,-.3,1.0),**kw)[:2]; k=(1. if t<1.35 else max(0,1-(t-1.35)/.2)); k>.02 and anillo(c,x,y,150,k,t)
    return im,ov
def b(t,P):
    im=OX.frame(clamp(.02+.78*t,0,3.95),zoom=1.06+.02*t); q=cuando(P,"oxida")-.35
    def ov(c): velo(c); T1(c,"FUERA DEL GAS",t,330,122); pill(c,"SE OXIDA",W/2,1390,104,RED,WHITE,pop(t,q))
    return im,ov
def cc(t,P):
    im=SG.frame(clamp(2.3+.38*t,0,3.95),zoom=1.40+.03*t,cx=.32,cy=.62)
    def ov(c): velo(c); T1(c,"ACABA EN EL CORDÓN",t,330,108,RED); pill(c,"SUCIEDAD DENTRO",W/2,1390,86,RED,WHITE,pop(t,cuando(P,"suciedad")-.1))
    return im,ov
def d(t,P):
    q=P["fr"][1]["t"]-.05; im=GA.frame(clamp(.05+.75*t,0,3.95),zoom=1.05+.02*t)
    def ov(c): velo(c); T1(c,"DENTRO DEL GAS",t,330,122,GREEN); pill(c,"¿TÚ LA CORTAS?",W/2,1390,92,YEL,DARK,pop(t,q))
    return im,ov
cliC(D,dict(a=a,b=b,c=cc,d=d),lambda T,Q:[("golpe_metal_seco",1.69,.9),("chapa_cae_clang",2.45,.35),("impacto_grave",T["b"]+cuando(Q["b"],"oxida")-.35,.6),("impacto_grave",T["c"]+cuando(Q["c"],"suciedad")-.1,.55),("ding_acierto",T["d"]+.05,.5)],lambda T,Q:[("gas_siseo_loop",T["b"],T["b"]+1.0,.16),("arco_mig_irregular",T["c"],T["d"],.09),("gas_siseo_loop",T["d"],T["d"]+Q["d"]["dur"],.17)],115)
