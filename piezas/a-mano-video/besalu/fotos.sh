#!/bin/bash
# Las fotos de Pexels, bajadas a baja/ y recortadas a act/ a la medida que pide besalu.js. Los números y autores, en banco/fotos/creditos.json.
set -e; cd "$(dirname "$0")"; mkdir -p baja act
for i in 14737216 12795369 13036181 14737201 14737219 33212771; do [ -s baja/$i.jpg ] || curl -sf -o baja/$i.jpg "https://images.pexels.com/photos/$i/pexels-photo-$i.jpeg"; done
c() { ffmpeg -v error -y -i baja/$1.jpg -vf "crop=iw*($4-$3):ih:iw*$3:0,scale=$5:-2:flags=lanczos" -q:v 3 act/$2.jpg; }
c 14737216 D 0 1 2400 & c 12795369 A .40 .95 2700 & c 13036181 B .50 .95 2000 & c 14737201 C 0 .5 2100 & c 14737219 E .15 .75 2200 & c 33212771 F 0 1 2200 & wait; ls -la act
