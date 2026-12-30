# Valencia: la pared que promete la vida eterna («Una parada con Nomad», 4)

Montado el 29-dic-2026. Al ver la muestra de 18 segundos, el dueño: «mola mucho». **Publicado el 30-dic.** Lo que pidió: «hacemos el video estilo montserrat, seria guay que simulase un grupo yendo de tour y parandose en el lugar que contanos y sea inmersivo al movil y cuente la historia».

- **El grupo:** cinco figuritas de madera con cascos que andan por el callejero y se paran alrededor de un móvil tumbado encima de la Lonja. Son figuritas y no gente: con personas de un banco de imágenes parecerían clientes nuestros.
- **La cámara, de una sola toma** (`camara.py`): va detrás del grupo, sube por encima de las cabezas, cae dentro del móvil y sigue hasta las letras.
- **Dentro del móvil hay una sala con fondo**, no una foto plana: la sala está por debajo del cristal, y las columnas y las lámparas se mueven más que la pared (`fondo_de()` en `compone.py`, marcado a mano sobre la foto).
- **El final es la app de verdad:** la cámara sale del móvil, la sala se convierte en la pantalla de la guía y el grupo sigue la ruta. La pantalla está pintada con el código de la app en un navegador, y no es una captura de un móvil. El texto lo escribió el 29-dic el mismo modelo y con las mismas instrucciones que usa la app, para «Paseo por la Lonja y el centro de Valencia», y no se ha tocado. Está en `baja/movil.png` y no se guarda aquí: sale del código privado.
- **El sonido entra contigo:** fuera, la calle y los pasitos; al cruzar la pantalla se apagan y la voz tiene el eco de la sala.

```bash
B=/opt/v01/.venv/bin/python                                    # el de Blender. Usa la mesa, la madera y la luz de ../montserrat (y su baja/)
$B bajar.py && $B papel.py                                     # el callejero del IGN y la foto de la Lonja; y el callejero con más tinta
HF_HUB_OFFLINE=1 /opt/voz/.venv/bin/python guion.py            # los tiempos (las tomas de voz, Kore, en baja/, con piezas/ia/voz.py)
for i in 0 1; do SPP=10 $B escena.py rinde $i 2 1280 & done; wait      # 264 fotos de la mesa a 1280 de alto; sigue por donde iba
PY=<python con opencv, Pillow y soundfile> bash montar.sh      # salida/parada-valencia.mp4
$B portada.py foto && GRANDE=1 $PY portada.py                  # salida/parada-valencia-portada.jpg
```

## Lo que se cuenta, y de dónde sale

| se dice | fuente |
|---|---|
| La pared promete la vida eterna al mercader que no engaña | [traducción](https://www.barcelo.com/guia-turismo/es/espana/valencia/que-ver/lonja-de-la-seda/) y [latín](https://en.wikipedia.org/wiki/Llotja_de_la_Seda). Es una promesa para los mercaderes, no para cualquiera |
| «Non decipit»: no engaña | Leído en la pared, en la foto. Wikipedia copia «non deficit» |
| Aquí cerraban sus tratos los mercaderes | Las mismas: era la sala de contratación |
| Más de quinientos años después, ahí sigue. Es de 1498 | [Ficha del Ayuntamiento](https://www.valencia.es/documents/20142/629631/1.16+LONJA+DE+LA+SEDA_firmado.pdf/8a127338-e710-2663-85e2-5cd38dee4e72). Dice que las letras son góticas, y las de la foto no lo parecen: no se habla de cómo son |

## El texto

> ¿Dónde paramos ahora? Escríbelo aquí abajo y síguenos para verlo.
>
> Hoy, la Lonja de la Seda, en Valencia. Aquí cerraban sus tratos los mercaderes, y en lo alto de la pared les dejaron escrito un aviso, en latín: el que no engañe se hará rico y tendrá la vida eterna. Lleva ahí desde 1498.
>
> Para verlo:
> 1. Entra en la sala de las columnas y mira arriba, a la franja oscura con letras doradas.
> 2. Busca «NON DECIPIT»: no engaña.
> 3. La entrada cuesta 2 €. Los domingos es gratis, y el 1 de enero cierra.
>
> ¿Estás en Valencia? Nomad se descarga gratis: entra en «Guías», escribe Valencia y desliza hasta la Lonja. El paseo empieza gratis y, si quieres seguir, cuesta 0,99 €.
>
> Mapas: © Instituto Geográfico Nacional, CC BY 4.0.
>
> #valencia #lonjadelaseda #ciutatvella #escapadas #historia

El último párrafo se cambió el 30-dic, antes de subirlo: ese día salió «Guías» en las dos tiendas, y la Lonja es la segunda de Valencia (leído en `city_musts`). Un paseo de más de tres paradas empieza con dos gratis.

**Comentario fijado:** «Si eres de Valencia: ¿habías leído la pared? Contesta sin engañar, que ya sabes lo que hay en juego.» **Ubicación:** Lonja de la Seda. **Etiqueta de IA:** marcada (la voz es sintética y la mesa es 3D).

El precio lo dicen igual el [Ayuntamiento](https://www.valencia.es/cas/cultura/museos-y-monumentos/-/content/lonja) y [VisitValencia](https://www.visitvalencia.com/que-hacer-valencia/cultura-valenciana/monumentos-en-valencia/lonja-seda) (29-dic). El horario no: por eso no va. Cierra el 1 de enero.

## Los créditos

- **Mapas** (el de la mesa y el del móvil): © Instituto Geográfico Nacional, CC BY 4.0. Van en el texto del reel.
- **Foto de la Lonja:** [Pexels 18115964](https://www.pexels.com/photo/ceiling-of-the-lonja-de-la-seda-valencia-spain-18115964/). No pide crédito. **Madera y luz:** Poly Haven, CC0. **Sonidos:** Mixkit.
