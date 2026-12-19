# Publicar «48 horas en París»

Reel orgánico de @app.nomad. **Lo sube el dueño**, desde la app de Instagram: es una publicación, no una
promoción, así que no paga la comisión de Apple.

- **El vídeo**: `nomad-48h-paris-reel-1080x1920.mp4` (unos 36 s, 1080×1920, **sin sonido**). La música se elige
  dentro de Instagram, de las de tendencia.
- **La portada**: el gancho, el fotograma con «48 horas en París.» (`nomad-48h-paris-portada-1080x1920.png`).
- **El pie y el enlace**: los de `piezas/48-horas/paris/GUION.md`, apartado 4. Las horas del pie coinciden con
  el plan grabado el 19-dic.
- **Etiqueta de IA**: no hace falta. No lleva voz, música ni imagen hechas con IA. Los fondos son de galerías
  públicas (Mixkit y Commons, CC0) y lo del móvil es la app grabada en el simulador, con el viaje listo
  copiado en la cuenta demo.
- **Atribución**: no se debe. El origen de cada fondo está en `escenas.json` (`origen`) y en
  `piezas/48-horas/METRAJE.md`.

## Lo que cambia respecto del guion

- **El plano 6 (la audioguía)** lleva de fondo el Cour Carrée, la parada 1 del paseo: la misma foto que el plano 5, por el ala derecha. En Mixkit, la única toma de las Tullerías tiene la licencia restringida.
- **La frase de la audioguía** es la de la parada 1 tal como sale en la app: «En 1564, Catalina de Médici ordenó levantar un palacio fuera de las murallas medievales de París.»
- **El Louvre** (plano 5) se ve en el móvil desde la grabación del paseo, que abre el día 2 desde arriba. La del plan lo abre a media lista.

## Cómo se rehace

```bash
# los fondos: los originales de Mixkit y Commons, con el nombre que dice escenas.json, en una carpeta
FONDOS=<carpeta> python3 -I piezas/historias-animadas/48h/hacer.py 48h-paris fondos
# las tomas: las grabaciones de capturas/reel-48h.sh (artefacto «capturas» del flujo «Capturas iOS»)
METRAJE=<carpeta> python3 -I piezas/historias-animadas/48h/hacer.py 48h-paris tomas
python3 -I piezas/historias-animadas/48h/hacer.py 48h-paris html
bash piezas/construir.sh
bash piezas/historias-animadas/48h/variantes.sh 48h-paris
```
