#!/bin/bash
# Renderiza un reel de la serie «48 horas en…» y sus fotogramas de revisión. Es el variantes.sh de
# puente-cerdanya, con los cortes leídos de <carpeta>/escenas.json. Con la voz de assets/voz/ si la hay
# (voz.json); sin ella, sin pista de sonido. La música se elige en Instagram. Escribe en <salida> (por defecto salida/ del repo):
#   nomad-<id>-reel-1080x1920.mp4     con la voz, o sin pista de sonido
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
# La voz, si la hay: cada toma de assets/voz/ en su segundo (voz.json), con un fundido corto en cada
# punta para que no chasque, y el conjunto a -16 LUFS. Sin voz.json sale sin pista de sonido, como antes.
if [ -f "$D/assets/voz/voz.json" ]; then
  FIN=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['cortes']['fin'])" "$D/escenas.json")
  python3 - "$D/assets/voz" "$FIN" "$OUT/.voz.wav" <<'PY'
import json, subprocess, sys
d, fin, sal = sys.argv[1], float(sys.argv[2]), sys.argv[3]
V = json.load(open(f'{d}/voz.json'))
ent, fil = [], []
for i, (k, v) in enumerate(V.items()):
    ent += ['-i', f"{d}/{v['fichero']}"]
    ms = int(round(v['entra'] * 1000))
    fil.append(f"[{i}:a]aresample=48000,afade=t=in:d=0.01,afade=t=out:st={max(0, v['dura'] - 0.04):.3f}:d=0.04,"
               f"adelay={ms}|{ms}[a{i}]")
n = len(V)
grafo = ';'.join(fil) + ';' + ''.join(f'[a{i}]' for i in range(n)) + \
        f"amix=inputs={n}:normalize=0,apad,atrim=0:{fin},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[v]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', grafo, '-map', '[v]', '-ac', '1', sal], check=True)
PY
  ffmpeg -v error -y -i "$OUT/.render.mp4" -i "$OUT/.voz.wav" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k \
    -ar 48000 -ac 2 -shortest -movflags +faststart "$OUT/nomad-$ID-reel-1080x1920.mp4"
  rm -f "$OUT/.voz.wav"
else
  ffmpeg -v error -y -i "$OUT/.render.mp4" -map 0:v:0 -c:v copy -an -movflags +faststart "$OUT/nomad-$ID-reel-1080x1920.mp4"
fi
rm -f "$OUT/.render.mp4"
echo "$OUT/nomad-$ID-reel-1080x1920.mp4"
( cd "$D" && $HF clean >/dev/null 2>&1 || true )
rm -f "$CHECK"
