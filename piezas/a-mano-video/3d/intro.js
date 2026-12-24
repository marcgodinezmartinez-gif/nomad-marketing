// La entrada de la serie: la tapa de un libro de papel, «Historias contadas por Nomad», que se abre y deja ver el vídeo.
// BASE=<vídeo> node render.js intro 0:99 f-intro-<vídeo>. El vídeo corre ya por detrás desde el fotograma DESDE.
import { T, W, H, PI, clamp, pr, suave, sale, entra, mez, muelle, azar, cam, foco, luces, dispara, mira, tex, prepara, mat, matImg, forma, papel, caja, plano, letras, foto, lienzo, cosas, APP } from './mundo.js';
import { trazo } from './piezas.js';
import { TTFLoader } from 'three/addons/loaders/TTFLoader.js'; import { Font } from 'three/addons/loaders/FontLoader.js';
export const DESDE = 26, FIN = 39; const ABRE = .78, TARDA = .62, AN = 4.4, AL = 7.6, q = new URLSearchParams(location.search), base = q.get('b'), B0 = +q.get('b0') || 0;
let S, tapa; const E = {}, crema = '#fdf6e6', oro = '#e9b44c', teja = '#d9694a', azul = '#8cc4cf';
const lienzoDe = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; }, K = [lienzoDe(), lienzoDe(), lienzoDe()], X = K.map(c => c.getContext('2d', { willReadFrequently: true }));
const pon = (g, m, x, y, z = 0, r = 0) => { m.position.set(x, y, z); m.rotation.z = r; g.add(m); return m; };
/** Los sitios que asoman por abajo: templo, torre del reloj, cúpula, pirámide y puente. */
function sitios() {
  const G = [], nuevo = (x, z, d) => { const g = new T.Group(); g.d = d; g.position.set(x * .86, -2.84, z); tapa.add(g); G.push(g); return g; }; let g;
  g = nuevo(-1.18, .16, .02); pon(g, caja(1.25, .18, .16, mat(oro)), 0, 1.52); pon(g, caja(1.05, .30, .12, mat(oro)), 0, 1.30); for (const x of [-.38, .38]) pon(g, caja(.30, 1.3, .12, mat(oro)), x, .60);
  g = nuevo(.02, .10, .10); pon(g, caja(.62, 2.0, .12, mat(crema)), 0, 1.0); pon(g, papel(forma([[-.42, 0], [.42, 0], [0, .42]]), mat(teja), { g: .14 }), 0, 1.98); pon(g, papel(new T.Shape().absarc(0, 0, .21, 0, 2 * PI), mat('#fffdf7'), { g: .05 }), 0, 1.55, .09); pon(g, caja(.03, .16, .03, mat('#1c1a1a')), 0, 1.61, .15); pon(g, caja(.12, .03, .03, mat('#1c1a1a')), .05, 1.55, .15);
  g = nuevo(1.12, .14, .18); { const s = new T.Shape(); s.moveTo(-.68, 0); s.lineTo(-.68, .72); s.absarc(0, .72, .68, PI, 0, true); s.lineTo(.68, 0); pon(g, papel(s, mat(teja), { g: .12 }), 0, 0); } pon(g, caja(1.5, .12, .16, mat(crema)), 0, .74, .04); for (const x of [-.45, 0, .45]) pon(g, caja(.16, .62, .10, mat(crema)), x, .36, .08); pon(g, papel(new T.Shape().absarc(0, 0, .10, 0, 2 * PI), mat(crema), { g: .12 }), 0, 1.44, .02);
  g = nuevo(-.50, .30, .14); pon(g, papel(forma([[-.62, 0], [.62, 0], [0, .92]]), mat(azul), { g: .08 }), 0, 0); for (const k of [.3, .6]) pon(g, caja(1.24 * (1 - k) - .05, .022, .02, mat(crema)), 0, .92 * k, .06); for (const s of [-1, 1]) pon(g, caja(.022, .98, .02, mat(crema)), s * .155, .40, .06, s * .30);
  g = nuevo(.58, .34, .22); { const s = new T.Shape(); s.moveTo(-.80, 0); s.lineTo(-.80, .52); s.lineTo(.80, .52); s.lineTo(.80, 0); s.lineTo(.62, 0); s.absarc(.34, 0, .28, 0, PI, false); s.absarc(-.34, 0, .28, 0, PI, false); s.lineTo(-.80, 0); pon(g, papel(s, mat('#f0dfbd'), { g: .10 }), 0, 0); } return G;
}
export async function monta() {
  await prepara(); const serif = new Font(new TTFLoader().parse(await (await fetch('act/serif.ttf')).arrayBuffer())); S = new T.Scene(); S.background = new T.Color('#000'); luces(S, { sol: [-5, 8, 10], fuerza: 2.7, cielo: 1.3, lado: 9 });
  const eje = E.eje = new T.Group(); eje.position.x = -AN / 2; S.add(eje); tapa = new T.Group(); tapa.position.x = AN / 2; eje.add(tapa); pon(tapa, caja(AN, AL, .10, mat(APP.verde)), 0, 0, -.05); pon(tapa, plano(AN - .12, AL - .12, mat('#efe6d2')), 0, 0, -.102).rotation.y = PI;
  const marco = (w, h, y, c, a, z) => { for (const s of [-1, 1]) { pon(tapa, caja(w, a, .02, mat(c)), 0, y + s * h / 2, z); pon(tapa, caja(a, h, .02, mat(c)), s * w / 2, y, z); } }; marco(3.10, 5.72, 0, oro, .035, .012); marco(2.94, 5.56, 0, oro, .012, .012);
  E.h = letras('Historias', .62, crema, .10); pon(tapa, E.h, 0, .82, .02, .03); E.c = letras('contadas por', .37, crema, .07); pon(tapa, E.c, .02, .34, .02, .03); { const f = cosas.f; cosas.f = serif; E.n = letras('Nomad', .76, '#ffffff', .10); cosas.f = f; } pon(tapa, E.n, 0, -.50, .02);
  E.i = new T.Group(); { const r = .13, a = .37, s = new T.Shape(); s.moveTo(-a + r, -a); s.lineTo(a - r, -a); s.absarc(a - r, -a + r, r, -PI / 2, 0); s.lineTo(a, a - r); s.absarc(a - r, a - r, r, 0, PI / 2); s.lineTo(-a + r, a); s.absarc(-a + r, a - r, r, PI / 2, PI); s.lineTo(-a, -a + r); s.absarc(-a + r, -a + r, r, PI, PI * 1.5); E.i.add(papel(s, matImg(await tex('act/icono.png')), { g: .07, uv: (x, y) => [x / a / 2 + .5, y / a / 2 + .5] })); } pon(tapa, E.i, 0, 1.92, .03);
  E.t = trazo([[-.95, .66, .06], [-.3, .72, .06], [.4, .68, .06], [1.0, .76, .06]], oro, .026); tapa.add(E.t); E.s = sitios(); return FIN / 30;
}
const img = async f => { const i = new Image(); i.src = f; await i.decode(); return i; };
export async function cuadro(k) {
  const t = k / 30, u = suave((t - ABRE) / TARDA) * .35 + entra((t - ABRE) / TARDA, 1.7) * .65; E.eje.rotation.y = -u * 1.95; E.s.forEach(g => { g.scale.set(.80, .80 * Math.max(.001, Math.min(1.06, muelle(t + .24, g.d, .55))), 1); }); E.i.rotation.z = (1 - muelle(t + .06, 0, .6)) * -.5; E.i.scale.setScalar(.9 + .1 * muelle(t + .06, 0, .5)); E.t.dibuja(sale((t + .05) / .42)); const e = Math.sin(clamp(t / .5) * PI) * .03; E.h.scale.setScalar(1 + e);
  mira([mez(.35, -.05, sale(t / .9)), mez(-.25, .05, sale(t / .9)), mez(10.5, 9.7, suave(t / 1.0))], [0, 0, 0], mez(.012, 0, sale(t / .9))); foco.a = 0; lienzo.setTransform(1, 0, 0, 1, 0, 0);
  if (k < DESDE) { lienzo.drawImage(dispara(S, k), 0, 0); return [foto(), foto()]; }
  X[0].drawImage(dispara(S, k), 0, 0); S.overrideMaterial = new T.MeshBasicMaterial({ color: '#fff' }); X[1].drawImage(dispara(S, k), 0, 0); S.overrideMaterial = null;   // la tapa, y su hueco
  const a = X[0].getImageData(0, 0, W, H), m = X[1].getImageData(0, 0, W, H), f = await img(`f-${base}/${String(B0 + k - DESDE).padStart(4, '0')}.jpg`); for (let i = 0; i < a.data.length; i += 4) { const v = m.data[i] < 26 ? 0 : Math.min(255, m.data[i] * 1.3); m.data[i] = m.data[i + 1] = m.data[i + 2] = 0; m.data[i + 3] = v; }
  X[2].clearRect(0, 0, W, H); X[2].putImageData(m, 0, 0); lienzo.drawImage(f, 0, 0); lienzo.save(); lienzo.globalAlpha = .55 * (1 - pr(t, ABRE + TARDA * .75, ABRE + TARDA)); lienzo.filter = 'blur(38px)'; lienzo.drawImage(K[2], 46, 16); lienzo.restore();   // la sombra que echa
  const z = lienzo.getImageData(0, 0, W, H); for (let i = 0; i < a.data.length; i += 4) { const v = m.data[i + 3] / 255; if (v) for (let j = 0; j < 3; j++) z.data[i + j] = Math.min(255, a.data[i + j] * (v > .98 ? 1 : 1) + z.data[i + j] * (1 - v)); } lienzo.putImageData(z, 0, 0); return [foto(), foto()];
}
