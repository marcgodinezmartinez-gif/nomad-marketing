#!/bin/bash
# Hace el vídeo entero desde cero. Lo que ya está calculado no se repite.
#   bash hacer.sh            calidad buena (unas 2 h en 4 núcleos)
#   bash hacer.sh borrador   en pequeño, para juzgar el movimiento (unos 12 min)
set -e; cd "$(dirname "$0")"; P=${PY:-/opt/v01/.venv/bin/python}; ALTO=1536; SPP=9; D=tmp/f; [ "$1" = borrador ] && ALTO=480 SPP=4 D=tmp/b
[ -f tmp/hojas/libro2.png ] || $P -c "import hojas; hojas.todas()"
[ -f tmp/fisica.npz ] || $P fisica.py
r() { $P render.py "$@" --alto $ALTO --spp $SPP --dir $D 2>&1 | grep -E "montada|cada|Error"; }
r mesa 0:9.3; r ciudad 9.3:25.2
[ -f tmp/pagina.png ] || { $P render.py ciudad 25.1667 --alto $ALTO --spp 24 --ancho 1.125 --dir tmp/pag --otra > /dev/null 2>&1; $P -c "from PIL import Image; import glob; Image.open(glob.glob('tmp/pag/*.jpg')[0]).save('tmp/pagina.png')"; }
r libro 25.2:29; $P sonido.py; [ "$1" = borrador ] || bash montar.sh
