# Contraste del viaje listo de Londres (R-5P3YLQDV) con la web de cada sitio

Hecho el 15 de diciembre de 2026. El viaje tiene 3 días y 17 actividades, sin fechas fijas.
Fichero contrastado: `viaje-listo-londres.json`, en esta misma carpeta.

**Resultado: 2 filas mal, 4 a medias y 11 bien.** Lo más grave está en el día 2: la Catedral de San
Pablo está puesta a las 17:30 y la última entrada es a las 16:00, y las dos entradas de pago del
viaje (Torre de Londres y San Pablo) salen entre un 25 y un 29 % por debajo de lo que cuestan.

## Cómo se ha hecho

- Cada dato sale de la página oficial del sitio, abierta ese día. La URL va en cada fila.
- **Dos webs oficiales no se dejan leer desde aquí** (contestan 403 a un lector automático): la de la
  Torre de Londres (hrp.org.uk) y la del British Museum (britishmuseum.org). Sus datos salen de lo
  que el buscador lee en esas mismas páginas. Van marcados como «leído por el buscador» y no están
  en la lista de datos seguros. Intenté leer la copia archivada de esas páginas y el sistema de
  permisos de la sesión lo denegó; no lo he hecho por otro camino.
- **La moneda.** El viaje marca las 17 filas en EUR y Londres cobra en libras. El cambio usado es el
  de referencia del BCE del 15-dic-2026: 1 € = 0,83685 £, o sea 1 £ = 1,195 €
  (<https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml>).
- Las distancias son en línea recta, con coordenadas de OpenStreetMap
  (<https://nominatim.openstreetmap.org/>). A pie suele ser un 25-30 % más. Dos puntos no los
  devolvió OSM y van con coordenadas aproximadas: el British Museum y Henrietta Street.
- No se ha escrito nada en la base ni en ningún repo. Las correcciones son propuestas.

## Fila a fila

| Día | Hora | Actividad | Estado | La app dice | La fuente dice | Fuente | Qué cambiar |
|---|---|---|---|---|---|---|---|
| 1 | 10:30 | Paseo por el centro histórico y Westminster | bien | Paseo guiado, 150 min, sin precio | El fichero no trae las paradas (la guía se genera al abrirla), así que no se puede contrastar parada a parada. El orden sí cuadra: de Parliament Square a Dishoom hay 1,27 km en línea recta, unos 20 min a pie. Acaba a las 13:00 y se come a las 13:15: justo | <https://nominatim.openstreetmap.org/> | Nada obligado. Si se quiere holgura, comida a las 13:30 |
| 1 | 13:15 | Comida en Dishoom Covent Garden | bien | 25 EUR, 75 min | Existe y abre: 12 Upper St Martin's Lane. L-J y D 8:00-23:00, V-S hasta las 24:00; cerrado 25 y 26-dic. A mediodía se entra sin reserva y «con poca o ninguna cola». Carta: House Black Daal 11,70 £, Chicken Ruby 18,90 £, naan 4,90 £, más un 12,5 % de servicio opcional. Menú de mediodía de lunes a viernes (12-17 h) a 16 o 20 £ por persona; no consta que Covent Garden lo sirva. 25 € son 20,92 £: cuadra con el menú; a la carta salen 27-32 £ (32-38 €) | <https://www.dishoom.com/covent-garden/> y <https://www.dishoom.com/menu/covent-garden-all-day/> | El precio va en libras. Si se quiere cubrir la carta, unos 30 € |
| 1 | 15:00 | British Museum | a_medias | Gratis, 150 min (hasta las 17:30) | Gratis. Abre todos los días de 10:00 a 17:00 y los viernes hasta las 20:30; última entrada 16:45. Cerrado del 24 al 26-dic. Recomienda reservar una entrada gratuita con hora: sin ella se entra según el aforo. **La visita de 150 min se sale 30 min del horario, salvo en viernes.** Salas cerradas por obras: sin comprobar. (Leído por el buscador en la web oficial) | <https://www.britishmuseum.org/visit> | Dejar la visita en 120 min (15:00-17:00). En las notas: «reserva la entrada gratuita con hora» |
| 1 | 18:00 | Paseo por el barrio de Soho y Chinatown | bien | 90 min, sin precio | Del British Museum a Gerrard Street (Chinatown) hay 0,89 km en línea recta. Es calle: no hay horario que comprobar | <https://nominatim.openstreetmap.org/> | En las notas falta una coma: «tiendas, teatros» |
| 1 | 20:00 | Cena en Hawksmoor Guildhall | a_medias | 45 EUR, 90 min | Existe y abre: 10 Basinghall Street, en la City. Cocina L-V 11:30-22:00, S 12:00-22:00 y **domingo sólo hasta las 18:00**. Cerrado del 24 al 27-dic. Tres pegas. 1) Está a 2,81 km en línea recta de Chinatown, donde acaba el paseo; el Hawksmoor Seven Dials (11 Langley Street) está a 0,41 km y su cocina abre hasta las 21:30 todos los días. 2) En domingo no se puede cenar a las 20:00. 3) El precio se queda corto: el filete más barato (rump de 275 g) cuesta 29 £ y unas patatas 7 £, o sea 36 £ (43 €) sin entrante ni bebida; un sirloin, 44 £. 45 € son 37,66 £. La página enseña un menú cerrado de 30/35 £, sin horas | <https://thehawksmoor.com/locations/guildhall/> y <https://thehawksmoor.com/locations/guildhall/food> | Cambiar a Hawksmoor Seven Dials (<https://thehawksmoor.com/locations/seven-dials/>) y subir el precio a unos 60 € |
| 2 | 09:30 | Torre de Londres | mal | 34 EUR, 150 min | **Adulto 38,00 £ sin donativo (41,80 £ con él): 45,41 € al cambio de hoy.** La app dice 34 EUR: un 25 % menos y en otra moneda. Otra página oficial, sin fecha, aún enseña 37,00 £ (44,21 €): con cualquiera de las dos el precio de la app está mal. Incluye las Joyas de la Corona. De noviembre a febrero abre M-S 9:00-16:30 y **D-L 10:00-16:30**: en domingo y lunes a las 9:30 está cerrada. Hay cupo por franja y se agotan fechas: conviene comprar con hora. Última entrada: las fuentes no coinciden, sin comprobar. (Leído por el buscador en la web oficial) | <https://www.hrp.org.uk/tower-of-london/visit/tickets-and-prices/> y <https://www.hrp.org.uk/tower-of-london/visit/opening-and-closing-times/> | Precio: 38 £ (unos 45 €). En las notas: «domingo y lunes abre a las 10:00; compra la entrada con hora» |
| 2 | 12:15 | Paseo por Tower Bridge y el paseo marítimo del Támesis | bien | 45 min, sin precio | De la Torre a Tower Bridge hay 0,31 km y del puente a Borough Market 1,07 km en línea recta: cabe en 45 min y se llega a comer a las 13:15. El paseo no entra en la exposición del puente (de pago, todos los días 9:30-18:00, cerrada 24-26 dic). Que cruzar el puente a pie es gratis no lo dice su web: sin comprobar | <https://www.towerbridge.org.uk/your-visit> | El Támesis es un río: «la ribera del Támesis», no «paseo marítimo» |
| 2 | 13:15 | Comida en Borough Market | a_medias | 15 EUR, 75 min | Existe: 8 Southwark Street. **En diciembre abre los siete días** (L-V 10:00-17:00, S 9:00-17:00, D 10:00-16:00), cerrado del 25 al 27-dic y el 1-ene. La web dice que eso es el horario de fiestas y que «el horario normal vuelve el sábado 2 de enero de 2027». El horario normal, leído por el buscador: **lunes cerrado**, M-V 10-17, S 9-17, D 10-16. Hoy la web sólo enseña la tabla de fiestas, así que el lunes cerrado no lo he podido leer en directo. Precio por persona: sin comprobar (son puestos, no hay carta oficial) | <https://boroughmarket.org.uk/events/christmas-at-borough-market/> y <https://boroughmarket.org.uk/visit-us/> | En las notas: «fuera de diciembre cierra los lunes; el domingo, hasta las 16:00» |
| 2 | 15:00 | Tate Modern | bien | Gratis, 120 min | La colección es gratis para todos y no pide reserva (las exposiciones sí se pagan). D-J 10:00-18:00, V-S 10:00-21:00; última entrada 30 min antes del cierre. De Borough Market hay 0,61 km. Cabe | <https://www.tate.org.uk/visit/tate-modern> | Nada |
| 2 | 17:30 | Catedral de San Pablo | mal | 23 EUR, 90 min | **A las 17:30 está cerrada todos los días.** La visita es de lunes a sábado desde las 8:30, con última entrada a las 16:00 y cierre a las 16:30. **Los domingos no hay visita turística.** Adulto: **27 £ (32,26 €)**; la app dice 23 EUR. En diciembre hay días con cierre adelantado (10, 12, 21, 23 y 24-dic) y el 25 no hay visita | <https://www.stpauls.co.uk/visit-us> y <https://www.stpauls.co.uk/sites/default/files/2026-08/st_pauls_cathedral_planned_closures_august_2026_-_february_2027.pdf> | Cambiar el orden de la tarde: San Pablo a las 14:45 (hasta las 16:15) y la Tate Modern después, de 16:30 a 18:00. Precio: 27 £ (unos 32 €). En las notas: «los domingos no se visita» |
| 2 | 20:00 | Cena en Bao Soho | a_medias | 20 EUR, 75 min | Existe y abre: 53 Lexington Street. **No admite reservas.** L-J 12:00-15:00 y 17:00-22:00, V-S 12:00-22:30, D 12:00-21:00 (en domingo, 75 min desde las 20:00 no caben). Carta: bao clásico de cerdo 5,75 £, bao de pollo frito 5,95 £, arroz Lu Rou Fan 9,95 £; sólo tarjeta y un 12,5 % de servicio. Dos baos y un arroz: 21,65 £, 24,36 £ con servicio (29 €). 20 € son 16,74 £: se queda corto. Está a 2,64 km de San Pablo; la casa tiene locales en Borough y en la City, más cerca de la ruta del día (sus direcciones, sin comprobar) | <https://baolondon.com/restaurant/bao-soho/> | Precio: unos 28 €. En las notas: «sin reserva, sólo tarjeta». En domingo, a las 19:30 |
| 3 | 10:00 | Victoria and Albert Museum | bien | Gratis, 135 min | Gratis y sin reserva. Todos los días 10:00-17:45, viernes hasta las 22:00. Cerrado del 24 al 26-dic. Hay salas cerradas por obras: la de moda (hasta otoño de 2028) y la del sur de Asia (desde marzo, hasta primavera de 2028). Cabe | <https://www.vam.ac.uk/south-kensington/visit> | Nada |
| 3 | 12:30 | Paseo por Hyde Park y Kensington Gardens | bien | 75 min, sin precio | Hyde Park abre sus puertas peatonales de 5:00 a medianoche. Del V&A a Marble Arch hay 2,02 km en línea recta y de ahí a Mercato Mayfair 0,39 km: cruzar el parque en 75 min y comer a las 14:00 cuadra. El horario de Kensington Gardens, sin comprobar | <https://www.royalparks.org.uk/visit/parks/hyde-park> | Nada |
| 3 | 14:00 | Comida en Mercato Mayfair | bien | 20 EUR, 75 min | Existe y abre: dentro de la iglesia de St Mark (catalogada de grado I), en North Audley Street. L-J 9:00-23:00, V-S 9:00-24:00, D 9:00-22:30, «los siete días, festivos incluidos». Precio por persona: sin comprobar (son puestos y la web no da precios) | <https://mercatometropolitano.com/mayfair/> | Nada |
| 3 | 15:45 | National Gallery | bien | Gratis, 135 min (hasta las 18:00) | Entrada general gratis; se puede ir sin reserva, y con una entrada gratuita reservada se entra antes. Todos los días 10:00-18:00, viernes hasta las 21:00. Cerrada del 24 al 26-dic y el 1-ene. La visita acaba justo a la hora del cierre. Se entra por el ala Sainsbury. Hay obras y algunas salas cerradas. De Mercato Mayfair hay 1,79 km | <https://www.nationalgallery.org.uk/visiting/plan-your-visit> | Nada obligado. Con 120 min queda margen antes del cierre |
| 3 | 18:15 | Paseo por Trafalgar Square y el Strand | bien | 45 min, sin precio | La National Gallery da a Trafalgar Square y el restaurante de la cena está a 0,41 km. Cuadra | <https://nominatim.openstreetmap.org/> | Nada |
| 3 | 19:30 | Cena temprana en Flat Iron Covent Garden | bien | 22 EUR, 75 min | Existe y abre: 17-18 Henrietta Street. D-M 11:30-22:30, X-J hasta las 23:00, V-S hasta las 23:30; admite reservas; cerrado el 25-dic. El filete de la casa cuesta 15 £ y las patatas 4,50 £: 19,50 £ (23,30 €) sin bebida. 22 € cuadra | <https://flatironsteak.co.uk/location/covent-garden/> y <https://flatironsteak.co.uk/menu/> | Nada, salvo que el precio va en libras |

## Las dos entradas de pago, en una línea

| Sitio | La app | La web | En euros hoy | Diferencia |
|---|---|---|---|---|
| Torre de Londres | 34 EUR | 38,00 £ sin donativo | 45,41 € | +11,41 € |
| Catedral de San Pablo | 23 EUR | 27 £ | 32,26 € | +9,26 € |
| Las dos | 57 EUR | 65 £ | 77,67 € | +20,67 € |

## Datos seguros para un vídeo

Leídos ese día en la web oficial de cada sitio, en directo.

1. La National Gallery es gratis y abre todos los días de 10:00 a 18:00; los viernes, hasta las 21:00. <https://www.nationalgallery.org.uk/visiting/plan-your-visit>
2. El Victoria and Albert Museum es gratis y no hace falta reservar; abre todos los días de 10:00 a 17:45 y los viernes hasta las 22:00. <https://www.vam.ac.uk/south-kensington/visit>
3. La colección de la Tate Modern es gratis para todo el mundo; viernes y sábado abre hasta las 21:00. <https://www.tate.org.uk/visit/tate-modern>
4. La entrada de adulto a la Catedral de San Pablo cuesta 27 libras. <https://www.stpauls.co.uk/visit-us>
5. En San Pablo la última entrada es a las 16:00 y los domingos no hay visita turística. <https://www.stpauls.co.uk/sites/default/files/2026-08/st_pauls_cathedral_planned_closures_august_2026_-_february_2027.pdf>
6. En Flat Iron el filete de la casa cuesta 15 libras. <https://flatironsteak.co.uk/menu/>
7. Bao Soho no admite reservas, y su bao clásico de cerdo cuesta 5,75 libras. <https://baolondon.com/restaurant/bao-soho/>
8. Dishoom Covent Garden abre desde las 8:00 y a mediodía se entra sin reserva. <https://www.dishoom.com/covent-garden/>
9. Mercato Mayfair es un mercado de comida dentro de una iglesia catalogada, y abre los siete días. <https://mercatometropolitano.com/mayfair/>
10. En diciembre Borough Market abre los siete días; cierra del 25 al 27 de diciembre y el 1 de enero. <https://boroughmarket.org.uk/events/christmas-at-borough-market/>

**Casi seguros, pero hay que abrir el enlace antes de grabar** (la web no se deja leer desde aquí):

- El British Museum es gratis y abre de 10:00 a 17:00; los viernes, hasta las 20:30. <https://www.britishmuseum.org/visit>
- La entrada de adulto a la Torre de Londres cuesta 38 libras sin donativo. <https://www.hrp.org.uk/tower-of-london/visit/tickets-and-prices/>

## Lo que no se ha podido comprobar

- Las paradas de los paseos: el fichero sólo trae el título, y la guía se genera al abrirla.
- El precio por persona en Borough Market y en Mercato Mayfair: no hay carta oficial.
- La última entrada a la Torre de Londres: las fuentes dan 15:00, 15:30 y 16:00.
- Qué salas del British Museum están cerradas por obras.
- El lunes cerrado de Borough Market fuera de diciembre, en directo.
- Que el menú de mediodía de Dishoom se sirva en Covent Garden.
- El horario de Kensington Gardens y si el mercado de Navidad ocupa parte de Hyde Park estos días.

## Según el día de la semana

- **Domingo**: San Pablo no se visita; la Torre abre a las 10:00; Borough Market cierra a las 16:00;
  la cocina de Hawksmoor Guildhall cierra a las 18:00 y Bao Soho a las 21:00.
- **Lunes**: Borough Market cierra fuera de diciembre; la Torre abre a las 10:00.
- **Viernes**: el mejor día para los museos. British Museum hasta las 20:30, National Gallery hasta
  las 21:00, V&A hasta las 22:00 y Tate Modern hasta las 21:00.
- **Navidad**: del 24 al 26-dic cierran el British Museum, la National Gallery y el V&A. La National
  Gallery cierra también el 1-ene. Borough Market cierra del 25 al 27-dic y el 1-ene, Hawksmoor
  Guildhall del 24 al 27-dic y Dishoom el 25 y el 26-dic.

## El día 2, como quedaría

| Hora | Actividad | Por qué |
|---|---|---|
| 09:30 | Torre de Londres (a las 10:00 en domingo y lunes) | Abre a las 9:00 de martes a sábado |
| 12:15 | Tower Bridge y la ribera del Támesis | Igual |
| 13:15 | Comida en Borough Market | Igual |
| 14:45 | Catedral de San Pablo, hasta las 16:15 | Última entrada a las 16:00. A 1,01 km de Borough Market |
| 16:30 | Tate Modern, hasta las 18:00 | A 0,71 km de San Pablo, al otro lado del río. Viernes y sábado, hasta las 21:00 |
| 20:00 | Cena en Bao Soho | Igual |

En domingo San Pablo no entra: ese día la tarde es sólo la Tate Modern.
