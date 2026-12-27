P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python; export LP_NATIVE_VECTOR_WIDTH=256; cd /home/user/opus; W=$1;N=$2;D=$3;O=$4;PAR=$5
for s in titulo ciudad final tormenta nubes e01 e02 e03 e04 e05 e06 e07 e08 e09 e10 e11 e12 valle; do echo $s; done | xargs -P $PAR -I{} $P rueda.py {} $W $N $D $O 2>&1 | grep -vE "WARN|libEGL"
echo COLA LISTA
