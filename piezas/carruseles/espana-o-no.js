// «¿España o no?»: un juego de siete fotos contra tu cuñado. Sirve para que la gente comente cuántas ha acertado.
//   node piezas/carruseles/espana-o-no.js [01 08 …]     (desde la raíz del repo; necesita Playwright y ffmpeg)
// El sitio de cada foto está comprobado en su página: banco/fotos/creditos.json.
const { U, PAPEL, TINTA, GRIS, VERDE, FONDO, circ, flecha, trazo, foto, mano, lin, montar } = require('./estilo-a-mano');
const S = [
  { f: 'f-espana-maspalomas', si: 1, t: 'Dunas de Maspalomas', s: 'Gran Canaria' },
  { f: 'f-nuevayork-dendur', si: 0, t: 'Templo de Dendur', s: 'Nueva York, dentro de un museo' },
  { f: 'f-espana-frigiliana', si: 1, t: 'Frigiliana', s: 'Málaga' },
  { f: 'f-espana-formentera', si: 1, t: 'Formentera', s: 'Islas Baleares' },
  { f: 'f-marruecos-madrasa', si: 0, t: 'Una madrasa', s: 'Marruecos' },
  { f: 'f-espana-bardenas', si: 1, t: 'Bardenas Reales', s: 'Navarra' },
  { f: 'f-escocia-skye', si: 0, t: 'Isla de Skye', s: 'Escocia' },
];
const ROJO = '#D6382E', SI = lin('<path d="M20 6 9 17l-5-5"/>', 17), NO = lin('<path d="M18 6 6 18M6 6l12 12"/>', 17);
const pregunta = n => `<div class="app" style="zoom:2.76;left:14.5px;bottom:15px;width:362px"><div class="tarj q"><div class="fila" style="justify-content:space-between"><div class="fila"><i class="nodo">${n}</i><b style="font-size:20px;line-height:25px">¿España?</b></div><span class="cap" style="font-size:13.5px">${n} de 7</span></div><div class="op"><span>${SI}Sí</span><span>${NO}No</span></div></div></div>`;
const cu = (x, y, t, s = 92, r = -3) => mano(x + 4, y, 60, 'tu cuñado:', r) + mano(x, y + 58, s, t, r);
const luz = b => `filter:brightness(${b})`;
const T = {
  '01': foto(S[0].f, luz(.8)) + trazo(circ(520, 470, 215, 92) + flecha(800, 728, 850, 610, 742, 528)) + mano(74, 104, 152, '¿esto es España?', -3) + mano(170, 745, 104, 'tu cuñado dice que no', -3) + pregunta(1),
  '02': foto(S[1].f, luz(.84)) + trazo(circ(262, 672, 150, 226) + flecha(620, 425, 640, 560, 432, 610)) + cu(330, 176, '“ese está en Madrid.<br>es el del atardecer”', 92) + pregunta(2),
  '03': foto(S[2].f, luz(.84)) + trazo(circ(912, 425, 92, 104) + flecha(660, 235, 800, 200, 868, 300)) + cu(70, 110, '“Grecia. fíjate<br>en las ventanas”', 98) + pregunta(3),
  '04': foto(S[3].f, luz(.84)) + trazo(circ(480, 590, 330, 84) + flecha(560, 330, 690, 380, 610, 486)) + cu(80, 96, '“el Caribe. aquí el agua<br>no es de ese color”', 98) + pregunta(4),
  '05': foto(S[4].f, luz(.7)) + trazo(circ(676, 512, 92, 146) + flecha(560, 150, 720, 170, 706, 340)) + cu(60, 96, '“Marruecos,<br>que yo he estado”', 98) + pregunta(5),
  '06': foto(S[5].f, luz(.82)) + trazo(circ(585, 560, 250, 165) + flecha(330, 310, 270, 380, 356, 455)) + cu(80, 60, '“Arizona. lo he visto<br>en mil películas”', 98) + pregunta(6),
  '07': foto(S[6].f, luz(.84)) + trazo(circ(190, 500, 150, 150) + flecha(590, 372, 560, 480, 366, 500)) + cu(330, 84, '“Asturias,<br>de toda la vida”', 104) + pregunta(7),
  '08': `<div class="t" style="background:${FONDO}"></div><div class="app" style="zoom:2.6866;left:0;top:0;width:402px;padding:17px 18px 0"><div class="fila" style="justify-content:space-between;align-items:baseline;margin-bottom:5px"><span class="serif" style="font-size:30px;line-height:33px">Soluciones</span><span class="cap" style="font-size:13.5px">4 de 7 son España</span></div>${S.map(s => `<div class="sol"><img src="${U}banco/fotos/post/${s.f}.jpg"><div style="flex:1"><b>${s.t}</b><div class="cap">${s.s}</div></div><span class="v ${s.si ? 'si' : ''}">${s.si ? 'España' : 'No'}</span></div>`).join('')}</div>`
    + trazo(circ(944, 744, 106, 50, ROJO, 9), 'filter:none') + mano(488, 706, 58, 'aquí ha acertado', -3, 'roja lisa')
    + mano(62, 1106, 118, 'tu cuñado, una. ¿y tú?', -2, 'tinta') + mano(66, 1236, 62, 'dilo en comentarios', -2, 'tinta') + `<div class="pie"><img src="${U}banco/marca/icono-app.png"><b>Nomad: guía de viajes</b></div>`,
};
module.exports = T;
montar('espana-o-no', T, `
.q{display:block;padding:14px 14px 14px 15px}.op{display:flex;gap:9px;margin-top:12px}.op span{flex:1;height:46px;border-radius:23px;display:flex;align-items:center;justify-content:center;gap:7px;background:rgba(15,118,110,.1);border:1px solid rgba(15,118,110,.22);color:${VERDE};font-size:17px;font-weight:600}
.m.lisa{text-shadow:none}
.sol{display:flex;align-items:center;gap:12px;height:49.5px}.sol img{width:42px;height:42px;border-radius:11px;object-fit:cover}.sol b{font-size:15.5px;line-height:19px}.v{min-width:64px;text-align:center;padding:0 12px;height:27px;line-height:26px;border-radius:14px;font-size:12.5px;font-weight:600;background:rgba(20,18,15,.08);color:${GRIS}}.v.si{background:${VERDE};color:${PAPEL}}
.pie{position:absolute;right:50px;bottom:40px;display:flex;align-items:center;gap:16px;font-size:30px;color:${TINTA}}.pie img{width:60px;border-radius:14px}`);
