# Clips 3D de Dani (sin texto, 1080x1920, 30 fps, sin audio)
| id | qué se ve | sirve para | sonido de `sfx/` |
|---|---|---|---|
| e_corto | electrodo con arco corto y estable | distancia del arco, buen baño | arco_soldadura_loop |
| e_largo | el arco se alarga, tiembla y salpica (desde 0,5 s) | arco largo, salpicaduras | arco_soldadura_loop |
| e_pegado | se pega (1,0 s) y tira tres veces (1,6 / 2,3 / 3,0 s) | por qué se pega, pocos amperios | golpe_metal_seco, chapa_cae_clang |
| e_escoria | piqueta: golpes en 0,75 / 1,30 / 1,85 s, cordón limpio | escoria, limpieza | picar_escoria |
| t_aporte | TIG: la varilla entra a toques cada 0,8 s | aporte, ritmo | gas_siseo_loop |
| t_contam | el tungsteno toca el baño (1,2 s), bola en la punta | contaminación, reafilar | arco_encendido_zap |
| t_colores | cordón de inox que se enfría y saca los colores | colores del inox, calor | - |
| t_corte | antorcha TIG en sección con el argón | gas, piezas de la antorcha | gas_siseo_loop |
| m_arco | MIG con hilo y gotas | qué es MIG, extensión del hilo | arco_mig_fritura |
| m_poros | el viento se lleva el gas (0,2-1 s), poros, pistola fuera (2,8 s) | poros, viento, caudal | arco_mig_irregular |
| x_al_rojo | varilla al rojo (4,3 s) | exceso de amperios | arco_soldadura_loop |
| x_corte_abombado | sección con poca penetración (3,9 s) | pocos amperios | radial_corte |
| x_corte_mordeduras | sección con mordeduras (3,1 s) | exceso de amperios | radial_corte |
| x_corte_penetracion | corte longitudinal en vivo (1,5 s) | penetración | - |
| e_cebar | baja, rasca como una cerilla (0,5-1,15 s), prende (1,3) y arranca el cordón | cebado, "se me pega al empezar" | arco_encendido_zap + arco_soldadura_loop |
| e_agujero | chapa fina: el baño crece (0,8 s), se hunde y se abre el agujero (1,85 s) | perforar chapa fina, amperios de más, ir lento | arco_soldadura_loop |
| t_afilar | tungsteno con bola que se afila en la muela, a lo largo (0,3-3,3 s) | afilado, contaminación | radial_corte |
| t_sin_gas | se corta el argón (1,1 s) y el cordón pasa de limpio a negro | sin gas, botella vacía, caudal | gas_siseo_loop |
| m_hilo_largo | la pistola se aleja (0,7-1,9 s), el hilo se pone al rojo y salpica | stick-out, salpicaduras MIG | arco_mig_irregular |
| d_grieta | el cordón se enfría y se raja a tirones (0,97 / 1,62 / 2,32 s) | grietas, enfriamiento, cráter | golpe_metal_seco |
| d_deforma | chapa al rojo que al enfriar levanta los lados (0,6-3,3 s) | deformación, punteado, embridar | - |
| p_pasadas | bisel en V que se llena con 5 pasadas (una cada 0,72 s desde 0,1 s) | raíz, relleno, peinado, bisel | arco_soldadura_loop |
| r_radial | la radial deja el cordón a ras | amoladora, discos, acabado | radial_corte |
| g_caudal | se abre la llave (0,45-1,8 s) y sube la bola del caudalímetro (sin números) | litros de gas, regulador | gas_siseo_loop |
| u_dentro | desde dentro del tubo: la raíz asoma y da la vuelta | raíz, purga, tubería | arco_soldadura_loop + gas_siseo_loop |
| u_bisel | la radial hace el bisel en el borde del tubo | preparación, bisel, radial | radial_corte |
| u_montaje | el tubo entra hasta la separación (1,0 s) y tres puntos (1,35 / 2,15 / 2,95 s) | separación, punteado | arco_encendido_zap |
| u_raiz | TIG: tobera apoyada en el bisel, varilla a toques, raíz | raíz, varilla | arco_soldadura_loop |
| u_corte | tubo cortado: bisel, y raíz, relleno y peinado (1,1 / 2,0 / 2,9 s) | sección, pasadas | - |
| u_peinado | la antorcha va de lado a lado y deja los colores del inox | peinado, colores | arco_soldadura_loop |
| u_final | tubo terminado, la cámara lo rodea | cierre, resultado | - |
| c_tramos | chapa fina soldada a saltos: orden 1-3-5-2-4, cada 0,74 s | deformación, chapa fina | arco_encendido_zap |
| c_cobre | chapa fina con pletina de cobre debajo | respaldo, chapa fina | arco_soldadura_loop |
| x_ultra | sonda de ultrasonidos sobre una pieza cortada; defecto oscuro en (.16,-.82,-1.16) | ensayos, defectos internos | - |
| x_yugo | yugo sobre el cordón, se apaga la luz (1,05 s) y la grieta sale verde (1,6-3 s) | partículas magnéticas | golpe_metal_seco |
| x_tintes | rojo (0,15-0,95), limpieza (1,15-1,75), blanco (1,95-2,55) y la grieta sangra (2,6-4 s) | líquidos penetrantes | gas_siseo_loop |
| t_alu | aluminio en alterna: cordón brillante y franja blanca | aluminio, AC | arco_soldadura_loop |
| t_alu_mal | aluminio en continua: cordón gris y sucio | aluminio, DC, óxido | arco_soldadura_loop |
| v_cinco | cinco pletinas con un fallo cada una, de arriba abajo: poros, final hundido, a un lado, escoria, grieta | comparar fallos, elegir número | - |
| v_poros | el electrodo pasa (0-1,9 s) y quedan los poros | poros | arco_soldadura_loop |
| v_crater | corta de golpe (1,1 s), se hunde y se abre en estrella (1,2-2,2 s) | cráter final | arco_soldadura_loop |
| v_lado | cordón cargado a un lado con zanja delante | ángulo, mordedura | arco_soldadura_loop |
| v_esc | escoria oscura atrapada en los bordes | limpieza entre pasadas | picar_escoria |
| v_grieta | se abre por el centro a tirones (0,5 / 1,1 / 1,7 s) | grietas | golpe_metal_seco |
| m_atasco | rodillos MIG: el hilo se frena (0,9 s), se dobla y hace un nido hasta el final | atasco, presión de rodillos | taladro |
| m_boquilla | boquilla de frente: las proyecciones se pegan y la van tapando (0,2-3,5 s) | limpieza de boquilla, gas | chispas |
| m_empuje | dos pistolas a la vez: delante arrastrando (estrecho y alto), detrás empujando (ancho y plano) | empujar o arrastrar | arco_mig_fritura |
| m_frio | cordón frío (0-1,55 s), golpe (2,35 s) y se despega entero | falta de fusión | arco_mig_fritura, martillo_yunque |
| v_sube | vertical subiendo con electrodo, balanceo y escamas | posiciones | arco_soldadura_loop |
| v_baja | vertical bajando con MIG, cordón fino y plano | posiciones, chapa fina | arco_mig_fritura |
| v_techo | bajo techo visto desde abajo, gotas y chispas que caen (usar a velocidad 1: a cámara lenta las gotas se duplican) | posiciones, seguridad | arco_soldadura_loop, chispas |
| j_esquina | unión en T, electrodo a 45 grados | ángulo, cordón en rincón | arco_soldadura_loop |
| j_solape | una chapa encima de otra, cordón en el escalón | solape | arco_soldadura_loop |
| j_hueco | demasiada separación: bordes comidos y gotas que caen (usar a velocidad 1) | separación, chapa fina | arco_soldadura_loop |
| s_galva | galvanizado: zinc quemado alrededor y humo blanco espeso | humos, seguridad | arco_soldadura_loop |
| s_trapo | chispas sobre un trapo: agujeros con brasa (0,55 s) y llama (2,2 s) | incendios | chispas |
| p_todas | taco con cinco tungstenos: bola, negro, pegote, rayas alrededor y bueno | elegir, comparar | - |
| p_bola / p_azul / p_pegote / p_rayas / p_buena | cada punta en grande, giro lento de cámara | diagnóstico del tungsteno | - |
| t_posgas | arco apagado, antorcha en sección y argón saliendo hasta 3,1-3,5 s | posgás | gas_siseo_loop |
| t_grosor | chapas de 1, 2 y 3 mm con varilla de 1, 1,6 y 2,4 | grosores, varilla | - |
| w_tonelada | cordón de 1 cm de cerca (0-1 s) y se aleja (1-3,3 s) hasta la pesa colgada | resistencia, carga | - |
| x_sin_color | misma llama: el acero se pone rojo; el aluminio se dobla y gotea (2,2-3,5 s) | aluminio, calor | gas_siseo_loop |
| j_mixta | inox y hierro oxidado unidos, barrido | inox con hierro, unión a tope | - |
| j_mixta2 | lo mismo con la antorcha TIG soldando | mezcla, aporte | arco_soldadura_loop |
| v_cornisa | horizontal sobre pared, el metal se descuelga | posiciones | arco_soldadura_loop |
| u_azucar | dentro del tubo sin purga: raíz negra y granulada | purga, inox | arco_soldadura_loop |
| t_sinvar | TIG sin varilla: dos bordes que se funden | sin varilla, chapa fina | arco_soldadura_loop |
| i_sinvar | cordón sin varilla terminado, tono paja | sin varilla | |
| i_todos | cinco cordones de inox, de plata a gris | colores del inox | |
| i_plata, i_paja, i_dorado, i_azul, i_gris | cada color de cerca | colores del inox | |
| q_lejos | tiran de una chapa soldada: se estira y se parte lejos del cordón (2,0 s) | resistencia, buena señal | golpe_metal_seco |
| q_borde | la chapa salta justo al lado del cordón (1,35 s) | ZAT, mordedura, rotura | golpe_metal_seco |
| n_monedas | una moneda pequeña, dos y una torre de 15 (caen de 0,1 a 2,9 s; no usar a cámara lenta) | costes, precios | clic_contador |
| tt_todos | cinco tungstenos en el taco con su color arriba: verde, gris, rojo, morado y azul | tipos de tungsteno | - |
| tt_verde / tt_gris / tt_rojo / tt_morado / tt_azul | ese color sube del taco y gira (0-1 s) | presentar un color | golpe_metal_seco |
| t_asoma | el tungsteno asoma demasiado y la tobera baja (0,9-2,1 s) | cuánto debe asomar | arco_soldadura_loop |
| t_tiembla | la antorcha tiembla y roza el baño (2,1 s) | pulso, mano en el aire | arco_encendido_zap |
| t_choca | la varilla entra muy de pie y choca con la punta (1,15 s) | ángulo de la varilla | arco_encendido_zap |
| e_giro | electrodo pegado: giro de muñeca a un lado y al otro (0,5-2 s) y salta (2,1 s) | se pega, qué hacer | golpe_metal_seco |
| e_suelta | la pinza se abre y se aparta (1,0 s) con un chispazo; el electrodo queda pegado y al rojo | se pega, qué hacer | arco_encendido_zap |
| e_masa / e_masa2 | pinza de masa sobre óxido (chisporrotea) / sobre metal limpio | masa, mala conexión | arco_encendido_zap |
| m_emp / m_arr | una pistola MIG empujando / arrastrando, de lado | dirección, ángulo | arco_mig_fritura |
| m_dos | dos cordones terminados: delante estrecho y alto, detrás ancho y plano | comparar A o B | - |
| m_cor_arr / m_cor_emp | cortes: arrastrado (hondo) y empujado (poco hondo) | penetración MIG | radial_corte |
| o_arco | maqueta de ojo que mira un arco: fogonazos (0,45-2,6 s) | ojo de arco, careta | arco_soldadura_loop |
| o_capa | células del ojo que se queman (0,2-1,2 s) y se sueltan (1,2-3,4 s); quedan los nervios | ojo de arco, por qué duele después | - |
| o_rojo | ojo irritado, con venas y lágrimas | ojo de arco, humos | - |
| u_cuatro | bandeja con tungsteno negro, dorado, azul y blanco; caen 0-0,6 s y el blanco tiembla 1,9-3,4 s | tungsteno, colores, elegir | golpe_metal_seco |
| u_dorado | el tungsteno dorado sale de la bandeja y gira | tungsteno dorado, lantano | golpe_metal_seco |
| u_probetas | tres tubos que se llenan distinto (1 / 1,5 / 2) con negro, dorado y azul | lantano, cantidad | clic_contador |
| t_falla | el arco TIG enciende y se corta varias veces sobre acero | mal encendido, arco inestable | arco_encendido_zap |
| d_dos | dos cordones anchos y planos: delante con bolitas y zanjas, detrás limpio | amperios o velocidad, comparar | - |
| d_bolas | electrodo con amperios de más: las bolitas se pegan alrededor | salpicaduras, exceso de amperios | arco_soldadura_loop |
| d_zanja | de cerca, la zanja junto al cordón | mordedura | - |
| d_rapido | va lento y ancho; desde 1,3 s avanza rápido y se estrecha | velocidad de avance | arco_soldadura_loop |
| p_tapa | un cordón nuevo pasa por encima de otro con poros y los tapa | poros, chapuza | arco_soldadura_loop |
| p_corte | corte con huecos dentro; una grieta sale de uno (1,9-3,3 s) | poros, defecto interno | golpe_metal_seco |
| p_radial | radial: primera pasada (0-1,8 s) quedan puntos negros, segunda (2,1-3,9 s) limpio | reparar poros | radial_corte |
| a_tumba | el electrodo se tumba de 8 a 60 grados; desde 25 salpica (ángulo = 8+52*suavizado(t, 0,35, 3,5)) | ángulo de avance | arco_soldadura_loop |
| a_bien / a_mal | a 10 grados, limpio / a 48 grados, salpica todo | ángulo de avance | arco_soldadura_loop |
| a_empuja | inclinado al revés: la escoria va por delante del baño | empujar, escoria | arco_soldadura_loop |
| a_corte | corte con escoria atrapada | inclusión de escoria | - |
| z_rompe | disco de corte usado de lado; revienta a los 0,8 s y los trozos vuelan a cámara lenta | discos, amoladora, accidente | radial_corte + impacto_grave |
| z_canto | disco de corte de canto cortando una barra; se separa a los 3,1 s | cortar, amoladora | radial_corte |
| z_desb | disco de desbaste a 30 grados comiendo un cordón | desbaste, amoladora | radial_corte |
| z_lam | disco de láminas casi plano repasando la zona | acabado, láminas | radial_corte |
| z_cajon | un cajón se abre con discos viejos dentro (0-1,3 s) | caducidad, taller | whoosh_metal |
| z_fecha | de cerca, el aro del disco con la fecha V 03/2023 | caducidad | clic_contador |
| z_rpm | etiqueta del disco: MÁX. 12.200 RPM | revoluciones | clic_contador |
| z_guarda | el disco revienta (0,7 s) y la protección frena los trozos | protección, seguridad | impacto_grave |
| h_carbon | electrodo de carbón con mango de madera (1881); no se funde | historia, arco de carbón | arco_soldadura_loop |
| h_varilla | carbón y varilla de aporte aparte, a toques | historia, como el TIG | arco_soldadura_loop |
| h_ascuas | dos hierros entre ascuas | forja, historia | - |
| h_fragua | martillo sobre yunque: golpes a 0,75, 1,85 y 2,95 s; los hierros se unen | forja, historia | martillo_yunque |
| h_baterias | cajón de baterías de vidrio; chispas a 2,0, 2,5 y 3,1 s | historia, electricidad | arco_encendido_zap |
| h_desnudo | varilla de hierro sin revestir; deja poros | historia, poros | arco_mig_irregular |
| h_pasta | varillas que bajan a un cubo de pasta (0-1,5 s) y salen revestidas (1,9-3,4 s) | historia, revestimiento | whoosh_metal |
| w_camina | la antorcha TIG rueda con la tobera apoyada en el tubo, vista de frente | caminar la copa, tubería | gas_siseo_loop |
| w_arriba | lo mismo desde arriba y a un lado | caminar la copa, tubería | gas_siseo_loop |
| t_gotas | varilla metida en el arco: gotas que caen a 0,95, 2,0 y 3,05 s (tocan la chapa 0,33 s después) | varilla mal puesta | golpe_metal_seco |
| t_charco | arco quieto: la chapa se calienta y el charco crece de 0,75 a 3,4 s | cuándo aportar, formar el baño | gas_siseo_loop |
| t_pegada | la varilla toca la chapa fría (0,9 s) y se queda pegada; tirones a 1,6, 2,4 y 3,2 s | adelantarse con la varilla | golpe_metal_seco |
| t_dentro | antorcha en sección con argón y varilla que no sale del gas | gas, varilla | gas_siseo_loop |
| v_oxida | punta de varilla al rojo que se vuelve negra (0,5-2,5 s) | oxidación de la varilla | gas_siseo_loop |
| v_corta | alicates que cortan la punta negra (1,35 s) | limpieza de la varilla | golpe_metal_seco |
| g_mojado / g_seco | guante de cuero agarrando la pinza, empapado y goteando / seco | electrocución, EPIs | - |
| g_charco | botas de trabajo dentro de un charco con ondas | electrocución, seguridad | arco_encendido_zap |
| q_dos | dos chapas soldadas idénticas, una encima de otra | comparar A o B | - |
| q_gota | cae una gota en cada chapa (0,72 s): arriba se queda, abajo hierve y se va en vapor (hasta 2,8 s) | pieza caliente, quemaduras | gas_siseo_loop |
| q_enfria | cordón al rojo que se apaga (0-2,7 s) hasta parecer frío | temperatura, quemaduras | - |
| q_tiza | la tiza escribe QUEMA en la chapa (0,2-2,4 s) | avisar, orden en el taller | - |
| s_junto | arco TIG sobre la chapa con el Sol enorme detrás | temperatura del arco, datos | arco_soldadura_loop |
| s_sol | el Sol de cerca, con gránulos y halo | temperatura, datos | - |
| s_mini | el arco muy de cerca, el Sol pequeño detrás | tamaño del arco | arco_soldadura_loop |
| s_columnas | tres columnas a escala: 1.500, 5.500 y 10.000 (0,1-2,5 s) | comparar temperaturas | clic_contador |
| r_oxida | cordón de inox limpio, cae agua salada y solo se oxida el cordón (0,8-3,6 s) | corrosión, varilla equivocada | impacto_grave |
| r_mar | barandilla de inox junto al mar con el cordón oxidado y chorretones | corrosión, inox 316 | - |
| r_iman | un imán baja sobre dos chapas de inox y no se pega | 304 y 316 | - |
| r_gota | gota de reactivo en dos chapas: la derecha se oscurece (2-3,5 s) | molibdeno, 304 y 316 | - |
| r_parejas | tres uniones de inox con su varilla, llegan a 0, 0,95 y 1,9 s; la tercera con hierro | tabla de varillas | golpe_metal_seco |
| c_caja | la caja vuelca y caen doce electrodos revueltos (0-1,3 s) | electrodos mezclados | golpe_metal_seco |
| c_marca | cuatro electrodos con su número: E 6013, E 7018, E 6010 y ENi-CI | tabla de electrodos | - |
| c_reja | reja de tubo fino soldada con electrodo | 6013, chapa fina | arco_soldadura_loop |
| c_oxido | electrodo entrando en chapa muy oxidada | 6010, óxido | arco_soldadura_loop |
| c_grieta | carcasa de fundición con una grieta | fundición | - |
| c_niquel | tres cordones cortos de níquel tapan la grieta (0,3, 1,4 y 2,5 s) | fundición, enfriar | arco_soldadura_loop |
| rc_culata | culata de aluminio: la cámara entra hasta la grieta entre asientos | automoción, aluminio | impacto_grave |
| rc_abre | fresa de carburo abriendo la grieta, asientos fuera (0,2-3,2 s) | preparar grieta | radial_corte |
| rc_aceite | el aluminio caliente suda aceite por los poros (0,2-3,4 s) | aluminio fundido, limpieza | - |
| rc_horno | la culata en un horno con resistencias | precalentar | - |
| rc_tigalu | tig en alterna rellena la ranura (0,1-3,5 s) y queda el cordón | tig aluminio, reparar | arco_soldadura_loop |
| rc_regla | regla que cojea y deja pasar luz | deformación | - |
| rc_fresa | plato de fresar dejando la cara plana (0-3,4 s) | mecanizar | radial_corte |
| rc_burb | prueba bajo el agua: burbujas por la grieta | prueba de presión, fugas | - |
| rc_lista | culata terminada, cámara lateral | resultado | - |
| t_agujero | TIG con amperios de más en chapa fina: el baño se hunde y se abre el agujero (1,85 s) | amperios de más, chapa fina, gancho | impacto_grave |
| g_bares | regulador de dos relojes con números: 20 bar y 0 L/min; la cámara entra al de bares | presión y caudal, botella | - |
| g_vacia | la aguja de la botella baja de 200 a 20 bar (0,5-3,6 s) | botella vacía | - |
| g_gatillo | reloj de litros a cero; se abre el gas (1,5 s) y sube a 8 L/min | caudal | gas_siseo_loop |
| g_dos | los dos relojes de frente: 120 bar y 8 L/min | comparar | - |
| g_medidor | medidor de bola en la boquilla TIG: marca 5 | fugas, caudal real | gas_siseo_loop |
| mq_corta | electrodo soldando; el arco se corta a 0,95 s y el metal se enfría | parada de la máquina | arco_soldadura_loop |
| mq_para | soldadora de frente: a 0,7 s salta el piloto TEMP y la pantalla pasa de 200 A a tres rayas | sobrecalentamiento, ciclo de trabajo | impacto_grave |
| mq_vent | ventilador trasero girando; el interior pasa de naranja a oscuro | refrigeración | gas_siseo_loop |
| mq_placa | placa de características: 60 % a 200 A y 100 % a 155 A; cambia de columna a los 2-3 s | ciclo de trabajo | - |
| mq_dos | dos soldadoras que marcan 200 A; la pequeña se para a 1,2 s | comparar máquinas | impacto_grave |
| j_raja | unión de inox y hierro: el cordón se raja a tirones (0,5 / 1,1 / 1,7 s) | varilla equivocada, grieta | golpe_metal_seco |
| j_varillas | la unión y tres varillas: la cobriza (1,0 s) y la segunda (1,9 s) ruedan fuera; la tercera se acerca al cordón (2,6-3,4 s) | elegir varilla, 309L | whoosh_metal |
| t_compas | TIG con ritmo: toca, avanza y para cada 0,8 s; salen monedas iguales | monedas, ritmo | arco_soldadura_loop |
| t_churro | TIG sin ritmo: toques a destiempo, cordón a bultos | monedas mal hechas | arco_soldadura_loop |
| t_par | dos cordones de inox terminados: delante monedas, detrás a bultos | comparar | - |
| t_liso | cordón de inox terminado y liso | varilla continua, comparar | - |
| t_abierto | cordón que pasa de estrecho y dorado a ancho y gris | arco largo, falta de gas | - |
| e_recto | electrodo en línea recta, cordón estrecho | movimientos | arco_soldadura_loop |
| e_luna | electrodo en media luna corta | movimientos | arco_soldadura_loop |
| e_ancho | electrodo de lado a lado, demasiado, con escoria atrapada | movimientos, escoria | arco_soldadura_loop |
| e_tres | tres cordones terminados: recto, media luna y demasiado ancho (de delante a atrás) | comparar | - |
| t_pulso | TIG pulsado, 1 pulso por segundo (arriba de 0,02 a 0,38 s de cada segundo) | pulsado | arco_soldadura_loop |
| t_sube | la antorcha se separa (0,45-2,6 s) y el cordón se ensancha | arco largo | arco_soldadura_loop |
| t_justo | punta de cerca, a la distancia de su grosor | distancia de arco | arco_soldadura_loop |
| t_derrite | solape: la chapa fina se derrite y se retira | fina con gruesa mal | arco_soldadura_loop |
| t_flota | solape: arco en la gruesa y toque a la fina cada segundo (0,70-0,98) | fina con gruesa bien | arco_soldadura_loop |
| m_golpea | MIG con demasiado hilo: golpea y empuja la pistola | ajuste MIG | arco_soldadura_loop |
| m_funde | MIG con demasiado voltaje: arco largo, hilo que se funde arriba | ajuste MIG | arco_soldadura_loop |
| m_tres | tres cordones MIG: a bultos, bueno y plano (de delante a atrás) | comparar | - |
| e_bulto | cordón terminado con un bulto en el empalme | empalme mal | - |
| e_unido | cordón terminado, empalme invisible | empalme bien | - |
| e_encima | reenciende encima del final y el metal se amontona (0,2-2,2 s) | empalme mal | arco_soldadura_loop |
| e_reinicio | enciende por delante, vuelve al cráter (1,5 s), lo rodea y sigue (2,3 s) | empalme bien | arco_soldadura_loop |
| h_unta | acelerado: cuatro cordones por los bordes estrechan un hueco (uno por segundo) | hueco grande | arco_soldadura_loop |
| h_une | el último cordón cierra el hueco por el medio | hueco grande | arco_soldadura_loop |
| h_tira | tira de chapa en el hueco, soldada por los dos lados | hueco grande | - |
| n_toca | electrodo tapado toca la chapa (0,55 / 1,55 / 2,55 s) y no enciende | reencender | golpe_metal_seco |
| n_corte | electrodo partido: alma metida y tapón de escoria | 7018, partes | - |
| n_golpe | punta contra una lima: salta el tapón (1,25 s) y enseña el metal (3,0 s) | 7018 | golpe_metal_seco |
| n_tres | tres puntas: tapada, limpia y con el revestimiento roto (de delante a atrás) | comparar | - |

Uso: `clip3d.py` (velocidad, espejo, zoom, tono y rótulos anclados con `punto`/`arco`). No repetir el mismo clip con el mismo encuadre en vídeos seguidos.
Nota: `espejo` cambia el sentido de avance; vale para todos porque no llevan texto.
Regenerar o crear otro: `motor_dani/b3d/clips.py`, `clips2.py`, `clips3.py` , `clips4.py`, `clips5.py` `clips6.py`, `clips7.py`, `clips7b.py` , `clips8.py`, `clips9.py` `clips10.py`, `clips11.py`, `clips12.py`, `clips13.py`, `clips14.py` `clips15.py`, `clips16.py` `clips16t.py` `clips17.py`, `clips18.py`, `clips19.py`, `clips21.py`, `clips22.py`, `clips23.py`, `clips24.py`, `clips25.py`, `clips26.py` y `clips27.py` + `clipost.py` (con 55 % y 3 spp, sin light tree: igual a la vista que 60/5; unos 8 min de render por clip de 4 s).
