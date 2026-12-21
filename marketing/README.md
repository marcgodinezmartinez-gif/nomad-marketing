# marketing/

Vídeos hechos enteros por código. Sin grabaciones, sin bancos de imágenes y sin generadores de vídeo.

```
out/        lo que se publica: el vídeo, la portada y los textos
video-01/   «Siempre lo organizas tú»: una maqueta de papel en 3D
```

## Cómo se hace el vídeo 01

Hace falta Python 3.13 con `bpy` (Blender como paquete), numpy, scipy, pillow y soundfile, además de ffmpeg:

```bash
python3.13 -m venv /opt/v01/.venv && /opt/v01/.venv/bin/pip install bpy numpy scipy pillow soundfile
bash marketing/video-01/hacer.sh borrador   # en pequeño, unos 12 minutos
bash marketing/video-01/hacer.sh            # el bueno, unas 2 horas en 4 núcleos
bash marketing/video-01/montar.sh voz.wav   # pone tu voz encima; la música baja sola
```

Las fuentes y el logo se leen de `/home/user/NOMAD/mobile`. Las fuentes se cambian con `NOMAD_FUENTES`.

| fichero | qué hace |
|---|---|
| `guion.json` | **los textos y los tiempos**: rótulos y voz |
| `papel.py` | la biblioteca: cartulina, muñecos articulados, bocadillos, cinta, pliegues, el logo, cámara y luz |
| `hojas.py`, `fisica.py` | los papeles de la torre y la simulación de su caída |
| `monumentos.py` | los edificios que se pliegan: la Torre de Londres, el puente, el mercado, San Pablo, la Tate, casas, farolillos |
| `mesa.py`, `ciudad.py`, `libro.py` | las tres escenas |
| `render.py` | calcula los fotogramas de una escena: `render.py ciudad 9.3:25.2` |
| `rotulos.py` | las tiras de papel con el texto, encima del 3D |
| `sonido.py` | la música y los efectos |

Cada escena tiene una función `pose(t)` que coloca todo para un instante. No hay fotogramas clave, así
que cualquier fotograma se puede calcular suelto y en cualquier orden. `hoja.sh` saca una hoja de
contactos: `bash hoja.sh ciudad 10,12,15.5`.

## Para hacer otra ciudad

1. En `monumentos.py`, una función por monumento, con las mismas piezas (`caja4`, `corona`, `muro`, `tapa`).
2. En `ciudad.py`, la lista `s.mon` (qué, dónde y cuándo se levanta), `RUTA`, `PASO` y `CAM`.
3. En `guion.json`, los textos. Las horas y los sitios salen de un viaje listo de la app, sin inventar.
4. En `mesa.py`, la ciudad de la ficha.
