#!/bin/bash
# rq_after.sh <esperar_id> <id>: espera a done_<esperar_id> y renderiza <id>
while [ ! -f /home/claude/noche/done_$1 ]; do sleep 10; done
sleep 5
cd /home/claude/noche/$2 && npx hyperframes render -o /home/claude/noche/out_${2}_raw.mp4 --fps 30 . > render.log 2>&1; echo fin > /home/claude/noche/done_$2
