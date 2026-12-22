// «Londres en viernes», a mano: foto, círculo y letra manuscrita, con el mapa de la app y las horas en su estilo.
//   node piezas/carruseles/a-mano.js [01 06 …]     (desde la raíz del repo; necesita Playwright y ffmpeg)
// Escribe salida/carruseles/londres/NN.jpg. El mapa es el de la app (banco/capturas/mapa-londres-1206.webp).
const { C, PAPEL, FONDO, circ, flecha, trazo, foto, mano, ENTRADA, firma, montar } = require('./estilo-a-mano');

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

const T = {
  '01': foto('f-londres-gallery-noche', 'filter:brightness(.82)') + trazo(circ(438, 480, 92, 215) + flecha(560, 905, 690, 850, 528, 640)) + mano(110, 900, 86, 'esto es gratis') + mano(110, 1010, 86, 'y los viernes, hasta las 9', -2) + mano(112, 1130, 58, '(y hay otros tres así en Londres)', -2),
  '02': foto('f-londres-british', 'filter:brightness(.86)') + trazo(circ(520, 480, 235, 285) + flecha(235, 800, 120, 720, 268, 590)) + mano(80, 812, 92, 'él te espera') + ficha(M[0]),
  '03': foto('f-londres-gallery', 'filter:brightness(.84)') + trazo(circ(552, 395, 235, 195) + flecha(330, 700, 215, 620, 318, 520)) + mano(90, 725, 88, 'sí, de noche también se entra') + ficha(M[1]),
  '04': foto('f-londres-tate', 'filter:brightness(.8);transform-origin:0 0;transform:translate(-90px,-262px) scale(1.2)') + trazo(circ(635, 822, 86, 124) + flecha(400, 715, 440, 835, 528, 830)) + mano(110, 520, 92, 'este eres tú,<br>un viernes por la noche') + ficha(M[2]),
  '05': foto('f-londres-va', 'filter:brightness(.84)') + trazo(circ(765, 680, 262, 246) + flecha(700, 318, 870, 318, 846, 412)) + mano(440, 95, 88, 'tu grupo, pensando<br>dónde cenar') + ficha(M[3]),
  '06': mapa(),
  '07': foto('f-londres-va-torre', 'filter:brightness(.72)') + `<img src="${C}plan-londres-tate-1206.webp" style="position:absolute;left:50px;top:452px;width:980px;border-radius:44px;box-shadow:0 20px 50px #0009;transform:rotate(-1.2deg)">` + trazo(circ(535, 737, 205, 76, '#D6382E')) + trazo(flecha(330, 985, 330, 860, 420, 826)) + mano(90, 170, 104, 'y cuando estés dentro,') + mano(90, 985, 104, 'dale aquí y te lo cuenta') + firma('Desde 2,99 € el viaje.'),
};
montar('londres', T);
