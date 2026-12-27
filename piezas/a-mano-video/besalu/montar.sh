#!/bin/bash
# PY=<python con numpy, opencv, scikit-image, scipy y soundfile> bash montar.sh : fotogramas en cuatro procesos, sonido y MP4. Un minuto y pico.
set -e; cd "$(dirname "$0")"; PY=${PY:-python3}; rm -rf f; F=$(python3 -c "import json;print(json.load(open('act/guion.json'))['fin'])")
P=(); $PY sonido.py & P+=($!); for q in 0 1 2 3; do node besalu.js $(python3 -c "f=$F;print(f'{round($q*f/4,1)}:{round(($q+1)*f/4,1) if $q<3 else f}')") & P+=($!); done; for p in "${P[@]}"; do wait $p; done
n=$(ls f | wc -l); u=$((10#$(ls f | tail -1 | sed 's/\.jpg//'))); [ "$n" -eq $((u+1)) ] || { echo "faltan fotogramas: hay $n y el último es el $u"; exit 1; }
C="scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709"; mkdir -p ../../../salida
ffmpeg -v error -y -framerate 30 -i f/%04d.jpg -i mezcla.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -vf "$C" -shortest -c:v libx264 -preset medium -crf 23 -maxrate 7M -bufsize 14M -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart ../../../salida/${SALE:-parada-besalu.mp4}; ls -la ../../../salida/${SALE:-parada-besalu.mp4}
