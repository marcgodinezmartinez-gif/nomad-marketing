#!/bin/bash
# bash montar.sh [1920|640]   junta los fotogramas de tmp/f-* con los rótulos y el sonido -> ../out/video-02-20-itinerarios-b.mp4
cd "$(dirname "$0")"; P=${B:-/opt/v01/.venv/bin/python}; A=${1:-1920}; rm -rf tmp/v; $P sonido.py | tail -1
for i in 0 1 2 3; do $P monta.py $A $i 4 & done; wait
n=$(ls tmp/v | wc -l); q=$(python3 -c "import json;print(round(json.load(open('guion.json'))['fin']*30))"); [ "$n" -eq "$q" ] || { echo "faltan fotogramas: hay $n de $q"; exit 1; }
ffmpeg -v error -y -framerate 30 -i tmp/v/%04d.jpg -i tmp/mezcla.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -vf "scale=1080:1920:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709" -shortest -c:v libx264 -preset slow -crf ${CRF:-15} -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart ${SALIDA:-../out/video-02-20-itinerarios-b.mp4}
