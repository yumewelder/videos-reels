"""Cortos de ~10 s, una idea: que_pasa, bien_mal, por_dentro, satisfactorio. Sin despedida hablada; el final enlaza con el principio"""
from historia import *
def cliC(D,planos,ev,g,sem,fs=None,cortes=()):
    M=Montaje(D,planos); T0={x["id"]:x["t0"] for x in M.TL}; Q={x["id"]:x for x in M.TL}; M.cortes+=[round(c*30) for c in cortes(T0,Q)] if cortes else []
    if sys.argv[1]=="st": M.stills([int((M.tot-1)*q/11) for q in range(12)],col=12)
    else: M.render(0,M.tot,D+"/mudo.mp4"); sonido(D,[("whoosh_metal",q/30-.12,.4) for q in M.cortes]+ev(T0,Q),M.tot,g(T0,Q)); mezcla(D,D+"/mudo.mp4",D+"/final.mp4",sem)
T1=lambda c,s,t,y=330,sz=112,col=WHITE:cab(c,s,t+1,y,sz,col)
