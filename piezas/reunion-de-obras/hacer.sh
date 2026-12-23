#!/bin/bash
# Hace el capítulo 1 entero en unos dos minutos con cuatro núcleos.
#   pip install opencv-python-headless pillow numpy   ·   hace falta ffmpeg
# Dos ficheros no están aquí: la captura de la app y el cuadro de Caná (4.214 × 2.863) viven en la
# rama `material-museo` del repo privado de la app. La captura no se sube a este repo, que es público.
set -e; cd "$(dirname "$0")"; APP=${APP:-../../../NOMAD}; R=origin/material-museo:material-museo
if [ ! -s orig/cana.jpg ] || [ ! -s orig/ficha.png ]; then git -C "$APP" fetch -q origin +material-museo:refs/remotes/origin/material-museo; fi
[ -s orig/cana.jpg ] || git -C "$APP" show $R/imagen/bodas-de-cana.jpg > orig/cana.jpg
[ -s orig/ficha.png ] || git -C "$APP" show $R/capturas/11-ficha-de-la-obra-louvre.png > orig/ficha.png
mkdir -p fuentes; for t in InstrumentSans_700Bold InstrumentSans_600SemiBold InstrumentSans_500Medium InstrumentSerif_400Regular; do [ -s fuentes/$t.ttf ] || git -C "$APP" show $R/marca/tipografias/$t.ttf > fuentes/$t.ttf; done
python3 sonido.py; for i in 0:6.6 6.6:13.2 13.2:18.6 18.6:26.4; do python3 escena.py $i & done; wait
ffmpeg -v error -y -framerate 30 -i f/%04d.jpg -i mezcla.wav -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest capitulo-1.mp4
