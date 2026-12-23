// El estilo «a mano»: foto a sangre, trazos y letra manuscrita, y piezas con el aspecto de la app. Lo usan los carruseles de esta carpeta.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const R = path.resolve(__dirname, '../..'), U = 'file://' + R + '/', F = U + 'banco/fotos/post/', C = U + 'banco/capturas/';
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
const firma = l => `<div class="firma"><img src="${U}banco/marca/icono-app.png"><div><b>Nomad: guía de viajes</b><span>${l}</span></div></div>`;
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
// Escribe salida/carruseles/<carpeta>/NN.jpg. Con nombres en la orden, sólo ésas.
const montar = async (carpeta, tarjetas, extra = '', alto = 1350, escala = 1) => {
  const SAL = `${R}/salida/carruseles/${carpeta}`; fs.mkdirSync(SAL, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: alto }, deviceScaleFactor: escala }), tmp = SAL + '/_.html', q = process.argv.slice(2);
  for (const [n, h] of Object.entries(tarjetas)) { if (q.length && !q.includes(n)) continue; fs.writeFileSync(tmp, `<meta charset=utf8><style>${css}${extra}</style>${h}`); await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150); await p.screenshot({ path: `${SAL}/_.png` }); execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', `${SAL}/_.png`, '-q:v', '2', '-pix_fmt', 'yuvj444p', `${SAL}/${n}.jpg`]); }
  for (const x of ['_.html', '_.png']) fs.unlinkSync(`${SAL}/${x}`); await b.close();
};
module.exports = { U, C, PAPEL, FONDO, TINTA, GRIS, VERDE, circ, flecha, trazo, foto, mano, lin, ENTRADA, firma, montar };
