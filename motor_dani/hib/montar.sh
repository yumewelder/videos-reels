# montar.sh <id> <salida> <semilla>: render en 2 tramos + sonido + mezcla + control de fluidez
cd /home/claude/video/hib/$1; N=$(python3 video.py tot 2>/dev/null | tail -1); H=$((N/2))
python3 video.py r 0 $H p1.mp4 & A=$!; python3 video.py r $H $N p2.mp4 & B=$!; wait $A && wait $B || { echo FALLA render; exit 1; }
printf "file 'p1.mp4'\nfile 'p2.mp4'\n" > l.txt; ffmpeg -y -loglevel error -f concat -i l.txt -c copy mudo.mp4 && python3 video.py a
python3 -c "import sys;sys.path.insert(0,'/home/claude/video/hib');from hib_lib import mezcla;mezcla('/home/claude/video/hib/$1','mudo.mp4','$2',$3)"; echo HECHO $1 $N
