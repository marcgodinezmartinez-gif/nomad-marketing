# nomad-marketing

Todo lo de NOMAD que **se publica en redes, se gasta en Meta o se mide en la lista de
espera**. Lo que se despliega o se somete a una tienda es código y vive en
`marcgodinezmartinez-gif/NOMAD` (la app, las funciones, la web con su formulario de
lista, los legales, la ficha de la tienda). Esa frase es la frontera; se separó el 1 de
septiembre de 2026 porque los tres trabajos —código, fabricar piezas, llevar la campaña—
vivían en la misma sesión y cada uno pagaba las reglas del otro.

```
campana/         los planes y sus decisiones: PLAN-INSTAGRAM, INSTAGRAM-ARRANQUE,
                 LANZAMIENTO-PUBLICIDAD, MERCADO. Son el porqué; se leen antes de opinar
piezas/          los generadores (reels, destacadas, el taller), preparar.sh, construir-todo.sh
banco/           el kit: fotos con sus créditos, capturas reales, marca, fuentes, iconos, QR
.claude/skills/  siete skills de marketing (Corey Haines, MIT); su README dice por qué siete
salida/          lo generado. No se versiona: se rehace en un minuto
```

**Lo pendiente vive en las GitHub issues de ESTE repo** (regla del dueño, 1-sep: «GitHub
Issues debe ser la biblia de lo que queda pendiente»). Las tres últimas de marketing
quedaron en el repo de la app —#68 subir destacadas y reels, #69 la tabla de parada,
#70 esta separación— y se cierran allí; las nuevas se abren aquí.

## Dónde estamos (24-oct-2026) — léelo antes de tocar cualquier pieza

- **La app está en la App Store desde el 19-oct**: «Nomad: guía de viajes», iPhone con iOS 15.1 o
  superior, **descarga gratis y se paga por viaje** (2,99 / 4,99 / 6,99 €), sin suscripción. Ficha:
  `https://apps.apple.com/app/id6797973945`. Datos leídos de la ficha pública (24-oct) con
  `itunes.apple.com/lookup?id=6797973945&country=es`; **la ficha está sólo en español en todos
  los países** (nombre, descripción y capturas), y hay media docena de apps «Nomad» en la tienda:
  una pieza nueva da el nombre exacto y el icono.
- **La lista de espera está cerrada para todos** (decisión del dueño, 17-oct, NOMAD#305): la web
  la oculta en cuanto una tienda está encendida. **El 1,99 € ya no se ofrece a nadie nuevo y no
  sale en ninguna pieza nueva.** Cómo lo canjean quienes estaban dentro no consta en este repo:
  hasta que el dueño lo confirme, no se afirma nada de eso en público.
- **Android: en Google Play desde el 19-nov** (comprobado ese día: la ficha se ve en siete países).
  Ficha: `https://play.google.com/store/apps/details?id=com.mgodinezdev.nomad`. Mismo nombre,
  «Nomad: guía de viajes», gratis y con los mismos precios por viaje. El enlace que sirve para
  los dos móviles es `travelsnomad.com/app`: cada uno cae en su tienda. **«Pronto en Android» ya
  no se dice**, y lo que lo diga se retira o se rehace (#21). A quien se le contestó «te avisamos
  el día que salga» hay que avisarle: el correo a la lista espera al dueño (NOMAD#470). Las
  descargas de Android que traiga una pieza se separan desde el 20-nov, si su enlace lleva etiqueta
  (ver «Medir antes de opinar»).
- **Todo lo anterior al 19-oct que diga «lista de espera», «llega en octubre», «apúntate» o «1,99 €»
  está desfasado**: el cierre «Lista de espera abierta / Llega en octubre / 1,99 €*» está horneado en
  casi todos los generadores, las destacadas «La lista» y «Qué es» (tarjeta 7) y los pies de los
  reels. No se reutiliza. La lista de lo que hay que retirar o rehacer, con quién actúa, vive en
  la issue de este repo «Ya en la App Store: lo que sigue diciendo "lista de espera"».
- **Black Friday (24-nov): el primer viaje de cada cuenta, gratis una semana** (NOMAD#479, decisión del
  dueño). El reel está montado y revisado en `piezas/historias-animadas/primer-viaje-gratis/` (#23) y
  **sin publicar: espera a que la promoción esté encendida en la app**. Dice «hasta el 3 de diciembre» y
  «un viaje gratis por cuenta»; si la fecha cambia, se cambia en su `index.html` y se vuelve a renderizar.
  El 4-dic se retira todo lo que diga «gratis». No va en la ficha de la App Store.
- **El anuncio de la salida** es `piezas/lanzamiento/gen-ios.py` (carrusel) y
  `gen-ios-historias.py` (historias); `gen-abre.py` («¿Qué pasa el día que abra?») está obsoleto.

## Los números que gobiernan las decisiones

Calculados de costes reales en `campana/LANZAMIENTO-PUBLICIDAD.md`; no se discuten en
cada sesión, se aplican:

- **Un alta vale 0,24 €** (margen esperado de un miembro de la lista).
- **Coste objetivo por alta (TCPL): 0,25 €.** Un alta pagada en Meta en España cuesta
  0,30-1,50 €, así que **lo pagado compra aprendizaje** (qué argumento mueve), no altas.
- **Precio**: **desde 2,99 € el viaje entero**, sin suscripción — 2,99 € hasta 3 días, 4,99 €
  de 4 a 7 y 6,99 € de 8 a 30, como dice la web—. *Hasta el 19-oct, en la lista, el primero por
  1,99 € sea cual sea la duración (hasta 30 días), siempre después del precio normal; desde la
  apertura la lista está cerrada y ese precio no se ofrece a nadie nuevo (ver «Dónde estamos»).*
  **Nunca «2,99 € el viaje entero» como cifra cerrada**: un viaje largo cuesta más, y así lo dijo el dueño el 13-sep
  al ver que ese texto estaba en el reel, en las destacadas y en los anuncios. El ancla del precio es **el café**, nunca «la audioguía de 6 €»:
  el dueño la ha tirado dos veces y no vuelve por ninguna puerta.

**La tabla de parada** (aritmética, no corazonadas):

| Situación | Qué hacer |
|---|---|
| Un anuncio ha gastado < 0,75 € (3× TCPL) | Esperar. No hay señal todavía |
| Cero altas con ≥ 0,75 € gastados | Matar el CONCEPTO, no iterarlo con otro texto |
| **Hay clics y no hay altas** (< ~3 % de los clics se apuntan) | **No matar todavía**: el fallo está DESPUÉS del clic. Comparar «visitas a la página de destino» con «clics en el enlace» antes de tocar el anuncio |
| Coste por alta ≤ 0,25 € | Candidato a ganador |
| Entre 0,25 y 0,38 € | Vigilar: varianza normal |
| > 0,38 € (1,5× TCPL) | Cambiarlo: fallo estructural |
| Meta apenas le da gasto | Matar ya: el no-reparto ES el veredicto |

Y dos reglas que se salta todo el mundo: al iterar un anuncio muerto por falta de reparto
se cambia el gancho o el visual, **nunca el texto** (nadie llegó a leerlo); y **nunca se
pausa sin reemplazo listo**.

La fila de «hay clics y no hay altas» la pagó la campaña el 2-sep: 20 000 de alcance, 677
clics (3,4 % de CTR, bueno para tráfico frío) y **1 alta** — 0,15 %. La fila de «cero
altas» habría matado el creativo, que era la única parte que funcionaba. El porqué y el
diagnóstico de la portada, en `campana/LANZAMIENTO-PUBLICIDAD.md`.

## Medir antes de opinar

**Desde el 19-oct esta sección mide la lista, que está cerrada: las consultas de abajo siguen
valiendo para la historia (septiembre-octubre) y ya no cuentan lo que traen las piezas nuevas.**
Lo que sí cuenta ahora son las **descargas y las compras**, y salen de App Store Connect y de la
consola de Google Play, no de este repo.

**Desde el 20-nov, `travelsnomad.com/app` lleva la etiqueta de cada pieza hasta su tienda**
(NOMAD#473). El enlace de un adhesivo o de un anuncio es
`travelsnomad.com/app?utm_source=instagram&utm_medium=organic&utm_campaign=<pieza>`, y la web la
pasa a Apple (como campaña) y a Google Play (como fuente y campaña). Antes la perdía. Lo que hay
que saber:

- **El nombre de la pieza**: letras sin acento, números y guiones, 30 como mucho. Lo que no tenga
  esa forma se ignora y la descarga sale como «web-app».
- **Dónde se ve**: en App Store Connect, Analíticas → Adquisición → Campañas, sólo con 5 personas
  distintas y pasadas 24 horas. En la consola de Google Play, en adquisición, por fuente y
  campaña; lo pequeño sale agrupado en «Otros». A este volumen, una etiqueta por canal o por
  prueba, no una por tarjeta.
- **Apple cuenta una campaña aunque su nombre no se haya creado antes en App Store Connect**: el
  dueño vio allí `web-app` el 20-nov, que es un nombre que sólo existe en el enlace de la web.
- **Sin comprobar todavía**, y sólo lo ve el dueño en la consola de Google Play: que la etiqueta
  sobreviva al salto desde el navegador de Instagram a la app de Play.

La tabla de parada y el «alta vale 0,24 €» de arriba están definidas para altas de lista. **No hay
todavía una unidad nueva.** Medido el 21-nov, separando a los probadores (NOMAD#429):

- Desde el 19-oct: 31 cuentas reales (23 de iPhone, 3 de Android ya en la tienda y 5 sin saber) y 2
  ventas, 9,98 € cobrados. Ninguna de las dos es de una cuenta creada desde que hay anuncios a la app.
- Los anuncios a la App Store (96,22 €, 1.557 toques, 441 llegadas a la página) coincidieron con 7
  cuentas de iPhone en sus 7 días con gasto. Es el mismo ritmo que en los cinco días sin anuncios
  de al lado. La segunda tanda (59 €) coincidió con 1.
- **Lo escrito aquí el 20-nov no vale**: «78 cuentas nuevas» y «una cuenta traída con anuncios
  costó al menos 4 €» contaban a los probadores de la prueba cerrada de Android (12 de las 14
  cuentas del 8 al 11-nov lo eran).
- Qué anuncio trae descargas sólo lo dicen las tiendas, por campaña. Desde la app no se ve a quien
  instala y no se registra.

Pagar por descargas compra aprendizaje, no ventas.

La única tabla de resultados era la base de datos, no lo que Meta se atribuya. Sin píxel,
a propósito. Dos consultas, cada día:

```sql
SELECT coalesce(source, '(directo)') AS origen, count(*) AS altas,
       min(created_at)::date AS primera, max(created_at)::date AS ultima
FROM public.waitlist GROUP BY 1 ORDER BY 2 DESC;

SELECT coalesce(lang, '(sin lang)') AS idioma, coalesce(source, '(directo)') AS origen, count(*)
FROM public.waitlist GROUP BY 1, 2 ORDER BY 3 DESC;
```

Se ejecutan contra el endpoint de consulta de la API de gestión de Supabase con el token
de gestión en la variable `SUPABASE_TOKEN_GESTION` (**nunca se imprime, nunca va a un
fichero del repo**). No existe todavía un rol de sólo lectura de Postgres; el día que
exista, la consulta diaria puede ser una Rutina programada. **El gasto de Meta no se
lee desde una sesión**: no hay conector, se mira en Business Suite y se anota en la
issue de la campaña.

Los orígenes que aparecen: `instagram/referral` (la bio), `meta/paid/lista-a|b|c|e` (los
cuatro anuncios), `invitacion` (/join), `recomendacion` (/r), y lo que lleve UTM propio.
**Lo que decía el 1-sep**: 8 altas, todas del 31-ago, todas `lang = es` — 4 `ig/social`,
3 `invitacion`, 1 `meta/paid/lista-a`; `lista-b`, `-c` y `-e` a cero.

## Instagram: cómo se publica aquí

- La cuenta es **@app.nomad**, empresa. Bio y enlace en `campana/INSTAGRAM-ARRANQUE.md`;
  el enlace es `travelsnomad.com` a secas (decisión del dueño): la portada atribuye por
  referrer y **redirige por idioma conservando el UTM**, así que un italiano cae en `/it/`.
- **El grid se sube al revés (9 → 1)**; **las destacadas, en orden (1 → 7)**. Las once
  tarjetas de una destacada se suben primero como historias, así que son el contenido del
  día.
- **Los reels salen sin pista de audio**, a propósito: se elige dentro de Instagram, de
  tendencias, que es lo que el algoritmo premia. Un reel que parece un anuncio se salta:
  primera persona, alguien enseñando lo que ha probado.
  **Excepción, por decisión del dueño (24-oct):** el anuncio de marca del lanzamiento
  (`piezas/historias-animadas/lanzamiento-ios/`) lleva la música y la voz dentro y se publica
  sin añadirle nada. Si eso pasa a ser la regla de los anuncios de marca, se decide en #15.
- **Zonas seguras**: en una historia la interfaz tapa ~250 px arriba y abajo — el texto
  vive entre y=280 e y=1500 y de 1520 para abajo va el adhesivo de enlace. En un reel,
  entre 230 y 1480.
- **UTM de cada adhesivo**: `utm_source=instagram&utm_medium=organic&utm_campaign=<pieza>`,
  con `-it` al final si es italiano, y entonces el enlace apunta a `travelsnomad.com/it/`
  directamente, no a la raíz.
- **Idiomas**: español es el mercado; el italiano es una prueba con UTM propio (la mitad de
  los seguidores lo son, y ninguno se ha apuntado); francés e inglés no tienen ni una señal
  y no se doblan. La regla superficie por superficie está en `piezas/destacadas/README.md`.
- **No se compran seguidores. Nunca.**
- **Un regalo o un sorteo no puede pedir a cambio que sigan, comenten, den a me gusta o compartan** (28-dic, #26). La [norma de spam de Meta](https://transparency.meta.com/policies/community-standards/spam/)
  lo prohíbe con anuncio y sin él, y rechazó el de los 20 itinerarios a los cuatro minutos. Pedir un comentario o un seguidor **sin dar nada** sí vale: es lo que hace Ronda. La norma se lee antes
  de fabricar la pieza, no después.

## Las piezas y cómo se fabrican

```bash
npm install                        # ffmpeg-static, una vez
bash piezas/construir-todo.sh      # prepara salida/, escribe todas las piezas y el taller
cd salida && node ../piezas/reels/exportar-reel.mjs && bash ../piezas/reels/montar-reel.sh
```

Los generadores leen de su directorio de trabajo (`Main.dc.html` con las fuentes,
`fotos/`, `plan-900.webp`, `mark.png`…) y no saben de este repo a propósito;
`piezas/preparar.sh` monta `salida/` con eso desde `banco/`. Hasta el 1-sep todo eso vivía
en el scratchpad de una sesión y moría con ella: **el banco existe para que no vuelva a
pasar**.

**El taller** (<https://claude.ai/code/artifact/0fea041b-1676-4675-94ab-fc326d44bdb3>) es
el lienzo editable con el kit, siete plantillas y todas las piezas. **Quién manda**:
mientras el dueño no toque el lienzo, manda el generador —se rehace la pieza, se
reconstruye y se vuelve a guardar—; en cuanto edite algo en el lienzo, manda el lienzo:
antes de sembrar hay que leerlo y construir sobre lo que haya, o su edición se pierde sin
aviso. `piezas/taller/README.md` tiene el detalle.

**Fotos: CC0, dominio público, o Unsplash/Pexels** (regla ampliada el 6-sep por el dueño).
Lo que manda es que **no se deba atribución y no haya marca de agua**; el crédito queda en
`banco/fotos/creditos.json` para poder demostrar la procedencia. Una foto nueva entra con
su origen y su licencia en ese fichero, y en los dos tamaños: `post/` (1080×1350) e
`historia/` (1080×1920), recortada del original, no de la otra.

**Por qué se amplió, medido**: para el carrusel de la Plaça del Diamant se buscaron 370
fotos CC0 y de dominio público de Barcelona en Openverse —Flickr, Wikimedia, Rijksmuseum—
y lo usable era **un edificio de Gran de Gràcia fotografiado tres veces**; el resto, motos
de museo, monedas de 1853, grabados y castellers. De la Plaça del Diamant, **ninguna**.
CC0 no tiene fotografía de calle española: la buena vive en Unsplash/Pexels o bajo CC BY.
El dueño, viendo las de Commons: *«se ven cutres todas»*, y **el feed es fotográfico, esa
es su esencia**. **CC BY y CC BY-SA entran sólo cuando el sitio lo exige** —decidido por el dueño el 7-sep
para la Plaça del Diamant y su refugio, de los que no hay foto libre— y **con la
atribución en el pie del post y en una línea pequeña de la tarjeta de cierre**
(`credito()` en `piezas/tarjetas.py`), nunca sobre la foto: el dueño lo vio y «se ve
feísimo», y la licencia sólo pide el crédito «de manera razonable para el medio».
ShareAlike deja la tarjeta que lleva la foto bajo la misma licencia, y el pie lo dice. Sin
el texto de atribución en `creditos.json`, el verificador las marca como no conformes. Las mejores siguen siendo **las que hace el dueño**, que además consiguen sitios
concretos que ningún banco tiene.

**Capturas: de la app real**, nunca maquetas. Están en `banco/capturas/` por pantalla e
idioma (`plan-900.webp`, `plan-900-it.webp`…). Si la app cambia una pantalla, se vuelven
a capturar; una captura vieja en un anuncio es una promesa que la app no cumple. Las
**grabaciones** de la app (vídeos por función, del simulador) no están en el repo, porque llevan el
código del viaje demo: `banco/metraje/README.md` dice dónde están y qué tapar antes de usarlas.

## Trampas ya pagadas

- **`zoompan` genera `d` frames POR CADA FRAME DE ENTRADA.** Con `-loop 1 -t 3` el primer
  reel salió de 5 minutos y 35 segundos. La entrada es UNA imagen suelta. Y el
  pre-escalado ×2 antes del `zoompan` es lo que quita el temblor.
- **El HELMET no trae emoji en color**: una carátula con 🎟 salió en blanco y negro. A 60
  px de diámetro sólo se lee una forma; las carátulas llevan la marca y se distinguen por
  el fondo. En el texto, un emoji como mucho y sólo para señalar (👇 👉), como en la bio.
- **Un velo global no basta sobre neón ni piedra labrada**, y subirlo entero deja la foto
  marrón. Va una banda oscura detrás del bloque de texto (`scrim`).
- **En el lienzo, la foto elegible por chip es una rama `<sc-if>` por foto, cada una con
  su `src` literal**: el lienzo sustituye texto literal por la imagen, no valores. Un
  `src="{{foto}}"` sale roto y sin aviso.
- **Tres postales salieron de recortes de 980×380** ampliados cinco veces en una historia.
  Las fotos de historia se recortan del original, y por eso el banco tiene los dos tamaños.
- **De Commons, la API vieja (`w/api.php`) devuelve 429 siempre, y el servidor de ficheros
  (`upload.wikimedia.org`) también si se le pide en tanda** — corregido el 7-sep: el 2-sep
  ponía que bajaba «sin rechistar», y con 25 ficheros seguidos, pausas de 6-12 s y
  reintentos a 25-75 s, más de la mitad volvió con 429. Las páginas del wiki
  (`/wiki/File:…`) y la API REST (`w/rest.php`) sí responden a 4 s. **Sí se pueden traer
  fotos nuevas desde aquí** (`python3 piezas/fotos/ampliar-banco.py`), de una en una y
  contando con que alguna habrá que repetir; desde un navegador es un clic.
- **El fondo CC0 de Openverse está lleno de digitalizaciones de museo**, y casan con
  cualquier búsqueda de texto. De 13 que bajó la primera pasada, 5 eran basura: «toledo»
  trajo un manuscrito medieval, «nápoles» una estatua, «venecia» el Venice Canal District
  **de California**. **Las fotos nuevas se miran una a una antes de darlas por buenas** —
  el título no basta, y el guion no puede decidirlo por ti.
- **Un `grep` encuentra la cadena también en los comentarios.** Se sonda el endpoint, no
  el fichero que lo llama. Y **una aserción se rompe a propósito antes de fiarse de ella**.
- **La comprobación de licencia de Commons estuvo rota hasta el 6-sep y daba CC0 a todo**:
  buscaba «Creative Commons CC0» en el HTML, y esa cadena está en el PIE DE CUALQUIER
  página de Commons. Lo que discrimina es la URL del *deed* (`.../deed.en`), que sólo
  aparece en la plantilla del fichero. Auditado el banco con el detector bueno: **las 19
  fotos son CC0 o dominio público de verdad** — salió bien porque el filtro de Openverse
  ya cribaba antes, no porque se comprobara. Ahora se comprueba:
  `python3 piezas/fotos/verificar-licencias.py`, que trae su propio control.
- **De un sitio concreto puede no haber NINGUNA foto CC0.** De la Plaça del Diamant hay 14
  usables en Commons y **las catorce son CC BY-SA**. La regla de «sólo CC0 o dominio
  público» no es gratis: deja fuera casi toda la fotografía de calle española, que es EL
  mercado. Cuando pase, se decide a conciencia (ver `piezas/barcelona/GUION.md`), no se
  cuela una CC BY-SA por las bravas.
- **Promocionar desde la app de Instagram del iPhone cobra la comisión de Apple.** El 5-oct,
  55 € de anuncios (11 €/día, 5 días) salían a **95,50 €**: 23,57 € de comisión de Apple,
  16,50 € de IVA, que se calcula también sobre la comisión, y 0,43 € de comisiones locales.
  Además, había que pagarlo todo por adelantado. **Se promociona desde el navegador**
  (Business Suite o el Administrador de anuncios) **o desde la app Meta Ads Manager**. Apple
  no le cobra comisión porque es una app de gestión de campañas (norma 3.1.3(g) de la App
  Store). La otra vía es añadir los fondos en la web y luego promocionar desde el móvil.
  Fuentes: [Engadget](https://www.engadget.com/meta-will-make-advertisers-cover-apples-30-percent-fee-on-boosted-facebook-and-instagram-posts-160823453.html)
  y [9to5Mac](https://9to5mac.com/2024/02/15/meta-app-store-in-app-boosts-apple-response/).
  **Antes de pagar se mira la pantalla de pago**: si aparece «Comisión de Apple», se cancela.
- **Un anuncio hecho con un reel ya publicado corre sobre una COPIA, y sus comentarios se quedan en ella** (26-dic, campaña de Ronda). En el creativo
  son dos números: `source_instagram_media_id`, el reel, y `effective_instagram_media_id`, la copia. El comentario que el dueño fija en el reel
  del perfil no lo ve quien llega por el anuncio, y los del anuncio no salen en el perfil. Los contadores del reel que da la API tampoco los suman.
  Si una campaña busca comentarios, el primero se escribe en la copia, entrando por el aviso o por el Administrador de anuncios.

## Al trabajar

- **Commit por pieza y push según se va.** El contenedor se recicla y lo no empujado muere.
- **Nunca `git checkout -- .`, `git restore <fichero>` ni `reset --hard`** como limpieza.
- **Ningún identificador de modelo** en commits ni en ficheros.
- Los tokens (Supabase, Expo) **no se imprimen** y no entran en el repo.
- Al terminar un trabajo la issue se cierra o se comenta con su estado real; al encontrar
  algo pendiente se abre una **antes** de que se pierda en un fichero.
