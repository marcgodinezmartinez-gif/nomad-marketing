#!/bin/bash
# Contactos: bash hoja.sh <escena> <instantes> [alto] [spp] [columnas]. Deja tmp/hoja.png
P=/opt/v01/.venv/bin/python; rm -rf tmp/p; $P render.py $1 $2 --alto ${3:-480} --spp ${4:-5} --dir tmp/p --otra 2>&1 | grep -vE "CUEW|Saved|Time:|^$|Fra:"
$P - ${5:-6} <<'PY'
from PIL import Image; import glob,sys
c=int(sys.argv[1]); f=sorted(glob.glob('tmp/p/*.jpg')); w,h=Image.open(f[0]).size; I=Image.new('RGB',(w*min(c,len(f)),h*((len(f)-1)//c+1)))
for i,x in enumerate(f): I.paste(Image.open(x),((i%c)*w,(i//c)*h))
I.save('tmp/hoja.png'); print(I.size)
PY
