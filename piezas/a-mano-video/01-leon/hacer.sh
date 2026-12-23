#!/bin/bash
# Hace «El león» entero en unos dos minutos.   pip install numpy pillow opencv-python-headless scikit-image scipy soundfile   ·   y ffmpeg
# El metraje y los sonidos son de Mixkit y se bajan aquí: su licencia deja usarlos en un vídeo, no repartirlos sueltos.
set -e; cd "$(dirname "$0")"; PY=${PY:-python3}; mkdir -p baja
[ -s baja/4458.mp4 ] || curl -sfL -o baja/4458.mp4 https://assets.mixkit.co/videos/4458/4458-1080.mp4
for i in 3194 2369 2368 1530 2380 2385 2384 386 3102 1101 375; do [ -s baja/$i.mp3 ] || curl -sfL -o baja/$i.mp3 https://assets.mixkit.co/active_storage/sfx/$i/$i-preview.mp3; done
$PY sonido.py; for i in 0:4 4:8.4 8.4:12.6 12.6:16.6; do $PY escena.py $i & done; wait
ffmpeg -v error -y -framerate 30 -i f/%04d.jpg -i mezcla.wav -af "volume=3.5dB,alimiter=limit=0.7:level=false,aresample=48000" -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest a-mano-01-leon.mp4
