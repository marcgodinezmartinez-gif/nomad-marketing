# Montserrat: la montaña hecha con otras montañas (muestra, 27-dic-2026)

El dueño, al ver Besalú: «dale otro estilo al video y cuenta otra cosa no crees?». Eran dos puentes seguidos con el mismo rotulador. **Enseñada una muestra de tres fotogramas; el vídeo entero espera a su sí.**

- **El estilo:** una maqueta de cartón cortada por curvas de nivel, con el relieve de verdad. La letra es la de la app (Instrument Serif), no la de rotulador.
- **La historia:** Montserrat está hecha con piedras de otras montañas, que ya no existen y estaban donde hoy está el mar. Se comprueba allí: la pared son cantos rodados.

```bash
/opt/v01/.venv/bin/python relieve.py                                  # el relieve, a baja/
/opt/v01/.venv/bin/python maqueta.py <hoy|antes> salida.png --alto 1920 --spp 12   # 80 s cada una, de dos en dos
```

## Las fuentes

| Dato | Fuente |
|---|---|
| Las montañas estaban donde hoy está el Mediterráneo | [El medi natural del Bages](https://elmedinaturaldelbages.cat/?iec_path=/hist-geologica/ehist-geologica.htm): «a mountain range of the Catalonian massif, a continental area that was located in the current Mediterranean sea» |
| El mar llegaba al Bages y Montserrat era un delta; de 42 a 37 millones de años | La misma: «a narrow sea spread to the area of Bages» |
| El mar se secó hace unos 35 millones de años | La misma |
| La roca es un conglomerado con piedras de esas montañas | [Wikipedia](https://en.wikipedia.org/wiki/Montserrat_(mountain)): «derived from the uplifting Catalan Coastal Ranges to the southeast of the basin» |
| Guijarros que se fueron cementando | [Wikipedia, en castellano](https://es.wikipedia.org/wiki/Montserrat_(monta%C3%B1a)) |

**Por comprobar antes del guion:** la altura del monasterio y desde dónde se toca la pared.

**Inventado, y hay que decirlo en el vídeo:** la forma de las montañas de antes. El relieve de hoy es real, exagerado en altura unas ocho veces.

**Créditos:** relieve de AWS Terrain Tiles (EU-DEM de Copernicus). Foto de Pexels 29570821; falta anotar su autor en `banco/fotos/creditos.json`.
