# Las historias a mano: una función de la app, contada como un misterio

El dueño, el 23-dic: potenciar «la audioguía y los tours por la ciudad», contarlo «como una historia» con «algún gancho que atraiga al público hasta el final» y «mini ganchos durante el vídeo».

**Los guiones de abajo son los de la primera versión, sin narradora.** El texto que se dice en la de ahora está en `3d/guion.py`. Los datos y las fuentes son los mismos.

## El molde

1. **El gancho, ya escrito en el primer fotograma.** Una pregunta o algo que se está haciendo mal.
2. **Un minigancho cada dos o tres segundos.** Cada respuesta abre otra pregunta.
3. **Una promesa a mitad que se cumple al final.** Es lo que sujeta hasta el último segundo.
4. **La app entra dentro de la historia**, no detrás. Resuelve algo o señala el sitio.
5. **El final pide un gesto fácil:** contestar, o mandárselo a alguien.

Todo se entiende sin sonido.

## 02 · «Lo que hay detrás» (la audioguía, 25 segundos)

| Segundo | Qué engancha |
|---|---|
| 0 | «Si haces esta foto…»: la sala de la Gioconda, todos de espaldas con el móvil en alto |
| 1,6 | «…te pierdes lo que hay detrás» |
| 3,2 | La audioguía de la app, con su voz de verdad: «Gira 180 grados desde la Monna Lisa…» |
| 6,2 | La mesa gira de golpe y aparece «Las bodas de Caná» |
| 7,9 | «El cuadro más grande del Louvre. Casi 10 metros» |
| 11 | La Gioconda, recortada a la misma escala: un sello |
| 12,6 | «Y esconde un gato. ¿Lo ves?» (la promesa) |
| 15 | «Las tropas de Napoleón se lo llevaron de Venecia» |
| 16,4 | Las tijeras: «lo cortaron en trozos» |
| 18,3 | «Y lo cosieron en París» |
| 20 | El gato: «aquí, arañando un jarrón» |
| 22,9 | «El Louvre, obra por obra, al oído» |

**Texto para publicar:**

> En la sala de la Gioconda, date la vuelta.
>
> Detrás está «Las bodas de Caná», de Veronés: el cuadro más grande del Louvre. Las tropas de Napoleón se lo llevaron de Venecia cortado y enrollado, y en París lo volvieron a coser.
>
> ¿Viste el gato antes de que lo enseñara? Dime la verdad.
>
> La voz que dice «gira 180 grados» es la audioguía de Nomad: te lleva por el museo obra por obra. La app se descarga gratis y se paga por viaje, desde 2,99 €.
>
> Mándaselo a quien vaya a París.
>
> #louvre #paris #viajaraparis #museos #curiosidades

**Portada:** `portadas/louvre.jpg`, a 2160×3840. Se rehace con `portadas/grandes.py`, `portadas/base.js louvre 2.33` y `portadas/portadas.js`. **No vale un fotograma del vídeo:** lleva el desenfoque y el grano de la cámara, y el dueño lo notó. La Gioconda grande es de [Commons](https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg), dominio público. El texto cabe en lo que se ve en la cuadrícula del perfil.

**Comentario fijado, nada más publicar:** «La Gioconda: ¿merece la cola o está sobrevalorada?» (El de devolver el cuadro a Venecia no le gustó al dueño.)

**Los datos**

| Dato | Fuente |
|---|---|
| Es el cuadro más grande del Louvre | [Louvre](https://www.louvre.fr/decouvrir/les-parcours-de-visite/chefs-d-oeuvre-du-louvre/une-star-face-a-132-personnages): «c'est le plus grand tableau du Louvre» |
| Ocupa la pared de enfrente de la Gioconda | [Louvre](https://www.louvre.fr/decouvrir/le-palais/de-la-joconde-aux-noces-de-cana) |
| 6,77 × 9,94 m | [Wikipedia](https://en.wikipedia.org/wiki/The_Wedding_at_Cana_(Veronese)). El Louvre dice «casi 10 metros» |
| Se lo llevaron de Venecia las tropas de Napoleón | Louvre y Wikipedia. El año cambia (1797 o 1798): por eso no se dice |
| Lo cortaron para el viaje y lo cosieron en París | Wikipedia y [Factum Arte](https://www.factum-arte.com/pag/38/a-facsimile-of-the-wedding-at-cana-by-paolo-veronese), que hizo la copia de Venecia. **La web del Louvre sólo dice «enrollado».** Los tres trozos del vídeo son un dibujo: nadie dice cuántos fueron |
| El gato | Se ve en el cuadro, abajo a la derecha |
| La Gioconda mide 79,4 × 53,4 cm | Está a esa escala. Es la medida de la tabla, sin marco |

**El gato y las tijeras no están en la guía de la app.** La guía dice que gires, que es el más grande y que hay más de 130 invitados. Por eso el final no dice «Nomad te cuenta esto».

**Ojo:** el dueño tiene en marcha otro vídeo con este mismo cuadro («En el Louvre, todos vienen a ver esto»). No van los dos la misma semana.

## 03 · «¿En qué país está esto?» (el tour a pie, 26 segundos)

| Segundo | Qué engancha |
|---|---|
| 0 | «¿En qué país está esto?»: un templo egipcio y su reflejo |
| 1 | Tres opciones: Egipto, Sudán, España |
| 2,8 | Se tachan dos |
| 4 | «Está en Madrid. ¿Y qué hace aquí?» |
| 7,6 | «Una presa en el Nilo iba a dejarlo bajo el agua» |
| 10 | «Así que lo desmontaron»: el templo se parte en sillares |
| 11,7 | «Y cruzó el mar en barco», de Alejandría a Valencia |
| 14,3 | «2.300 piezas, una a una» |
| 16,3 | «Fue un regalo de Egipto. Y no fue el único…» (la promesa) |
| 18,3 | «Hoy es la parada 5 de este tour a pie. Y te la cuenta al oído» |
| 22,5 | «Egipto regaló cuatro. ¿Dónde están los otros tres?» |

**El arranque se rehizo el 23-dic por la noche** (el dueño eligió la A de tres). La tabla de arriba es de la primera versión. El vídeo en 3D empieza así: «Una presa iba a hundir este templo. Hoy está en Madrid», entero y en grande desde el primer fotograma, con el agua subiendo. En «Hoy» el agua se va de golpe y aparece la ciudad. Después, Nomad: «Y al pasar por delante, te lo cuenta la audioguía de Nomad», cae la tarjeta de la parada y suena la guía, «Levantado hace más de 2.200 años…». Es la primera frase de la guía de esa parada, letra por letra, leída en la captura del dueño, con la voz Kore y el tono de la app. Luego sigue la historia: «En los años sesenta, la presa de Asuán iba a dejarlo bajo el Nilo». La portada es `portadas/debod.jpg`, a 2160 × 3840.

**Texto para publicar:**

> Este templo egipcio tiene unos 2.200 años y está en Madrid.
>
> La presa de Asuán iba a dejarlo bajo el agua. Lo desmontaron, viajó en barco de Alejandría a Valencia y se volvió a montar piedra a piedra en el Parque del Oeste. Fue un regalo de Egipto por ayudar a salvar otros templos.
>
> Regaló cuatro. Los otros tres están bajo techo. El de Madrid, al aire libre, y hay quien pide cubrirlo. ¿Tú lo cubrirías o lo dejarías como está?
>
> Mándaselo a quien pase por delante y no lo sepa.
>
> El paseo es un tour a pie de Nomad, con audioguía en cada parada. La app se descarga gratis y se paga por viaje, desde 2,99 €.
>
> #madrid #templodedebod #queverenmadrid #historia #curiosidades

**Comentario fijado, nada más publicar:** «Una pista: los otros tres están dentro de museos. El de Madrid es el único al aire libre. ¿Tú lo cubrirías? Sí o no.»

**Al día siguiente, la respuesta, también fijada:** «Dendur, en Nueva York. Ellesiya, en Turín. Taffa, en Leiden.»

**Por qué dos preguntas.** La del vídeo sólo la contesta quien sabe. La de cubrirlo la contesta cualquiera, y es un debate de verdad: el Ayuntamiento [rechazó cubrirlo en febrero de 2025](https://www.elindependiente.com/tendencias/2025/02/18/madrid-lo-mata-polemica-por-el-estado-de-conservacion-del-templo-de-debod/amp/), porque lo ve en buen estado, y [hay quien sigue pidiéndolo](https://madridsecreto.co/en/outrage-in-madrid-the-temple-of-debod-is-vandalized-reigniting-the-debate-over-the-need-to-cover-it/). La cuenta pregunta y no toma partido.

**Los datos:** [Wikipedia](https://es.wikipedia.org/wiki/Templo_de_Debod) (la presa, 1961, el barco «Benisa», Alejandría y Valencia en junio de 1970, las 2.300 piezas y los cuatro templos) y [Turismo de Madrid](https://www.madridcitytourism.com/puntos-de-interes/templo-de-debod) («reconstruido piedra a piedra», 1968 y 1972). La captura es del dueño, del 11-sep.

La app escribe cada guía al abrirla: a otra persona le puede salir otro orden de paradas.

## De dónde sale cada cosa

- **La sala de la Gioconda:** [Commons](https://commons.wikimedia.org/wiki/File:Visitors_of_the_Louvre_taking_photographs_of_Mona_Lisa_(1325512_1920).jpg), CC0, leído en su ficha el 23-dic-2026. Nadie sale de cara.
- **La Gioconda y «Las bodas de Caná»:** dominio público, por Commons.
- **El templo en movimiento:** Mixkit, [4146](https://mixkit.co/free-stock-video/temple-in-madrid-4146/), licencia `Free`.
- **El templo recortado:** `banco/fotos/post/f-debod-nubes.jpg`, Unsplash, Arthur Hinton.
- **La costa y el Nilo** (`mediterraneo.json`): Natural Earth, dominio público.

## Lo que no está aquí

Este repo es público. La audioguía y las dos capturas del Louvre viven en el repo privado de la app, en la rama `material-museo`, y el dueño pidió que no se suban aquí. Van a `02-louvre/baja/`, que git ignora:

- `audio/bodas-de-cana-kore-tramo-1.mp3` se copia como `audioguia-tramo-1.mp3`.
- `imagen/bodas-de-cana.jpg`, tal cual.
- `capturas/12-audioguia-sonando.png` se recorta dos veces: `app-reproductor.png` es (50, 1622, 1156, 1868) y `app-como-llegar.png` es (50, 2112, 1156, 2448).
