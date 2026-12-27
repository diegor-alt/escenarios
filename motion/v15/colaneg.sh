cd /home/user/motion/v15; P=/tmp/claude-0/s/805329790446/scratchpad/car/v/bin/python
n(){ $P neg3d.py "$@" 2>&1 | grep -E " ok |Error"; }
(for c in pan1 lechuga tomate queso1 carne1 queso2 carne2 pan2; do n burger 4 5 860 18 $c; done; n burger 0 24 700 14 -; n anillo 84 96 700 14 -; n anillo 0 16 700 14 -; echo FINA) &
(for c in caja correa maquina esfera agujas cristal; do n reloj 0 1 860 18 $c; done; n reloj 84 96 760 14 -; n reloj 0 14 760 14 -; n perfume 84 96 700 14 -; n perfume 0 16 700 14 -; echo FINB) &
wait; $P villa.py 0 24 640 14 2>&1 | grep -E " ok|Error" & $P villa.py 24 48 640 14 2>&1 | grep -E " ok|Error" & wait; echo FINNEG
