# saca.sh n nombre  -> 4 trozos en paralelo y se unen sin recomprimir
cd /home/user/montes; P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; q=$1; rm -f tr$q.txt; for a in 0 1 2 3; do $P camara.py $q tr${q}_$a.mp4 v $a,4 & echo "file 'tr${q}_$a.mp4'" >> tr$q.txt; done; wait
ffmpeg -v error -y -f concat -safe 0 -i tr$q.txt -c copy -movflags +faststart $2.mp4 && rm tr${q}_*.mp4 tr$q.txt; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -show_entries format=size -of csv $2.mp4; echo LISTO $2 $(date +%T)
