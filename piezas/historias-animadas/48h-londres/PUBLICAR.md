# Publicar «48 horas en Londres»

Reel orgánico de @app.nomad. **Lo sube el dueño**, desde la app de Instagram: es una publicación, no una
promoción, así que no paga la comisión de Apple.

- **El vídeo**: `nomad-48h-londres-reel-1080x1920.mp4` (unos 36 s, 1080×1920, **sin sonido**). La música se elige
  dentro de Instagram, de las de tendencia.
- **La portada**: el gancho, el fotograma con «48 horas en Londres.» (`nomad-48h-londres-portada-1080x1920.png`).
- **El pie y el enlace**: los de `piezas/48-horas/londres/GUION.md`, apartado 4. Las horas del pie coinciden con
  el plan grabado el 19-dic.
- **Etiqueta de IA**: no hace falta. No lleva voz, música ni imagen hechas con IA. Los fondos son de galerías
  públicas (Mixkit y Commons, CC0) y lo del móvil es la app grabada en el simulador, con el viaje listo
  copiado en la cuenta demo.
- **Atribución**: no se debe. El origen de cada fondo está en `escenas.json` (`origen`) y en
  `piezas/48-horas/METRAJE.md`.

## Lo que cambia respecto del guion

- **El plano 3 (Dishoom)** lleva de fondo la noria y el Támesis de día, no el restaurante. Es Londres a mediodía, como la terraza del plano 4 de París no es Le Procope. Commons, de donde iba a salir la mesa con platos, contestó 429 el 18 y el 19-dic.
- **El plano 6 (la audioguía)** lleva de fondo Trafalgar Square, la parada 1 del paseo (Mixkit 4459).
- **La frase de la audioguía** es la de la parada 1 tal como sale en la app: «A principios del siglo XIX, este espacio albergaba los establos reales.»

## Cómo se rehace

```bash
# los fondos: los originales de Mixkit y Commons, con el nombre que dice escenas.json, en una carpeta
FONDOS=<carpeta> python3 -I piezas/historias-animadas/48h/hacer.py 48h-londres fondos
# las tomas: las grabaciones de capturas/reel-48h.sh (artefacto «capturas» del flujo «Capturas iOS»)
METRAJE=<carpeta> python3 -I piezas/historias-animadas/48h/hacer.py 48h-londres tomas
python3 -I piezas/historias-animadas/48h/hacer.py 48h-londres html
bash piezas/construir.sh
bash piezas/historias-animadas/48h/variantes.sh 48h-londres
```
