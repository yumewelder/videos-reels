# Plantilla Teloexplicoen30 (HyperFrames)

Flujo para un vídeo nuevo `<id>`:

1. Añade el guion a `guiones.json`: `intro` (frase de marca que es el gancho), `body` (5-7 frases, ~30 s), `outro` (pregunta SÍ/NO + «mándaselo a quien…»).
2. `python3 voz.py <id>` → `<id>/assets/voz.wav` y `<id>/timeline.json` (ajusta sola la velocidad entre 1,0 y 1,32 para que el cuerpo dure 29,8 s).
3. `python3 mezcla.py <id>` → `<id>/assets/audio.wav` (voz + música con ducking + efectos). Añade los efectos del tema en el bloque `if vid == '<id>'`.
4. Escribe `escenas/<id>.py` con `HOOK_KEYS`, `ASK`, `SHARE`, `CSS`, `HTML`, `JS` (`host.update(t)`, `S[i]` = inicio de la frase i) y `MODULE` (Three.js opcional: `host.render3d(t)` + `host.ready()`).
5. Copia `package.json`, `hyperframes.json` y `meta.json` en `<id>/`, luego `python3 build.py <id>`.
6. `npx hyperframes lint` y `npx hyperframes snapshot --at …`; revisa la hoja de contacto.
7. Render con `rq.sh <id>` (setsid; espera 15 s antes del primer render) y espera en la misma sesión: los procesos en segundo plano mueren al terminar el turno. Normaliza: `ffmpeg -i raw.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 192k final.mp4`.
8. Comprime a <3 MB para Drive: `./comprimir.sh /ruta/final.mp4 /ruta/cola.mp4` (rutas absolutas).
9. Portada: `python3 portada.py final.mp4 <segundo> portada.jpg "LÍNEA 1|LÍNEA 2|LÍNEA 3" "PALABRA_AMARILLA"`.

Requisitos: hyperframes (npm), kokoro-onnx + voces en /home/claude/voces, faster-whisper, scipy, Pillow, fuente Archivo Black.

## v7 (07/12/2026): multiplano + Crono
- voz: `TARGET=22.5 python3 voz6.py <id>`; mezcla: `python3 mezcla7.py <id>`; build: `python3 build7.py <id>` (base7.html).
- Cada escena exporta HOOK_KEYS, ASK, BTN, NUM, SHARE, FIX, CSS, HTML, JS, MODULE, CUTS(T) y MOODS(T).
- Ejemplos: fruta.py (2D), surtidor.py (2D), boli.py (híbrido 2D + 3D Three.js).
- Crono: estados wow/point/think/nope/happy en MOODS(T) -> [[inicio, fin, estado], ...].
- GSAP+SVG: fromTo con immediateRender:false; evita rotation+svgOrigin en el mismo tween.

## Instalación (rutas fijas)
Copiar esta carpeta a /home/claude/noche (cp -r plantilla_telo_v7/. /home/claude/noche/) y hf_test/ a /home/claude/hf_test. Voces Kokoro en /home/claude/voces (kokoro-v1.0.onnx y voices-v1.0.bin, ver skill). Escena nueva: añadir el guion a guiones.json, `TARGET=22.5 python3 voz6.py <id>`, escribir escenas/<id>.py, `python3 mezcla7.py <id>`, `python3 build7.py <id>`, lint + snapshot, `bash rq.sh <id>` (en segundo plano), loudnorm a -14 LUFS, coverbg.sh + portada.py.

## v8 (08/12/2026): formato «qué pasaría si» con personajes (escenas/saltar.py)
- Escena 2D en un solo canvas (`#cj`, 1080x1920) dibujado por `host.update(t)`; sin Three.js. Se construye igual que las demás (voz6, mezcla7, build7, rq.sh).
- Kit de personajes de palitos: `fig(x,y,s,crouch,up,tuck,col,skin,mouth,ph)` y `pstate(i,t)` (agacharse, saltar, caer) con multitud en filas con perspectiva (`crowd`). Pueblo/plaza (`town`, `house`), cielo con sol y nubes (`sky`).
- Cámara continua: `world(t)` mueve cámara y planeta (R de 6000 a 380); al alejarse la gente y el pueblo se funden y el cielo pasa a espacio con estrellas.
- Ondas de choque (anillos) desde el aterrizaje; tiembla la pantalla con `shakeAmp`. Tiempos de las palabras (cuenta atrás, salto) leídos de `T.words`.
- Estructura de «qué pasaría si»: gancho + situación espectacular («cómo lo imaginas») + corte seco a «la realidad» con el dato comprobado (zoom hasta lo pequeño o grande) + vuelta a la calma. Rotula siempre la exageración.
