# Besalú: por qué está torcido el puente («Una parada con Nomad», 2)

Montado el 27-dic-2026. El dueño: «monta el post de otro lugar para que le llegue a la gente. Yo creo que algo cerca de Barcelona puede ser buena idea». Lo publica el dueño.
46 segundos, con la voz de Kore y sonidos, sin música, como Ronda (`../parada/`). Sale en `salida/parada-besalu.mp4` y la portada en `salida/parada-besalu-portada.jpg` (2160×3840).

```bash
bash fotos.sh && /opt/voz/.venv/bin/python guion.py      # fotos y tiempos (las tomas de voz, en baja/, con piezas/ia/voz.py)
PY=<python con numpy y soundfile> NODE_PATH=$(npm root -g) bash montar.sh; NODE_PATH=$(npm root -g) node besalu.js portada
```

El rotulador (círculos, letra a mano, tarjetas) está aparte, en `../rotulador.js`, para la siguiente parada. Ronda sigue con el suyo.

## El texto

> ¿Qué pueblo te cuento ahora? Escríbelo aquí abajo. Osuna ya está apuntado.
>
> Hoy, Besalú, una escapada a menos de dos horas de Barcelona. Su puente está torcido, y lo hicieron a propósito: los pilares se levantaron sobre las rocas del río, y las rocas no están en línea recta.
>
> La parada, en orden:
> 1. En el puente, justo antes de la torre. Asómate y busca las rocas.
> 2. Casi todos los pilares pisan roca. Uno no. En 2011 vieron que estaba moviendo el puente entero, y hubo que reforzarlo.
> 3. El baño judío, el miqvé. Lo encontraron por casualidad en 1964. Se entra con guía: pregunta en la oficina de turismo.
>
> Guárdalo para cuando vayas.
>
> Nomad es una app de viajes con audioguía. Se descarga gratis y se paga por viaje, desde 2,99 €.
>
> #besalu #girona #garrotxa #barcelona #escapadas

**Comentario fijado:** «¿A qué pueblo llevas a quien viene de fuera? Yo, a ____.» **Ubicación:** Besalú.

**Que no salga el 28 de diciembre**: es el día de los Inocentes, y «está torcido a propósito» suena a broma.

## Las fuentes

| Dato | Fuente |
|---|---|
| Gira porque los pilares pisan las rocas del río, que no están alineadas | [Visit Pirineus](https://visitpirineus.com/en/node/82) |
| Todos los pilares pisan roca menos el de levante, que movía el monumento poco a poco | [Diari de Girona, 17-may-2011](https://bibgirona.cat/assets/documents/000/059/130/article.pdf) y [25-ago-2011](https://bibgirona.cat/assets/documents/000/068/472/article.pdf) |
| Se reforzó | [La prensa de 2015](https://bibgirona.cat/assets/documents/000/215/843/article.pdf): «van consolidar els pilars del Pont Vell» |
| El baño judío, por casualidad y en 1964 | [Oh Garrotxa](https://ohgarrotxa.com/en/?p=89401) |
| Se entra con guía, por la oficina de turismo | [Ayuntamiento de Besalú](https://besalu.cat/guia/oficina-de-turisme-2) |
| El trazado del dibujo | OpenStreetMap, vías 114648294, 457496474 y 457496475. El crédito va en la tarjeta. Las rocas son un dibujo, y la tarjeta lo dice |
| «A menos de dos horas de Barcelona» | Unos 135 km por carretera. Es un cálculo |

**Deducido, no leído:** que el pilar rodeado en rojo es ése. Es el del extremo de fuera, el este, y en la foto se apoya en la grava sin roca a la vista. Las fuentes dicen «el de levante» y no enseñan cuál.

**Lo que no se dice:** la fecha del puente (hay varias reconstrucciones), que volaron dos arcos en 1939, ni el horario y el precio del baño judío, que cambian según la web.

## Las fotos

Seis de Pexels, con su licencia, autor y dirección en `banco/fotos/creditos.json` (`besalu-<número>`). No están en el banco: las baja `fotos.sh`. No piden crédito.
