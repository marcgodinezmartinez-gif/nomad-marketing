"""Pone los rótulos de guion.json sobre los tres fotogramas de la propuesta: tmp/e*.jpg -> tmp/r*.jpg y tmp/h.jpg"""
import sys, os, json; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ+'/../video-01'); import rotulos as R; from PIL import Image
G = json.load(open(AQ+'/guion.json')); o = Image.new('RGB', (1640, 960))
for k, t in ((1, 1.7), (2, 6.6), (3, 11.2)):
    i = Image.open(f'{AQ}/tmp/e{k}.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).convert('RGBA'); i = R.pinta(i, t, G).convert('RGB'); i.save(f'{AQ}/tmp/r{k}.jpg', quality=95); o.paste(i.resize((540, 960), Image.LANCZOS), ((k-1)*550, 0))
o.save(AQ+'/tmp/h.jpg', quality=93)
