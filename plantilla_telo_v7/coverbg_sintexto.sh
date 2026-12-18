#!/bin/bash
# coverbg_sintexto.sh <id> <segundo>: como coverbg.sh, pero quita también el texto dibujado en el canvas (bigText/smallText)
rm -rf /tmp/cov_$1; cp -r /home/claude/noche/$1 /tmp/cov_$1; cd /tmp/cov_$1; rm -rf snaps renders
sed -i 's#</head>#<style>\#ui,\#grain,.lab,\#qm,\#till,\#euro,\#eco,\#flash,.big,\#hud,\#crac,\#achis,\#guard{display:none !important}</style></head>#' index.html
sed -i 's#^function bigText(txt, x, y, size, col, sc, a, stroke) {#function bigText() { return; }\nfunction _bigTextOff(txt, x, y, size, col, sc, a, stroke) {#' index.html
npx hyperframes snapshot -o snaps --no-end --at $2 . > /dev/null 2>&1
cp snaps/frame-00-*.png /home/claude/noche/portadas/bg_$1.png
