from adultos import *
import sys
sc = limpia(); mundo('crema', .75); fondo('cielo', prof=3, ancho=30); area((-3, -4, 5), (0, 0, 1), 260, 2.0, (1, .95, .86)); area((4, -4, 2), (0, 0, 1), 60, 3)
a = Adulto(gafas=True, bufanda='menta'); a.pose(((-6, -4), (7, -5)), ((-6, 10), (-20, 6)), 0, 14, x=-1.05); m = Maleta().pose(-1.52, .05)
b = Adulto(piel='pielB', abrigo='verde', pantalon='tinta', bota='teja', pelo='gris', peinado='corto', barba='gris', alto=1.80, largo=.72, sombra='#0B5750'); b.pose(((-3, 0), (4, -3)), ((62, 78), (52, 92)), -2, 10, x=-.25)
c = Adulto(piel='pielB', abrigo='coral', pantalon='noche', bota='papel', pelo='tinta', peinado='rizo', mochila='verde', alto=1.66, largo=.76, sombra='#B94F39'); c.anda(.02).pose; c.r.location.x = .62
d = Adulto(piel='pielD', abrigo='noche', pantalon='kraft', bota='tinta', pelo='ladrillo', peinado='melena', bufanda='mostaza', alto=1.64, sombra='#052523'); d.anda(.27, movil=True); d.r.location.x = 1.42
cam = camara(50, 0); cam.location = (.0, -7, 1.0); cam.rotation_euler = (math.radians(90), 0, 0); cam.data.sensor_fit = 'HORIZONTAL'; cam.data.lens = 60
r = sc.render; r.resolution_x, r.resolution_y = 1500, 900; sc.cycles.samples = 12; r.image_settings.file_format = 'JPEG'; r.filepath = os.path.abspath('tmp/gente.jpg'); bpy.ops.render.render(write_still=True)
