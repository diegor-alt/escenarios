P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; export LP_NATIVE_VECTOR_WIDTH=256; cd /home/user/opus
printf '%s\n' "ciudad 1080 8" "e01 864 4" | xargs -P 2 -L1 bash -c '$0 rueda.py $1 $2 $3 fin 1080' $P 2>&1 | grep -vE "WARN|libEGL"
echo COLA LISTA
