# las cuatro fotos con el movimiento nuevo, en trozos en paralelo y unidas sin recomprimir
cd /home/user/montes; P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; M=4
for q in $1; do rm -f f/x_${q}_*.mp4; for a in $(seq 0 $((M-1))); do echo $q,$a; done; done | xargs -P4 -I{} bash -c 'q=${0%,*}; a=${0#*,}; '$P' f/vivo.py $q f/x_${q}_$a.mp4 v $a,'$M {}
nom=(x lago-helado reflejo tormenta sol); for q in $1; do ls f/x_${q}_*.mp4 | sed "s#f/#file '#;s#\$#'#" > f/l$q.txt; ffmpeg -v error -y -f concat -safe 0 -i f/l$q.txt -c copy -movflags +faststart vivo-$q-${nom[$q]}.mp4; echo LISTO $q $(ffprobe -v error -show_entries stream=width,height,nb_frames,duration -show_entries format=size -of csv=p=0 vivo-$q-${nom[$q]}.mp4 | tr '\n' ' ') $(date -u +%T); done; echo FIN4
