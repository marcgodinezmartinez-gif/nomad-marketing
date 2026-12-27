# Vídeo 02: «Regalamos 20 itinerarios»

Encargo del dueño, 27-dic-2026. **Estado: propuesta.** Guion y tres fotogramas para su visto bueno. No hay vídeo, ni bases, ni campaña todavía.

El estilo es el de `../video-01` (cartulina en 3D, los colores de la app), con personas nuevas: adultas, de perfil y a tamaño real. Una unidad es un metro: ella mide 1,70, la puerta 2,40 y la torre Eiffel guarda sus proporciones.

| fichero | qué hace |
|---|---|
| `adultos.py` | las personas articuladas y la maleta |
| `escenas.py` | las tres escenas: `paris`, `movil`, `calle`. Cada una con su `pose(t)` |
| `guion.json` | la voz y los rótulos, con sus tiempos |
| `mira.sh`, `ficha.py` | los tres fotogramas de la propuesta, y con rótulos |

```bash
bash mira.sh && /opt/v01/.venv/bin/python ficha.py      # en pequeño, medio minuto -> tmp/h.jpg
```

`baja/plan-54.png` es la pantalla del plan, de una grabación de la app en el simulador de iPhone (19-dic, el viaje listo a París). No se guarda aquí.

## El guion

| segundos | se ve | se mueve, en este orden | voz (Kore) y rótulo |
|---|---|---|---|
| 0-2,9 | Trocadéro, con la torre Eiffel detrás. Ella llega con la maleta y se para | ella anda y se para; un hombre baja la cámara; una mujer levanta la mano. Detrás, un paseante | «Regalamos 20 itinerarios de viaje.» |
| 2,9-5 | su mano con el móvil: la pantalla de crear, con «París» | sólo el móvil | «Tú dices adónde vas.» |
| 5-9 | el mismo móvil: el plan de tres días en París | el plan se desliza y cambia de día | «Nomad te lo organiza día a día.» |
| 9-12 | una calle de París. Ella anda con la maleta | ella y, al rato, un hombre que se cruza. La de la ventana, quieta | «Gratis para los 20 primeros.» |
| 12-15 | la misma calle, con el logo colgado y @app.nomad | ella sigue; el logo se balancea un poco | «Dinos adónde vas.» |

Música y efectos hechos por código, como en el vídeo 01: no hay licencia de nadie que pedir para el anuncio.
