#!/bin/bash
# mix.sh video_mudo salida
cd /home/claude/video/b3d; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); python3 /home/claude/video/v7/ambient.py mus.wav $D 4
ffmpeg -y -loglevel error -i "$1" -i voz48.wav -i sfx.wav -i mus.wav -filter_complex "[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=3,volume=1.7,asplit=3[v][k1][k2];[2:a]volume=.62[s0];[s0][k1]sidechaincompress=threshold=0.04:ratio=5:attack=10:release=220[s];[3:a]volume=.45[m0];[m0][k2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[m];[v][s][m]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,volume=1.9dB,alimiter=limit=0.80:level=disabled,aresample=48000,aformat=channel_layouts=stereo[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$2"
