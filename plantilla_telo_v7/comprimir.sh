#!/bin/bash
# comprimir.sh entrada.mp4 salida.mp4  -> < 3 MB (2 pasadas, 1080x1920, audio 96k)
f=$1; o=$2; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
vb=$(python3 -c "print(int((2.85*8*1024*1024/$d - 96000)/1000))")
cd /tmp && ffmpeg -v error -y -i "$f" -c:v libx264 -preset medium -b:v ${vb}k -pass 1 -an -f null /dev/null && ffmpeg -v error -y -i "$f" -c:v libx264 -preset medium -b:v ${vb}k -pass 2 -c:a aac -b:a 96k -movflags +faststart "$o"
