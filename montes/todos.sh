cd /home/user/montes; L=/tmp/claude-0/s/805329790446/scratchpad/foto/srt.log
until grep -q TRES $L; do sleep 1; done; bash saca.sh 1 1-lago-helado; bash saca.sh 2 2-reflejo; bash saca.sh 3 3-tormenta
until grep -q CUATRO $L; do sleep 1; done; bash saca.sh 4 4-sol
