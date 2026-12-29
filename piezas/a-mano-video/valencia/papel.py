"""El callejero del IGN, con más tinta: el suyo es muy pálido para una hoja de papel.  baja/mapa-ign.png -> baja/mapa.png"""
from PIL import Image
import numpy as np, os
p = os.path.dirname(os.path.abspath(__file__)) + '/baja/'; a = np.asarray(Image.open(p + 'mapa-ign.png').convert('RGB'), np.float32) / 255; m = a.mean(-1, keepdims=True)
a = np.clip(m + (a - m) * 2.7, 0, 1); a = np.clip(1 - (1 - a) * 1.6, 0, 1) ** 1.25 * np.array([1.0, .965, 1.06], np.float32); Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(p + 'mapa.png')
if not os.path.exists(p + 'negro.png'): Image.new('RGB', (393, 852)).save(p + 'negro.png')
