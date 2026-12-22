Plantilla de vídeos híbridos (clips 3D + 2D). Copiar a /home/claude/video/hib/<id>/.
1. guion.yaml -> `python3 voz.py <id>` (voz + tiempo de cada palabra).
2. video.py: una función por plano que devuelve (imagen, dibujo encima). `st f,f` hoja de fotogramas, `a` sonido, `r a b salida` render por tramos (2 a la vez), luego `hib_lib.mezcla`.
Render de 39 s: ~2 min. Necesita motor_animaciones.zip descomprimido, v7/ambient.py y b3d/mix.sh. Ejemplo: toca/.
