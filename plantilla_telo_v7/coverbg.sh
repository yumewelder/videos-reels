#!/bin/bash
# coverbg.sh <id> <segundo> -> /home/claude/noche/portadas/bg_<id>.png (escena sin interfaz)
rm -rf /tmp/cov_$1; cp -r /home/claude/noche/$1 /tmp/cov_$1; cd /tmp/cov_$1; rm -rf snaps renders
sed -i 's#</head>#<style>\#ui,\#grain,.lab,\#qm,\#till,\#euro,\#eco,\#flash,.big,\#hud,\#crac,\#achis{display:none !important}</style></head>#' index.html
npx hyperframes snapshot -o snaps --no-end --at $2 . > /dev/null 2>&1
cp snaps/frame-00-*.png /home/claude/noche/portadas/bg_$1.png
