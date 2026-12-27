cd /home/user/calma; P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python
rm -f tv.txt; for a in 0 1 2 3; do $P ventana.py tv_$a.mp4 v $a,4 & echo "file 'tv_$a.mp4'" >> tv.txt; done; wait
ffmpeg -v error -y -f concat -safe 0 -i tv.txt -i ventana.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart videos/lluvia-ventana.mp4 && rm tv_?.mp4 tv.txt; echo ventana $(date +%T) >> lluvia.log
until [ -s pl/fiordo.exr ]; do sleep 5; done; bash video.sh ll_fiordo lluvia-lago >> lluvia.log 2>&1
[ -s pl/mojada.exr ] || $P escenas.py mojada 1080 64 > pl/mojada.log 2>&1; bash video.sh ll_carretera lluvia-carretera >> lluvia.log 2>&1
until grep -q "^bambu " cola.log; do sleep 10; done; bash video.sh ll_bambu lluvia-bambu >> lluvia.log 2>&1; echo TODO >> lluvia.log
