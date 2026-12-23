# Vídeos a mano

Papel, fotos impresas, cinta y rotulador. Salen de los carruseles de «Londres en viernes», que es el estilo que el dueño ve más humano.

**Estado (23-dic-2026):** al dueño le gusta el camino («vamos por el buen camino»). «El león» es el prototipo. «Lo que hay detrás» y «¿En qué país está esto?» cuentan la audioguía y el tour a pie como una historia (`HISTORIAS.md`). La primera versión le pareció «bastante simple»; la que vale es la de `3d/`, con cámara, luz y una narradora. Ninguno está publicado.

## Qué lo hace parecer de una persona

1. **Metraje de verdad**, grabado por alguien. Nada generado.
2. **La letra se escribe trazo a trazo**, en el orden de una mano. Los acentos y los puntos van al final de cada palabra.
3. **Nada sale igual dos veces.** La presión, la línea y el tamaño de la letra cambian un poco.
4. **Las piezas se mueven a saltos**, como fotos hechas una a una. La cámara sí va suave.
5. **Sonidos grabados**: lápiz, papel, cinta y el ruido de la calle.
6. **La voz cuenta, no anuncia.** «El león» va sin voz. Las historias llevan narradora desde el 23-dic, por decisión del dueño, y la audioguía de la app suena con la suya.
7. **La app, siempre en captura real**, impresa y pegada como una foto más.

## El guion de «El león»

| Segundo | Qué pasa |
|---|---|
| 0 | La cara seria del león de Trafalgar Square: «tú, organizando el viaje» |
| 1,5 | La cámara se aleja: es una foto pegada en un papel. «Tus amigos» son los que están sentados |
| 3,7 | Las preguntas: «¿qué toca ahora?», «¿está lejos?», «¿dónde cenamos?» |
| 5,4 | Primer plano del león: «uf…» |
| 6,1 | Hoja nueva: el plan de Nomad contesta las tres, señaladas con rotulador |
| 11,3 | Al león le caen unas gafas de sol de papel: «tú, por fin de vacaciones» |
| 13,5 | «Mándaselo a quien siempre organiza» |

## Las herramientas que se miraron

| Herramienta | Coste | Veredicto |
|---|---|---|
| Lo nuestro (`taller.py`) | 0 € | Hace todo lo de arriba. Es lo que se usa |
| HyperFrames | 0 € | Convierte una página web en vídeo. Es otra forma de hacer lo mismo |
| Remotion | 0 € hasta 3 personas | Igual. Trae círculos y subrayados a mano ya hechos |
| Stewdio (conector de Claude) | Tiene plan gratis con marca | Piensa en anuncios de producto. No habla de papel ni de letra a mano |
| After Effects con conector | 26,43 € al mes | El más potente, pero corre en el ordenador del dueño |

Ninguna arregla lo que más se nota: que el metraje y la letra sean de alguien. Eso no se compra ahí.

## Lo que lo mejoraría, gratis

- **La letra del dueño.** Un folio escrito a rotulador y una foto. Hoy es la fuente Caveat, que otros también usan.
- **Planos suyos**, grabados con el móvil en vertical.

## De dónde sale cada cosa

- **El vídeo del león:** Mixkit, [4458](https://mixkit.co/free-stock-video/giant-lion-statue-in-trafalgar-square-in-london-4458/), licencia `Free`, leída en su página el 23-dic-2026. Se usan sólo los fotogramas sin nadie delante del león.
- **Los sonidos:** Mixkit, «Sound Effects Free License»: vale para anuncios y redes. No se suben aquí sueltos.
- **El papel:** ambientCG, `Paper001` y `Paper006`, CC0.
- **El plan y el mapa:** `banco/capturas/`, de la app. **Antes de publicar, se vuelve a capturar el plan**: el viaje listo de Londres cambió la cena el 18-dic.
- **La letra:** Caveat, en `banco/fuentes/caveat`.

`bash 01-leon/hacer.sh` lo hace entero. Los otros, `bash hacer.sh 02-louvre` y `bash hacer.sh 03-debod`: lo común está en `comun.py`.
