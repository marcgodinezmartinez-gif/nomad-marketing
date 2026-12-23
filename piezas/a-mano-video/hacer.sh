#!/bin/bash
# bash hacer.sh 02-louvre | 03-debod    ·  unos tres minutos, en cuatro procesos
# pip install numpy pillow opencv-python-headless scikit-image scipy soundfile   ·   y ffmpeg
# El metraje y los sonidos son de Mixkit y se bajan aquí: su licencia deja usarlos en un vídeo, no repartirlos sueltos.
set -e; cd "$(dirname "$0")/$1"; PY=${PY:-python3}; mkdir -p baja; rm -rf f
for i in 3194 2369 2368 1530 2380 386 1430 2378; do [ -s baja/$i.mp3 ] || curl -sfL -o baja/$i.mp3 https://assets.mixkit.co/active_storage/sfx/$i/$i-preview.mp3; done
if [ "$1" = 03-debod ]; then [ -s baja/4146.mp4 ] || curl -sfL -o baja/4146.mp4 https://assets.mixkit.co/videos/4146/4146-1080.mp4; fi
if [ "$1" = 02-louvre ]; then for f in bodas-de-cana.jpg app-reproductor.png app-como-llegar.png audioguia-tramo-1.mp3; do [ -s baja/$f ] || { echo "Falta baja/$f: mira el README, apartado «Lo que no está aquí»"; exit 1; }; done; fi
FIN=$($PY -c "import re;print(re.search(r'FIN=([\d.]+)',open('escena.py').read())[1])"); $PY sonido.py & for q in 0 1 2 3; do $PY escena.py $($PY -c "f=$FIN;print(f'{round($q*f/4,1)}:{round(($q+1)*f/4,1)}')") & done; wait
ffmpeg -v error -y -framerate 30 -i f/%04d.jpg -i mezcla.wav -af "volume=4dB,alimiter=limit=0.75:level=false,aresample=48000" -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "a-mano-$1.mp4"
