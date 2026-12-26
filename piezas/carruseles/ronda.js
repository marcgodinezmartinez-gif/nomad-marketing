// UNA PARADA CON NOMAD, 1: Ronda. El trozo que queda del puente que se cayó.
//   node piezas/carruseles/ronda.js [01 08 …]     (desde la raíz del repo; necesita Playwright y ffmpeg)
// Cada tarjeta es un paso de una parada: dónde ponerte, qué mirar, la historia y la siguiente. El vídeo, en ../a-mano-video/parada.
// Los datos y las fuentes, en piezas/carruseles/README.md. Las fotos, en banco/fotos/creditos.json.
const { U, VERDE, circ, flecha, trazo, foto, mano, firma, montar } = require('./estilo-a-mano');
const ROJO = '#D6382E', ORO = '#FFD9A0', sombra = (a, b, h) => `<div class="s" style="${a}:0;height:${h}px;background:linear-gradient(to ${a === 'top' ? 'bottom' : 'top'},rgba(12,10,8,${b}),rgba(12,10,8,0))"></div>`;
const az = s => { const v = Math.sin(s * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v) - .5; };
const ficha = (n, b, p, y) => `<div class="app" style="zoom:2.55;left:28px;top:${Math.round(y / 2.55)}px;width:368px"><div class="tarj"><i class="nodo">${n}</i><div><b>${b}</b><p>${p}</p></div></div></div>`;
// El arco de 1735 sobre la foto del mirador, piedra a piedra. q = segundos desde que se cae (0: en pie). Las cuentas son las del vídeo.
const arco = (q = 0) => { const N = 23, P = (u, v) => [u * 1080, (v * 2700 - 9) * .6], O = [.365, .572], pt = (g, k) => { const x = O[0] - (.375 + k) * Math.cos(g); return P(x, O[1] + (x < O[0] ? .035 * (1 - Math.sin(g)) : 0) - (.252 + k * .72) * Math.sin(g)); };
  return trazo(Array.from({ length: N }, (_, i) => { const a = i / N * Math.PI, b = (i + 1) / N * Math.PI, p = [pt(a, 0), pt(b, 0), pt(b, .05), pt(a, .05)], r = Math.abs(i - (N - 1) / 2) / (N / 2), t = i < 1 || i > N - 2 ? 0 : Math.max(0, q - r * .34 - .03 * (az(i) + .5)), c = [(p[0][0] + p[2][0]) / 2, (p[0][1] + p[2][1]) / 2];
    return `<path d="M${p.map(z => z.map(Math.round)).join('L')}Z" fill="rgba(247,233,205,.9)" stroke="rgba(70,52,30,.85)" stroke-width="5" transform="translate(${az(i + 3) * 210 * t} ${1500 * t * t}) rotate(${az(i + 9) * 400 * t} ${c})"/>`; }).join('')); };
const T = {
  '01': foto('f-ronda-dos') + sombra('top', .62, 620) + sombra('bottom', .72, 560) + mano(70, 58, 186, 'En esta foto', -2) + mano(66, 226, 172, 'hay dos puentes', -2)
    + mano(300, 860, 168, 'uno se cayó', -3, 'roja') + `<div class="firma"><img src="${U}banco/marca/icono-app.png"><div><b>Una parada con Nomad</b><span>Ronda · Puente Nuevo</span></div></div>`,
  '02': foto('f-ronda-dos', 'filter:brightness(.8)') + sombra('top', .5, 560) + mano(66, 60, 190, 'ponte aquí', -3)
    + trazo(`<path d="M170 560V500H232M910 560V500H848M170 940V1000H232M910 940V1000H848" stroke="#fff" stroke-width="11"/>`) + mano(196, 846, 92, 'todos hacen esta foto', -2) + ficha(1, 'Mirador de Aldehuela', 'Al acabar el puente, en el casco antiguo. Ve por la mañana: le da el sol.', 1046),
  '03': foto('f-ronda-trozo') + sombra('bottom', .85, 640)
    + trazo(circ(626, 700, 196, 218, '#fff', 13) + flecha(330, 392, 300, 520, 432, 590, '#fff', 12)) + mano(196, 262, 150, 'mira aquí', -4)
    + mano(62, 990, 106, 'debajo de las terrazas hay', -2) + mano(62, 1100, 106, 'un trozo de arco que no', -2) + mano(62, 1210, 106, 'lleva a ninguna parte', -2),
  '04': foto('f-ronda-dos') + arco() + sombra('top', .35, 460) + sombra('bottom', .85, 560) + `<div class="gz"><u>Gazeta de Madrid, 24 de mayo de 1735</u>«…el mayor, y mas especial Puente,<br>que ay, no solo en esta Monarquìa,<br>sino en Europa…»</div>`
    + mano(62, 996, 102, 'es lo que queda del primero:', -2) + mano(62, 1104, 102, 'un solo arco, de lado a lado,', -2) + mano(62, 1212, 102, 'hecho en ocho meses', -2),
  '05': foto('f-ronda-dos') + arco(.52) + sombra('bottom', .85, 560) + mano(172, 930, 210, 'se hundió', -3, 'roja') + mano(180, 1160, 84, 'cuentan que murieron', -2) + mano(180, 1238, 84, 'unas 50 personas', -2),
  '06': foto('f-ronda-lado', 'filter:brightness(.86)') + sombra('top', .5, 500) + sombra('bottom', .85, 520)
    + trazo(`<path d="M536 868V806A58 58 0 0 1 652 806V868" stroke="#fff" stroke-width="14"/><path d="M458 806A136 136 0 0 1 730 806" stroke="${ORO}" stroke-width="12" stroke-dasharray="26 24"/>` + flecha(300, 480, 330, 610, 476, 690, ORO, 11) + flecha(836, 962, 760, 960, 672, 880, '#fff', 11))
    + mano(62, 84, 112, 'por eso éste es así:', -2) + mano(130, 380, 104, 'antes, unos 35 metros', -2) + mano(690, 966, 104, 'ahora, 15', -2)
    + mano(62, 1104, 108, 'todo lo demás es piedra,', -2) + mano(62, 1216, 108, '98 metros hasta el río', -2),
  '07': foto('f-ronda-abajo') + sombra('bottom', .88, 640) + trazo(circ(196, 560, 100, 100) + circ(512, 640, 92, 92) + `<path d="M334 586L386 594M330 616L384 624" stroke="#fff" stroke-width="11"/>`)
    + mano(62, 896, 108, 'parece que sale de la roca:', -2) + mano(62, 1008, 108, 'es la misma piedra, subida', -2) + mano(62, 1120, 108, 'desde el fondo del Tajo', -2) + mano(62, 1240, 92, 'tardaron más de 30 años', -2),
  '08': foto('f-ronda-ventana') + sombra('top', .3, 300) + sombra('bottom', .5, 500) + trazo(circ(535, 490, 118, 150) + `<path d="M504 436V566M526 430V570M548 430V570M570 436V566M492 476H582M492 528H582" stroke="#fff" stroke-width="10"/>`)
    + mano(62, 778, 104, 'esa ventana era una cárcel', -2) + mano(66, 890, 104, 'y hoy se puede entrar', -2) + ficha(2, 'Centro de Interpretación', 'Se baja por el lado del Parador. Se paga entrada: horario en turismoderonda.es.', 1046),
  '09': foto('f-ronda-tajo') + sombra('top', .5, 480) + mano(62, 66, 130, 'y ahora, míralo', -2) + mano(62, 200, 130, 'desde abajo', -2) + ficha(3, 'Arco del Cristo', 'Se baja desde la plaza de María Auxiliadora. Es gratis. Mejor por la tarde.', 900) + mano(62, 1206, 100, 'guárdalo para cuando vayas', -2),
  '10': foto('f-ronda-valle') + sombra('top', .5, 700) + sombra('bottom', .5, 400) + mano(62, 96, 190, '¿qué pueblo', -3) + mano(62, 270, 160, 'te cuento ahora?', -3) + firma('Las paradas de tu viaje, contadas'),
};
module.exports = T;
montar('ronda', T, `.s{position:absolute;left:0;right:0}.m.roja{color:${ROJO}}
.gz{position:absolute;left:92px;top:62px;width:896px;padding:22px 30px 30px;background:#F1E6CE;border-radius:6px;transform:rotate(-2deg);font:400 58px/66px Ser;color:#2B2114;text-align:center;box-shadow:0 12px 34px #0007}.gz u{display:block;font-size:37px;line-height:46px;color:#5B4A31;text-decoration:none;border-bottom:2px solid #5B4A31;margin-bottom:14px;padding-bottom:8px}
.app .tarj{align-items:flex-start;gap:12px;padding:15px 16px 16px}.app b{display:block;font-size:19px;line-height:24px}.app p{font-size:15.5px;line-height:21px;margin-top:3px}`);
