# Valencia: la pared que promete la vida eterna («Una parada con Nomad», 4)

**Muestra, 29-dic-2026. Sin el visto bueno del dueño todavía.** Lo que pidió: «hacemos el video estilo montserrat, seria guay que simulase un grupo yendo de tour y parandose en el lugar que contanos y sea inmersivo al movil y cuente la historia».

- **El grupo:** cinco figuritas de madera con cascos que andan por el callejero y se paran alrededor de un móvil tumbado encima de la Lonja. Son figuritas y no gente: con personas de un banco de imágenes parecerían clientes nuestros.
- **La cámara, de una sola toma** (`camara.py`): va detrás del grupo, sube por encima de las cabezas, cae dentro del móvil y sigue hasta las letras.
- **Dentro del móvil hay una sala con fondo**, no una foto plana: la sala está por debajo del cristal, y las columnas y las lámparas se mueven más que la pared (`fondo_de()` en `compone.py`, marcado a mano sobre la foto).
- **El sonido entra contigo:** fuera, la calle y los pasitos; al cruzar la pantalla se apagan y la voz tiene el eco de la sala.

```bash
B=/opt/v01/.venv/bin/python                                    # el de Blender. Usa la mesa, la madera y la luz de ../montserrat (y su baja/)
$B bajar.py && $B papel.py                                     # el callejero del IGN y la foto de la Lonja; y el callejero con más tinta
HF_HUB_OFFLINE=1 /opt/voz/.venv/bin/python guion.py            # los tiempos (las tomas de voz, Kore, en baja/, con piezas/ia/voz.py)
for i in 0 1; do SPP=10 $B escena.py rinde $i 2 1280 & done; wait      # 113 fotos de la mesa a 1280 de alto; sigue por donde iba
PY=<python con opencv, Pillow y soundfile> bash montar.sh      # salida/valencia-muestra.mp4
```

## Lo que se cuenta, y de dónde sale

| se dice | fuente |
|---|---|
| La pared promete la vida eterna al mercader que no engaña | [traducción](https://www.barcelo.com/guia-turismo/es/espana/valencia/que-ver/lonja-de-la-seda/) y [latín](https://en.wikipedia.org/wiki/Llotja_de_la_Seda). Es una promesa para los mercaderes, no para cualquiera |
| «Non decipit»: no engaña | Leído en la pared, en la foto. Wikipedia copia «non deficit» |
| Aquí cerraban sus tratos los mercaderes | Las mismas: era la sala de contratación |
| Lleva ahí desde 1498 (no sale en la muestra) | [Ficha del Ayuntamiento](https://www.valencia.es/documents/20142/629631/1.16+LONJA+DE+LA+SEDA_firmado.pdf/8a127338-e710-2663-85e2-5cd38dee4e72). Dice que las letras son góticas, y las de la foto no lo parecen: no se habla de cómo son |

## Los créditos

- **Mapa:** © Instituto Geográfico Nacional, CC BY 4.0. Va en el texto del reel.
- **Foto de la Lonja:** [Pexels 18115964](https://www.pexels.com/photo/ceiling-of-the-lonja-de-la-seda-valencia-spain-18115964/). No pide crédito. **Madera y luz:** Poly Haven, CC0. **Sonidos:** Mixkit.
