# monte2.sh "NN NN:1,3 …": como monte.sh, pero para si falla un trozo, permite repetir solo algunos y limita el volumen
cd /home/user/motion/v15
for it in $1; do v=${it%%:*}; P=${it#*:}; [ "$P" = "$it" ] && P=0,1,2,3; T=$(date +%s); node rinde.js $v cues && python3 son15.py $v || { echo FALLA SON $v; continue; }
F=(); for a in ${P//,/ }; do node rinde.js $v video $a 4 & F+=($!); done; mal=0; for q in "${F[@]}"; do wait $q || mal=1; done; [ $mal = 1 ] && { echo FALLA TROZO $v; continue; }
ffmpeg -v error -y -f concat -safe 0 -i segs.txt -c:v libx264 -preset medium -crf 18 -maxrate 30M -bufsize 45M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tr/junto.mp4 || { echo FALLA $v; continue; }
for s in mus fx; do ffmpeg -v error -y -i tr/junto.mp4 -i tr/$v-$s.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-$([ $s = mus ] && echo 14 || echo 17):TP=-2.5:LRA=14,aresample=192000,alimiter=limit=0.7:attack=1:release=60:level=false,aresample=48000" -c:a aac -b:a 320k -shortest -movflags +faststart videos/$v-$s.mp4; done
echo LISTO $v $(ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 videos/$v-mus.mp4 | tr '\n' ' ') $(( $(date +%s)-T ))s; done; echo FINMONTE
