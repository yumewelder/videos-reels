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

Uso: `clip3d.py` (velocidad, espejo, zoom, tono y rótulos anclados con `punto`/`arco`). No repetir el mismo clip con el mismo encuadre en vídeos seguidos.
Nota: `espejo` cambia el sentido de avance; vale para todos porque no llevan texto.
Regenerar o crear otro: `motor_dani/b3d/clips.py` y `clips2.py` + `clipost.py` (con 55 % y 3 spp, sin light tree: igual a la vista que 60/5; unos 8 min de render por clip de 4 s).
