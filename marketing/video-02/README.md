# Vídeo 02: «Regalamos 20 itinerarios»

Encargo del dueño, 27-dic-2026. Visto bueno a la idea y encargo del definitivo ese mismo día, con un cambio: el final cuenta los tres pasos (síguenos, comenta adónde vas, te escribimos por privado). El texto y el anuncio, en `campana/CAMPANA-20-ITINERARIOS.md`.

El estilo es el de `../video-01` (cartulina en 3D, los colores de la app), con personas nuevas: adultas, de perfil y a tamaño real. Una unidad es un metro: ella mide 1,70, la puerta 2,40 y la torre Eiffel guarda sus proporciones.

**Lo que se publica es la versión b** (`montar.sh` la saca a `../out/video-02-20-itinerarios-b.mp4`). Cambia el final, porque Meta no admite dar algo a cambio de seguir o comentar. Y arregla un fallo de la primera: la franja de abajo salía negra desde el segundo 10, porque esos fotogramas sólo se pintaron hasta el 94 % del alto. Se vio al comparar el color de abajo fotograma a fotograma.

| fichero | qué hace |
|---|---|
| `adultos.py` | las personas articuladas y la maleta |
| `escenas.py` | las tres escenas: `paris`, `movil`, `calle`. Cada una con su `pose(t)` |
| `guion.json` | los tiempos: la voz, los rótulos, los cortes y lo que hace la pantalla |
| `rinde.py` | los fotogramas en 3D de París y de la calle, y las piezas del móvil |
| `monta.py` | junta todo en 2D: el móvil, los cortes y los rótulos |
| `sonido.py` | música, efectos y voz, con los instrumentos del vídeo 01 |
| `montar.sh`, `portada.py` | el MP4 y la portada, en `../out/` |

```bash
P=/opt/v01/.venv/bin/python
$P rinde.py movil                                                             # mano, pulgar y fondo
for i in 0 1; do ( $P rinde.py paris 0:2.83 $i 2 1920 6; $P rinde.py calle 6.3:12.63 $i 2 1920 6 ) & done; wait   # lo largo
bash montar.sh && $P portada.py
# para mirar antes: rinde.py con 640 4 al final, y monta.py ver 1.7,5.2,11.7
```

**Las pantallas no están en el repo** (`baja/`). Son dos cosas distintas:

- El plan de tres días en París (jueves y viernes) es una grabación de la app en el simulador de iPhone, del 19-dic, con el viaje listo.
- La pantalla de crear («¿A dónde vas?») es de después de esa grabación. Está pintada con el código de la app, como las capturas de los documentos de NOMAD. La hora y la batería de arriba se dibujan.
- Entre tocar «Generar ya» y ver el plan se corta la espera, que en la app dura más.

## El guion

| segundos | se ve | se mueve, en este orden | voz (Kore) y rótulo |
|---|---|---|---|
| 0-2,5 | la torre Eiffel. Ella llega con la maleta y se para | ella anda y se para; un hombre baja la cámara; una mujer levanta la mano. Detrás, un paseante | «Regalamos 20 itinerarios de viaje.» |
| 2,5-4,3 | el móvil: escribe «Pa», sale París y toca «Generar ya» | el pulgar | «Tú dices adónde vas,» |
| 4,3-6,4 | el plan: jueves, y pasa a viernes | el plan se desliza | «y Nomad te lo organiza, día a día.» |
| 6,4-9 | una calle de París. Ella anda con la maleta | ella y, al rato, un hombre que se cruza | «Son gratis para los 20 primeros.» |
| 9-14 | se para. Dice «¡A París!» y le baja una carta de Nomad colgada de dos hilos | ella, el bocadillo, la carta y, al final, la mujer del café | «Síguenos, comenta adónde vas, y te escribimos por privado.» **Versión b (28-dic):** «Dinos adónde vas, en comentarios o por privado, y te enviamos tu código.» |

**Andar sin que resbalen los pies.** El pie de apoyo se queda clavado porque el cuerpo avanza lo que da la pierna (`zancada`, en `adultos.py`). Con la primera versión patinaba: la velocidad se había puesto a ojo.
