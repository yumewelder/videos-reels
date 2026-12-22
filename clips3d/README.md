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

Uso: `clip3d.py` (velocidad, espejo, zoom, tono y rótulos anclados con `punto`/`arco`). No repetir el mismo clip con el mismo encuadre en vídeos seguidos.
Nota: `espejo` cambia el sentido de avance; vale para todos porque no llevan texto.
Regenerar o crear otro: `motor_dani/b3d/clips.py` + `clipost.py` (unos 10 min de render por clip de 4 s).
