#!/bin/bash
# Monta el vídeo final a partir de los fotogramas de tmp/f.
#   bash montar.sh            tres versiones: música y efectos, sólo efectos, y con hueco para la voz
#   bash montar.sh voz.wav    la versión con voz: usa los rótulos y los tiempos de guion-voz.json
set -e; cd "$(dirname "$0")"; P=${PY:-/opt/v01/.venv/bin/python}; OUT=../out; mkdir -p $OUT
V="-c:v libx264 -profile:v high -pix_fmt yuv420p -crf 19 -preset slow -r 30 -movflags +faststart -colorspace bt709 -color_primaries bt709 -color_trc bt709"; A="-c:a aac -b:a 256k -ar 48000"
mudo() { ffmpeg -y -loglevel error -framerate 30 -i $1/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" $V $2; }
if [ -f "$1" ]; then
  export GUION=${GUION:-guion-voz.json}; S=${SALIDA:-video-01-con-voz.mp4}; $P sonido.py > /dev/null; [ "$2" = "--sin-rotular" ] || { $P rotulos.py tmp/f tmp/gv; mudo tmp/gv tmp/mudo-voz.mp4; }
  ffmpeg -y -loglevel error -i tmp/mudo-voz.mp4 -i tmp/mezcla_voz.wav -i "$1" -filter_complex "[2:a]highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140:makeup=2.15,equalizer=f=3200:t=q:w=1:g=1.5,aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]volume=${MUSICA:-0.84}[m];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.78:level=false:attack=4:release=80[a]" -map 0:v -map "[a]" -c:v copy $A -movflags +faststart $OUT/$S; echo "$OUT/$S"; exit
fi
if [ "$1" != "--sin-rotular" ]; then $P sonido.py > /dev/null; $P rotulos.py tmp/f tmp/g; fi
mudo tmp/g tmp/mudo.mp4
une() { ffmpeg -y -loglevel error -i tmp/mudo.mp4 -i $1 -c:v copy $A -shortest -movflags +faststart $OUT/$2; echo "$OUT/$2"; }
une tmp/mezcla.wav video-01.mp4; une tmp/efectos.wav video-01-solo-efectos.mp4; une tmp/mezcla_voz.wav video-01-para-voz.mp4
