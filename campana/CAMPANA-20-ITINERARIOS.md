# «Regalamos 20 itinerarios» (seguidores y destinos)

Encargo del dueño, 27-dic-2026. Issue #26. Al principio de la tarde no había nada en Meta; ahora, un borrador (abajo).

La idea, con sus palabras: «abrirla y que la gente pues eso nos siga, comente el destino al que va, entonces por privado contactaremos con ellos».

## La publicación

Vídeo: `marketing/video-02/` (14 s, voz de Kore, música hecha por código). Con la etiqueta de contenido hecho con IA de Instagram.

```
Regalamos 20 itinerarios de viaje.

Si viajas de aquí a Semana Santa, Nomad te organiza el viaje día a día. Gratis para los 20 primeros.

1. Sigue a @app.nomad.
2. Comenta adónde vas.
3. Te escribimos por privado y te lo activamos.

Hasta el 10 de enero o hasta completar las 20 plazas. Viajes de hasta 7 días. Mayores de 18 años. No incluye transporte, alojamiento ni entradas. Instagram no patrocina, avala ni administra esta promoción, no está asociado a ella y queda libre de toda responsabilidad. Bases en la web de Nomad.
```

- **Las bases, en la web y sin enlaces en Instagram** (el dueño, 27-dic: «montalas en la página web y ponemos rollo bases en la web de Nomad y ya está, y no hace falta poner ningún link ni historias»). Son `travelsnomad.com/bases`, con un enlace en el pie de la portada, que es a donde lleva la biografía. Quien organiza figura como «Nomad», igual que en los términos.
- Comentario fijado: «Dime la ciudad y cuántos días. Voy por orden de llegada y te escribo por privado.» Va en el reel **y en el anuncio**: son dos sitios (`CAMPANA-RONDA.md`).

Los dos mensajes privados. El primero:

```
Hola. Tienes una de las 20 plazas. ¿Con qué correo vas a entrar en Nomad? Si entras con Google, dime el de Google. Lo apunto y tu viaje te sale gratis.
```

Y cuando esté apuntado:

```
Listo. Descarga Nomad en travelsnomad.com/app, entra con ese correo y crea tu viaje: te sale gratis. Si entras con Apple, elige compartir tu correo.
```

Y sólo si dice que no le sale gratis:

```
Abre tu perfil en Nomad y dime el correo que sale debajo de tu nombre. Lo apunto, cierras la app, la abres otra vez y ya te sale gratis.
```

**Sale gratis sólo a quien se apunta** (el dueño, 27-dic: «si alguien mientras monta un viaje... y no ha comentado, le va a salir gratis igual»). Se
apunta el correo con `docs/regalar-viaje-por-correo.sql`, del repo de la app: cuenta las 20 plazas y guarda la huella, no el correo. Hace falta la migración
`20261227200000_viaje_gratis_por_correo` (NOMAD#479), **escrita y probada en la base deshaciéndolo todo, sin aplicar**. Lo descartado ese día: que la persona
mandara el código de su viaje («es demasiada faena para el cliente») y encender la promoción de noviembre para todos.

- Los correos no se escriben en este repo, que es público.
- No comprueba que el viaje dure 7 días o menos.
- **Con Google funciona siempre; con Apple, si comparte su correo.** Probado el 27-dic con las cuentas que hay, deshaciéndolo: apuntadas, sale gratis en 78 de 78 de Google y en
  13 de 13 de Apple. Pero 10 de las 15 cuentas de Apple ocultan su correo, y Apple le da a la app otro distinto. Ese otro sale en el perfil: para eso es el tercer mensaje.
- **Falta verlo en un móvil**, con una cuenta que no haya tenido el viaje gratis de noviembre.

## El anuncio

| | |
|---|---|
| Objetivo | Interacción con la publicación, como Ronda. **Sin el botón «Enviar mensaje»**: el vídeo pide un comentario, y dos cosas que hacer son menos que una. Cambia lo que decía el primer encargo (Instagram Direct); lo decide el dueño |
| A quién | España, 18+, público amplio, sólo Instagram y sin historias, donde no se comenta a la vista |
| Dinero | 5 € al día, 7 días, 35 € como máximo. Empieza el 3-ene como muy tarde para acabar el 10 |

Se para al llenar las 20 plazas, o con 15 € gastados y menos de 3 personas con un viaje real.

**En borrador desde el 27-dic**, con el sí del dueño a prepararla («Prepara tanto […] los 20 viajes gratis, que la subo hoy. Y la de Montserrat»). No gasta nada: falta el anuncio, que sale del reel publicado.

| | número | |
|---|---|---|
| campaña | `120249790607580710` | «Instagram · comentarios · Regalamos 20 itinerarios», 35 € en total |
| conjunto | `120249790608710710` | del 28-dic a las 00:00 al 3-ene a las 23:59 |

- El tope va en total y no por día: con 5 € al día Meta puede pasarse algún día, y con 35 € en total no.
- **Publicar un borrador lo enciende.** Meta no lo deja en pausa: lo publicado sale activo. Se publica con el sí del dueño, y nunca con el botón de publicarlo todo, que se llevaría también Montserrat.
- Si se enciende después del 28, se mueven las dos fechas. Nunca más allá del 10-ene.

## Las tres campañas a la vez: lo que se le propuso (27-dic)

Ronda, a las 17:20: 11,27 € de 40, 4.165 personas, 47 compartidos, 4 comentarios y 6 seguidores según Meta. Al dueño le salían 9 seguidores más con 8,66 €. El Louvre, 4 con 36,30 €.

1. **Ronda no se para.** Es la que mejor va, le quedan 28,73 € y acaba sola el 30-dic. A los 20 € se mira, como estaba escrito.
2. **La de los 20 itinerarios entra primero**, porque tiene fecha de cierre.
3. **Montserrat entra cuando acabe Ronda**, con lo mismo: 40 € como máximo en cuatro días. Así nunca hay más de dos encendidas.
4. **Montserrat no se publica el 28-dic.** Es el día de los Inocentes, y «Montserrat es un montón de piedras de río» suena a broma.

Con 5 € al día cada una, tres a la vez aprenden todas despacio y no se sabe a cuál se debe cada seguidor.
