# Las historias en papel y en 3D

Las dos historias de `../HISTORIAS.md`, rehechas el 23-dic. El dueño vio las primeras y dijo: «bastante simples, les faltan más animaciones profesionales y que haya una voz que los relate».

## Qué cambia

- **Un mundo de verdad, no capas planas.** Papel con grosor, luz, sombras y una cámara que se mueve dentro y desenfoca como un objetivo.
- **La sala del Louvre está a escala real** (1 unidad = 1 metro). La Gioconda mide 53 × 79 cm y Las bodas de Caná, 9,94 × 6,77 m. El giro de 180° es un giro de verdad.
- **El templo está hecho de 39 piedras**, cortadas por las juntas de la foto. Las mismas piedras se levantan, viajan en barco y vuelven a montarse.
- **Una narradora** cuenta la historia. La audioguía de la app suena con su propia voz y se distingue.
- **Todo salta con la palabra que se dice.** Los edificios suben en «pleno Madrid», la presa cae en «presa» y el gato aparece en «Aquí está».
- **Los rótulos salen palabra a palabra**, a mano. Los números van en cifras.

## Las piezas

| Fichero | Qué hace |
|---|---|
| `guion.py` | El texto y el momento de cada palabra (`act/guion-*.json`). Acelera a la narradora un 14 % |
| `activos.py`, `louvre_piezas.py` | Recortan fotos, cuadro y mapa. Todo va a `act/` |
| `mundo.js` | El motor: luz, desenfoque, papel, muelles, rótulos |
| `debod.js`, `louvre.js`, `reloj.js`, `panteon.js` | Las cuatro películas |
| `piezas.js` | Lo que se repite: el cartel colgado, el rotulador que rodea y tacha, la persona con cascos, el paraguas y la tarjeta de la app |
| `sonido.py` y `<vídeo>_sonido.py` | La voz y los sonidos. Los ruidos bajan cuando ella habla |
| `render.js` | Fotogramas en Chromium, sin tarjeta gráfica |
| `montar.sh` | El MP4 |
| `portada-hd.js` | La portada en foto fija, a 2160×3840 |

## Cómo se hace uno

```bash
npm i three@0.170 --prefix <carpeta> && ln -s <carpeta>/node_modules node_modules
python activos.py && python guion.py
node render.js debod -1.2667:12 & node render.js debod 12:24 & node render.js debod 24:99 & wait
bash montar.sh debod
```

Cada fotograma tarda entre 1,5 y 3 segundos. Con tres a la vez, un vídeo sale en unos 25 minutos.

**Cambiar un rótulo no obliga a repetir eso.** Los fotogramas se guardan también sin texto (`p-*`), y `TEXTO=1 node render.js louvre 0:99` sólo vuelve a escribir. Del templo faltan los que no cambiaron en la última pasada.

## El arranque

De las reglas de [ContentSkills](https://github.com/blotato/contentskills) (MIT, leído el 23-dic) se quedan cuatro. Se midió con ellas el primer templo: entre el segundo 1 y el 2 cambiaba un 7 % de la imagen cada medio segundo (en el del Louvre, un 30 %), y lo primero que se leía era «¿En qué».

- **El gancho entero y en grande desde el primer fotograma**, no palabra a palabra. Va en un cartel de la escena (`renglones`, en `debod.js`) y el rótulo de abajo calla mientras tanto (`fuera`).
- **Algo nuevo cada segundo o segundo y medio**, y nada quieto en el primero.
- **La primera palabra, la más fuerte. Una idea por gancho.** Un dato concreto gana a una frase general.
- **Tres comienzos escritos** por vídeo, y se elige uno.
- **Nomad sale antes del segundo 7**, dentro de la historia: se ve la tarjeta de la app y se oye qué hace. En la primera versión del templo no aparecía hasta el 21, y el dueño vio el fallo: «si la gente no se queda hasta el final, no sabe el porqué». El final lo repite, no lo descubre.
- **La marca, nunca detrás de «y» ni de «cuenta».** «Y Nomad» y «cuenta Nomad» suenan a «y no más» y «cuentan o más»; el transcriptor falló en las cinco tomas. «La audioguía de Nomad» se oye bien.

**Cambiar el arranque no obliga a repetir el vídeo.** `desde`, en `guion.py`, es el segundo en el que empieza la película: con él, las frases de después caen en el mismo fotograma que antes y sus imágenes valen tal cual. Tiene que ser un número entero de fotogramas. Puede ser negativo: `base` es lo que se suma al número de cada fotograma para que ninguno empiece por debajo de cero. Los rótulos se inclinan según su orden: si cambia cuántos hay delante, `sem` lo compensa.

## La intro de la serie (24-dic, idea del dueño)

«Historias contadas por Nomad»: la tapa de un libro de papel que se abre y deja ver la historia (`intro.js`). Primero se probó una
etiqueta pequeña sobre el gancho; al dueño no le gustó y prefirió una intro.

- **Retrasa el gancho 0,87 segundos, no más.** El vídeo corre ya por detrás mientras la tapa se abre, y la voz entra con ella.
  Siete de cada diez se van antes del segundo 3: cada décima cuenta.
- **El título se lee entero en el primer fotograma.** Nada aparece letra a letra.
- **El reel del Louvre no la lleva**: sirve para comparar cuántos pasan de los 3 segundos con ella y sin ella.
- **No cambia los fotogramas del vídeo.** Se monta aparte:

```bash
BASE=debod B0=22 node render.js intro 0:9 f-intro-debod   # B0: el número del primer fotograma (0 en casi todos)
INTRO=1 SALE=debod-intro.mp4 bash montar.sh debod
```

## Un giro se hace como gira una persona

El primero del Louvre era un barrido: 180 grados en menos de dos segundos con un encuadre de 34 grados. Pasaban nueve pantallas de pared vacía y sólo se veía un borrón («se ve bastante mal», 23-dic). Lo que vale:

- **Dos pasos**, no una curva: `giroEn`, en `louvre.js`. Unos dos segundos y medio.
- **El encuadre se abre** al empezar (de 34 a 58 grados) y se cierra al andar hacia el cuadro.
- **Algo que ver en cada ángulo:** gente, un banco, una puerta. Todo de cuerpo entero: un busto recortado flota en cuanto se ve el suelo.
- **La cabeza** baja un poco al pisar, se inclina hacia el lado del giro y mira al suelo a la mitad.
- **Poco desenfoque:** medio fotograma, no uno entero.
- **Gira cuando se dice.** El giro va en «darte la vuelta», sin flecha que lo anuncie (lo pidió el dueño, 23-dic). La audioguía entra a mitad y dice «Gira 180 grados» mientras giras. Por eso ya no está la frase «Escucha lo que dice la audioguía»: caía cuando seguías mirando a la Gioconda.

## Lo que cuenta la historia va a mano; lo que es de Nomad va como en Nomad

El dueño preguntó el 23-dic si el estilo casa con la app nueva. Casaban el papel, el verde y el mapa con paradas. No casaban dos cosas, y se cambiaron con su sí:

- **La ruta** era roja y un atajo inventado. Ahora sigue el trazado de la captura, punto a punto: gris lo andado, verde lo que falta. Los pines llevan la letra y los colores del mapa de la app (`APP` y `cabeza`, en `mundo.js`).
- **El cierre** era un papel con «Nomad» a mano. Ahora sube la portada de la app a pantalla completa, con su nombre en una tarjeta (`cierre`, en `mundo.js`).

La letra a mano, el papel y el rojo se quedan: son la voz de quien cuenta. El rojo no entra en nada que sea de la app.

**De dónde sale la portada.** De `portada/`: la foto y lo que va encima, en dos capas. Es el componente real de la app (`PortadaDeListos`), con los datos de los viajes de ese día, pintado en un navegador. No es una captura de un móvil. Si la portada cambia, se repite. El Louvre acaba en París. El templo acaba en Japón, porque una ciudad europea parecería la respuesta a «¿dónde están los otros tres?».

## Las voces

- Narradora: Sulafat (`gemini-3.8-flash-tts`, con `piezas/ia/voz.py`), la misma del reel de París. En el texto se escribe «Nómad» para que lo diga bien.
- Audioguía: la de la app, tal cual suena, con Kore.
- Las tomas se transcribieron una a una antes de montarlas.

## De dónde sale cada cosa

- Napoleón: Jacques-Louis David, «Napoleón cruzando los Alpes». [Dominio público](https://commons.wikimedia.org/wiki/File:David_-_Napoleon_crossing_the_Alps_-_Malmaison2.jpg).
- Mapa: Natural Earth, dominio público. Papel y cartón: ambientCG, CC0.
- Fotos de la portada: París, de Rosivan Morais, y Kioto, de Luca Sammarco. Pexels, sin atribución obligatoria.
- Letra: Caveat; en lo de la app, Instrument Serif e Instrument Sans (OFL). Sonidos: Mixkit, licencia gratuita.
- El resto, en `../HISTORIAS.md`.

## Lo que se ilustra y no se afirma

- **Los cortes del cuadro.** Consta que se cortó y se volvió a coser, y no en cuántas piezas. Los tres trozos son un dibujo.
- **La fachada de Venecia y el Louvre** son de papel, sin medidas de verdad.
- **Los números 1 y 2** de la última escena no son obras concretas. El 3 sí: en la guía, Las bodas de Caná es la 3 de 10.
- **El gato no sale en la guía de la app.** Por eso el final dice «obra por obra, al oído» y no «te lo cuenta».

`act/`, `baja/`, `f-*` y `p-*` no se suben: llevan la captura y la audioguía, que son privadas.
