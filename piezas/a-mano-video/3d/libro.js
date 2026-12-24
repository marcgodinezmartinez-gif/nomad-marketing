// La web: un libro desplegable abierto sobre la mesa. A la izquierda, los días escritos; a la derecha, la ciudad que se levanta.
// MAS='&w=1920&h=1080&vi=.35' node render.js libro 0:9 f-libro-ancho ; sin MAS, la vertical del móvil.
import { T, W, H, PI, clamp, pr, suave, sale, mez, muelle, azar, luces, dispara, mira, prepara, mat, forma, papel, caja, plano, letras, foto, lienzo, foco, APP } from './mundo.js';
import { trazo, paseante } from './piezas.js';
const crema = '#fdf6e6', oro = '#e9b44c', teja = '#d9694a', azul = '#8cc4cf', hierro = '#8a5a44', PW = 3.05, PD = 4.5, ancho = W > H; let S; const E = { sube: [] };
const pon = (g, m, x, y, z = 0, r = 0) => { m.position.set(x, y, z); m.rotation.z = r; g.add(m); return m; };
const nuevo = (x, z, d, e = 1, r = 0) => { const g = new T.Group(); g.d = d; g.e = e; g.position.set(x, .165, z); g.rotation.y = r; S.add(g); E.sube.push(g); return g; };
function ciudad() {
  let g = nuevo(1.55, -1.62, .10, 1.08); { const s = new T.Shape(); s.moveTo(-.92, 0); s.quadraticCurveTo(-.28, .95, -.07, 3.0); s.lineTo(.07, 3.0); s.quadraticCurveTo(.28, .95, .92, 0); s.lineTo(.52, 0); s.quadraticCurveTo(0, .95, -.52, 0); pon(g, papel(s, mat(hierro), { g: .10 }), 0, 0); } for (const [y, w] of [[.92, .92], [1.72, .56]]) pon(g, caja(w, .11, .18, mat('#a87055')), 0, y); pon(g, caja(.035, .36, .035, mat(hierro)), 0, 3.12);
  g = nuevo(2.52, -1.15, .22, .96); { const s = new T.Shape(); s.moveTo(-.56, 0); s.lineTo(-.56, .72); s.absarc(0, .72, .56, PI, 0, true); s.lineTo(.56, 0); pon(g, papel(s, mat(teja), { g: .12 }), 0, 0); } pon(g, caja(1.24, .11, .16, mat(crema)), 0, .74, .04); for (const x of [-.36, 0, .36]) pon(g, caja(.14, .62, .10, mat(crema)), x, .36, .08); pon(g, papel(new T.Shape().absarc(0, 0, .09, 0, 2 * PI), mat(crema), { g: .12 }), 0, 1.34, .02);
  g = nuevo(.62, -1.02, .16, .92); pon(g, caja(.54, 1.75, .14, mat(crema)), 0, .87); pon(g, papel(forma([[-.37, 0], [.37, 0], [0, .40]]), mat(teja), { g: .16 }), 0, 1.74); pon(g, papel(new T.Shape().absarc(0, 0, .18, 0, 2 * PI), mat('#fffdf7'), { g: .05 }), 0, 1.36, .10); pon(g, caja(.028, .14, .03, mat('#1c1a1a')), 0, 1.41, .15); pon(g, caja(.11, .028, .03, mat('#1c1a1a')), .045, 1.36, .15);
  g = nuevo(2.35, -.12, .34, .86); pon(g, caja(1.10, .15, .16, mat(oro)), 0, 1.16); pon(g, caja(.94, .22, .12, mat(oro)), 0, 1.0); for (const x of [-.33, .33]) pon(g, caja(.26, .95, .12, mat(oro)), x, .47);
  g = nuevo(1.38, -.10, .30, .95); pon(g, papel(forma([[-.54, 0], [.54, 0], [0, .80]]), mat(azul), { g: .08 }), 0, 0); for (const k of [.3, .6]) pon(g, caja(1.08 * (1 - k) - .05, .02, .02, mat(crema)), 0, .80 * k, .06); for (const s of [-1, 1]) pon(g, caja(.02, .84, .02, mat(crema)), s * .135, .35, .06, s * .30);
  g = nuevo(1.62, 1.15, .42, .92); { const s = new T.Shape(); s.moveTo(-1.2, 0); s.lineTo(-1.2, .46); s.lineTo(1.2, .46); s.lineTo(1.2, 0); s.lineTo(1.02, 0); for (const c of [.72, 0, -.72]) s.absarc(c, 0, .27, 0, PI, false); s.lineTo(-1.2, 0); pon(g, papel(s, mat('#f0dfbd'), { g: .12 }), 0, 0); } pon(g, caja(2.5, .06, .18, mat(crema)), 0, .48);
  const R = azar(5); for (const [x, z] of [[.42, -.05], [2.86, .52], [.55, .55], [2.05, .45], [.95, -1.75], [2.75, -1.95]]) { const a = nuevo(x, z, .30 + R() * .3, .8 + R() * .3); for (const q of [0, PI / 2]) { const c = papel(forma([[-.20, 0], [.20, 0], [0, .62]]), mat('#5f9a72'), { g: .04 }); c.position.y = .10; c.rotation.y = q; a.add(c); } pon(a, caja(.05, .14, .05, mat('#7a5636')), 0, .06); }
}
function hoja() {   // la página de la izquierda, escrita a mano
  const c = document.createElement('canvas'); c.width = 1220; c.height = 1800; const x = c.getContext('2d'); x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 1220, 1800); x.strokeStyle = '#d9cfba'; x.lineWidth = 3; for (let y = 470; y < 1700; y += 118) { x.beginPath(); x.moveTo(110, y); x.lineTo(1110, y); x.stroke(); } x.fillStyle = '#cf3328'; x.font = '700 250px Mano'; x.fillText('Viernes', 100, 290); x.font = '700 142px Mano';
  [['9:30', 'Louvre'], ['13:00', 'comida'], ['15:00', 'Tullerías'], ['16:15', 'Orangerie'], ['20:30', 'cena']].forEach(([h, q], i) => { const y = 575 + i * 236; x.fillStyle = '#0F766E'; x.fillText(h, 100, y); x.fillStyle = '#26211c'; x.fillText(q, 470, y); }); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t;
}
export async function monta() {
  await prepara(); S = new T.Scene(); S.background = new T.Color('#0b4f49'); luces(S, { sol: [-6, 10, 5], fuerza: 2.9, cielo: 1.15, lado: 9, tierra: '#5d7f76' });
  const mesa = plano(240, 240, mat('#0F6B63')); mesa.rotation.x = -PI / 2; mesa.position.y = -.12; mesa.receiveShadow = true; S.add(mesa);
  const tapa = caja(PW * 2 + .34, .07, PD + .30, mat('#b9472f')); tapa.position.y = -.06; S.add(tapa);
  E.p = [-1, 1].map(s => { const g = new T.Group(); g.position.y = .02; for (let i = 0; i < 5; i++) { const m = caja(PW - i * .03, .028, PD - i * .015, mat(i % 2 ? '#efe4cd' : '#fffaf0')); m.position.set(s * (PW - i * .03) / 2, i * .032, 0); g.add(m); } S.add(g); return g; });
  const h = plano(PW - .16, PD - .10, new T.MeshStandardMaterial({ map: hoja(), roughness: .95 })); h.rotation.x = -PI / 2; h.position.set(-PW / 2, .172, 0); h.receiveShadow = true; S.add(h);
  const rio = papel((() => { const s = new T.Shape(); s.moveTo(.06, .78); s.bezierCurveTo(1.0, .62, 1.9, 1.05, PW - .1, .80); s.lineTo(PW - .1, 1.62); s.bezierCurveTo(2.0, 1.75, 1.1, 1.35, .06, 1.62); return s; })(), mat('#7fbccb'), { g: .02 }); rio.rotation.x = PI / 2; rio.position.y = .175; S.add(rio);
  E.t = trazo([[.35, .215, 2.0], [.75, .215, 1.75], [.55, .215, .70], [1.05, .215, .32], [1.95, .215, .22], [2.80, .215, .05], [2.70, .215, -.70], [1.75, .215, -.78], [1.05, .215, -.60]], '#cf3328', .028); S.add(E.t);
  ciudad(); E.n = [[.62, .62, 'a'], [2.02, .24, 'b'], [2.72, -.62, 'c']].map(([x, z], i) => { const g = nuevo(x, z, .62 + i * .16, 1); pon(g, papel(new T.Shape().absarc(0, 0, .20, 0, 2 * PI), mat(APP.verde), { g: .06 }), 0, .62); const l = letras(String(i + 1), .24, '#fffdf9', .03); pon(g, l, 0, .53, .05); pon(g, caja(.035, .45, .035, mat(APP.verde)), 0, .22); return g; });
  return 2.6;
}
export function cuadro(k) {
  const t = k / 30; E.sube.forEach(g => { const u = Math.max(.001, muelle(t, .25 + g.d, .75)); g.scale.set(g.e, g.e * u, g.e); g.rotation.x = -(1 - clamp(u)) * 1.1; }); E.t.dibuja(sale((t - .9) / 1.3)); const v = sale(t / 2.4);
  if (ancho) mira([mez(-1.6, -1.2, v), mez(8.0, 7.0, v), mez(10.6, 9.6, v)], [-2.75, .72, -.1]); else mira([mez(.7, .35, v), mez(11.8, 11.0, v), mez(17.4, 16.3, v)], [.06, 2.15, -.9]);
  foco.a = 0; lienzo.setTransform(1, 0, 0, 1, 0, 0); lienzo.drawImage(dispara(S, k), 0, 0); return [foto(), foto()];
}
