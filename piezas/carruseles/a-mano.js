// «Londres en viernes», a mano: foto, círculo y letra manuscrita, con el mapa de la app y las horas en su estilo.
//   node piezas/carruseles/a-mano.js [01 06 …]     (desde la raíz del repo; necesita Playwright y ffmpeg)
// Escribe salida/carruseles/londres/NN.jpg. El mapa es el de la app (banco/capturas/mapa-londres-1206.webp).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const R = path.resolve(__dirname, '../..'), U = 'file://' + R + '/', F = U + 'banco/fotos/post/', C = U + 'banco/capturas/', SAL = R + '/salida/carruseles/londres';
const PAPEL = '#FFFDF9', FONDO = '#F5F0E8', TINTA = '#14120F', GRIS = '#6E675C', VERDE = '#0F766E'; // mobile/src/theme/tokens.ts
let sd = 7; const az = () => { sd = (sd * 16807) % 2147483647; return sd / 2147483647 - .5; };
const curva = p => { let d = `M${p[0]}`; for (let i = 1; i < p.length - 1; i++) d += `Q${p[i]} ${(p[i][0] + p[i + 1][0]) / 2},${(p[i][1] + p[i + 1][1]) / 2}`; return d + `L${p[p.length - 1]}`; };
const circ = (x, y, a, b, c = '#fff', w = 11) => { sd = Math.round(x * 7 + y); const p = []; for (let i = -3; i <= 41; i++) { const t = i / 36 * 2 * Math.PI - 1.9, k = 1 + i * .0022; p.push([x + a * k * Math.cos(t) + az() * 4, y + b * k * Math.sin(t) + az() * 4]); } return `<path d="${curva(p)}" stroke="${c}" stroke-width="${w}"/>`; };
const flecha = (x1, y1, cx, cy, x2, y2, c = '#fff', w = 11) => { const an = Math.atan2(y2 - cy, x2 - cx), h = 44, q = s => [x2 - h * Math.cos(an + s), y2 - h * Math.sin(an + s)]; return `<path d="M${x1},${y1}Q${cx},${cy} ${x2},${y2}M${q(.55)}L${x2},${y2}L${q(-.6)}" stroke="${c}" stroke-width="${w}"/>`; };
const trazo = (s, x = '') => `<svg viewBox="0 0 1080 1350" class="t" style="${x}">${s}</svg>`;
const foto = (n, x = '') => `<img class="f" src="${F}${n}.jpg" style="${x}">`;
const mano = (x, y, s, t, r = -3, c = '') => `<div class="m ${c}" style="left:${x}px;top:${y}px;font-size:${s}px;transform:rotate(${r}deg)">${t}</div>`;
const lin = (d, s = 14) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const ENTRADA = lin('<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="m9 12 2 2 4-4"/>');

// Las horas, leídas en la web de cada museo el 22-dic-2026 (la del British, el 15-dic). Se vuelven a mirar el día de publicar.
const M = [
  { n: 1, t: 'British Museum', corto: 'British Museum', d: 'VIE', h: '20:30', s: 'Museo · gratis', r: 'Mejor con reserva', p: [51.5194, -.1270] },
  { n: 2, t: 'National Gallery', corto: 'National Gallery', d: 'VIE', h: '21:00', s: 'Museo · gratis', r: 'Puedes ir sin reserva', p: [51.5089, -.1283] },
  { n: 3, t: 'Tate Modern', corto: 'Tate Modern', d: 'VIE Y SÁB', h: '21:00', s: 'Museo · la colección, gratis', r: 'Sin reserva', p: [51.5076, -.0994] },
  { n: 4, t: 'Victoria and Albert', corto: 'V&A', d: 'VIE', h: '22:00', s: 'Museo · gratis', r: 'Sin reserva', p: [51.4966, -.1722] },
];
// Todo lo de la app va en puntos de iPhone; «zoom» lo lleva al ancho de la tarjeta.
const ficha = m => `<div class="app" style="zoom:2.76;left:14.5px;bottom:15px;width:362px"><div class="tarj"><div style="flex:1;min-width:0"><div class="fila"><i class="nodo">${m.n}</i><b style="font-size:20px;line-height:25px;white-space:nowrap">${m.t}</b></div><div class="cap" style="margin:3px 0 11px 1px;font-size:13.5px">${m.s}</div><span class="pil">${ENTRADA}${m.r}</span></div><div class="chip"><u>${m.d}</u><span>hasta las</span><em>${m.h}</em></div></div></div>`;
const pin = (m, x, y) => `<div class="pin" style="left:${x}px;top:${y}px"><i class="halo"></i><i class="punto">${m.n}</i><span>${m.corto}</span></div>`;
const Y0 = 318, ES = 1080 / 1206, Z = 1080 / 402, xy = ([la, lo]) => [(10217.87 * lo + 1920.66) * ES, (-10217.87 * Math.asinh(Math.tan(la * Math.PI / 180)) * 180 / Math.PI + 616710.97 - Y0) * ES];
const mapa = () => {
  const [v, t] = [xy(M[3].p), xy(M[2].p)];
  return `<div class="t" style="background:${FONDO}"></div><div style="position:absolute;left:0;top:0;width:1080px;height:705px;overflow:hidden"><img src="${C}mapa-londres-1206.webp" style="position:absolute;left:0;top:${-Y0 * ES}px;width:1080px"></div>
  ${trazo(`<path d="M${v[0] + 58},${v[1] + 20}Q${(v[0] + t[0]) / 2 + 60},${v[1] + 150} ${t[0] - 10},${t[1] + 112}" stroke="${PAPEL}" stroke-width="20"/><path d="M${v[0] + 58},${v[1] + 20}Q${(v[0] + t[0]) / 2 + 60},${v[1] + 150} ${t[0] - 10},${t[1] + 112}" stroke="#D6382E" stroke-width="9" stroke-dasharray="26 22"/>`, 'filter:none')}
  <div class="app" style="zoom:${Z};left:0;top:0">${M.map(m => { const [x, y] = xy(m.p); return pin(m, x / Z, y / Z); }).join('')}</div>
  ${mano(388, 556, 78, '5 km', -4, 'roja')}
  <div class="app hoja" style="zoom:${Z}"><div class="fila" style="justify-content:space-between;align-items:baseline;padding:0 18px"><span class="serif" style="font-size:25px;line-height:28px">Viernes en Londres</span><span class="cap">4 museos · gratis</span></div>${M.map(m => `<div class="paso"><div class="hora"><u>HASTA</u>${m.h}</div><i class="nodo gris">${m.n}</i><div><b style="font-size:15.5px;line-height:19px">${m.t}</b><div class="cap">${m.r}</div></div></div>`).join('')}</div>
  ${mano(694, 892, 72, 'no vayas<br>a los cuatro:<br>elige uno o dos', -5, 'tinta')}`;
};
const firma = l => `<div class="firma"><img src="${U}banco/marca/icono-app.png"><div><b>Nomad: guía de viajes</b><span>${l}</span></div></div>`;

const T = {
  '01': foto('f-londres-gallery-noche', 'filter:brightness(.82)') + trazo(circ(438, 480, 92, 215) + flecha(560, 905, 690, 850, 528, 640)) + mano(110, 900, 86, 'esto es gratis') + mano(110, 1010, 86, 'y los viernes, hasta las 9', -2) + mano(112, 1130, 58, '(y hay otros tres así en Londres)', -2),
  '02': foto('f-londres-british', 'filter:brightness(.86)') + trazo(circ(520, 480, 235, 285) + flecha(235, 800, 120, 720, 268, 590)) + mano(80, 812, 92, 'él te espera') + ficha(M[0]),
  '03': foto('f-londres-gallery', 'filter:brightness(.84)') + trazo(circ(552, 395, 235, 195) + flecha(330, 700, 215, 620, 318, 520)) + mano(90, 725, 88, 'sí, de noche también se entra') + ficha(M[1]),
  '04': foto('f-londres-tate', 'filter:brightness(.8);transform-origin:0 0;transform:translate(-90px,-262px) scale(1.2)') + trazo(circ(635, 822, 86, 124) + flecha(400, 715, 440, 835, 528, 830)) + mano(110, 520, 92, 'este eres tú,<br>un viernes por la noche') + ficha(M[2]),
  '05': foto('f-londres-va', 'filter:brightness(.84)') + trazo(circ(765, 680, 262, 246) + flecha(700, 318, 870, 318, 846, 412)) + mano(440, 95, 88, 'tu grupo, pensando<br>dónde cenar') + ficha(M[3]),
  '06': mapa(),
  '07': foto('f-londres-va-torre', 'filter:brightness(.72)') + `<img src="${C}plan-londres-tate-1206.webp" style="position:absolute;left:50px;top:452px;width:980px;border-radius:44px;box-shadow:0 20px 50px #0009;transform:rotate(-1.2deg)">` + trazo(circ(535, 737, 205, 76, '#D6382E')) + trazo(flecha(330, 985, 330, 860, 420, 826)) + mano(90, 170, 104, 'y cuando estés dentro,') + mano(90, 985, 104, 'dale aquí y te lo cuenta') + firma('Desde 2,99 € el viaje.'),
};
const w = f => `${U}banco/fuentes/webfonts/${f}`, css = `
@font-face{font-family:Man;src:url(${U}banco/fuentes/caveat/Caveat_700Bold.ttf)}
@font-face{font-family:Ser;src:url(${w('instrument-serif-jizBRFtNs2ka5fXjeivQ4LroWlx-6zUTjg.woff2')})}
@font-face{font-family:San;font-weight:400 700;src:url(${w('instrument-sans-pxiTypc9vsFDm051Uf6KVwgkfoSxQ0GsQv8ToedPibnr0SZe1Q.woff2')})}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:San;color:${TINTA}}
.f{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}.t{position:absolute;inset:0;width:1080px;height:1350px;fill:none;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 3px 7px #0007)}
.m{position:absolute;font-family:Man;line-height:1.02;color:#fff;text-shadow:0 3px 10px #0008,0 0 26px #0005;white-space:nowrap;transform-origin:left}
.m.tinta{color:${TINTA};text-shadow:none}.m.roja{color:#D6382E;text-shadow:${[[-5, 0], [5, 0], [0, -5], [0, 5], [-4, -4], [4, 4], [-4, 4], [4, -4]].map(([a, b]) => `${a}px ${b}px 0 ${PAPEL}`).join()}}
.app{position:absolute;font-family:San}.app i,.app em,.app u{font-style:normal;text-decoration:none}.app b{font-weight:700;letter-spacing:-.01em}.serif{font-family:Ser;letter-spacing:-.01em}
.fila{display:flex;align-items:center;gap:9px}.cap{font-size:12.5px;line-height:17px;color:${GRIS}}
.tarj{background:${PAPEL};border:1px solid rgba(15,118,110,.2);border-radius:20px;padding:15px 13px 15px 16px;display:flex;align-items:center;gap:10px;box-shadow:0 6px 18px #0005}
.nodo{width:24px;height:24px;border-radius:12px;background:${VERDE};color:${PAPEL};font-size:12px;font-weight:600;display:grid;place-items:center;flex:none}.nodo.gris{background:rgba(20,18,15,.09);color:${GRIS}}
.pil{display:inline-flex;align-items:center;gap:7px;height:33px;padding:0 14px 0 12px;border-radius:17px;background:rgba(15,118,110,.1);border:1px solid rgba(15,118,110,.2);color:${VERDE};font-size:12.5px;font-weight:600;white-space:nowrap}
.chip{flex:none;width:92px;background:${VERDE};color:${PAPEL};border-radius:16px;padding:10px 0 9px;text-align:center}.chip u{display:block;font-size:10px;line-height:13px;font-weight:600;letter-spacing:.09em}.chip span{display:block;font-size:12px;line-height:16px;opacity:.85}.chip em{display:block;font-family:Ser;font-size:36px;line-height:37px}
.pin{position:absolute;width:0;height:0}.pin i{position:absolute;border-radius:50%}.pin .halo{width:32px;height:32px;left:-16px;top:-16px;background:rgba(15,118,110,.25);border:.6px solid ${VERDE}}.pin .punto{width:22px;height:22px;left:-11px;top:-11px;background:${VERDE};border:2px solid #fff;color:${PAPEL};font-size:11px;font-weight:600;display:grid;place-items:center}.pin span{position:absolute;top:17px;left:0;transform:translateX(-50%);height:20px;line-height:18px;padding:0 8px;border-radius:10px;background:${PAPEL};border:1px solid rgba(20,18,15,.1);font-size:12.5px;font-weight:600;white-space:nowrap}
.hoja{left:0;top:256px;width:402px;height:250px;background:${FONDO};border-radius:20px 20px 0 0;box-shadow:0 -4px 14px #0002;padding-top:14px}
.paso{display:flex;align-items:center;gap:13px;padding:0 18px;height:46.5px}.paso:nth-child(2){margin-top:5px}.hora{width:52px;font-family:Ser;font-size:22px;line-height:21px;color:${TINTA}}.hora u{display:block;font-family:San;font-size:8.5px;line-height:10px;font-weight:600;letter-spacing:.09em;color:${GRIS}}
.firma{position:absolute;left:74px;right:74px;bottom:56px;background:${PAPEL};border-radius:34px;padding:20px;display:flex;align-items:center;gap:26px;box-shadow:0 12px 34px #0007}.firma img{width:102px;border-radius:24px}.firma b{display:block;font-size:46px;line-height:54px}.firma span{font-size:36px;font-weight:600;color:${VERDE}}`;
(async () => {
  fs.mkdirSync(SAL, { recursive: true }); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } }), tmp = SAL + '/_.html', q = process.argv.slice(2);
  for (const [n, h] of Object.entries(T)) { if (q.length && !q.includes(n)) continue; fs.writeFileSync(tmp, `<meta charset=utf8><style>${css}</style>${h}`); await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150); await p.screenshot({ path: `${SAL}/_.png` }); execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', `${SAL}/_.png`, '-q:v', '2', '-pix_fmt', 'yuvj444p', `${SAL}/${n}.jpg`]); }
  for (const x of ['_.html', '_.png']) fs.unlinkSync(`${SAL}/${x}`); await b.close();
})();
