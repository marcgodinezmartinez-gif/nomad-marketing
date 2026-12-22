#!/bin/bash
# Monta el vídeo final a partir de los fotogramas de tmp/f.
#   bash montar.sh            tres versiones: música y efectos, sólo efectos, y con hueco para la voz
#   bash montar.sh voz.wav    además, una con tu voz encima (la música baja sola donde hablas)
set -e; cd "$(dirname "$0")"; P=${PY:-/opt/v01/.venv/bin/python}; OUT=../out; mkdir -p $OUT
V="-c:v libx264 -profile:v high -pix_fmt yuv420p -crf 19 -preset slow -r 30 -movflags +faststart -colorspace bt709 -color_primaries bt709 -color_trc bt709"; A="-c:a aac -b:a 256k -ar 48000"
if [ "$1" != "--sin-rotular" ]; then $P rotulos.py tmp/f tmp/g; fi
ffmpeg -y -loglevel error -framerate 30 -i tmp/g/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" $V tmp/mudo.mp4
une() { ffmpeg -y -loglevel error -i tmp/mudo.mp4 -i $1 -c:v copy $A -shortest -movflags +faststart $OUT/$2; echo "$OUT/$2"; }
une tmp/mezcla.wav video-01.mp4; une tmp/efectos.wav video-01-solo-efectos.mp4; une tmp/mezcla_voz.wav video-01-para-voz.mp4
if [ -f "$1" ]; then
  ffmpeg -y -loglevel error -i tmp/mudo.mp4 -i tmp/mezcla_voz.wav -i "$1" -filter_complex "[2:a]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-2,aresample=48000[v];[1:a][v]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=false[a]" -map 0:v -map "[a]" -c:v copy $A -shortest -movflags +faststart $OUT/video-01-con-voz.mp4; echo "$OUT/video-01-con-voz.mp4"
fi
