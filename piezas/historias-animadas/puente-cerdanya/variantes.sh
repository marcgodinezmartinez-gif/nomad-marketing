#!/bin/bash
# Renderiza «Puente en la Cerdanya» y sus fotogramas de revisión. Es el variantes.sh de primer-viaje-gratis
# sin voz ni música: es un reel orgánico y la música se elige en Instagram. Escribe en <salida> (por
# defecto salida/ del repo):
#   nomad-puente-cerdanya-reel-1080x1920.mp4     sin pista de sonido
#   nomad-puente-cerdanya-portada-1080x1920.png  el gancho, quieto
# Y en revision/, un PNG por escena y el tour y el cierre con las zonas seguras dibujadas.
# Antes: METRAJE=<carpeta> python3 -I cortar-tomas.py  y  python3 -I poner-audioguia.py
# Uso: bash piezas/historias-animadas/puente-cerdanya/variantes.sh [salida]
set -e
D="$(cd "$(dirname "$0")" && pwd)"
R="$(cd "$D/../../.." && pwd)"
OUT="${1:-$R/salida}"
mkdir -p "$OUT" "$D/revision"
HF="npx -y hyperframes@0.8.203"
ls "$D"/assets/tomas/*.mp4 >/dev/null 2>&1 || { echo "faltan las tomas: METRAJE=<carpeta> python3 -I cortar-tomas.py" >&2; exit 1; }
CHECK="$(mktemp)"
ESCENAS=$(python3 - "$D/assets/tiempos.js" <<'PY'
import re, sys
c = {k: float(v) for k, v in re.findall(r'(\w+): ([0-9.]+)', open(sys.argv[1]).read().split('cortes:')[1])}
print(' '.join(f'{t:.2f}:{n}' for t, n in [
    (0.03, '00-el-fotograma-0'), (c['cascada'] - 0.3, '01-el-gancho'), (c['tour'] - 0.4, '02-la-cascada'),
    (c['audioguia'] - 0.3, '03-el-tour'), (c['comer'] - 0.4, '04-la-audioguia'), (c['domingo'] - 0.4, '05-las-galettes'),
    (c['andorra'] - 0.4, '06-el-domingo'), (c['cuentas'] - 0.4, '07-andorra'), (c['cierre'] - 0.4, '08-las-cuentas'),
    (c['fin'] - 0.4, '09-el-cierre')]))
PY
)
( cd "$D" && $HF check 2>&1 | sed 's/\x1b\[[0-9;]*m//g' | grep -E "Check (passed|failed)|✗|WCAG|error\(s\)" ) | tee "$CHECK"
grep -q "Check passed" "$CHECK" || { echo "check no pasa" >&2; exit 1; }
T=$(mktemp -d)
( cd "$D" && $HF snapshot --no-end --at "$(echo $ESCENAS | tr ' ' '\n' | cut -d: -f1 | paste -sd,)" -o "$T" >/dev/null 2>&1 )
i=0
for E in $ESCENAS; do
  F=$(ls "$T"/frame-$(printf %02d $i)-at-*.png)
  python3 -c "from PIL import Image;Image.open('$F').convert('RGB').save('$D/revision/${E#*:}.png',optimize=True)"
  i=$((i+1))
done
# Las zonas seguras de un reel: texto entre y=230 e y=1480, y la columna de botones a la derecha (x>900,
# de y=900 a y=1480).
for N in 01-el-gancho 04-la-audioguia 08-las-cuentas 09-el-cierre; do
python3 - "$D/revision/$N.png" "$D/revision/$N-zonas.png" <<'PY'
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGBA')
capa = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
rojo = (200, 40, 40, 70)
d.rectangle([0, 0, 1080, 230], fill=rojo); d.rectangle([0, 1480, 1080, 1920], fill=rojo); d.rectangle([900, 900, 1080, 1480], fill=rojo)
Image.alpha_composite(im, capa).convert('RGB').save(sys.argv[2], optimize=True)
PY
done
python3 -c "from PIL import Image;Image.open('$D/revision/01-el-gancho.png').save('$OUT/nomad-puente-cerdanya-portada-1080x1920.png',optimize=True)"
rm -rf "$T"
( cd "$D" && $HF render --quiet --fps 30 --video-bitrate 12M --output "$OUT/.render.mp4" >/dev/null 2>&1 )
ffmpeg -v error -y -i "$OUT/.render.mp4" -map 0:v:0 -c:v copy -an -movflags +faststart "$OUT/nomad-puente-cerdanya-reel-1080x1920.mp4"
rm -f "$OUT/.render.mp4"
echo "$OUT/nomad-puente-cerdanya-reel-1080x1920.mp4"
( cd "$D" && $HF clean >/dev/null 2>&1 || true )
rm -f "$CHECK"
