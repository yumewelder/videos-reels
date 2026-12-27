import sys; sys.path.insert(0,"/home/claude/video/hib"); from planos import *
D="/home/claude/video/hib/l_llueve"; GO,AP,CK,DE,OX,AF=[Clip(x) for x in("t_gotas","t_aporte","t_choca","t_dentro","v_oxida","t_afilar")]
PL=dict(
a=plano([(0,GO,0,.95,1.06,.02,.5,.55),("#1",AP,.1,.8,1.12,.02,.52,.55)],[(0,"LLUEVE METAL",YEL),("#1","TRES ARREGLOS",WHITE)],[("última","EL TERCERO CASI NADIE",1400,"n")]),
b=plano([(0,GO,.98,.44,1.55,.03,.45,.50)],[(0,"ESTÁ EN EL ARCO",WHITE),("aire","SE FUNDE EN EL AIRE",RED)],[("cae","CAE DONDE QUIERE",1400,"r")]),
c=plano([(0,GO,2.4,.38,1.75,.03,.62,.68)],[(0,"LA CHAPA ESTÁ FRÍA",WHITE)],[("encima","PEGADA, SIN FUNDIR",1400,"r")]),
d=plano([(0,AP,.02,.92,1.10,.02,.55,.6)],[(0,"1. BÁJALA",GREEN)],[("tumbada","CASI TUMBADA",1400,"n")]),
e=plano([(0,AP,.6,.80,1.45,.03,.50,.62)],[(0,"2. AL BORDE DEL CHARCO",GREEN)],[("toca","TOCA Y RETIRA",1400,"n")]),
f=plano([(0,CK,.0,.95,1.08,.02,.5,.55),("afilar",AF,.5,.9,1.05,.02,.5,.5)],[(0,"SI VA MUY DE PIE…",WHITE),("chocas","CHOCAS",RED),("afilar","Y A AFILAR",RED)],[]),
g=plano([(0,DE,.05,.80,1.05,.02,.5,.5),("#1",OX,.02,.85,1.06,.02,.5,.5)],[(0,"3. DENTRO DEL GAS",GREEN),("oxida","SE OXIDA",RED)],[("suciedad","SUCIEDAD EN EL CORDÓN",1400,"r")]),
h=cierre(AP,.8,.55,"¿TE HA LLOVIDO?"))
hacer(D,PL,lambda T,Q:[("golpe_metal_seco",x,.42) for x in(1.33,2.45)]+[("arco_encendido_zap",T["f"]+1.2,.5)],lambda T,Q:[("arco_mig_irregular",0,T["d"],.09),("gas_siseo_loop",0,T["h"],.13)],122)
