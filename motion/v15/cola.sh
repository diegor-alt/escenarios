# cola con prioridad: hace siempre el primero de la lista que ya tenga sus escenas 3D
cd /home/user/motion/v15; L="27 28 26 24 06 09 22 23 25 08 15"
while [ -n "${L// /}" ]; do h=""; for v in $L; do case $v in
27) grep -q "japon relleno ok" tr/epicos.log || continue;; 28) grep -q "EPICOS FIN" tr/epicos.log || continue;; 26) [ -f seq/cohete/059.webp ] && ! pgrep -f "cohete.py 0 60" >/dev/null || continue;; esac; h=$v; break; done
if [ -z "$h" ]; then sleep 5; continue; fi; L=$(echo " $L " | sed "s/ $h / /"); bash monte3.sh $h 4; done; echo COLA TERMINADA
