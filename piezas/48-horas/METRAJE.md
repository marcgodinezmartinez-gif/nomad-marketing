# Las imágenes de ciudad de la serie

Elegidas el 18-dic-2026 en **Mixkit** (`mixkit.co`), la galería de vídeo gratuita de Envato.

## Por qué Mixkit y no Pexels

Pexels y Pixabay piden una clave para su buscador, y sus webs no contestan desde la sesión. Mixkit sí.

Su licencia de vídeo gratuita («Stock Video Free License», leída en `mixkit.co/license` el 18-dic) dice
que los vídeos se pueden usar en anuncios y en redes de una empresa, y que la atribución no es
obligatoria. Cumple la regla de la casa: sin atribución debida y sin marca de agua.

**Ojo: Mixkit tiene dos licencias.** Algunos vídeos van con la «Restricted License», sólo para
proyectos personales, y ésa prohíbe la publicidad y las redes de una empresa. Cada vídeo dice la suya
en su página, en `copyrightNotice`: `Free` vale y `Mixkit Restricted License` no. Las dos se miraron
vídeo a vídeo.

## Los que valen

Todos con `copyrightNotice: Free` y en 1920×1080. El fichero bueno es
`https://assets.mixkit.co/videos/<id>/<id>-1080.mp4`.

| id | qué se ve | para qué plano |
|---|---|---|
| 4145 | La torre Eiffel de día, con cielo azul | París, gancho (1, 2 y 7) |
| 4352 | Tejados y fachadas de París desde lo alto, de día | París, gancho (otra opción) |
| 4329 | Notre-Dame desde lo alto, con el Sena, de día | París, plano 3 |
| 4350 | La terraza de un café de noche, con gente pequeña | París, plano 4 (la cena) |
| 4348 | Una calle tranquila con bicis aparcadas, de día | París, plano 4 (otra opción) |
| 4079 | La torre del reloj del Parlamento, en cámara rápida | Londres, gancho (1, 2 y 7) |
| 4150 | La noria y el Támesis, de día | Londres, gancho (otra opción) |
| 4261 | Chinatown de noche, con su puerta y los farolillos | Londres, plano 4 |
| 4364 | Piccadilly Circus de noche | Londres, plano 4 (otra opción) |
| 4299 | El puente del Milenio con San Pablo al fondo | Londres, plano 5 o San Pablo |
| 4264 | El Támesis junto a la torre Oxo, con San Pablo al fondo | Londres, plano 5 (otra opción) |
| 4459 | Trafalgar Square, de día | Londres, plano 6 si la parada 1 cae allí |

## Lo que no vale, y por qué

- **Notre-Dame (4329) es de antes del incendio de 2019**: se ve la aguja, sin andamios. Hoy se ve igual,
  porque la aguja se rehízo como era. La fachada estaba más oscura. Se mira entera antes de usarla, por
  si sale alguna grúa.
- **El Louvre (4267)**: la pirámide es el motivo, y tiene derechos de autor (I. M. Pei, muerto en 2019).
  El guion la deja fuera. Para el plano 5 de París hace falta otra imagen del palacio, sin pirámide.
- **Los barrios chinos 2011 y 2012 son de Ciudad de México**: el cartel dice «唐人街 墨西哥城».
- **La torre Eiffel de noche (4353)**: la iluminación tiene derechos. No se usa.
- Con la «Restricted License», y por eso fuera: 31666, 24024, 25220, 27045, 22389, 26953, 33823, 26857,
  28048, 45727 y 20826.

## Lo que se usó (19-dic)

| plano | París | Londres |
|---|---|---|
| gancho (1, 2 y 7) | 4145 | 4079 |
| 3 | 4329, Notre-Dame | 4150, la noria y el Támesis. No es Dishoom: Commons contestó 429 a la búsqueda de la mesa |
| 4 | 4350, la terraza de noche | 4261, Chinatown |
| 5 | Commons, «Cour Carrée in Louvre Palace (28006726830).jpg», CC0 | Commons, la Sala de Turbinas de la Tate, CC0 |
| 6, la audioguía | la misma foto del Cour Carrée, por el ala derecha: es la parada 1 | 4459, Trafalgar Square: es la parada 1 |

El origen exacto de cada uno está en `escenas.json` de cada reel (`origen`). Los fondos cortados no se guardan
en el repo: se rehacen con `hacer.py <carpeta> fondos` desde los originales, que se bajan de
`https://assets.mixkit.co/videos/<id>/<id>-1080.mp4` y de Commons.

## Lo que sigue faltando

- **Londres, plano 3**: una mesa con platos para compartir, sin rótulos ni caras. Mixkit no tiene una
  libre, y Commons no contestó. Si se encuentra, cambia `fondos.comida` de `48h-londres/escenas.json`.
- **París, plano 6**: las Tullerías. En Mixkit, la única toma (26953) tiene la licencia restringida.
