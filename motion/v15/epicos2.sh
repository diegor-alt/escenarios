cd /home/user/motion/v15; PY=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python
for e in "japon 0 48 720 14 3" "gym 0 6 720 18 5" "gym 6 40 720 18 2" "gym 40 48 720 18 2" "barra 4 26 720 16 1" "barra 26 48 720 16 2"; do $PY epico.py $e 2>&1 | grep -E "ok|Error" || echo "FALLA epico $e"; done
until grep -qE 'ok|Error' tr/roca2.log; do sleep 3; done; echo EPICOS FIN
