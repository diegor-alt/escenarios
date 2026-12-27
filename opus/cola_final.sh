P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; export LP_NATIVE_VECTOR_WIDTH=256; cd /home/user/opus
printf '%s\n' "titulo 1080 8" "ciudad 1080 8" "e01 864 4" "e02 864 3" "e03 864 4" "e04 864 4" "e05 864 4" "e06 864 4" "e07 864 4" "e08 864 4" "e09 1080 2" "e10 1080 1" "e11 864 3" "e12 1080 2" "tormenta 864 4" "nubes 720 4" "final 864 5" "valle 864 3" | xargs -P 3 -L1 bash -c '$0 rueda.py $1 $2 $3 fin 1080' $P 2>&1 | grep -vE "WARN|libEGL"
echo COLA LISTA
