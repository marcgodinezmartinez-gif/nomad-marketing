# Montserrat: la montaña hecha con otras montañas («Una parada con Nomad», 3)

Montado el 27-dic-2026. El dueño, al ver Besalú: «dale otro estilo al video y cuenta otra cosa no crees?». Y al ver la muestra de cartón: «montalo pero que se ves mejor, que no parezca IA». Lo publica el dueño.

- **El estilo:** vídeo y fotos reales de Montserrat, y una mesa con un mapa de carreteras, piedras de río, papel azul y lana, movidos a mano a 10 fotos por segundo. Lo que se dice va en tiras de papel con la letra de la app.
- **La mesa está hecha en 3D** (Blender), con lo de encima sacado de cosas reales: el mapa del IGN, piedras y madera escaneadas y la luz medida en una habitación. Las piedras caen con física. La primera muestra, una maqueta de cartón con banderitas, se quitó: se notaba el ordenador.
- **La historia:** Montserrat está hecha con piedras de otras montañas, que ya no existen y estaban donde hoy está el mar. Se comprueba allí: la pared son cantos rodados.

44 segundos, con la voz de Kore y sonidos, sin música. Sale en `salida/parada-montserrat.mp4` y la portada en `salida/parada-montserrat-portada.jpg`.

```bash
B=/opt/v01/.venv/bin/python                       # el de Blender (bpy)
$B bajar.py && $B mesa.py sim                     # el mapa, las piedras, los vídeos; y dónde caen las piedras
HF_HUB_OFFLINE=1 /opt/voz/.venv/bin/python guion.py   # los tiempos (las tomas de voz, en baja/, con piezas/ia/voz.py)
$B anima.py lista; for i in 0 1; do SPP=10 $B anima.py rinde $i 2 & done; wait      # 140 fotos, casi dos horas con 4 núcleos; sigue por donde iba
PY=<python con opencv, Pillow y soundfile> bash montar.sh
```

`uno.py` saca una foto suelta y `ver.py` una hoja con las que hay. `anima.py rinde <i> <de> 480` hace un borrador en diez minutos.

## El texto

> ¿Qué sitio te cuento ahora? Escríbelo aquí abajo. Osuna ya está apuntado.
>
> Hoy, Montserrat, muy cerca de Barcelona. Está hecha con piedras de otras montañas, y esas montañas ya no existen. Estaban donde hoy está el Mediterráneo. Los ríos las fueron trayendo hasta aquí hace unos 40 millones de años.
>
> La parada, en orden:
> 1. En el monasterio, busca el camino de los Degotalls. Es fácil: 1,6 km, unos 25 minutos. Al final se da la vuelta.
> 2. Va pegado a la pared. Acércate y busca las piedras redondas: son cantos rodados, piedras de río.
> 3. Ahora mira las agujas. Las tallaron el agua y el hielo.
>
> Guárdalo para cuando vayas.
>
> Nomad es una app de viajes con audioguía. Se descarga gratis y se paga por viaje, desde 2,99 €.
>
> Mapa: © Instituto Geográfico Nacional, CC BY 4.0. La forma de las montañas de antes es inventada.
>
> #montserrat #barcelona #catalunya #escapadas #geologia

**Comentario fijado:** «¿Cómo subiste tú a Montserrat: andando, en el cremallera o en el aeri?» **Ubicación:** Montserrat. **Etiqueta de IA:** marcada (la voz es sintética y la mesa es 3D).

**Que no salga el 28 de diciembre**, el día de los Inocentes.

## Las fuentes

| Dato | Fuente |
|---|---|
| Las montañas estaban donde hoy está el Mediterráneo | [El medi natural del Bages](https://elmedinaturaldelbages.cat/?iec_path=/hist-geologica/ehist-geologica.htm): «a mountain range of the Catalonian massif, a continental area that was located in the current Mediterranean sea» |
| El mar llegaba al Bages y Montserrat era un delta; de 42 a 37 millones de años | La misma: «a narrow sea spread to the area of Bages» |
| El mar se secó hace unos 35 millones de años | La misma: «the sea steadily reduced until it dried off» |
| La roca es un conglomerado con piedras de esas montañas, traídas por un río | [Wikipedia](https://es.wikipedia.org/wiki/Montserrat_(monta%C3%B1a)): «un delta formado por guijarros y demás material detrítico arrastrado por un gran río torrencial» |
| Las agujas las tallaron el agua y el hielo | [El medi natural del Bages](https://elmedinaturaldelbages.cat/?iec_path=/geologia/egeologia1.htm): «the erosion by water and ice which is responsible for sculpting and rounding the columnar structures». El primer guion decía «la lluvia», y ninguna fuente lo dice |
| El camino de los Degotalls sale del monasterio y va pegado a la pared; 1,6 km, 25 minutos, dificultad baja | [Parc de Montserrat](https://muntanyamontserrat.gencat.cat/ca/el_parc/senderisme/itineraris_montserrat/cami_degotalls/): «discorre a tocar de les parets que es desplomen des del Pla de la Trinitat» |

**Inventado:** la forma y el sitio exacto de las montañas viejas, y por dónde bajaban los ríos. El montón de piedras y la lana lo explican, no lo miden.
**Deducido:** que en la pared de los Degotalls se ven los cantos. Toda la montaña es de esa roca, y en la foto del monasterio se ven. Nadie de aquí ha ido a mirar.

## Los créditos

- **Mapa:** © Instituto Geográfico Nacional, CC BY 4.0. Va en el texto del reel.
- **Piedras, madera y luz:** Poly Haven, CC0. **Sonidos:** Mixkit.
- **Vídeos y fotos de Montserrat:** Pexels, en `banco/fotos/creditos.json` (`montserrat-<número>`). No piden crédito.

## Lo que hay que llevarse

- **Lo que delataba al ordenador era lo que estaba demasiado limpio:** fondo liso, plástico y rótulos flotando. Ahora la hoja tiene pliegues, la ventana hace sombra, el objetivo desenfoca y no hay dos piedras iguales.
- **Las piedras escaneadas salían con grietas al redondearlas:** traen las costuras abiertas. Se sueldan antes (`WELD`).
- **Un montón no se hace colocando piedras, se cae solo:** se sueltan dentro de un cerco y el cerco se quita.
