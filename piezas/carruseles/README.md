# Los carruseles de Navidad y Reyes

Montados el 22-dic-2026 a partir de los guiones de `campana/CARRUSELES.md`. **Los publica el dueño.** 1080×1350, para Instagram.

| carrusel | tarjetas | con qué está hecho | cuándo |
|---|---|---|---|
| `reyes` | 7 | Papel en 3D y una captura real del plan | Antes del 3-ene |
| `quien` | 8 | Los muñecos de papel del vídeo 01 | Cuando sea |
| `londres` | 7 | **A mano**: fotos reales, círculos y letra manuscrita, el mapa de la app y las horas en su estilo | El 23-dic, lo sube el dueño: el pie avisa de que cierran del 24 al 26 |
| `espana-o-no` | 8 | **A mano**: siete fotos, dos botones con el estilo de la app y las soluciones al final | El 24-dic por la mañana, antes de la cena |
| `sorteo-reyes` | 4 | **A mano**: tres viajes de Nomad, uno de cada precio | **Descartado el 28-dic (#25): no se publica.** Pide seguir y comentar a cambio de un premio, y Meta no lo admite |

La marca sale sólo en la última tarjeta. En la segunda de `reyes` se nombra Nomad porque es el paso que se explica.

**Las tarjetas acabadas están en `hechos/`**: las escenas de papel tardan 12 minutos en volver a calcularse.

## Rehacerlos

```bash
P=/opt/v01/.venv/bin/python        # el entorno del vídeo 01: bpy, Pillow y numpy
cd piezas/carruseles
$P escenas.py q1,q2,q3,q4,q5,q6,q7,q8,r1,r2,r3,r4,r5,r6,r7 --spp 24   # unos 12 min
$P montar.py                       # rótulos; salen en salida/carruseles/
```

**Los dos hechos a mano van aparte** (lo común está en `estilo-a-mano.js`), desde la raíz del repo y en unos diez segundos (necesita Playwright y ffmpeg):

```bash
node piezas/carruseles/a-mano.js          # las siete; o sólo unas: a-mano.js 02 06
node piezas/carruseles/espana-o-no.js     # el juego, ocho
node piezas/carruseles/plan-londres.js    # el plan que se manda por mensaje
node piezas/carruseles/sorteo-reyes.js    # el sorteo, cuatro
```

Para mirar una escena rápido: `--alto 500 --spp 6`, tres segundos cada una.

## Lo que se comprobó

- **Los horarios de Londres**, el 22-dic en la web de cada museo: National Gallery (viernes hasta las 21:00), Tate
  Modern (viernes y sábado hasta las 21:00) y Victoria and Albert (viernes hasta las 22:00). La del British Museum no
  contesta desde la sesión (403): su dato es el del 15-dic, de `piezas/48-horas/londres/CONTRASTE.md`. **Se miran otra
  vez el día de publicar.**
- **El 1 de enero de 2027 es viernes y la National Gallery cierra.** Va en el pie.
- **Las fotos de Londres**: seis de Flickr, CC0 o dominio público, con la licencia leída en su ficha, y un fotograma de
  Mixkit con licencia `Free`. Están en `banco/fotos/creditos.json`. Son de 1024 px: valen para un post y no para una
  historia.
- **El mapa de Londres es el de la app** (`banco/capturas/mapa-londres-1206.webp`): sale de la grabación de la guía del paseo por
  Westminster. Se le quitaron los cinco pines de ese paseo y la palabra «Londres», que quedaba tapada a medias, y se le pusieron los
  cuatro museos en su coordenada. Los pines, las letras y los colores son los de `MapPin.tsx` y `theme/tokens.ts`.
- **La app no enseña a qué hora cierra un museo.** Las fichas usan su diseño para dar un dato nuestro. Por eso no llevan marco de
  móvil ni barra de menú: no se presentan como una captura. La de la última tarjeta sí es una captura, sin tocar.
- **Los 5 km** son del Victoria and Albert a la Tate Modern en línea recta (5,2 calculados con sus coordenadas).
- **La foto pequeña de la Tate, en la captura de la última tarjeta, es CC BY-SA 2.0**: su autora va en el pie.
- **Las siete fotos del juego**: CC0 o dominio público, con la licencia y el sitio mirados en la página de cada una. El templo de
  Dendur lleva la posición del Metropolitan de Nueva York. La madrasa dice sólo «Marruecos»: su título pone Marrakech y su
  posición es Fez.
- **El juego no es una función de la app.** Usa sus colores y sus letras, sin marco de móvil.
- **El código del viaje**: quien entra con él manda una solicitud y quien organiza la acepta. El pie lo dice. El de la
  tarjeta está tapado a propósito: no es el de ningún viaje.

- **Las capturas del plan son de diciembre** (`plan-paris-dic-680.webp` y `plan-londres-viernes-680.webp`), sacadas de las
  grabaciones de los reels de 48 horas. La de Lisboa de noviembre ponía «Tour guiado · gratis» y la app ya no lo pone.

## Y dos cosas que costaron un rato

- **Flickr contesta 429 al nombre que `curl` manda por defecto**, no a la cantidad de peticiones. Con un nombre propio
  (`-A "image-downloader/1.0"`) baja a la primera. Sin cuenta da como mucho 1024 px.
- **Las escenas se componen con el rótulo puesto.** Dos bocadillos y dos sellos quedaban bien en la escena y tapaban
  texto al montarla.

## Textos de publicación

### Reyes

Regalar un viaje está muy bien. Regalarlo ya organizado, mejor.

Elige la ciudad y los días, hazle el plan y escribe una pista para cada día. En el último sobre, la ciudad y el código del viaje.

Cuando entre con el código, te llega su solicitud. La aceptas y ya tiene el plan en su móvil.

¿A quién se lo regalarías?

#regalosreyes #regalaviajes #ideaspararegalar #escapadas #paris

### Quién es quién

En tu grupo también hay seis. ¿Cuál eres tú?

Mándaselo a los demás y que cada uno confiese el suyo. Y al que organiza, dale las gracias.

#viajarconamigos #viajeengrupo #humorviajero #organizarviajes #escapadaconamigos

### Londres en viernes

Cuatro museos de Londres, gratis y abiertos hasta tarde los viernes. Guárdalo para tu viaje.

Ojo con las fiestas: del 24 al 26 de diciembre cierran los cuatro. Y el 1 de enero es viernes, pero la National Gallery cierra. Mira la web del museo antes de ir.

Comenta LONDRES y te mando por mensaje un plan de tres días, con horas y precios.

Foto pequeña de la Tate, en la última imagen: Christine Matthews, CC BY-SA 2.0.

#londres #viajaralondres #museosdelondres #londresgratis #quehacerenlondres

**A quien comente LONDRES** se le contesta en el comentario («te lo acabo de mandar») y se le manda por mensaje
`hechos/plan-londres/plan-londres.jpg` con este texto:

Aquí lo tienes: Londres en tres días, con horas y precios. Si lo quieres en el móvil, con la guía de voz de los paseos y los museos, está en Nomad: https://travelsnomad.com/app?utm_source=instagram&utm_medium=organic&utm_campaign=dm-londres

### ¿España o no?

En toda cena de Nochebuena hay uno que ha estado en todas partes. Pásale esto y que lo demuestre.

Siete fotos y una pregunta: ¿es España, sí o no? Las soluciones, en la última.

¿Cuántas has acertado? Dilo en comentarios. Sin trampas.

#adivinaellugar #viajarporespaña #rinconesdeespaña #humorviajero #nochebuena

### Sorteo de Reyes

**Descartado el 28-dic, no se publica** (#25).

Ya vienen los Reyes, y este año traen tres viajes en Nomad: uno de hasta 3 días, otro de hasta 7 y otro de hasta 30.

Tú eliges el destino y te llega el plan día a día, con el mapa y la guía de voz de los paseos y los museos. Los vuelos y el hotel van por tu cuenta.

Para participar:
1. Sigue a @app.nomad.
2. Comenta adónde irías y con quién.

Tienes hasta el 5 de enero a las 20:00. El 6 decimos los tres nombres.

BASES. Sorteo gratuito que organiza [TU NOMBRE], contacto: soporte@travelsnomad.com. Del 27 de diciembre de 2026 al 5 de enero de 2027 a las 20:00, hora peninsular. Para mayores de 18 años que vivan en España. Un comentario por persona. Sacamos tres al azar: el primero gana el viaje de hasta 30 días (6,99 €); el segundo, el de hasta 7 (4,99 €); el tercero, el de hasta 3 (2,99 €). Avisamos el 6 de enero por mensaje privado; si alguien no contesta en 5 días, pasa al siguiente. El ganador crea su viaje en la app antes del 30 de junio de 2027 y le devolvemos lo que pague por él. Sólo usamos tu nombre de usuario, para el sorteo, y lo borramos al terminar. Al participar liberas a Instagram de toda responsabilidad: no patrocina, avala ni administra este sorteo, ni está asociado a él.

#sorteo #reyesmagos #viajar #escapadas #regalosdereyes

### Ronda («Una parada con Nomad», 1)

Rehecho el 26-dic. El dueño, al ver el primero: «que la info que cuenta aporte valor y sirva como una parada de una guía». Cada tarjeta es un paso:
dónde ponerte, qué mirar, la historia, la celda y la siguiente parada. Diez tarjetas: `node piezas/carruseles/ronda.js`, en `hechos/ronda/`.
El mismo guion en vídeo, de 57 segundos y con la voz de Kore: `../a-mano-video/parada/`.

**Publicado en vídeo por el dueño el 26-dic a las 17:06** ([el reel](https://www.instagram.com/reel/DhavdPcKu16/)), con este texto. Pidió que la
pregunta fuera lo primero, «para que la gente interaccione». El carrusel se guarda para enero.

> ¿De qué pueblo eres? Escríbelo aquí abajo: el próximo que cuente sale de los comentarios.
>
> Hoy, Ronda. En el mirador de Aldehuela todo el mundo le hace la foto al Puente Nuevo. Casi nadie mira a la derecha, debajo de las terrazas. Ahí sigue un trozo del puente anterior.
>
> La parada, en orden:
> 1. Mirador de Aldehuela, al acabar el puente, en el casco antiguo. Por la mañana le da el sol.
> 2. La celda: esa ventana de encima del arco era una cárcel. Se entra por el lado del Parador.
> 3. El Arco del Cristo, para verlo desde abajo. Es gratis, y mejor por la tarde.
>
> El primer puente se hizo en ocho meses, en 1735, y se hundió. Unos papeles de la época dicen que a los pocos días. Otros, que seis años después. Con el de ahora tardaron más de 30.
>
> Guárdalo para cuando vayas.
>
> Nomad es una app de viajes con audioguía. Se descarga gratis y se paga por viaje, desde 2,99 €.
>
> #ronda #malaga #andalucia #puentenuevo #queverenronda

**Comentario fijado:** «Empiezo yo: soy de ____. ¿Y tú?», con el pueblo o el barrio del dueño.

**Al publicar:** ubicación «Puente Nuevo, Ronda» y etiqueta a @turismoderonda, que es la cuenta que enlaza su web.

| Dato | Fuente |
|---|---|
| Queda un trozo del primer puente, a la derecha del arco de ahora, bajo las terrazas | [Siles, «El puente que antecedió al Puente Nuevo de Ronda»](https://iers.squarespace.com/s/Actas_IIICIHSR_19_Siles-Sanchez-2_pp_395-415.pdf), figura 5. Es el mismo trozo que se ve en la foto que usamos: se compararon de cerca |
| Un solo arco, hecho en ocho meses, «el mayor… sino en Europa» | Gazeta de Madrid, 24-may-1735, copiada en Siles |
| Unos 35 metros | De 31,7 a 39 según la fuente (Siles). Por eso, «unos» |
| El arco central de ahora, 15 metros. Lo demás, macizo hasta el río | Siles y [Xataka](https://www.xataka.com/magnet/historia-puente-nuevo-ronda-obra-ingenieria-disenada-miedo) |
| Hicieron el arco más pequeño por el que se cayó | [Cadiñanos, Boletín de Arte](https://revistas.uma.es/index.php/boletin-de-arte/article/download/3382/3100/10709): los arquitectos de después redujeron el arco y subieron los pilares desde el fondo |
| «Cuentan que murieron unas 50 personas» | Lo dice un viajero de 1772 y se repite desde entonces. Una carta de 1780 dice «muchas vidas» |
| La piedra es del fondo del Tajo | [Escapada Rural](https://www.escapadarural.com/blog/el-puente-nuevo-de-ronda/), [Ronda Today](https://rondatoday.com/puente-nuevo/) y Xataka |
| 98 metros; de 1759 a 1793 | Ronda Today y Escapada Rural. Se abrió al paso en noviembre de 1787 ([Torres-Blanco y otros](https://riuma.uma.es/bitstreams/a6a69b9e-cfbc-499a-bbf8-71607b5eac48/download)) |
| La cárcel, y que se entra por el lado del Parador | Ronda Today y [Andalucia.com](https://andalucia.com/ronda/puentenuevo.htm) |
| Aldehuela por la mañana; Arco del Cristo, gratis y por la tarde | [Conversant Traveller](https://www.conversanttraveller.com/ronda-bridge-viewpoints-and-other-incredible-city-panoramas/) y dos guías más |

**Lo que se corrigió.** La primera versión decía «se cayó en 1741, a los seis años». Sale en un libro de 1748 y lo repite casi todo el mundo, pero
una carta de 1780, un plano de 1785 y un informe de 1787 dicen que se hundió nada más cerrarlo. No se sabe cuál es buena, así que en las
tarjetas y en el vídeo no hay fecha de la caída, y el texto cuenta las dos.

**Lo que no se dice:** que se tiró a presos por la ventana o desde el puente en la guerra civil. Mataron a mucha
gente en Ronda, y a muchos los fusilaron en el cementerio; lo del barranco «carecía de todo fundamento» (Paul Preston, *El holocausto español*; lo citan
con el estudio de Corbin de 1995 [aquí](https://creatureandcreator.ca/?p=5584)), que el arquitecto se mató allí (murió en Málaga en
1802), ni el precio de la entrada, que en la web oficial no se pudo leer. Tampoco que esta parada sea la de la app: se generó el paseo con el
motor de la app para comparar, y da por hecho lo de los presos.
