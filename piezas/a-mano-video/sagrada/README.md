# Sagrada Família: la iglesia sin permiso («Una parada con Nomad», en inglés)

**Versión final del 31-dic-2026, sin publicar.** Pensada como anuncio para quien visita Barcelona con el móvil en inglés, sin subirla al perfil. Primero hubo una muestra de 31 s; el dueño preguntó «se nota que es una app de viajes y guías con ese vídeo?» y no se notaba. Esta versión, con su sí al guion nuevo, cambia tres cosas: se presenta al principio, enseña la app dos veces y acaba diciendo qué es y cómo se usa.

- **El teatro:** las figuritas de Valencia, de pie en el borde del mapa y mirando hacia arriba. Detrás, la iglesia de cada año. Las fotos son de verdad: 1883, 1892, 1897, 1908, 1917, 1929, 2017 y octubre de 2026.
- **El hilo:** una solicitud de permiso de atrezo, con «Answer» en blanco, que se queda ahí mientras la iglesia crece. En 2019 cae el sello. No lleva escudo ni firma: no imita ningún documento.
- **La mesa y el móvil** son los de Valencia (`escena.py` y `camara.py` los cargan de `../valencia`), con el callejero de Barcelona.
- **La app:** al principio y al final, la sección «Guides» con la Sagrada Família y su botón «Listen for free»; al darle, la primera parada de la muestra. Son las pantallas del código de la app, pintadas en un navegador con sus textos en inglés de producción. Van en `baja/app-guias.png` y `baja/app-parada.png`, sin versionar. Dos cosas a mano: la foto de «Guides» es la del dueño (la app elige la suya) y la guía de la parada se generó para esta pieza con el código de la app.
- **La guía de la app no cuenta lo del permiso.** Hay que resolverlo antes de anunciarlo.

```bash
B=/opt/v01/.venv/bin/python; $B bajar.py && $B papel.py        # el callejero del IGN, y con más tinta
HF_HUB_OFFLINE=1 /opt/voz/.venv/bin/python guion.py            # los tiempos (las tomas de voz, Kore, en baja/, con piezas/ia/voz.py)
for n in 0 1 2 3; do $B escena.py grupo $n baja/g$n.png; done  # el grupo de espaldas, sin fondo
for i in 0 1; do SPP=10 $B escena.py rinde $i 2 1280 & done; wait      # 207 fotos de la mesa; sigue por donde iba
PY=<python con opencv, Pillow y soundfile> bash montar.sh      # salida/sagrada-familia.mp4
```

## Lo que se cuenta, y de dónde sale

| se dice | fuente |
|---|---|
| 137 años sin permiso. En 1885 lo piden y no consta respuesta. En 2019, el ayuntamiento firma | [La basílica](https://sagradafamilia.org/en/-/entregada-la-llicencia-d-obres-a-la-sagrada-familia), [NPR](https://www.npr.org/2019/06/09/731115388/not-too-little-too-late-unfinished-gaud-basilica-gets-permit-137-years-later) y [Smithsonian](https://www.smithsonianmag.com/smart-news/la-sagrada-familia-receives-building-permit-137-years-after-construction-began-180972390/). El ayuntamiento de 1885 era el de Sant Martí de Provençals |
| Las primeras paradas son gratis | La muestra de «Guides»: dos paradas |
| Es la iglesia más alta del mundo | La torre central llegó a 172,5 m el 20-feb-2026 (National Geographic, Domus) |

No se dice «illegal».

## Las fotos

Las de época están en `fotos/`, porque Commons corta enseguida a quien las baja seguidas.

| en pantalla | foto | licencia |
|---|---|---|
| 1882 y 1885 | [Las obras en 1883](https://commons.wikimedia.org/wiki/File:SF_1883.jpg) | dominio público |
| 1892 | [1892](https://commons.wikimedia.org/wiki/File:SF_1892.jpg) | dominio público |
| 1897 y 1908 | [1897](https://commons.wikimedia.org/wiki/File:SF_-_Nacimiento_(1897).jpg) y [1908](https://commons.wikimedia.org/wiki/File:SF_-_Nacimiento_(1908).jpg) | dominio público |
| 1917 | [1917](https://commons.wikimedia.org/wiki/File:SF_1917.jpg) | dominio público |
| 1926 | [1929](https://commons.wikimedia.org/wiki/File:SagradaFamilia-1929.jpg): una sola torre acabada, como al morir Gaudí | dominio público |
| 2019 | `f-sagrada-estanque.jpg`, de 2017 | CC0 |
| al principio y «Today» | `f-sagrada-pasion.jpg`, del dueño, del 4-oct-2026 | propia |

Todas están hechas desde la calle o antes de 1930. Dentro del recinto no se graba para publicidad (`piezas/videos/RODAJE.md`). La de «c. 1915» de Commons se descartó: pide atribución.

**Mapa:** © Instituto Geográfico Nacional, CC BY 4.0. El crédito va en el texto del anuncio. **Madera y luz:** Poly Haven, CC0. **Sonidos:** Mixkit. **Etiqueta de IA:** marcada (voz sintética y mesa en 3D).
