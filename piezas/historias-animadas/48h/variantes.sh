#!/bin/bash
# Renderiza un reel de la serie «48 horas en…» y sus fotogramas de revisión. Es el variantes.sh de
# puente-cerdanya, con los cortes leídos de <carpeta>/escenas.json. Sin pista de sonido: la música se
# elige en Instagram. Escribe en <salida> (por defecto salida/ del repo):
#   nomad-<id>-reel-1080x1920.mp4     sin pista de sonido
#   nomad-<id>-portada-1080x1920.png  el gancho, quieto
# Y en <carpeta>/revision/, un PNG por plano y tres con las zonas seguras dibujadas.
# Antes: python3 -I 48h/hacer.py <carpeta> fondos | tomas | html, y bash piezas/construir.sh (las fuentes).
# Uso: bash piezas/historias-animadas/48h/variantes.sh 48h-paris [salida]
set -e
A="$(cd "$(dirname "$0")/.." && pwd)"
D="$A/$1"
R="$(cd "$A/../.." && pwd)"
OUT="${2:-$R/salida}"
[ -f "$D/escenas.json" ] || { echo "no hay $D/escenas.json" >&2; exit 1; }
ID=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['id'])" "$D/escenas.json")
mkdir -p "$OUT" "$D/revision"
HF="npx -y hyperframes@0.8.203"
ls "$D"/assets/tomas/*.mp4 >/dev/null 2>&1 || { echo "faltan las tomas: hacer.py $1 tomas" >&2; exit 1; }
CHECK="$(mktemp)"
ESCENAS=$(python3 - "$D/escenas.json" <<'PY'
import json, sys
c = json.load(open(sys.argv[1]))['cortes']
m = [(0.03, '00-el-fotograma-0'), (c['p2'] - 0.3, '01-el-gancho'), (c['p3'] - 0.3, '02-la-firma'),
     (c['p4'] - 0.4, '03-el-plano-3'), (c['p5'] - 0.4, '04-el-plano-4'), (c['p6'] - 0.4, '05-el-plano-5'),
     (c['cita'] - 0.3, '06-la-audioguia'), (c['p7'] - 0.4, '07-la-cita'), (c['cierre'] - 0.4, '08-el-dia-3'),
     (c['fin'] - 0.4, '09-el-cierre')]
print(' '.join(f'{t:.2f}:{n}' for t, n in m))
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
for N in 01-el-gancho 07-la-cita 09-el-cierre; do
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
python3 -c "from PIL import Image;Image.open('$D/revision/01-el-gancho.png').save('$OUT/nomad-$ID-portada-1080x1920.png',optimize=True)"
rm -rf "$T"
[ "${SOLO_REVISION:-}" = 1 ] && { echo "revisión en $D/revision"; rm -f "$CHECK"; exit 0; }
( cd "$D" && $HF render --quiet --fps 30 --video-bitrate 12M --output "$OUT/.render.mp4" >/dev/null 2>&1 )
ffmpeg -v error -y -i "$OUT/.render.mp4" -map 0:v:0 -c:v copy -an -movflags +faststart "$OUT/nomad-$ID-reel-1080x1920.mp4"
rm -f "$OUT/.render.mp4"
echo "$OUT/nomad-$ID-reel-1080x1920.mp4"
( cd "$D" && $HF clean >/dev/null 2>&1 || true )
rm -f "$CHECK"
