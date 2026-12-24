// El mundo de papel: luz, sombras, desenfoque, piezas con grosor y los rótulos que siguen a la voz.
import * as T from 'three';
import { TTFLoader } from 'three/addons/loaders/TTFLoader.js';
import { Font } from 'three/addons/loaders/FontLoader.js';
export { T };
const Q = new URLSearchParams(location.search); export const W = +Q.get('w') || 1080, H = +Q.get('h') || 1920, FPS = 30, PI = Math.PI;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const pr = (t, a, b) => clamp((t - a) / (b - a));
export const suave = x => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };
export const sale = (x, n = 3) => 1 - Math.pow(1 - clamp(x), n);
export const entra = (x, n = 3) => Math.pow(clamp(x), n);
export const mez = (a, b, u) => a + (b - a) * u;
export const muelle = (t, a, d = .6, re = 1) => { const x = (t - a) / d; return x <= 0 ? 0 : 1 - Math.exp(-5.4 * x) * Math.cos(9 * x * re); };   // llega, se pasa y se asienta
export function azar(s) { let x = s * 7919 + 13; return () => { x = (x * 16807) % 2147483647; return x / 2147483647; }; }

// ---------- la máquina de fotos
const gl = document.createElement('canvas'); gl.width = W; gl.height = H;
export const R = new T.WebGLRenderer({ canvas: gl, antialias: false, preserveDrawingBuffer: true });
R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.toneMapping = T.NoToneMapping;
const rt = new T.WebGLRenderTarget(W, H, { samples: 4, type: T.HalfFloatType, depthTexture: new T.DepthTexture(W, H, T.UnsignedIntType) });
export const cam = new T.PerspectiveCamera(34, W / H, .1, 200);
export const foco = { d: 10, a: .0 };   // distancia enfocada y cuánto se desenfoca lo demás
const post = new T.ShaderMaterial({
  depthTest: false, depthWrite: false,
  uniforms: { c: { value: rt.texture }, z: { value: rt.depthTexture }, n: { value: .1 }, f: { value: 200 }, d: { value: 10 }, a: { value: 0 }, k: { value: 0 }, gr: { value: .026 }, luz: { value: 1 }, vi: { value: +(Q.get('vi') ?? .62) } },
  vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader: `uniform sampler2D c,z;uniform float n,f,d,a,k,luz,gr,vi;varying vec2 v;const vec2 px=vec2(1./1080.,1./1920.);
  float prof(vec2 p){float q=texture2D(z,p).r;return n*f/(f-q*(f-n));}
  float coc(vec2 p){float q=prof(p);return clamp(abs(q-d)/q*a,0.,15.);}
  float rnd(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
  vec3 toma(vec2 p){vec3 q=texture2D(c,p).rgb;if(q.r>=0.&&q.r<9.&&q.g>=0.&&q.g<9.&&q.b>=0.&&q.b<9.)return q;q=texture2D(c,p+vec2(0.,4.)*px).rgb;return (q.r>=0.&&q.r<9.)?q:texture2D(c,p-vec2(5.,5.)*px).rgb;}
  void main(){float C=coc(v);vec3 s=toma(v);float w=1.;
   if(a>.01){float g=rnd(v+k*.01)*6.283;for(int i=1;i<26;i++){float r=sqrt(float(i)/26.)*15.,t=float(i)*2.39996+g;vec2 p=v+vec2(cos(t),sin(t))*r*px;float q=coc(p);float m=smoothstep(r-1.5,r+1.5,min(q,max(C,q*.55)+.0));s+=toma(p)*m;w+=m;}}
   vec3 o=s/w*luz;o=o*(1.+o*.10)/(1.+o*.18);o=pow(clamp(o,0.,1.),vec3(1./2.2));o=mix(o,o*o*(3.-2.*o),.30);
   vec2 q=(v-vec2(.5,.52))*vec2(.82,1.);o*=1.-vi*dot(q,q)*1.15;o+=(rnd(v*vec2(1.3,1.7)+fract(k*.137))-.5)*gr;gl_FragColor=vec4(o,1.);}`
});
const pe = new T.Scene(); pe.add(new T.Mesh(new T.PlaneGeometry(2, 2), post)); const pc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1);
export function luces(e, { sol = [-6, 11, 9], fuerza = 2.7, cielo = 1.25, color = '#fff1dc', lado = 12, tierra = '#c9b9a0' } = {}) {
  const s = new T.DirectionalLight(color, fuerza); s.position.set(...sol); s.castShadow = true; s.shadow.mapSize.set(2048, 2048); s.shadow.radius = 5; s.shadow.bias = -.0004; s.shadow.normalBias = .025;
  Object.assign(s.shadow.camera, { left: -lado, right: lado, top: lado, bottom: -lado, near: .5, far: 60 }); e.add(s, s.target); const h = new T.HemisphereLight('#ffffff', tierra, cielo); e.add(h);
  s.sigue = p => { s.target.position.copy(p); s.position.set(p.x + sol[0], p.y + sol[1], p.z + sol[2]); }; return s;
}
export function dispara(escena, k, luz = 1) { cam.updateMatrixWorld(); R.setRenderTarget(rt); R.render(escena, cam); R.setRenderTarget(null); const u = post.uniforms; u.d.value = foco.d; u.a.value = foco.a; u.k.value = k; u.luz.value = luz; R.render(pe, pc); return gl; }
/** Una foto fija para portadas: al doble de tamaño, sin desenfoque ni grano, y con las texturas grandes que haya en act/xl-*.jpg. */
export async function fija(escena, nombres, K = 2) {
  const G = Object.fromEntries(await Promise.all(nombres.map(async n => [n, await tex(`act/xl-${n}.jpg`)]))); escena.traverse(m => [m.material].flat().forEach(q => { const n = q?.map?.image?.src?.split('/').pop().replace('.jpg', ''); if (G[n]) q.map = G[n]; }));
  R.setSize(W * K, H * K, false); rt.setSize(W * K, H * K); foco.a = 0; post.uniforms.gr.value = .006; dispara(escena, 0); return gl.toDataURL('image/jpeg', .97);
}
export function mira(p, a, giro = 0, fov = 34) { cam.fov = fov; cam.position.set(...p); cam.up.set(Math.sin(giro), Math.cos(giro), 0); cam.lookAt(...a); cam.updateProjectionMatrix(); foco.d = Math.hypot(p[0] - a[0], p[1] - a[1], p[2] - a[2]); }
export const pulso = (t, a, s) => a * (Math.sin(t * 1.3 + s) + .5 * Math.sin(t * 2.3 + s * 2));   // el temblor de quien lleva la cámara
export function recorrido(P, t, o = 0) {   // P: [segundo, [cámara], [a dónde mira], giro, fov]; suave entre una y otra
  let i = 0; while (i < P.length - 1 && t >= P[i + 1][0]) i++; const A = P[i], B = P[Math.min(i + 1, P.length - 1)], u = A === B ? 0 : (B[5] || suave)(pr(t, A[0], B[0])), m = (x, y) => x.map((q, j) => mez(q, y[j], u)); const mv = (s, a) => pulso(t + o, a, s);
  const p = m(A[1], B[1]), a = m(A[2], B[2]), d = Math.hypot(p[0] - a[0], p[1] - a[1], p[2] - a[2]) * .0026; mira([p[0] + mv(1, d), p[1] + mv(2, d), p[2]], a, mez(A[3] || 0, B[3] || 0, u) + mv(3, .0016), mez(A[4] || 34, B[4] || 34, u));
}
// ---------- papel
const L = new T.TextureLoader(), J = f => fetch(f).then(r => r.json());
export const tex = async (f, { color = true, rep } = {}) => { const x = await L.loadAsync(f); if (color) x.colorSpace = T.SRGBColorSpace; x.anisotropy = 8; if (rep) { x.wrapS = x.wrapT = T.RepeatWrapping; x.repeat.set(rep, rep); } return x; };
export const cosas = {};
export async function prepara() {
  cosas.papel = await tex('act/papel.jpg', { rep: .22 }); cosas.carton = await tex('act/carton.jpg', { rep: .16 }); cosas.bulto = await tex('act/papel.jpg', { rep: .22, color: false }); cosas.bimg = await tex('act/papel.jpg', { rep: 2.2, color: false });
  cosas.J = await J('act/piezas.json'); cosas.f = new Font(new TTFLoader().parse(await (await fetch('act/caveat.ttf')).arrayBuffer())); const ff = new FontFace('Mano', 'url(act/caveat.ttf)'); await ff.load(); document.fonts.add(ff);
  for (const [n, f, w] of [['AppSans', 'sans-500', 500], ['AppSans', 'sans-700', 700], ['AppSerif', 'serif', 400]]) { const q = new FontFace(n, `url(act/${f}.ttf)`, { weight: String(w) }); await q.load(); document.fonts.add(q); }
}
export const mat = (color = '#fff', o = {}) => new T.MeshStandardMaterial({ color, map: o.carton ? cosas.carton : cosas.papel, bumpMap: cosas.bulto, bumpScale: 1.1, roughness: .95, metalness: 0, ...o.m });
export const matImg = (map, o = {}) => new T.MeshStandardMaterial({ map, bumpMap: cosas.bimg, bumpScale: .7, roughness: .92, ...o });
const sombra = m => { m.castShadow = m.receiveShadow = true; return m; };
export const forma = P => new T.Shape(P.map(p => new T.Vector2(p[0], p[1])));
/** Papel recortado con su grosor. `uv` lleva la imagen a la cara; sin ella, la fibra del papel a escala. */
export function papel(s, m, { g = .03, uv, lado } = {}) {
  const G = new T.ExtrudeGeometry(s, { depth: g, bevelEnabled: false, curveSegments: 8 }), p = G.attributes.position, u = G.attributes.uv; for (let i = 0; i < p.count; i++) { const q = uv ? uv(p.getX(i), p.getY(i)) : [p.getX(i), p.getY(i)]; u.setXY(i, q[0], q[1]); } G.translate(0, 0, -g / 2); G.computeVertexNormals();
  return sombra(new T.Mesh(G, [m, lado || mat('#f4efe4')]));
}
/** Un recorte de foto: alto en el mundo, apoyado en su base. */
export async function recorte(n, alto, o = {}) { const q = cosas.J[n], e = alto / q.h, t = await tex(`act/${n}.jpg`); return papel(forma(q.p.map(([x, y]) => [(x - q.w / 2) * e, y * e])), matImg(t), { g: o.g || .04, uv: (x, y) => [x / e / q.w + .5, y / e / q.h] }); }
export const caja = (w, h, d, m) => sombra(new T.Mesh(new T.BoxGeometry(w, h, d), m));
export const plano = (w, h, m) => { const x = new T.Mesh(new T.PlaneGeometry(w, h), m); x.receiveShadow = true; const u = x.geometry.attributes.uv; if (!m.map || m.map === cosas.papel || m.map === cosas.carton) for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * w, u.getY(i) * h); return x; };
/** Un letrero: lienzo con lo que haga falta, sobre papel. */
export function cartel(w, h, pinta, { g = .03, S = 200, fondo = '#fbf8f0' } = {}) {
  const c = document.createElement('canvas'); c.width = w * S; c.height = h * S; const x = c.getContext('2d'), t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; const re = f => { x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = fondo; x.fillRect(0, 0, c.width, c.height); x.scale(S, S); (f || pinta)(x, w, h); t.needsUpdate = true; }; re();
  const r = azar(Math.round(w * 97 + h * 31)), j = () => (r() - .5) * .035, m = papel(forma([[-w / 2 + j(), -h / 2 + j()], [0, -h / 2 + j()], [w / 2 + j(), -h / 2 + j()], [w / 2 + j(), h / 2 + j()], [0, h / 2 + j()], [-w / 2 + j(), h / 2 + j()]]), matImg(t), { g, uv: (a, b) => [a / w + .5, b / h + .5] }); m.pinta = re; return m;
}
export const escribe = (s, tam, color = '#1c1a1a', dy = 0) => (x, w, h) => { x.font = `700 ${tam}px Mano`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = color; const l = s.split('\n'); l.forEach((q, i) => x.fillText(q, w / 2, h / 2 + dy + (i - (l.length - 1) / 2) * tam * .86)); };
/** Letras con cuerpo, cada una suelta para poder moverla. */
export function letras(s, tam, color, g = .12) {
  const G = new T.Group(), m = mat(color), l = mat('#fbf7ee'); let x = 0; const e = tam / cosas.f.data.resolution; G.l = [];
  for (const c of s) { const q = cosas.f.data.glyphs[c]; if (c !== ' ' && q) { const S = cosas.f.generateShapes(c, tam), b = papel(S, m, { g, lado: l }); b.position.x = x; b.casa = x; G.add(b); G.l.push(b); } x += (q ? q.ha : 400) * e; } G.children.forEach(b => { b.casa -= x / 2; b.position.x = b.casa; }); G.ancho = x; return G;
}
// ---------- los rótulos
const fin = document.createElement('canvas'); fin.width = W; fin.height = H; const F = fin.getContext('2d'); let trozos = [];
export function rotulos(g) {
  trozos = []; for (const v of g.voz) {
    const rojo = [...v.rojo], O = [[]]; v.w.forEach((p, i) => { const j = rojo.indexOf(p[0]); if (j >= 0) rojo.splice(j, 1); O.at(-1).push([...p, j >= 0]); if (/[.?…:;»]$/.test(p[0]) && i < v.w.length - 1) O.push([]); });   // una idea por tira
    for (const o of O) {   // cada tira cabe de un vistazo y corta donde se respira: tras una coma, nunca tras un artículo
      const L = o.map(p => p[0].length + 1), l = L.reduce((a, b) => a + b, 0), n0 = Math.ceil(l / 28), flojo = /^(un|una|el|la|los|las|de|del|a|al|en|y|lo|se|te|que|por|este|esta|su|desde|con|es|iba|casi)$/i; let me = 1e9, mj = null;
      for (const n of [n0, n0 + 1]) { if (n > o.length) continue; const va = (i, k, q, c) => { if (k === 1) { const s = L.slice(i).reduce((a, b) => a + b, 0), z = c + (s - l / n) ** 2 + (s > 30 ? 900 : 0); if (z < me) { me = z; mj = q; } return; } for (let j = i + 1, s = 0; j <= o.length - k + 1; j++) { s += L[j - 1]; const w = o[j - 1][0]; va(j, k - 1, [...q, j], c + (s - l / n) ** 2 + (s > 30 ? 900 : 0) + (flojo.test(w) ? 170 : 0) - (/,$/.test(w) ? 70 : 0)); } };
      va(0, n, [], (n - n0) * 130); } [...mj, o.length].reduce((a, b) => { trozos.push({ id: v.id, w: o.slice(a, b) }); return b; }, 0);
    }
  }
  trozos.forEach((z, i) => { z.a = z.w[0][1] - .05; const s = trozos[i + 1]; z.b = Math.min(s ? s.w[0][1] - .05 : 1e9, z.w.at(-1)[2] + .75); });
}
export function subtitula(t, { y = 1392, tam = 104, fuera = [], sem = 3 } = {}) {
  const z = trozos.find(q => t >= q.a && t < q.b); if (!z || fuera.includes(z.id)) return; const x = F; x.font = `700 ${tam}px Mano`; const esp = tam * .23; let L = [[]], an = [0];
  const tot = z.w.reduce((s, p) => s + x.measureText(p[0]).width + esp, -esp), tope = tot > 900 ? Math.max(tot / 2 + 130, 520) : 940; for (const p of z.w) { const m = x.measureText(p[0]).width; if (an.at(-1) + m > tope && L.at(-1).length) { L.push([]); an.push(0); } L.at(-1).push([p, m]); an[an.length - 1] += m + esp; }
  const lh = tam * .92, w = Math.max(...an) - esp + 96, h = L.length * lh + 58, i = trozos.indexOf(z), e = mez(.72, 1, muelle(t, z.a, .34)), r = azar(i + sem), g = (r() - .5) * .045; x.save(); x.translate(W / 2, y); x.rotate(g + (1 - e) * .15); x.scale(e, e);
  x.shadowColor = 'rgba(20,12,4,.42)'; x.shadowBlur = 22; x.shadowOffsetY = 11; x.fillStyle = '#fcf9f1'; x.beginPath(); const n = 16; for (let q = 0; q <= n; q++) x.lineTo(-w / 2 + w * q / n, -h / 2 + (r() - .5) * 7); for (let q = 0; q <= n; q++) x.lineTo(w / 2 - w * q / n, h / 2 + (r() - .5) * 9); x.closePath(); x.fill(); x.shadowColor = 'transparent';
  x.textBaseline = 'middle'; L.forEach((l, j) => { let px = -(an[j] - esp) / 2; for (const [p, m] of l) { const s = muelle(t, p[1] - .04, .26); if (s > 0) { x.save(); x.translate(px + m / 2, (j - (L.length - 1) / 2) * lh + 2); x.scale(mez(.5, 1, s), mez(.5, 1, s)); x.globalAlpha = clamp((t - p[1] + .05) / .06); x.fillStyle = p[3] ? '#cf3328' : '#1b1919'; x.fillText(p[0], -m / 2, 0); x.restore(); } px += m + esp; } }); x.restore();
}
export const lienzo = F; export const tiras = () => trozos;
export function revela(c) { F.setTransform(1, 0, 0, 1, 0, 0); F.globalAlpha = 1; F.drawImage(c, 0, 0); }
// ---------- lo que es de Nomad va como en Nomad: sus colores, sus letras y su pantalla
export const APP = { verde: '#0F766E', hecho: '#6E675C', andado: '#9CA3AF', papel: '#FFFDF9', tinta: '#14120F' };
/** La cabeza de un pin del mapa de la app: disco del color, aro blanco y número en Instrument Sans. */
export function cabeza(n, c) { const z = document.createElement('canvas'); z.width = z.height = 256; const x = z.getContext('2d'); x.fillStyle = APP.papel; x.fillRect(0, 0, 256, 256); x.fillStyle = c; x.beginPath(); x.arc(128, 128, 101, 0, 7); x.fill(); x.font = '700 142px AppSans'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = APP.papel; x.fillText(n, 128, 137); const t = new T.CanvasTexture(z); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; }
let cie; const img = async f => { const i = new Image(); i.src = 'act/' + f; await i.decode(); return i; };
export async function preparaCierre(v) { const [a, b, c] = await Promise.all([img(`foto-${v}.jpg`), img(`capa-${v}.png`), img('icono.png')]); cie = { foto: a, capa: b, icono: c }; }
/** El final: sube la portada de la app, tal como se ve al abrirla, y encima su nombre. */
export function cierre(t, a) {
  const u = 1 - Math.pow(1 - clamp((t - a) / .6), 5); if (u <= 0) return; const x = F, y = H * (1 - u), r = 110 * (1 - clamp((u - .9) / .1)), z = 1 + .075 * Math.pow(1 - clamp((t - a) / 2.8), 2); x.save(); x.fillStyle = `rgba(20,18,15,${.42 * u})`; x.fillRect(0, 0, W, H); x.translate(0, y);
  x.beginPath(); x.roundRect(0, 0, W, H + 200, [r, r, 0, 0]); x.clip(); x.fillStyle = APP.tinta; x.fillRect(0, 0, W, H + 200); x.drawImage(cie.foto, W / 2 - W * z / 2, H / 2 - H * z / 2, W * z, cie.foto.height * z); x.globalAlpha = suave((t - a - .28) / .4); x.drawImage(cie.capa, 0, 0); x.globalAlpha = 1; x.restore();
  const s = 1 - Math.pow(1 - clamp((t - a - .62) / .42), 4); if (s <= 0) return; x.save(); x.globalAlpha = clamp(s * 1.6); x.translate(W / 2, 640 + (1 - s) * 46); x.scale(.95 + .05 * s, .95 + .05 * s); x.shadowColor = 'rgba(0,0,0,.34)'; x.shadowBlur = 44; x.shadowOffsetY = 18; x.fillStyle = APP.papel; x.beginPath(); x.roundRect(-352, -118, 704, 236, 60); x.fill(); x.shadowColor = 'transparent';
  x.save(); x.beginPath(); x.roundRect(-316, -80, 160, 160, 37); x.clip(); x.fillStyle = '#E8E1D6'; x.fillRect(-316, -80, 160, 160); x.drawImage(cie.icono, -316, -80, 160, 160); x.restore(); x.textBaseline = 'alphabetic'; x.textAlign = 'left'; x.fillStyle = APP.tinta; x.font = '400 128px AppSerif'; x.fillText('Nomad', -118, 18); x.fillStyle = APP.hecho; x.font = '500 45px AppSans'; x.fillText('guía de viajes', -114, 76); x.restore();
}
export const finDeVoz = g => { const v = g.voz.at(-1); return v.a + v.fin - v.ini; };
export const foto = () => fin.toDataURL('image/jpeg', .94);
export const lee = J;
/** Varias exposiciones en un mismo fotograma: el barrido de una cámara de verdad. */
export function expone(n, f) { F.setTransform(1, 0, 0, 1, 0, 0); for (let i = 0; i < n; i++) { F.globalAlpha = 1 / (i + 1); F.drawImage(f(i / n), 0, 0); } F.globalAlpha = 1; }
