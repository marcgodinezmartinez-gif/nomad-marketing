// UNA PARADA CON NOMAD: Besalú. Foto real, rotulador y la voz de la audioguía. Las herramientas, en ../rotulador.js
//   node besalu.js 0:15 [carpeta]   ·   node besalu.js 1.2,8.4 prueba   ·   node besalu.js portada
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../../..') + '/', b64 = f => fs.readFileSync(f).toString('base64'), W = 'banco/fuentes/webfonts/';
const G = JSON.parse(fs.readFileSync(__dirname + '/act/guion.json'));
const escena = async ({ G, img, fnt, S }) => {
  for (const [n, d, w] of fnt) { const f = new FontFace(n, `url(data:font/${d[1]};base64,${d[0]})`, { weight: w }); await f.load(); document.fonts.add(f); }
  const I = {}; for (const k in img) { I[k] = new Image(); I[k].src = 'data:image/' + (k === 'icono' ? 'png' : 'jpeg') + ';base64,' + img[k]; await I[k].decode(); }
  const c = document.getElementById('c'), x = c.getContext('2d'); x.scale(S, S); x.imageSmoothingQuality = 'high';
  // Qué trozo de la foto entera hay en cada fichero (fotos.sh), y su forma
  const F = { A: { r: 5568 / 3712, x0: .40, x1: .95 }, B: { r: 4503 / 3002, x0: .50, x1: .95 }, C: { r: 4288 / 2848, x0: 0, x1: .5 }, D: { r: 2810 / 4231, x0: 0, x1: 1 }, E: { r: 4288 / 2848, x0: .15, x1: .75 }, F: { r: 3870 / 5806, x0: 0, x1: 1 } };
  const LEE = { b: [5, 2, 5, 2, 5, 5], c: [4, 2, 5, 3, 3, 3], d: [3, 3], e: [3, 5, 5, 5, 4], f2: [3, 4, 4, 3, 3, 3, 3], h: [4, 5, 4, 2], k: [3, 3, 2] };   // las cinco últimas de k van en grande
  const { PAPEL, TINTA, GRIS, VERDE, ROJO, lim, sua, sal, pr, V, en, az, foto, sombra, linea, circ, flecha, mano, cae, caja, txt, rotulo, P, esc } = window.rotulador({ G, I, F, LEE, x });
  const visto = (a, p, d) => sal(pr(a, p, d)), fin = id => V(id).a + V(id).fin - V(id).ini;
  const hoy = (al, f) => { if (al <= 0) return; x.save(); x.globalAlpha *= al; f(); x.restore(); };
  const chapa = (n, X, Y, r = 34) => { x.fillStyle = VERDE; x.beginPath(); x.arc(X, Y, r, 0, 7); x.fill(); x.textAlign = 'center'; x.font = `700 ${r + 4}px San`; x.fillStyle = PAPEL; x.fillText(n, X, Y + r * .38); };

  // 1 · El gancho: la calzada del puente, con su curva
  const CALZADA = [[.329, .386], [.341, .423], [.364, .452], [.409, .478], [.49, .493], [.582, .502], [.727, .521], [.864, .536], [.985, .5495]];
  const D1 = t => { foto('D', [[0, .56, .5, .835], [1.6, .55, .5, .78], [en('b') + .4, .54, .5, .76]], t); const s = 1 - sua(pr(t, en('b') - .1, .3)); if (s <= 0) return;
    hoy(s, () => { const g = x.createLinearGradient(0, 0, 0, 800); g.addColorStop(0, 'rgba(12,10,8,.66)'); g.addColorStop(1, 'rgba(12,10,8,0)'); x.fillStyle = g; x.fillRect(0, 0, 1080, 800); mano('Este puente', 540, 390, 190, { cen: true }); mano('está torcido', 540, 562, 190, { cen: true });
      const q = CALZADA.map(p => P(...p)), u = .12 + .88 * sua(pr(t, .15, 1.15)); linea(q, u, '#fff', 20); const e = q[q.length - 1], a = q[q.length - 2], g2 = Math.atan2(e[1] - a[1], e[0] - a[0]); if (u >= 1) linea([[e[0] - 60 * Math.cos(g2 + .6), e[1] - 60 * Math.sin(g2 + .6)], e, [e[0] - 60 * Math.cos(g2 - .6), e[1] - 60 * Math.sin(g2 - .6)]], pr(t, 1.3, .15), '#fff', 20);
      sombra(1000, 1920, .62); mano('y lo hicieron', 540, 1290, 150, { cen: true, ...cae(t, en('a', 'lo') - .06) }); mano('a propósito', 540, 1436, 184, { cen: true, col: ROJO, ...cae(t, en('a', 'a') - .06) }); }); };

  // 2 · Dónde ponerse, y a dónde mirar
  const tarjeta = (t, a, z) => { const u = pr(t, a, .4), s = pr(t, z, .3), y = 250 - 40 * (1 - sal(u)) - 520 * sua(s); if (!u || s >= 1) return; const m = visto(t, en('b', 'Te') - .1, .35); x.save(); x.globalAlpha = lim(u * 2); caja(80, y, 920, 178 + 172 * m);
    x.save(); x.beginPath(); x.roundRect(116, y + 34, 110, 110, 26); x.clip(); x.drawImage(I.icono, 116, y + 34, 110, 110); x.restore(); txt('Una parada con Nomad', 256, y + 84, 46, TINTA, 700); txt('Besalú · Pont Vell', 256, y + 136, 38, VERDE, 600);
    if (m > .05) { x.globalAlpha *= m; x.fillStyle = 'rgba(20,18,15,.1)'; x.fillRect(116, y + 178, 848, 2); chapa('1', 171, y + 264); txt('En el puente, antes de la torre', 256, y + 256, 42, TINTA, 700); txt('Entrando al pueblo, a la izquierda', 256, y + 306, 34, GRIS, 500); } x.restore(); };
  const A1 = t => { const b0 = en('b'), to = en('c', 'torre'), tu = en('c', 'Tú'), ab = en('c', 'abajo'), ve = en('c', '¿Ves'), ya = en('c', 'Ya');
    foto('A', [[b0 - .3, .745, .5, .373], [en('c') - .2, .735, .5, .366], [to, .715, .42, .30], [tu + .15, .715, .42, .30], [ab + .35, .565, .74, .20], [ya + 1.6, .56, .75, .185]], t);
    // el sitio: una equis en el suelo, donde te paras
    const e = pr(t, en('b', 'justo') - .1, .4), fu = 1 - pr(t, en('c') - .1, .3); if (e) hoy(fu, () => { const [X, Y] = P(.868, .598); linea([[X - 62, Y - 26], [X + 62, Y + 26]], lim(e * 2), '#fff', 17); linea([[X + 62, Y - 26], [X - 62, Y + 26]], lim(e * 2 - 1), '#fff', 17); mano('aquí', X - 92, Y - 58, 116, { ...cae(t, en('b', 'antes')), giro: -4 }); });
    // lo que mira todo el mundo
    const uf = pr(t, en('c', 'mira') - .1, .35), sf = 1 - pr(t, tu + .1, .25); if (uf) hoy(sf, () => { const L = 95, a = P(.612, .185), b = P(.80, .543); for (const [px, py, sx, sy] of [[a[0], a[1], 1, 1], [b[0], a[1], -1, 1], [a[0], b[1], 1, -1], [b[0], b[1], -1, -1]]) linea([[px + sx * L, py], [px, py], [px, py + sy * L]], uf, '#fff', 12); });
    // las rocas
    const r = pr(t, ve - .1, .6); if (r) { const [X, Y] = P(.553, .762); linea(circ(X, Y, .062 * esc(), .038 * esc()), sal(r), '#fff', 14); const [X2, Y2] = P(.641, .842); linea(circ(X2, Y2, .026 * esc(), .026 * esc(), 3), pr(t, ve + .35, .45), '#fff', 14); mano('ya estaban', 540, 470, 150, { cen: true, ...cae(t, ya - .05) }); mano('en el río', 540, 610, 150, { cen: true, ...cae(t, en('c', 'Son') - .05) }); }
    tarjeta(t, b0 - .05, en('c') - .05); };

  // 3 · El pilar encima de su roca
  const cr = (X, Y) => [.42 * X / 1300, .33 + .62 * Y / 1276];
  const ROCA = [[515, 965], [540, 880], [600, 790], [640, 722], [690, 706], [760, 740], [850, 748], [888, 755], [898, 870], [940, 930], [932, 988], [850, 1006], [720, 1016], [600, 1012], [530, 992], [513, 962]].map(p => cr(...p));
  const PILAR = [[[575, 700], [552, 420], [470, 200]], [[888, 700], [905, 470], [985, 300]]].map(l => l.map(p => cr(...p)));
  const C1 = t => { const d0 = en('d'); foto('C', [[d0 - .4, .235, .74, .185], [d0 + .4, .235, .735, .19], [en('e') + .3, .238, .70, .222]], t);
    linea(ROCA.map(p => P(...p)), sua(pr(t, d0 - .02, .75)), '#FFD9A0', 14); for (const [i, l] of PILAR.entries()) linea(l.map(p => P(...p)), sua(pr(t, en('d', 'levantaron') - .1 + i * .12, .55)), '#fff', 14);
    const [X, Y] = P(.245, .752); mano('roca', X, Y, 132, { cen: true, col: '#fff', ...cae(t, d0 + .4) }); };

  // 4 · Desde arriba: el trazado de verdad (OpenStreetMap, caminos 114648294, 457496474 y 457496475), en metros desde el pueblo. Las rocas son un dibujo.
  const VIA = [[0, 0], [6.6, 0], [22.3, -1.1], [47, -3.3], [61.9, -4.4], [67.7, -1.1], [70.2, 1.1], [73.5, 3.3], [95.8, 20], [114, 48.9]], K = 6.7, M0 = [158, 640], m = ([a, b]) => [M0[0] + a * K, M0[1] + b * K];
  const ROCAS = [[21, -4, 44, 50, 1], [43, -5, 50, 62, 2], [63, -4, 56, 70, 3], [79, 7, 44, 50, 4]];
  const roca = (X, Y, a, b, s, u) => { if (u <= 0) return; x.save(); x.translate(X, Y); x.scale(.6 + .4 * sal(u), .6 + .4 * sal(u)); x.globalAlpha *= lim(u * 2); x.beginPath(); for (let i = 0; i <= 22; i++) { const g = i / 22 * Math.PI * 2, k = 1 + .10 * Math.sin(g * 3 + s * 2) + .06 * Math.sin(g * 5 + s); x[i ? 'lineTo' : 'moveTo'](a * k * Math.cos(g), b * k * Math.sin(g)); } x.closePath(); x.fillStyle = '#B9A88C'; x.fill(); x.lineWidth = 6; x.lineJoin = 'round'; x.strokeStyle = '#6B5B42'; x.stroke(); x.lineWidth = 4; x.beginPath(); x.moveTo(-a * .4, -b * .35); x.quadraticCurveTo(0, -b * .55, a * .35, -b * .2); x.stroke(); x.restore(); };
  const tinta = (p, u, col, gr) => { x.save(); const s = x.shadowColor; linea(p, u, col, gr); x.shadowColor = s; x.restore(); };
  const E1 = t => { const e0 = en('e'), re = en('e', 'recta'), ta = en('e', 'tampoco'), va = en('e', 'Va'), gi = en('e', 'gira'); foto('C', [[e0 - .5, .238, .70, .222], [fin('e'), .24, .69, .23]], t, .5); const u = visto(t, e0 - .1, .35), y0 = 60 * (1 - u); x.save(); x.globalAlpha = lim(u * 1.6); x.translate(0, y0); caja(70, 330, 940, 790, 30, '#F6EFE0'); x.beginPath(); x.roundRect(70, 330, 940, 790, 30); x.clip();
    // el río, por debajo
    x.fillStyle = 'rgba(70,132,150,.20)'; x.beginPath(); x.moveTo(150, 1190); x.bezierCurveTo(210, 960, 130, 760, 230, 330); x.lineTo(830, 330); x.bezierCurveTo(690, 560, 860, 820, 640, 1190); x.closePath(); x.fill(); x.strokeStyle = 'rgba(50,110,130,.35)'; x.lineWidth = 5; x.lineCap = 'round'; for (let i = 0; i < 9; i++) { const X = 290 + (i * 137) % 370, Y = 430 + i * 76; x.beginPath(); x.moveTo(X, Y); x.quadraticCurveTo(X + 34, Y - 16, X + 68, Y); x.quadraticCurveTo(X + 100, Y + 14, X + 130, Y - 2); x.stroke(); }
    txt('Desde arriba', 116, 404, 44, TINTA, 700);
    ROCAS.forEach(([a, b, w, h, s], i) => { const [X, Y] = m([a, b]); roca(X, Y, w, h, s, pr(t, en('e', 'rocas') - .1 + i * .09, .3)); });
    // en línea recta no pisa ninguna… y tachado
    const r0 = m([-6, -2]), r1 = m([116, 50]), ur = pr(t, en('e', 'línea') - .15, .5), n = 17; hoy(1 - .75 * pr(t, va - .1, .3), () => { for (let i = 0; i < n; i++) if (i / n < ur) { const a = i / n, b = a + .55 / n; linea([[r0[0] + (r1[0] - r0[0]) * a, r0[1] + (r1[1] - r0[1]) * a], [r0[0] + (r1[0] - r0[0]) * b, r0[1] + (r1[1] - r0[1]) * b]], 1, ROJO, 11); } const X = 560, Y = 880; linea([[X - 60, Y - 56], [X + 60, Y + 56]], pr(t, ta - .1, .16), ROJO, 18); linea([[X + 58, Y - 58], [X - 58, Y + 58]], pr(t, ta + .06, .16), ROJO, 18); });
    // el de verdad
    const uv = sua(pr(t, va - .05, 1.75)); linea(VIA.map(m), uv, TINTA, 30); linea(VIA.map(m), uv, PAPEL, 14);
    const [tx, ty] = m([70, 0]), ug = pr(t, gi - .25, .35); if (ug) { linea(circ(tx + 6, ty + 4, 96, 96, 2), ug, ROJO, 13); mano('aquí gira', tx - 40, ty - 128, 112, { col: ROJO, cen: true, ...cae(t, gi - .1), giro: -4 }); }
    txt('el pueblo', 96, 522, 36, GRIS, 600); hoy(pr(t, va + 1.5, .3), () => txt('la entrada', 800, 1034, 36, GRIS, 600)); txt('El trazado es el real (© OpenStreetMap). Las rocas, un dibujo.', 116, 1090, 28, GRIS, 500); x.restore(); };

  // 5 · El pilar que no pisa roca
  const B1 = t => { const f0 = en('f2'), an = en('f2', '2011'), mo = en('f2', 'moviendo'), re = en('f2', 'Hubo'), q = t - mo, z = q > 0 && t < re ? Math.sin(Math.min(1, q / 1.9) * Math.PI) * 7 : 0;
    x.save(); x.translate(z * Math.sin(t * 9), 0); foto('B', [[f0 - .4, .735, .53, .30], [f0 + 1.3, .715, .56, .25], [re, .70, .575, .225], [fin('f2'), .70, .58, .222]], t); x.restore(); sombra(760, 0, .5);
    const [X, Y] = P(.7, .618), s = 1 - pr(t, re - .05, .3); hoy(s, () => { linea(circ(X + 8, Y + 6, .040 * esc(), .021 * esc(), 2), pr(t, en('f2', 'no') - .1, .55), ROJO, 14); flecha([X - 300, Y - 150], [X - 260, Y - 60], [X - 196, Y - 18], pr(t, en('f2', 'roca') - .15, .4), ROJO, 13); mano('sin roca', 60, Y - 176, 124, { col: ROJO, ...cae(t, en('f2', 'roca')) }); });
    mano('2011', 540, 430, 230, { cen: true, ...cae(t, an - .05) });
    // la línea del puente, y la misma un poco corrida
    const TOPE = [[.60, .506], [.655, .511], [.6955, .5135], [.7035, .513], [.76, .514], [.815, .518]], ut = pr(t, mo - .15, .55); if (ut) hoy(1 - pr(t, re - .05, .3), () => { linea(TOPE.map(p => P(...p)).map(([a, b]) => [a, b - 6]), ut, '#fff', 10); const L = TOPE.map(p => P(...p)).map(([a, b], i) => [a + 10, b - 6 - 58 * Math.max(0, 1 - Math.abs(i - 2.5) / 3)]); const w = pr(t, en('f2', 'poquito') - .1, .9); for (let i = 0; i < 14; i++) if (i / 14 < w) { const a = i / 14 * (L.length - 1), k = Math.floor(a), d = a - k, b = Math.min(L.length - 1.001, a + .2), kb = Math.floor(b), e = b - kb; linea([[L[k][0] + (L[k + 1][0] - L[k][0]) * d, L[k][1] + (L[k + 1][1] - L[k][1]) * d], [L[kb][0] + (L[kb + 1][0] - L[kb][0]) * e, L[kb][1] + (L[kb + 1][1] - L[kb][1]) * e]], 1, ROJO, 11); } });
    // reforzado: vendado por abajo
    const v = pr(t, re, .55); if (v) { const q = [[.6855, .60], [.7125, .60], [.7145, .632], [.683, .632]].map(p => P(...p)); linea([...q, q[0]], lim(v * 1.6), '#fff', 13); x.save(); x.beginPath(); q.forEach((p, i) => x[i ? 'lineTo' : 'moveTo'](...p)); x.closePath(); x.clip(); for (let i = 0; i < 9; i++) { const X0 = q[3][0] - 60 + i * 38; linea([[X0, q[3][1] + 4], [X0 + 90, q[0][1] - 4]], lim(v * 3 - i * .16), '#fff', 9); } x.restore(); } };

  // 6 · Así que no
  const D2 = t => { const g0 = en('g2'), no = en('g2', 'no'); foto('D', [[g0 - .4, .52, .5, .74], [fin('g2') + .3, .54, .5, .80]], t); sombra(780, 0, .55); linea(CALZADA.map(p => P(...p)), 1, '#fff', 16); mano('no está', 540, 390, 184, { cen: true, ...cae(t, no - .06) }); mano('mal hecho', 540, 562, 190, { cen: true, ...cae(t, en('g2', 'mal') - .06) }); const k = pr(t, en('g2', 'hecho') + .05, .4); sombra(1000, 1920, .4); if (k) linea([[430, 1330], [512, 1412], [676, 1216]], k, '#fff', 26); };

  // 7 · La parada siguiente
  const E2 = t => { const h0 = en('h'), cr0 = en('h', 'cruza'), ba = en('h', 'baño'), lo = en('h', 'Lo'), a4 = en('h', '1964'); foto('E', [[h0 - .4, .56, .5, .37], [ba, .47, .5, .355], [fin('h') + .2, .45, .5, .345]], t);
    flecha(P(.725, .538), P(.60, .50), P(.462, .535), pr(t, cr0 - .05, .75), '#fff', 17); const u = pr(t, ba - .1, .4); if (u) { const y = 262 - 50 * (1 - sal(u)); hoy(lim(u * 2), () => { caja(80, y, 920, 190); chapa('2', 171, y + 95, 38); txt('El baño judío (miqvé)', 250, y + 84, 48, TINTA, 700); txt('Con guía: pregunta en Turismo', 250, y + 138, 38, GRIS, 500); }); }
    mano('por casualidad', 540, 640, 140, { cen: true, ...cae(t, en('h', 'casualidad') - .05) }); mano('1964', 540, 830, 220, { cen: true, ...cae(t, a4 - .05) }); };

  // 8 · Guárdatelo, y la pregunta
  const F1 = t => { const k0 = en('k'), y = en('k', 'Y'), q = en('k', '¿qué'); foto('F', [[k0 - .4, .50, .52, .70], [G.fin, .50, .50, .80]], t); sombra(760, 0, .5); hoy(1 - pr(t, y - .1, .25), () => linea([[455, 330], [625, 326], [628, 560], [541, 486], [452, 564], [455, 326]], pr(t, k0 + .1, .5), '#fff', 15));
    if (t > q - .1) { mano('¿qué pueblo', 540, 430, 190, { cen: true, ...cae(t, q - .05) }); mano('te cuento ahora?', 540, 596, 158, { cen: true, ...cae(t, en('k', 'te') - .05) }); } const u = pr(t, fin('k') - .25, .45); if (u) { const Y = 1250 + 90 * (1 - sal(u)); hoy(lim(u * 2), () => { caja(80, Y, 920, 200, 44); x.save(); x.beginPath(); x.roundRect(116, Y + 36, 128, 128, 30); x.clip(); x.drawImage(I.icono, 116, Y + 36, 128, 128); x.restore(); txt('Nomad: guía de viajes', 276, Y + 92, 52, TINTA, 700); txt('Las paradas de tu viaje, contadas', 276, Y + 150, 40, VERDE, 600); }); } };

  const ESC = [[0, D1], [en('b') - .26, A1], [en('d') - .24, C1], [en('e') - .02, E1, 1], [en('f2') - .28, B1], [en('g2') - .24, D2], [en('h') - .26, E2], [en('k') - .26, F1]];
  window.cuadro = t => { x.clearRect(0, 0, 1080, 1920); let i = ESC.length - 1; while (t < ESC[i][0]) i--; const u = i && !ESC[i][2] ? pr(t, ESC[i][0], .36) : 1;
    if (u < 1) { x.save(); ESC[i - 1][1](t); x.restore(); const v = sal(u); x.save(); x.translate(1140 * (1 - v), 40 * (1 - v)); x.rotate(.05 * (1 - v)); x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 60; x.fillStyle = PAPEL; x.fillRect(-14 * (1 - v), 0, 1080, 1920); x.shadowBlur = 0; x.beginPath(); x.rect(0, 0, 1080, 1920); x.clip(); ESC[i][1](t); x.restore(); } else { x.save(); ESC[i][1](t); x.restore(); }
    if (t > en('b') && !(t > en('g2') - .2 && t < en('h') - .1) && t < fin('k')) { sombra(1000, 1920, .72); rotulo(t); } return c.toDataURL('image/jpeg', .93); };
};
(async () => { const [q, dir = 'f'] = process.argv.slice(2), por = q === 'portada', S = por ? 2 : 1, sal = `${__dirname}/${por ? 'portada' : dir}`; fs.mkdirSync(sal, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', e => { console.error(e); process.exit(1); }); await p.setContent(`<canvas id=c width=${1080 * S} height=${1920 * S}></canvas>`); await p.addScriptTag({ content: 'window.rotulador = ' + require('../rotulador.js').toString() });
  const img = { icono: b64(R + 'banco/marca/icono-app.png') }; for (const k of 'ABCDEF') img[k] = b64(`${__dirname}/act/${k}.jpg`);
  await p.evaluate(escena, { G, S, img, fnt: [['Man', [b64(R + 'banco/fuentes/caveat/Caveat_700Bold.ttf'), 'ttf'], '700'], ['San', [b64(R + W + 'instrument-sans-pxiTypc9vsFDm051Uf6KVwgkfoSxQ0GsQv8ToedPibnr0SZe1Q.woff2'), 'woff2'], '400 700']] });
  const T = por ? [2.75] : q.includes(':') ? null : q.split(',').map(Number), K = T ? T.map(t => Math.round(t * 30)) : (([a, z]) => Array.from({ length: Math.round(Math.min(z, G.fin) * 30) - Math.round(a * 30) }, (_, i) => Math.round(a * 30) + i))(q.split(':').map(Number));
  for (const k of K) fs.writeFileSync(`${sal}/${String(k).padStart(4, '0')}.jpg`, Buffer.from((await p.evaluate(t => cuadro(t), k / 30)).split(',')[1], 'base64')); await b.close(); console.log(sal, K.length); })();
