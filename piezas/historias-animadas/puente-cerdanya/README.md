# Puente en la Cerdanya (14-dic) — el viaje de verdad, en la app

Un reel de **30 s**, orgánico y en primera persona: el puente de diciembre (4-8 dic) del dueño con tres
amigos en la Cerdanya, con sus fotos y su vídeo, y la app grabada con ese viaje dentro.

**Lo pidió el dueño así** (14-dic): «tengo bastantes fotos para que puedas montar el viaje en la app y con
todo el contenido montes el reel para subirlo a instagram». Y después: «con todo lo que te he dicho hagas
el planning en la app para que se vea. ponle un tour por puigcerda que tambien queda bien. usa el video 29».

## Las escenas

| seg. | detrás | arriba | en el móvil |
|---|---|---|---|
| 0-3,2 | **el vídeo 29**: tres de los cuatro andando entre abedules (el cuarto graba), camino de la cascada | «Puente en la Cerdanya.» «Cuatro amigos, cinco días.» «Así queda el viaje en Nomad.» | — |
| 3,2-6,4 | la cascada (foto 35) | **Sábado · 10:30** «La cascada del Molí del Salt.» | el plan del sábado |
| 6,4-13,6 | el campanario de Puigcerdà de noche (foto 22) | **Sábado · 17:00** «Un tour por Puigcerdà, con audioguía.» y, desde el 8,4, lo que dice la audioguía, palabra a palabra | la guía del paseo: la parada 1 y el toque de reproducir |
| 13,6-16,6 | la crêpe de chocolate (foto 30) | **Sábado · 20:30** «Galettes en Ty Menez.» | Lugares, con «Comida» |
| 16,6-19,6 | el valle desde la casa (foto 31) | **Domingo · 14:00** «Hamburguesas en Sunset Alp.» | el plan del domingo |
| 19,6-22,6 | Andorra la Vella (foto 05) | **Lunes** «De tiendas por Andorra.» | el plan del lunes |
| 22,6-26,2 | el atardecer sobre las casas (foto 27) | **Martes · de vuelta** «Y las cuentas, en la app.» | los gastos: 271,93 € |
| 26,2-30,2 | el cierre: icono, nombre, las dos tiendas, «El plan, la audioguía y las cuentas del grupo», «Desde 2,99 € el viaje. Sin suscripción.» y «Enlace en el perfil» | | |

**Sin voz ni música**, como pide la casa para un reel orgánico: la música se elige en Instagram. Los tiempos
están escritos a mano en `assets/tiempos.js`.

## Qué es de verdad y qué no

- **Lo que hicieron es de verdad**, contado por el dueño el 14-dic: viernes subir; sábado la cascada del Molí
  del Salt desde Lles, comida en casa, paseo por Puigcerdà y cena en La Crêperie Ty Menez; domingo, algo en
  Mooma (el aeródromo), comida en Sunset Alp y el Carrefour; lunes, tiendas en Andorra la Vella; martes,
  vuelta.
- **Las fotos y el vídeo son del dueño**, del puente. Llegaron sin fecha ni lugar (sin EXIF): cada una se
  colocó por lo que se ve. La de la cascada (35) y el vídeo (29) son del paseo del sábado; la 31 es el
  valle desde la casa, no Sunset Alp, del que no hay foto. Caras: sólo salen en el vídeo 29, pequeñas, y el
  dueño lo eligió. Las demás fotos con caras (06, 09-11, 15, 16) no se usan.
- **El viaje de la app no es el que usaron.** El grupo tenía el suyo, generado por la app, y no siguió nada de
  ese plan (NOMAD#481). Lo que sí usaron fueron las cuentas. Para el reel se escribió en la cuenta demo el
  viaje que hicieron (`capturas/datos/cerdanya-demo.sql` del repo de la app), con el tour por Puigcerdà que
  pidió el dueño: en el puente fue un paseo sin guía. Por eso el gancho dice «así queda el viaje en Nomad», y
  no que lo organizaran con la app.
- **Las fechas de la app son del 18 al 22 de diciembre**, con los mismos días de la semana: un viaje que ya
  terminó cierra sus guías, y el tour tenía que abrirse en la grabación. **Y se leen**: en el plan («Sábado,
  19 dic» y la tira del 18 al 22) y en los gastos («20 de diciembre de 2026»). El texto del reel no da fechas.
- **Los gastos son los del grupo**: los seis que apuntaron en la app, con sus importes (peajes, la compra,
  la comida de Sunset Alp y la gasolina, 271,93 €). La cuenta demo tiene dos personas y el grupo eran
  cuatro, así que «Para quedar en paz» sale entre dos. La cena de las crepes no la apuntaron y no está.
- **La guía del tour la generó la app en la grabación** (get-smart-tour): «Paseo por el centro de
  Puigcerdà», 5 paradas y 70 minutos, y la parada 1 es la Torre del Campanar. La frase de arriba es de «La
  historia» de esa parada, tal cual, la pone `poner-audioguia.py`. **Pero no es la primera frase**: la primera
  dice «Esta solitaria torre del siglo XII», y la torre no es de ese siglo (la base es del XIV y lo de arriba
  del XVIII, según campaners.com; del XII es el origen de la iglesia). Se usa la segunda, la del derribo del
  templo en 1936, que sí se sostiene. Y la toma del tour se enseña desde arriba del todo (`y0` 0, con la barra
  de estado del móvil) para que esa primera frase, que la app pinta al pie de la parada, quede fuera del
  móvil. El error de la guía está en el repo de la app.
- **Lo del móvil es la app grabada** en el simulador de iPhone de un Mac de GitHub, guion `reel-cerdanya` de
  `capturas/` del repo de la app. Nadie ha pintado nada encima.

## Cómo se rehace

```bash
bash ../construir.sh                          # las fuentes embebidas
METRAJE=<carpeta> python3 -I cortar-tomas.py  # las seis tomas, de las grabaciones del simulador (tomas.json)
python3 -I poner-audioguia.py                 # la frase de la audioguía (lee la guía de la base)
bash variantes.sh <salida>                    # el vídeo, la portada y los fotogramas de revisión
```

Las grabaciones enteras no están en el repo: se sacan otra vez con el flujo «Capturas iOS» del repo de la
app, guion `reel-cerdanya`, mientras el viaje de la cuenta demo no haya terminado (hasta el 22-dic).
