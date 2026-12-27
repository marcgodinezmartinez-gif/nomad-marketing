"""La maqueta de Montserrat: cartón cortado por curvas de nivel, con el relieve de verdad (AWS Terrain Tiles).
    /opt/v01/.venv/bin/python maqueta.py <hoy|antes> salida.png [--alto 960] [--spp 32]"""
import sys, os, math, argparse, time
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{AQ}/../../../marketing/video-01')
import bpy, numpy as np
from papel import *
from scipy.ndimage import map_coordinates, gaussian_filter
from skimage.measure import find_contours, approximate_polygon
from PIL import Image, ImageDraw, ImageFont
DEM = os.environ.get('DEM', f'{AQ}/baja/cat.npy'); LA0, LO0, LA1, LO1, Z = 41.05, 1.25, 42.15, 2.60, 10
MLA, MLO = 41.605, 1.811; PASO, GR = 100, .085                  # cada cartón, 100 m; una unidad son 10 km en planta
def xy(la, lo): n = 2**Z*256; return (lo+180)/360*n, (1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def aplano(la, lo):                                             # x al nordeste, y tierra adentro; en decenas de km y con Montserrat en el 0
    e, n = (lo-MLO)*math.cos(math.radians(MLA))*11.132, (la-MLA)*11.132; r = math.sqrt(.5); return (e+n)*r, (n-e)*r
def campo(w=(-2.7, 2.7), h=(-6.0, 3.6), px=110):
    M = np.load(DEM); x0, y1 = xy(LA0, LO0); x1, y0 = xy(LA1, LO1); r = math.sqrt(.5)
    X, Y = np.meshgrid(np.linspace(*w, int((w[1]-w[0])*px)), np.linspace(*h, int((h[1]-h[0])*px))); e, n = (X-Y)*r, (X+Y)*r
    la, lo = MLA+n/11.132, MLO+e/11.132/math.cos(math.radians(MLA)); N = 2**Z*256
    c, f = (lo+180)/360*N-x0, (1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*N-y0
    return X, Y, gaussian_filter(map_coordinates(M, [f*(M.shape[0]-1)/M.shape[0], c*(M.shape[1]-1)/M.shape[1]], order=1, mode='nearest'), 2.0)
def carton(top, canto='#B98A55'):
    """Por encima, cartulina. Por el canto, cartón marrón con su raya."""
    k = ('carton', top, canto)
    if k in _m: return _m[k]
    m = mat(top, grano=.16).copy(); nt = m.node_tree; b = nt.nodes['Principled BSDF']; g = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['True Normal'], s.inputs[0])
    a = nt.nodes.new('ShaderNodeMath'); a.operation = 'GREATER_THAN'; a.inputs[1].default_value = .5; nt.links.new(s.outputs[2], a.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*lin(canto), 1); nt.links.new(a.outputs[0], mx.inputs[0]); nt.links.new(b.inputs['Base Color'].links[0].from_socket, mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color']); _m[k] = m; return m
_m = {}
def capa(X, Y, H, nivel, z, color, min_l=.34, g=GR):
    P = np.pad(H, 1, constant_values=-9999); cs = find_contours(P, nivel); px = X[0, 1]-X[0, 0]; cu = bpy.data.curves.new('capa', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = g/2*.96; cu.bevel_depth = .004; n = 0
    for c in cs:
        c = approximate_polygon(c, .16); q = np.c_[X[0, 0]+(c[:, 1]-1)*px, Y[0, 0]+(c[:, 0]-1)*px]
        if len(q) < 5 or np.abs(np.diff(q, axis=0)).sum() < min_l: continue
        s = cu.splines.new('POLY'); s.points.add(len(q)-2); s.points.foreach_set('co', np.c_[q[:-1], np.zeros((len(q)-1, 2))+[0, 1]].ravel()); s.use_cyclic_u = True; n += 1
    if not n: return None
    cu.materials.append(carton(color)); o = bpy.data.objects.new('capa', cu); bpy.context.collection.objects.link(o); o.location.z = z+g/2; return o
def agua(w, h, z, color='#1F7F86', zb=-.5):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (w[1]-w[0]-.004, h[1]-h[0]-.004, z-zb); o.location = ((w[0]+w[1])/2, (h[0]+h[1])/2, (z+zb)/2)
    m = bpy.data.materials.new('agua'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*lin(color), 1); b.inputs['Roughness'].default_value = .16; b.inputs['Specular IOR Level'].default_value = .6
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 5; n.inputs['Detail'].default_value = 3; tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector']); tc.object = None
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .12; bu.inputs['Distance'].default_value = .05; nt.links.new(n.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], b.inputs['Normal']); o.data.materials.append(m); return o
def bandera(txt, x, y, z, alto=.62, tam=150, col='#FFFDF9', tinta='#14120F', lado=1, esc=.0021):
    f = ImageFont.truetype(F_SANS_B, tam); w = int(f.getlength(txt))+110; h = int(tam*1.62); i = Image.new('RGB', (w, h), col); ImageDraw.Draw(i).text((w/2, h/2), txt, font=f, fill=tinta, anchor='mm'); p = f'/tmp/claude-0/b-{abs(hash(txt+col))}.png'; i.save(p)
    bpy.ops.mesh.primitive_cylinder_add(radius=.011, depth=alto, location=(x, y, z+alto/2)); bpy.context.object.data.materials.append(mat('#3A332A', brillo=.4))
    W, Hh = w*esc, h*esc; me = bpy.data.meshes.new('b'); v = [(0, 0, 0), (W*lado, 0, 0), (W*lado, 0, Hh), (0, 0, Hh)]; me.from_pydata(v if lado > 0 else [v[1], v[0], v[3], v[2]], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[k], 'uv', c) for k, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    me.materials.append(mat_foto(p)); o = bpy.data.objects.new('b', me); bpy.context.collection.objects.link(o); o.location = (x, y, z+alto-Hh); s = o.modifiers.new('g', 'SOLIDIFY'); s.thickness = .012; return o
TIERRA = ['#D9C79F', '#DECDA8', '#E3D4B2', '#E8DBBD', '#ECE1C8', '#F0E8D4', '#F4EEDF', '#F8F3E8']; TEJA = ['#C4684A', '#CB7355', '#D27F61', '#D98B6E', '#DF987C', '#E5A58B']
def color(l, pal): return pal[min(len(pal)-1, max(0, int(l/PASO/1.4)))]
def ruido(sh, s, sem): r = np.random.RandomState(sem); g = gaussian_filter(r.normal(0, 1, sh), s, mode='wrap'); return g/g.std()
def zona(X, Y): return ((X+.02)/.72)**2+((Y-.02)/.40)**2 < 1      # la montaña, para darle su color
def mesa():
    limpia(); mundo('#F3ECE0', .42); fondo('#E9E0CF', prof=9); area((-7.5, -1, 5.2), (0, -1.5, 0), 780, 1.6, (1, .93, .82)); area((8, -5, 7), (0, -1, 0), 210, 6, (.86, .94, 1))
def hoy(mar=0.):
    mesa(); w, h = (-2.7, 2.7), (-6.0, 3.6); X, Y, H = campo(w, h); mz = zona(X, Y); print('Montserrat', H[mz].max())
    for k, l in enumerate(range(0, 2300, PASO)):
        z = k*GR; T = np.where(mz & (H > 350), -9999, H) if l > 350 else H; capa(X, Y, T, max(l, 1), z, color(l, TIERRA))
        if l > 350: capa(X, Y, np.where(mz, H, -9999), l, z, color(l-250, TEJA))
    agua(w, h, .02+mar); return X, Y, H
def antes():
    """Hace unos 40 millones de años, más o menos: el mar, tierra adentro; las montañas, donde hoy está el Mediterráneo. Las formas son inventadas."""
    mesa(); w, h = (-2.7, 2.7), (-6.0, 3.6); X, Y, H = campo(w, h); sh = X.shape
    cresta = lambda q, a: np.clip(1-np.abs(ruido(sh, q, a))*.8, 0, 1)**1.6
    B = np.clip((-Y-1.75+.22*ruido(sh, 60, 5))/1.5, 0, 1)*np.clip((Y+6.5+.2*ruido(sh, 50, 9))/1.3, .12, 1); B = B*B*(3-2*B); M = 40+B*(180+1150*cresta(46, 3)*(.45+.55*cresta(20, 21))+520*cresta(24, 8)+130*ruido(sh, 9, 4))
    costa = -Y-.55+.16*ruido(sh, 40, 11); T = gaussian_filter(np.where(costa < 0, -200, np.maximum(M, 30)), 2.2); A = np.hypot(X/.80, (Y+.72)/.95)+.10*ruido(sh, 26, 2)
    for k, l in enumerate(range(0, 2300, PASO)): capa(X, Y, T, max(l, 1), k*GR, color(l, TIERRA) if l < 200 else color(l-150, TEJA))
    for k, q in enumerate((1.0, .74, .48)): capa(X, Y, gaussian_filter(q-A, 2), 0, (k+.5)*GR, TEJA[2+k])      # lo que traen los ríos, en la orilla
    agua(w, h, .05); return X, Y, T
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('que'); p.add_argument('sale'); p.add_argument('--alto', type=int, default=960); p.add_argument('--spp', type=int, default=32); a = p.parse_args(); t0 = time.time()
    X, Y, H = hoy() if a.que == 'hoy' else antes()
    def alt(x, y): return max(0, H[np.argmin(abs(Y[:, 0]-y)), np.argmin(abs(X[0]-x))])/PASO*GR
    bx, by = aplano(41.387, 2.170); print('Barcelona', round(bx, 2), round(by, 2))
    if a.que == 'hoy': bandera('Montserrat', 0, .02, 1.0, alto=.75, col='#0F766E', tinta='#FFFDF9'); bandera('Barcelona', bx, by, alt(bx, by), alto=.62, lado=-1)
    else: bandera('El mar', -1.35, 1.5, .05, alto=.7); bandera('Montserrat', -.10, -.62, .25, alto=.75, col='#0F766E', tinta='#FFFDF9', tam=130)
    c = camara(46, 1.6); c.location = (-1.5, -10.6, 5.4); apunta(c, (.05, -1.35, .35)); c.data.dof.focus_distance = (Vector((0, -.6, .6))-c.location).length
    sc = bpy.context.scene; r = sc.render; r.resolution_y = a.alto; r.resolution_x = round(a.alto*9/16/2)*2; sc.cycles.samples = a.spp; r.image_settings.file_format = 'PNG'; r.filepath = os.path.abspath(a.sale); bpy.ops.render.render(write_still=True); print('listo', round(time.time()-t0, 1), 's')
