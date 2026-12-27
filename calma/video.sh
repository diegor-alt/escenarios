# video.sh escena nombre [trozos]
cd /home/user/calma; P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; q=$1; M=${3:-4}; rm -f tr_$q.txt; for r in $(seq 0 $((M-1))); do $P mueve.py $q tr_${q}_$r.mp4 v $r,$M & echo "file 'tr_${q}_$r.mp4'" >> tr_$q.txt; done; wait
ffmpeg -v error -y -f concat -safe 0 -i tr_$q.txt -i $q.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart videos/$2.mp4 && rm tr_${q}_*.mp4 tr_$q.txt; ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -show_entries format=size -of csv videos/$2.mp4
