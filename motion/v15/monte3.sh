# monte3.sh "NN NN:1,3 …" [a la vez]: cada vídeo guarda sus propios trozos; si uno cae, lo repite una vez
cd /home/user/motion/v15; J=${2:-3}; [ "$J" -gt 3 ] && J=3
[ -f tr/logo.ok ] && { rm -f tr/logo.ok; bash monte3.sh 28:3; }
for it in $1; do v=${it%%:*}; P=${it#*:}; [ "$P" = "$it" ] && P=0,1,2,3; T=$(date +%s); node rinde.js $v cues && python3 son15.py $v || { echo FALLA SON $v; continue; }
trozo(){ SEG=$1-seg node rinde.js $1 video $2 4 > tr/$1-$2.log 2>&1 || { echo repito $1 $2; sleep 5; SEG=$1-seg node rinde.js $1 video $2 4 > tr/$1-$2.log 2>&1; }; }; export -f trozo
echo ${P//,/ } | tr ' ' '\n' | xargs -P $J -I{} bash -c "trozo $v {}" || { echo FALLA TROZO $v; continue; }
for a in 0 1 2 3; do echo "file $v-seg$a.mp4"; done > tr/$v-segs.txt
ffmpeg -v error -y -f concat -safe 0 -i tr/$v-segs.txt -c:v libx264 -preset medium -crf 18 -maxrate 30M -bufsize 45M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tr/$v-junto.mp4 || { echo FALLA $v; continue; }
for s in mus fx; do ffmpeg -v error -y -i tr/$v-junto.mp4 -i tr/$v-$s.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-$([ $s = mus ] && echo 14 || echo 17):TP=-2.5:LRA=14,aresample=192000,alimiter=limit=0.7:attack=1:release=60:level=false,aresample=48000" -c:a aac -aac_tns 0 -b:a 320k -shortest -movflags +faststart videos/$v-$s.mp4; done
echo LISTO $v $(ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 videos/$v-mus.mp4 | tr '\n' ' ') $(( $(date +%s)-T ))s; done; echo FINMONTE
