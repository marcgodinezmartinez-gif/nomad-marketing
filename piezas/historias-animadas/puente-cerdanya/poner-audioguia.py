# LA FRASE DE LA AUDIOGUÍA: el principio de «La historia» de la parada 1 del tour por Puigcerdà, tal como la
# escribió la app en la grabación (get-smart-tour la generó y la fijó para el viaje de la cuenta demo).
#
# Lee la guía de la base, sin escribir nada: tours_del_viaje del viaje de la Cerdanya → su fila de
# tours_cache → stops (por stop_order) → la primera → main_explanation. Coge las primeras palabras hasta un
# final de frase, sin pasar de las que caben en el tiempo del tour (assets/tiempos.js), las parte en líneas
# de 27 caracteres como mucho y las pone en index.html entre las marcas AUDIOGUIA. Deja el texto entero de
# la parada en assets/audioguia.txt, para poder comprobar que la frase es la de la app.
#
# El token de gestión de Supabase lo pone el proxy de la sesión: no se lee ni se imprime.
# Uso: python3 -I poner-audioguia.py
import json, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
VIAJE = '5ec13307-f29c-4a40-b612-0753f7bebe70'   # «Puente en la Cerdanya», cuenta demo (capturas/datos/cerdanya-demo.sql)
REF = 'xltqbmaffheyktoajhsz'
SQL = f"""select c.response_data->'stops' as stops, c.topic
  from public.tours_del_viaje t join public.tours_cache c on c.id = t.tour_id
 where t.trip_id = '{VIAJE}' order by c.created_at limit 1"""

r = subprocess.run(['curl', '-s', '-X', 'POST', '-H', 'Authorization: Bearer ' + os.environ.get('SUPABASE_ACCES_TOKEN', 'proxy'),
                    '-H', 'Content-Type: application/json', '--data', json.dumps({'query': SQL}),
                    f'https://api.supabase.com/v1/projects/{REF}/database/query'], capture_output=True, text=True, check=True)
filas = json.loads(r.stdout)
if not isinstance(filas, list) or not filas:
    sys.exit(f'no hay guía fijada para el viaje: {r.stdout[:300]}')
stops = sorted(filas[0]['stops'], key=lambda s: s.get('stop_order', 0))
parada = stops[0]
texto = parada['main_explanation'].strip()
open('assets/audioguia.txt', 'w', encoding='utf-8').write(
    f"Tour: {filas[0]['topic']}\nParada 1: {parada['title']}\n\n{texto}\n")

C = {k: float(v) for k, v in re.findall(r'(\w+): ([0-9.]+)', open('assets/tiempos.js').read().split('cortes:')[1])}
tope = int((C['comer'] - C['audioguia'] - 0.15) / C['palabra'])
palabras = texto.split()
# DESDE la frase n.º DESDE (contando desde 1). La primera de esta parada dice «Esta solitaria torre del siglo
# XII», y no lo es: la base del campanario es del siglo XIV y lo de arriba del XVIII (campaners.com); del
# siglo XII es el origen de la iglesia (1178). Lo que se publica se contrasta, aunque lo diga la app: se usa la
# segunda frase, la del derribo de 1936, que sí se sostiene.
DESDE = int(os.environ.get('DESDE', '2'))
frases = re.split(r'(?<=[.!?])\s+', texto)
palabras = ' '.join(frases[DESDE - 1:]).split()
# La frase más larga que acaba en punto, coma o punto y coma y cabe; si ninguna, las que quepan y «…».
fin = 0
for i, p in enumerate(palabras[:tope]):
    if p.endswith(('.', ';', ':')):
        fin = i + 1
if fin < 8:
    for i, p in enumerate(palabras[:tope]):
        if p.endswith(','):
            fin = i + 1
if fin < 8:
    fin = min(tope, len(palabras))
elegidas = palabras[:fin]
if not elegidas[-1].endswith(('.', ';', ':', '!', '?')):
    elegidas[-1] = elegidas[-1].rstrip(',') + '…'

lineas, actual = [], []
for p in elegidas:
    if actual and len(' '.join(actual + [p])) > 30:
        lineas.append(actual); actual = []
    actual.append(p)
lineas.append(actual)
if len(lineas) > 4:
    sys.exit(f'la frase no cabe en cuatro líneas: {lineas}')

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

clases = 'abcd'
html = ''.join(f'        <p id="q-{clases[k]}" class="q {clases[k]} sans">'
               + ' '.join(f'<span>{esc(p)}</span>' for p in linea) + '</p>\n' for k, linea in enumerate(lineas))
h = open('index.html', encoding='utf-8').read()
h2 = re.sub(r'(<!-- AUDIOGUIA -->\n).*?([ \t]*<!-- /AUDIOGUIA -->)', lambda m: m.group(1) + html + m.group(2), h, flags=re.S)
open('index.html', 'w', encoding='utf-8').write(h2)
print(f"parada 1: {parada['title']}")
print(f"{len(elegidas)} palabras de {len(palabras)} (caben {tope}):")
for linea in lineas:
    print('  ' + ' '.join(linea))
