#!/bin/bash
# [INTRO=1] [SALE=x.mp4] bash montar.sh <vídeo> : junta los fotogramas de f-<vídeo> con su sonido. Sale <vídeo>.mp4, 1080×1920 a 30.
set -e; cd "$(dirname "$0")"; V=$1; PY=${PY:-python3}
mkdir -p baja/s; for i in 1103 1104 368 603 619 1059 1330 1345 2393 2399 2994 400 756 1105 1113 1194 1195 1198 1208 1489 1530 2299 2358 2364 2380 2385 2498 2996 3076 3141 3194; do [ -s baja/s/$i.mp3 ] || curl -sfL -o baja/s/$i.mp3 https://assets.mixkit.co/active_storage/sfx/$i/$i-preview.mp3; done
$PY sonido.py "$V"; n=$(ls "f-$V" | wc -l); u=$(ls "f-$V" | tail -1 | sed 's/^0*//;s/\.jpg//'); p=$(ls "f-$V" | head -1 | sed 's/\.jpg//;s/^0*//'); p=${p:-0}; [ "$n" -eq $((u-p+1)) ] || { echo "faltan fotogramas: hay $n y el último es el $u"; exit 1; }
C="scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709"; SALE=${SALE:-$V.mp4}; N="loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000"
if [ -n "$INTRO" ]; then   # la tapa del libro (intro.js): 39 fotogramas, y desde el 26 ya corre el vídeo por detrás
  [ "$(ls "f-intro-$V" | wc -l)" -eq 39 ] || { echo "falta la intro: BASE=$V B0=$p node render.js intro 0:9 f-intro-$V"; exit 1; }
  $PY intro_sonido.py; E=(-framerate 30 -i "f-intro-$V/%04d.jpg" -framerate 30 -start_number $((p+13)) -i "f-$V/%04d.jpg" -i mezcla-intro.wav -i "mezcla-$V.wav" -filter_complex "[0:v][1:v]concat=n=2:v=1,$C[s];[3:a]adelay=867:all=1[b];[2:a][b]amix=inputs=2:duration=longest:normalize=0,$N[a]" -map "[s]" -map "[a]")
else E=(-framerate 30 -start_number "$p" -i "f-$V/%04d.jpg" -i "mezcla-$V.wav" -af "$N" -vf "$C" -shortest); fi
ffmpeg -v error -y "${E[@]}" -c:v libx264 -preset slow -crf 20 -maxrate 13M -bufsize 26M -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "$SALE"; ls -la "$SALE"
