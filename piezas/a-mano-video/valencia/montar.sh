#!/bin/bash
# PY=<python con numpy, opencv, Pillow y soundfile> bash montar.sh : con las fotos de la mesa ya hechas (baja/t<ALTO>), junta todo, el sonido y el MP4.
set -e; cd "$(dirname "$0")"; PY=${PY:-python3}; rm -rf f
$PY -c "import compone; compone.limpia()"      # la foto sin grano, una vez, antes de repartir el trabajo
P=(); $PY sonido.py & P+=($!); for q in 0 1 2 3; do $PY compone.py $q 4 & P+=($!); done; for p in "${P[@]}"; do wait $p; done
n=$(ls f | wc -l); u=$((10#$(ls f | tail -1 | sed 's/\.jpg//'))); [ "$n" -eq $((u+1)) ] || { echo "faltan fotogramas: hay $n y el último es el $u"; exit 1; }
C="scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709"; mkdir -p ../../../salida
ffmpeg -v error -y -framerate 30 -i f/%04d.jpg -i mezcla.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -vf "$C" -shortest -c:v libx264 -preset medium -crf 21 -maxrate 11M -bufsize 22M -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart ../../../salida/${SALE:-valencia-muestra.mp4}; ls -la ../../../salida/${SALE:-valencia-muestra.mp4}
