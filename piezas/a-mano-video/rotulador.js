// EL ROTULADOR: foto real, trazos a mano y el rótulo palabra a palabra. Se ejecuta dentro de la página (canvas de 1080×1920).
// Sale de parada/parada.js (Ronda), que se queda como se publicó. Lo usan las paradas siguientes: besalu/besalu.js.
//   F = { A: { r: ancho/alto de la foto entera, x0, x1: qué trozo de ella hay en el fichero } }   ·   LEE = cuántas palabras lleva cada renglón
// Las fotos se miden en tantos por uno de la foto entera, así un trazo cae siempre en su piedra.
module.exports = ({ G, I, F, LEE, x }) => {
  const PAPEL = '#FFFDF9', TINTA = '#14120F', GRIS = '#6E675C', VERDE = '#0F766E', ROJO = '#D6382E', PIEDRA = 'rgba(247,233,205,.86)';
  const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), sua = u => u * u * (3 - 2 * u), sal = u => 1 - (1 - u) ** 3, pr = (t, a, d) => lim((t - a) / d);
  const V = id => G.voz.find(v => v.id === id), en = (id, p) => p === undefined ? V(id).a : V(id).w.find(w => w[0].startsWith(p))[1];
  const az = s => { const v = Math.sin(s * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v) - .5; };
  const camara = (K, t) => { if (t <= K[0][0]) return K[0].slice(1); for (let i = 0; i < K.length - 1; i++) if (t < K[i + 1][0]) { const u = sua(pr(t, K[i][0], K[i + 1][0] - K[i][0])), a = K[i], b = K[i + 1], w = Math.exp(Math.log(a[3]) * (1 - u) + Math.log(b[3]) * u), v = Math.abs(a[3] - b[3]) < 1e-4 ? u : (w - a[3]) / (b[3] - a[3]); return [a[1] + (b[1] - a[1]) * v, a[2] + (b[2] - a[2]) * v, w]; } return K[K.length - 1].slice(1); };
  let P, esc; // de la foto a la pantalla, y cuántos puntos es un tanto por uno de ancho
  const foto = (n, K, t, osc = 0) => { let [cx, cy, w] = camara(K, t); const f = F[n], hh = w * f.r * 16 / 9; cx += .0016 * w * Math.sin(t * 1.7) + .001 * w * Math.sin(t * 2.9 + 1); cy += .0016 * hh * Math.sin(t * 1.3 + 2);
    cx = lim(cx, f.x0 + w / 2, f.x1 - w / 2); cy = lim(cy, hh / 2, 1 - hh / 2); esc = 1080 / w; const ey = 1920 / hh; P = (u, v) => [540 + (u - cx) * esc, 960 + (v - cy) * ey];
    const [X, Y] = P(f.x0, 0), [X2, Y2] = P(f.x1, 1); x.drawImage(I[n], X, Y, X2 - X, Y2 - Y); if (osc) { x.fillStyle = `rgba(12,10,8,${osc})`; x.fillRect(0, 0, 1080, 1920); } };
  const sombra = (y0, y1, k) => { const g = x.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, 'rgba(12,10,8,0)'); g.addColorStop(1, `rgba(12,10,8,${k})`); x.fillStyle = g; x.fillRect(0, Math.min(y0, y1), 1080, Math.abs(y1 - y0)); };
  // El rotulador: una línea que se va dibujando
  const linea = (p, u, col = '#fff', gr = 11, sem = 1) => { if (u <= 0) return; const L = [0]; for (let i = 1; i < p.length; i++) L.push(L[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); const fin = L[L.length - 1] * u;
    x.save(); x.lineCap = x.lineJoin = 'round'; x.strokeStyle = col; x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = 9; x.shadowOffsetY = 3; x.lineWidth = gr; x.beginPath(); x.moveTo(p[0][0], p[0][1]);
    for (let i = 1; i < p.length; i++) { if (L[i] <= fin) x.lineTo(p[i][0], p[i][1]); else { const q = (fin - L[i - 1]) / (L[i] - L[i - 1]); x.lineTo(p[i - 1][0] + (p[i][0] - p[i - 1][0]) * q, p[i - 1][1] + (p[i][1] - p[i - 1][1]) * q); break; } } x.stroke(); x.restore(); };
  const circ = (cx, cy, a, b, s = 1) => Array.from({ length: 60 }, (_, i) => { const g = -1.9 + i / 59 * Math.PI * 2.16, k = 1 + i * .0016 + .02 * Math.sin(g * 2 + s); return [cx + a * k * Math.cos(g), cy + b * k * Math.sin(g)]; });
  const curva = (a, m, b, n = 24) => Array.from({ length: n + 1 }, (_, i) => { const u = i / n; return [(1 - u) ** 2 * a[0] + 2 * u * (1 - u) * m[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * m[1] + u * u * b[1]]; });
  const flecha = (a, m, b, u, col, gr = 11) => { linea(curva(a, m, b), lim(u / .7), col, gr); const g = Math.atan2(b[1] - m[1], b[0] - m[0]), h = 44; if (u > .7) linea([[b[0] - h * Math.cos(g + .55), b[1] - h * Math.sin(g + .55)], b, [b[0] - h * Math.cos(g - .6), b[1] - h * Math.sin(g - .6)]], (u - .7) / .3, col, gr); };
  const mano = (s, X, Y, tam, o = {}) => { const { al = 1, giro = -2, col = '#fff', cen = false, esq = 1 } = o; if (al <= 0) return; x.save(); x.globalAlpha *= al; x.translate(X, Y); x.rotate(giro * Math.PI / 180); x.scale(esq, esq); x.font = `700 ${tam}px Man`; x.textAlign = cen ? 'center' : 'left'; x.textBaseline = 'alphabetic';
    if (col !== '#fff') { x.lineJoin = 'round'; x.lineWidth = tam * .13; x.strokeStyle = PAPEL; x.shadowColor = 'rgba(0,0,0,.35)'; x.shadowBlur = 12; x.strokeText(s, 0, 0); x.shadowBlur = 0; } else { x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 16; x.shadowOffsetY = 3; } x.fillStyle = col; x.fillText(s, 0, 0); if (col === '#fff') x.fillText(s, 0, 0); x.restore(); };
  const cae = (t, a, d = .28) => { const u = pr(t, a, d); return { al: lim(u * 2.2), esq: 1 + .22 * (1 - sal(u)) }; };
  const caja = (X, Y, w, h, r = 36, col = PAPEL) => { x.save(); x.shadowColor = 'rgba(0,0,0,.38)'; x.shadowBlur = 36; x.shadowOffsetY = 12; x.fillStyle = col; x.beginPath(); x.roundRect(X, Y, w, h, r); x.fill(); x.restore(); };
  const txt = (s, X, Y, tam, col = TINTA, peso = 600, f = 'San') => { x.font = `${peso} ${tam}px ${f}`; x.fillStyle = col; x.textAlign = 'left'; x.textBaseline = 'alphabetic'; x.fillText(s, X, Y); };
  // Lo que se lee abajo: a mano, palabra a palabra, en renglones de una frase. n = cuántas palabras lleva cada renglón
  for (const v of G.voz) { const n = LEE[v.id]; if (n && n.reduce((a, b) => a + b) !== v.w.length - (v.id === 'k' ? 5 : 0)) throw new Error('renglones de ' + v.id + ': hay ' + v.w.length); }
  const rotulo = t => { for (const v of G.voz) { const n = LEE[v.id]; if (!n) continue; let i = 0; for (let k = 0; k < n.length; k++) { const q = v.w.slice(i, i + n[k]); i += n[k]; if (!q.length) continue; const sig = v.w[i], fin = sig ? sig[1] - .04 : v.a + v.fin - v.ini + .16; if (t < q[0][1] - .06 || t >= fin) continue;
      const tam = 96; x.font = `700 ${tam}px Man`; const R = [[]]; let an = 0; const esp = x.measureText(' ').width; for (const w of q) { const m = x.measureText(w[0]).width; if (an && an + m > 890) { R.push([]); an = 0; } R[R.length - 1].push([w, an, m]); an += m + esp; }
      R.forEach((r, j) => { const u = r[r.length - 1], tot = u[1] + u[2], X0 = 540 - tot / 2; for (const [w, dx, m] of r) { const z = cae(t, w[1] - .06, .16); mano(w[0], X0 + dx, 1400 - (R.length - 1) * 92 + j * 92 - (X0 + dx - 540) * .026, tam, { al: z.al, giro: -1.5 }); } }); } } };
  return { PAPEL, TINTA, GRIS, VERDE, ROJO, lim, sua, sal, pr, V, en, az, foto, sombra, linea, circ, curva, flecha, mano, cae, caja, txt, rotulo, P: (u, v) => P(u, v), esc: () => esc, ey: () => 1 };
};
