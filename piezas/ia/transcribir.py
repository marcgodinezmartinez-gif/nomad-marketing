# LO QUE DICE UN AUDIO, LETRA POR LETRA, por el modelo de texto de Gemini (19-dic).
#
# Para comprobar una toma de voz antes de montarla: que diga la frase entera y nada más (un modelo
# de voz puede leer en alto la instrucción de tono, NOMAD#478, o comerse una palabra). La
# transcripción dice qué se dice, no cómo suena: eso lo decide quien lo escucha.
#
# Uso: python3 piezas/ia/transcribir.py <audio.wav> [<audio2.wav> …]   (una línea por fichero)
import base64, json, os, sys, urllib.request, urllib.error

MODELO = 'gemini-3.6-flash'
PIDE = ('Transcribe este audio literalmente, en el idioma en que se habla. No corrijas ni completes nada: '
        'si falta o sobra una palabra, se transcribe tal cual. Los números, como se dicen, con letras. '
        'Devuelve sólo la transcripción, sin comillas ni comentarios.')
for f in sys.argv[1:]:
    cuerpo = {'contents': [{'parts': [{'inline_data': {'mime_type': 'audio/wav', 'data': base64.b64encode(open(f, 'rb').read()).decode()}},
                                      {'text': PIDE}]}],
              'generationConfig': {'temperature': 0, 'thinkingConfig': {'thinkingLevel': 'low'}}}
    req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent',
                                 data=json.dumps(cuerpo).encode(),
                                 headers={'x-goog-api-key': os.environ['GEMINI_API_KEY'], 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.load(r)
        texto = ''.join(p.get('text', '') for p in d['candidates'][0]['content']['parts']).strip()
    except urllib.error.HTTPError as e:
        texto = f'HTTP {e.code}: {e.read().decode()[:300]}'
    print(f'{os.path.basename(f)}\t{texto}')
