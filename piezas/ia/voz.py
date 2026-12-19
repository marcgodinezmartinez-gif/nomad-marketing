# UNA FRASE CON UNA VOZ DE GEMINI (Kore, Puck, Charon, Sulafat…) a WAV.
#
# Desde el 19-dic va por la API de interacciones (`POST /v1beta/interactions`), como `narrate` en la
# app (NOMAD, `_shared/vozDeGemini.ts`). El 3.1 se apagó el 18-dic, y con los modelos 3.8:
# - El tono va en su campo (`speech_metadata.style`), nunca delante del texto: lo leerían en voz alta.
# - Se pide el sonido en crudo (`audio/l16`, 24 kHz, el byte bajo primero). Un WAV de `generateContent`
#   lleva detrás del sonido un trozo `C2PA` que, leído como sonido, son 0,16 s de ruido.
#
# Cada toma se transcribe antes de usarla: el 5-oct una de cuatro se comió una palabra
# («Estás de la fachada» por «Estás delante de la fachada»). Lo hace `transcribir.py`.
#
# Uso: python3 piezas/ia/voz.py <salida.wav> <voz> <modelo|-> "<texto>" ["<tono>"]
#      Con «-», el modelo de la app (gemini-3.8-flash-tts). La clave sale del entorno y no se imprime.
import base64, json, os, re, struct, sys, urllib.request, urllib.error, wave

salida, voz, modelo, texto = sys.argv[1:5]
tono = sys.argv[5] if len(sys.argv) > 5 else ''
if modelo == '-':
    modelo = 'gemini-3.8-flash-tts'
HZ = 24000
parte = {'type': 'text', 'text': texto}
if tono:
    parte['annotations'] = [{'type': 'speech_metadata', 'style': tono}]
cuerpo = {'model': modelo, 'input': [{'type': 'user_input', 'content': [parte]}],
          'generation_config': {'speech_config': [{'voice': voz}]},
          'response_format': {'type': 'audio', 'mime_type': 'audio/l16', 'sample_rate': HZ},
          'store': False}
req = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions',
                             data=json.dumps(cuerpo).encode(),
                             headers={'x-goog-api-key': os.environ['GEMINI_API_KEY'], 'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
except urllib.error.HTTPError as e:
    sys.exit(f'HTTP {e.code}: {e.read().decode()[:600]}')


def sonido_de_un_wav(b):
    """El trozo `data` de un WAV, con el tamaño que declara (nunca hasta el final del fichero)."""
    if b[:4] != b'RIFF' or b[8:12] != b'WAVE':
        return None, None
    i, hz = 12, None
    while i + 8 <= len(b):
        nombre, largo = b[i:i + 4], struct.unpack('<I', b[i + 4:i + 8])[0]
        if nombre == b'fmt ':
            hz = struct.unpack('<I', b[i + 12:i + 16])[0]
        if nombre == b'data':
            fin = len(b) if largo == 0 or i + 8 + largo > len(b) else i + 8 + largo
            return b[i + 8:fin], hz
        i += 8 + largo + (largo % 2)
    return None, None


# TODAS las partes de audio, en orden: quedarse con la última sería decir sólo el final de la frase.
pcm, hz = b'', HZ
for paso in d.get('steps') or []:
    for c in paso.get('content') or []:
        if c.get('type') != 'audio' or not c.get('data'):
            continue
        b = base64.b64decode(c['data'])
        mime = c.get('mime_type', '')
        if b[:4] == b'RIFF':
            b, h = sonido_de_un_wav(b)
            if b is None:
                sys.exit('un WAV sin trozo data')
            hz = h or hz
        else:
            m = re.search(r'rate=(\d+)', mime)
            hz = int(m.group(1)) if m else hz
        pcm += b
if not pcm:
    sys.exit('la respuesta no trae audio: ' + json.dumps(d)[:400])
uso = d.get('usage') or {}
with wave.open(salida, 'wb') as w:          # 16 bits, mono, sin el trozo C2PA
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz); w.writeframes(pcm[:len(pcm) - len(pcm) % 2])
print(salida, f'{len(pcm) / (2 * hz):.2f} s', 'fichas', uso.get('total_input_tokens'), uso.get('total_output_tokens'))
