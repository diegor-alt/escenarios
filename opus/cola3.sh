P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; export LP_NATIVE_VECTOR_WIDTH=256; cd /home/user/opus
printf '%s\n' "final 864 5" "tormenta 864 4" "nubes 720 4" "valle 864 3" "e02 864 3" "e03 864 4" "e04 864 4" "e05 864 4" "e06 864 4" "e07 864 4" "e08 864 4" "e09 1080 2" "e10 1080 1" "e11 864 3" "e12 1080 2" | xargs -P 2 -L1 bash -c '$0 rueda.py $1 $2 $3 fin 1080 || true' $P 2>&1 | grep -vE "WARN|libEGL"
echo COLA LISTA
