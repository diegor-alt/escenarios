cd /home/user/motion/v15; PY=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python
for e in "logo 0 48 720 20 2" "roca 0 48 720 18 2" "barra 0 26 720 18 1" "barra 26 48 720 18 2" "japon 0 48 720 14 3" "gym 0 6 720 18 5" "gym 6 40 720 20 2" "gym 40 48 720 18 2"; do $PY epico.py $e 2>&1 | grep -E "ok|Error" || echo "FALLA epico $e"; done; echo EPICOS FIN
