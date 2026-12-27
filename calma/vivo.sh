# vivo.sh escena nombre [trozos]
cd /home/user/calma; P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; q=$1; M=${3:-3}; rm -f tf_$q.txt; for a in $(seq 0 $((M-1))); do $P vive.py $q tf_${q}_$a.mp4 v $a,$M & echo "file 'tf_${q}_$a.mp4'" >> tf_$q.txt; done; wait
ffmpeg -v error -y -f concat -safe 0 -i tf_$q.txt -i $q.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart videos/$2.mp4 && rm tf_${q}_*.mp4 tf_$q.txt; ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv videos/$2.mp4; echo LISTO $2 $(date +%T)
