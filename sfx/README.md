# Sonidos de taller (propios, sin licencia ni créditos)

Generados por código (`generar_sfx.py`), no son grabaciones reales. Libres de derechos: no hace falta dar créditos en los reels.
WAV 44,1 kHz, mono, pico -1 dBFS. Usar a volumen bajo-medio por debajo de la voz (la voz va a -14 LUFS).

URL: https://raw.githubusercontent.com/yumewelder/videos-reels/main/sfx/<nombre>.wav

| Archivo | Duración | Uso |
|---|---|---|
| arco_encendido_zap | 0,7 s | cebar el arco / inicio de soldadura |
| arco_soldadura_loop | 4,75 s (bucle) | soldando (arco eléctrico) |
| chispas | 2,2 s | salpicaduras, chispas |
| radial_corte | 3,2 s | amoladora cortando |
| martillo_yunque | 1,4 s | martillazo con resonancia metálica |
| golpe_metal_seco | 0,5 s | golpe seco, chapa, escuadra |
| picar_escoria | 1,3 s | picar escoria con la piqueta |
| gas_siseo_loop | 3,75 s (bucle) | gas, soplete, aire |
| taladro | 2,6 s | taladro con barrena |
| cepillo_alambre | 1,8 s | cepillar el cordón |
| chapa_cae_clang | 1,8 s | chapa que cae, golpe fuerte |
| whoosh_metal | 0,9 s | transición |
| clic_contador | 0,12 s | contador, interfaz (Teloexplicoen30) |
| ding_acierto | 1,2 s | acierto, recompensa |
| impacto_grave | 1,6 s | impacto grave, revelación |
| arco_mig_fritura | 4,75 s (bucle) | MIG bien ajustado: chisporroteo de fritura constante |
| arco_mig_palomitas | 4,75 s (bucle) | MIG con sobra de hilo: chasquidos irregulares tipo palomitas |
| arco_mig_siseo | 4,75 s (bucle) | MIG con falta de hilo / arco largo: siseo continuo con gotas |
| arco_mig_irregular | 4,75 s (bucle) | MIG con mucho hilo fuera: cambia de densidad y tono a ratos |
| escaner_rayos | 2,2 s | barrido de escáner / rayos X (interfaz) |

Los cinco últimos se generan con `generar_sfx_mig.py` (semilla propia, no altera los anteriores).

Los bucles (`_loop`) empalman sin salto: repetir con `-stream_loop` o ffmpeg `aloop`.
