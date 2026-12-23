#!/bin/bash
# bash montar.sh debod|louvre : junta los fotogramas de f-<vídeo> con su sonido. Sale <vídeo>.mp4, 1080×1920 a 30.
set -e; cd "$(dirname "$0")"; V=$1; PY=${PY:-python3}
mkdir -p baja/s; for i in 368 603 619 1059 1330 1345 2393 2399 2994 400 756 1105 1113 1194 1195 1198 1208 1489 1530 2299 2358 2364 2380 2385 2498 2996 3076 3141 3194; do [ -s baja/s/$i.mp3 ] || curl -sfL -o baja/s/$i.mp3 https://assets.mixkit.co/active_storage/sfx/$i/$i-preview.mp3; done
$PY sonido.py "$V"; n=$(ls "f-$V" | wc -l); u=$(ls "f-$V" | tail -1 | sed 's/^0*//;s/\.jpg//'); p=$(ls "f-$V" | head -1 | sed 's/\.jpg//;s/^0*//'); p=${p:-0}; [ "$n" -eq $((u-p+1)) ] || { echo "faltan fotogramas: hay $n y el último es el $u"; exit 1; }
ffmpeg -v error -y -framerate 30 -start_number "$p" -i "f-$V/%04d.jpg" -i "mezcla-$V.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -c:v libx264 -preset slow -crf 20 -maxrate 13M -bufsize 26M -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709" -c:a aac -b:a 192k -movflags +faststart -shortest "$V.mp4"; ls -la "$V.mp4"
