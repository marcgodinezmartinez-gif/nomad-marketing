"""Los papeles de la torre: listas, planos, billetes, calendario... Dibujados por código."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math, os
from papel import F_SERIF, F_SERIF_I, F_SANS, F_SANS_B, AQUI
D = os.path.join(AQUI, 'tmp', 'hojas'); T='#14120F'; V='#0F766E'; M='#5EEAD4'; R='#E0644B'; G='#B9AF9F'
def f(p, s): return ImageFont.truetype(p, s)
def hoja(c='#FFFDF9', w=512, h=704): i = Image.new('RGB', (w, h), c); return i, ImageDraw.Draw(i)
def garabato(d, x, y, w, r, c=G, g=7):
    p = [(x+k*w/14, y+r.uniform(-4, 4)) for k in range(15)]; d.line(p, fill=c, width=g, joint='curve')
def todas():
    os.makedirs(D, exist_ok=True); r = random.Random(4); out = []
    def g(i, n):   # los planos se ven muy de cerca: más tamaño y sin dientes
        p = f'{D}/{n}.png'; i = i.resize((i.size[0]*4, i.size[1]*4), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2.6)) if n.startswith('plano') else i; i.save(p); out.append(p)
    for k, tit in enumerate(('Día 1', 'Día 2', 'Pendiente')):
        i, d = hoja(('#FFFDF9', '#FBEFC9', '#DFF5EF')[k]); d.text((44, 34), tit, font=f(F_SERIF, 92), fill=T)
        for j in range(8):
            y = 176+j*62; d.rounded_rectangle((46, y-18, 82, y+18), 8, outline=T, width=5)
            if r.random() < .3: d.line((52, y, 62, y+11, 80, y-16), fill=R, width=8)
            garabato(d, 108, y, r.randint(170, 340), r)
        g(i, f'lista{k}')
    for k in range(2):
        i, d = hoja('#EFE4CF' if k else '#DCEDE6')
        for j in range(26):
            x, y = r.randint(-60, 512), r.randint(-60, 704); d.rounded_rectangle((x, y, x+r.randint(50, 130), y+r.randint(40, 120)), 8, fill=r.choice(('#FFFDF9', '#E3D4B4', '#CFE3D8')))
        d.line([(k2*60-30, 380+70*math.sin(k2*.8+k)) for k2 in range(11)], fill='#8CCFC4', width=54, joint='curve')
        d.line([(80, 610), (140, 480), (260, 430), (300, 250), (430, 120)], fill=V, width=14, joint='curve')
        for x, y in ((80, 610), (260, 430), (430, 120)): d.ellipse((x-22, y-22, x+22, y+22), fill=R, outline='#FFFDF9', width=6)
        g(i, f'plano{k}')
    i, d = hoja('#FFFDF9'); d.rectangle((0, 0, 512, 170), fill=V); d.text((40, 36), 'Billete', font=f(F_SERIF, 96), fill='#FFFDF9')
    for j, t in enumerate(('Asiento 14 C', 'Puerta 7', '06:40')): d.text((44, 214+j*84), t, font=f(F_SANS, 52), fill=T)
    x = 44
    while x < 460: w = r.choice((4, 7, 12)); d.rectangle((x, 520, x+w, 650), fill=T); x += w+r.choice((5, 8))
    g(i, 'billete')
    i, d = hoja('#FFFDF9'); d.rectangle((0, 0, 512, 130), fill=R); d.text((40, 16), 'Enero', font=f(F_SERIF, 88), fill='#FFFDF9')
    for j in range(31):
        x, y = 36+(j+4) % 7*64, 170+((j+4)//7)*84
        if j in (14, 15, 16): d.ellipse((x-12, y-10, x+50, y+52), fill=M)
        d.text((x, y), str(j+1), font=f(F_SANS, 34), fill=T)
    g(i, 'calendario')
    i, d = hoja('#F6D573', 512, 512); d.text((40, 60), '¿Quién\npaga\nel hotel?', font=f(F_SERIF_I, 112), fill=T, spacing=0); g(i, 'nota')
    i, d = hoja('#0F766E'); d.text((44, 60), 'Guía\nde viaje', font=f(F_SERIF, 118), fill='#FFFDF9', spacing=0); d.ellipse((150, 380, 362, 592), fill=M); d.rectangle((248, 470, 264, 640), fill='#FFFDF9'); g(i, 'libro')
    i, d = hoja('#E0644B'); d.text((44, 60), 'Mapas', font=f(F_SERIF, 118), fill='#FFFDF9'); d.line([(40, 640), (180, 420), (300, 520), (480, 300)], fill='#FFFDF9', width=16, joint='curve'); g(i, 'libro2')
    return out
if __name__ == '__main__': print(len(todas()))
