# Una parada con Nomad, en vídeo

Una parada de audioguía de un minuto: foto real, rotulador encima y la voz de Kore. La primera es Ronda (26-dic-2026). El formato y sus cinco
pasos, en `campana/POTENCIAR-LA-CUENTA.md`. Los datos, las fuentes y el texto para publicar, en `piezas/carruseles/README.md`.

| Fichero | Qué hace |
|---|---|
| `guion.py` | El texto y el segundo de cada palabra (`act/guion.json`). Quita silencios y acelera la voz un 15 % |
| `parada.js` | La película. Todo se mide en tantos por uno de la foto, así un trazo cae siempre en su piedra |
| `sonido.py` | La voz y los sonidos, atados a las palabras |
| `montar.sh` | Fotogramas en cuatro procesos, sonido y MP4, en `salida/`. Dos minutos |
| `hoja.py` | Los fotogramas de una carpeta, en una hoja |

```bash
PY=<python con faster-whisper> ; $PY guion.py                       # sólo si cambia la voz
node parada.js 0,2.8,14.6 prueba && python3 hoja.py prueba h.jpg   # mirar unos segundos sueltos
PY=<python con opencv, scikit-image, scipy y soundfile> bash montar.sh
node parada.js portada                                              # la portada, a 2160×3840
```

Las voces salen de `piezas/ia/voz.py` con Kore y este tono: «Guía de una audioguía, cercana y tranquila, con curiosidad. Español de España. Ritmo
natural, sin prisa pero viva». Son unos céntimos. Se transcriben antes de montarlas: «la roca» se oía «las rocas» en la primera toma.

Las fotos se bajan de Pexels a `baja/` y no se guardan aquí (los números, en `banco/fotos/creditos.json`): 29150078 es la del mirador, 17589486 la de
frente, 33005627 la de abajo y 32702434 la del valle. `act/A|L|B|V.jpg` son ésas, a la medida que pide `parada.js`: A entera a 3.000 de ancho, L sólo
su mitad derecha a 1.948, B a 1.900 y V a 1.700.

**El arco de 1735 es un dibujo.** Sale del trozo que queda y llega al otro lado con la curva de un medio punto. No hay ningún plano de aquel puente.
La música no va dentro: se elige al publicar, muy baja, por debajo de la voz.
