# Montserrat: hecha de piedras de río («Una parada con Nomad», 3)

Montado el 27-dic-2026. El dueño, al ver Besalú: «dale otro estilo al video y cuenta otra cosa no crees?». Al ver la muestra de cartón: «montalo pero que se ves mejor, que no parezca IA». Y al ver el primer borrador: «el gancho final deberia hacer que la gente sepa que estas historias son de las guias de nomad» y «la explicacion es un poco mierda. no se entiende mucho». Lo publica el dueño.

- **El estilo:** vídeo y fotos reales de Montserrat, y una mesa con un mapa de carreteras, piedras de río y lana, movidos a mano a 10 fotos por segundo. Lo que se dice va en tiras de papel con la letra de la app.
- **La mesa está hecha en 3D** (Blender), con lo de encima sacado de cosas reales: el mapa del IGN, piedras y madera escaneadas y la luz medida en una habitación. Las piedras caen con física. La primera muestra, una maqueta de cartón con banderitas, se quitó: se notaba el ordenador.
- **La historia, con una sola idea:** Montserrat está hecha de piedras de río. Había otras montañas donde hoy está el mar; un río trajo sus piedras hasta aquí y se pegaron. Se comprueba allí.
- **Nomad, al principio y al final:** la voz se presenta como la audioguía, y acaba con un móvil encima del mapa: la guía de Montserrat, con las piedras de río en su texto.

43 segundos, con la voz de Kore y sonidos, sin música. Sale en `salida/parada-montserrat-2.mp4` (`parada-montserrat.mp4` es el de antes, sin publicar) y la portada en `salida/parada-montserrat-portada.jpg`.

```bash
B=/opt/v01/.venv/bin/python                       # el de Blender (bpy)
$B bajar.py && $B mesa.py sim                     # el mapa, las piedras, los vídeos; y dónde caen las piedras
HF_HUB_OFFLINE=1 /opt/voz/.venv/bin/python guion.py   # los tiempos (las tomas de voz, en baja/, con piezas/ia/voz.py)
$B anima.py lista; for i in 0 1; do SPP=10 $B anima.py rinde $i 2 & done; wait      # 123 fotos, hora y media con 4 núcleos; sigue por donde iba
PY=<python con opencv, Pillow y soundfile> bash montar.sh
```

`uno.py` saca una foto suelta y `ver.py` una hoja con las que hay. `anima.py rinde <i> <de> 480` hace un borrador en diez minutos.

**El 28-dic se quitó «un montón de piedras».** El dueño: «a lo mejor crea controversia empezar diciendo 'montserrat es un monton de piedras de rio'». Para mucha gente de allí la montaña es un símbolo, y el anuncio sale a 80 km. La voz, los rótulos, la portada y el texto dicen ahora «está hecha de piedras de río», y al final, «y todas esas piedras son Montserrat». Sólo cambian dos tomas y 160 fotogramas: `arranque.py`. De paso, el rótulo «es Montserrat» salía un segundo antes que la voz, y ya no.

## El texto

> ¿Qué sitio te cuento ahora? Escríbelo aquí abajo y síguenos para verlo. Osuna ya está apuntado.
>
> Hoy, Montserrat, muy cerca de Barcelona. Está hecha de piedras de río. Hace unos 40 millones de años había otras montañas donde hoy está el mar, y un río fue trayendo sus piedras hasta aquí. Con el tiempo se pegaron.
>
> Para verlo:
> 1. En el monasterio, busca el camino de los Degotalls. Es fácil: 1,6 km, unos 25 minutos. Al final se da la vuelta.
> 2. Va pegado a la pared. Acércate y busca las piedras redondas.
>
> Guárdalo para cuando vayas.
>
> Así son las guías de Nomad: tú paseas y te cuentan lo que ves. La app se descarga gratis y se paga por viaje, desde 2,99 €.
>
> Mapas: © Instituto Geográfico Nacional e Institut Cartogràfic i Geològic de Catalunya, CC BY 4.0. La forma de las montañas de antes es inventada.
>
> #montserrat #barcelona #catalunya #escapadas #geologia

**Comentario fijado:** «Y no, no es una inocentada. ¿Cómo subiste tú a Montserrat: andando, en el cremallera o en el aeri?» **Ubicación:** Montserrat. **Etiqueta de IA:** marcada (la voz es sintética y la mesa es 3D).

Se le propuso no publicarlo el 28 de diciembre, el día de los Inocentes. El dueño lo sube ese día «igualmente», y por eso el comentario fijado empieza así. En la copia del anuncio, que sale el 31, va sin esa frase.

## Las fuentes

| Dato | Fuente |
|---|---|
| Las montañas estaban donde hoy está el Mediterráneo | [El medi natural del Bages](https://elmedinaturaldelbages.cat/?iec_path=/hist-geologica/ehist-geologica.htm): «a mountain range of the Catalonian massif, a continental area that was located in the current Mediterranean sea» |
| Fue hace entre 42 y 37 millones de años | La misma |
| La roca es un conglomerado con piedras de esas montañas, traídas por un río | [Wikipedia](https://es.wikipedia.org/wiki/Montserrat_(monta%C3%B1a)): «un delta formado por guijarros y demás material detrítico arrastrado por un gran río torrencial» |
| Las agujas las tallaron el agua y el hielo | [El medi natural del Bages](https://elmedinaturaldelbages.cat/?iec_path=/geologia/egeologia1.htm): «the erosion by water and ice which is responsible for sculpting and rounding the columnar structures». El primer guion decía «la lluvia», y ninguna fuente lo dice |
| El camino de los Degotalls sale del monasterio y va pegado a la pared; 1,6 km, 25 minutos, dificultad baja | [Parc de Montserrat](https://muntanyamontserrat.gencat.cat/ca/el_parc/senderisme/itineraris_montserrat/cami_degotalls/): «discorre a tocar de les parets que es desplomen des del Pla de la Trinitat» |

**La fuente para enseñar, si alguien lo discute** (28-dic, llamaron «mentirosa» a la audioguía en el anuncio): el [Patronat de la Muntanya de Montserrat](https://muntanyamontserrat.gencat.cat/ca/el_parc/historia-i-origens/). Dice «còdols, sorres i un duríssim ciment calcari», traídos por «impetuosos rius procedents dels vessants d'un massís catalano-balear desaparegut». Dos diferencias con el vídeo: pone unos 50 millones de años donde decimos 40, y cuenta que los ríos daban a un mar que había ahí, que el vídeo se salta.

**Inventado:** la forma y el sitio exacto de las montañas viejas, y por dónde bajaba el río. El montón de piedras y la lana lo explican, no lo miden.
**Deducido:** que en la pared de los Degotalls se ven los cantos. Toda la montaña es de esa roca, y en la foto del monasterio se ven. Nadie de aquí ha ido a mirar.

## Los créditos

- **Mapas:** © Instituto Geográfico Nacional (el de la mesa) e Institut Cartogràfic i Geològic de Catalunya (el del móvil), los dos [CC BY 4.0](https://icgc.cat/en/Web/Help/Re-use-of-the-information). Van en el texto del reel.
- **Piedras, madera y luz:** Poly Haven, CC0. **Sonidos:** Mixkit.
- **Vídeos y fotos de Montserrat:** Pexels, en `banco/fotos/creditos.json` (`montserrat-<número>`). No piden crédito.

## El móvil del final

Es la pantalla de la guía de la app, pintada con su código en un navegador, y no una captura de un móvil. El texto lo escribió el 27-dic el mismo modelo y con las mismas instrucciones que usa la app, para «Paseo por Montserrat», y no se ha tocado. La foto es de Pexels y el mapa, del Institut Cartogràfic i Geològic de Catalunya. Las dos imágenes están en `baja/movil-*.png` y no se guardan aquí: salen del código privado.

## Lo que hay que llevarse

- **Una idea por vídeo.** El primer guion contaba el mar al otro lado, tres ríos, la orilla, el mar que se seca y el hielo que talla. Todo era verdad y no se entendía. Ahora cada frase enseña una sola cosa en la mesa.
- **Quién lo cuenta se dice dos veces:** al presentarse y al acabar. «Guárdatelo» no decía de dónde salía la historia.
- **Lo que delataba al ordenador era lo que estaba demasiado limpio:** fondo liso, plástico y rótulos flotando. Ahora la hoja tiene pliegues, la ventana hace sombra, el objetivo desenfoca y no hay dos piedras iguales.
- **Las piedras escaneadas salían con grietas al redondearlas:** traen las costuras abiertas. Se sueldan antes (`WELD`).
- **Un montón no se hace colocando piedras, se cae solo:** se sueltan dentro de un cerco y el cerco se quita.
