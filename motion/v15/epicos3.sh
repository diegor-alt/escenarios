cd /home/user/motion/v15; PY=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python
while pgrep -f "epico.py gym 6 40" >/dev/null; do sleep 1; done
export SINRELLENO=1
$PY epico.py gym 1 5 720 18 1 2>&1 | grep -E "ok|Error"; $PY epico.py gym 7 40 720 18 2 2>&1 | grep -E "ok|Error"; $PY epico.py gym 40 48 720 18 1 2>&1 | grep -E "ok|Error"; echo gym real relleno ok
unset SINRELLENO; for e in "barra 4 26 720 16 1" "barra 26 48 720 16 2"; do $PY epico.py $e 2>&1 | grep -E "ok|Error" || echo "FALLA epico $e"; done; echo EPICOS FIN
