# saca los vídeos en trozos en paralelo, los une y les pone el sonido (solo efectos); borra los trozos al acabar
cd /home/user/motion
for v in $1; do for a in 0 1 2 3; do node rinde.js $v $a 4 & done; wait
for a in 0 1 2 3; do echo "file '$v$a.mp4'"; done > tr/$v.txt
if ffmpeg -v error -y -f concat -safe 0 -i tr/$v.txt -c:v libx264 -preset medium -crf 19 -maxrate 30M -bufsize 45M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tr/$v-ok.mp4 && ffmpeg -v error -y -i tr/$v-ok.mp4 -i $v-fx.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-17:TP=-1.8:LRA=16,aresample=48000" -c:a aac -b:a 256k -movflags +faststart videos/$v.mp4
then rm -f tr/$v?.mp4 tr/$v-ok.mp4; echo LISTO $v $(ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 videos/$v.mp4 | tr '\n' ' ') $(date -u +%T); else echo FALLA $v; fi; done; echo FIN4
