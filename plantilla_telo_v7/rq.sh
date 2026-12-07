#!/bin/bash
sleep 15
for v in "$@"; do cd /home/claude/noche/$v && npx hyperframes render -o /home/claude/noche/out_${v}_raw.mp4 --fps 30 . > render.log 2>&1; echo fin > /home/claude/noche/done_$v; done
