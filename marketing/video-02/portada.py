"""La portada en alta: la explanada de París, con ella mirando la torre. -> ../out/video-02-portada.jpg  (la cuadrícula del perfil enseña de y=240 a y=1680)"""
import os, sys; from escenas import *; sys.argv = ['x']
if __name__ == '__main__':
    e = Paris(); sc = bpy.context.scene; r = sc.render; r.resolution_y, r.resolution_x = 1920, 1080; sc.cycles.samples = 40; sc.cycles.denoising_prefilter = 'ACCURATE'; e.pose(1.9); r.image_settings.file_format = 'PNG'; r.filepath = AQ+'/tmp/portada.png'; bpy.ops.render.render(write_still=True)
    import rotulos as R; from PIL import Image
    G = {'rotulos': [{'ini': 0, 'fin': 9, 'lineas': [dict(texto='Regalamos', y=350, tam=150, x=430, giro=-1.2), dict(texto='20 itinerarios', y=520, tam=150, x=590, giro=1.0, color='menta')]}, {'ini': 0, 'fin': 9, 'lineas': [dict(texto='Dinos adónde vas', y=655, tam=70, x=640, giro=-.6, fuente='sans', color='noche')]}]}
    R.pinta(Image.open(AQ+'/tmp/portada.png').convert('RGBA'), 5, G).convert('RGB').save(AQ+'/../out/video-02-portada.jpg', quality=96, subsampling=0)
