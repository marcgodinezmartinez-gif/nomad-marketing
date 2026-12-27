#!/bin/bash
# bash mira.sh <alto> <muestras> : los tres fotogramas de la propuesta, juntos en tmp/h.jpg
cd "$(dirname "$0")"; P=${B:-/opt/v01/.venv/bin/python}; mkdir -p tmp; p=()
for e in "paris 1.7 1" "movil 5 2" "calle 11.6 3"; do set -- $e $1 $2; [[ " ${SOLO:-paris movil calle} " == *" $1 "* ]] && { $P escenas.py $1 $2 tmp/e$3.jpg ${ALTO:-960} ${SPP:-10} 2>&1 | grep -i "error:\|Trace\|line [0-9]" | tail -4 & p+=($!); }; done
for q in "${p[@]}"; do wait $q; done
$P -c "
from PIL import Image; o=Image.new('RGB',(1640,960)); [o.paste(Image.open('tmp/e%d.jpg'%k).resize((540,960)),((k-1)*550,0)) for k in (1,2,3)]; o.save('tmp/h.jpg',quality=92)"
