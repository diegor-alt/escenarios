# monte.sh "01 02 …": señales → sonido → imagen en 4 partes a la vez → une y pone las dos versiones de audio
cd /home/user/motion/v15
for v in $1; do T=$(date +%s); node rinde.js $v cues && python3 son15.py $v || { echo FALLA SON $v; continue; }
for a in 0 1 2 3; do node rinde.js $v video $a 4 & done; wait
ffmpeg -v error -y -f concat -safe 0 -i segs.txt -c:v libx264 -preset medium -crf 18 -maxrate 30M -bufsize 45M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tr/junto.mp4 || { echo FALLA $v; continue; }
for s in mus fx; do ffmpeg -v error -y -i tr/junto.mp4 -i tr/$v-$s.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-$([ $s = mus ] && echo 14 || echo 17):TP=-1.5:LRA=14,aresample=48000" -c:a aac -b:a 256k -shortest -movflags +faststart videos/$v-$s.mp4; done
echo LISTO $v $(ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 videos/$v-mus.mp4 | tr '\n' ' ') $(( $(date +%s)-T ))s; done; echo FINMONTE
