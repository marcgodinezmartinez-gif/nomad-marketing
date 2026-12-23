// Sorteo de Reyes: tres viajes de Nomad, uno de cada precio (2,99, 4,99 y 6,99 €). Cuatro tarjetas a mano.
//   node piezas/carruseles/sorteo-reyes.js [01 …]     (desde la raíz del repo; necesita Playwright y ffmpeg)
// El texto y las bases están en README.md. La tarjeta 3 lleva una captura de la app sin tocar.
const { U, C, PAPEL, TINTA, GRIS, VERDE, circ, flecha, trazo, foto, mano, lin, montar } = require('./estilo-a-mano');
const CORONA = lin('<path d="m3 7 4.5 4L12 4l4.5 7L21 7l-2 11H5L3 7Z" fill="currentColor"/>', 15);
const app = (h, x = '') => `<div class="app" style="zoom:2.76;left:14.5px;bottom:15px;width:362px"><div class="tarj" style="${x}">${h}</div></div>`;
const rey = (n, d, s) => `<div class="rey"><i class="nodo">${CORONA}</i><div style="flex:1"><b>${n}</b><div class="cap">${s}</div></div><span class="v">${d}</span></div>`;
const paso = (n, t, s, x = '') => `<div class="rey"><i class="nodo">${n}</i><div style="flex:1"><b>${t}</b><div class="cap">${s}</div></div>${x}</div>`;
const T = {
  '01': foto('f-marruecos-caravana', 'filter:brightness(.8)') + trazo(circ(606, 745, 128, 74) + flecha(330, 505, 300, 660, 462, 730)) + mano(74, 110, 134, 'ya vienen los Reyes', -3) + mano(82, 300, 134, 'y traen tres viajes', -3)
    + app(`<div style="flex:1"><b style="font-size:20px;line-height:25px">Sorteo de Reyes</b><div class="cap" style="font-size:13.5px;margin-top:3px">Tres viajes en Nomad: el plan, el mapa y la guía que te lo cuenta</div></div><div class="chip"><u>HASTA EL</u><em>5</em><span>de enero</span></div>`),
  '02': foto('f-jordania-camellos', 'filter:brightness(.84)') + trazo(flecha(236, 462, 214, 510, 262, 548) + flecha(556, 402, 560, 430, 548, 468) + flecha(864, 442, 880, 480, 846, 520)) + mano(70, 80, 112, 'tres Reyes, tres viajes', -3) + mano(140, 370, 84, 'Melchor') + mano(470, 312, 84, 'Gaspar') + mano(760, 352, 84, 'Baltasar')
    + app(rey('Un viaje corto', 'hasta 3 días', 'Lo trae Melchor') + rey('Una semana', 'hasta 7 días', 'Lo trae Gaspar') + rey('Un viajazo', 'hasta 30 días', 'Lo trae Baltasar'), 'display:block;padding:7px 14px 7px 15px'),
  '03': foto('f-paris-eiffel', 'filter:brightness(.62)') + `<img src="${C}plan-paris-dic-680.webp" style="position:absolute;left:112px;top:206px;width:856px;border-radius:52px;box-shadow:0 20px 50px #0009;transform:rotate(-1.2deg);clip-path:inset(0 0 772px 0 round 52px)">` + trazo(circ(502, 779, 150, 56, '#D6382E', 10)) + mano(70, 66, 112, 'esto es lo que te traen', -3) + mano(676, 752, 68, 'dale aquí y<br>te lo cuenta', -4, 'roja') + mano(90, 1098, 104, 'los vuelos,<br>pídeselos a tu madre', -3),
  '04': foto('f-jordania-camello-cara', 'filter:brightness(.88)') + trazo(circ(536, 736, 112, 62) + flecha(770, 215, 960, 480, 662, 700)) + mano(110, 60, 116, 'este ya ha comentado', -3)
    + app(paso(1, 'Sigue a @app.nomad', 'Si ya nos sigues, medio viaje hecho', `<img src="${U}banco/marca/icono-app.png" style="width:29px;border-radius:7px">`) + paso(2, 'Comenta adónde irías y con quién', 'Un comentario por persona') + paso(3, 'Hasta el 5 de enero, a las 20:00', 'El 6 decimos los tres nombres') + `<div class="cap leg">Es gratis. Mayores de 18, en España. Bases en el texto. Instagram no patrocina, avala ni administra este sorteo.</div>`, 'display:block;padding:4px 14px 7px 15px').replace('class="app"', 'class="app pasos"'),
};
montar('sorteo-reyes', T, `
.rey{display:flex;align-items:center;gap:11px;height:46px}.rey+.rey{border-top:1px solid rgba(20,18,15,.07)}.rey b{font-size:15.5px;line-height:19px}.nodo svg{display:block}
.v{height:27px;line-height:26px;padding:0 12px;border-radius:14px;font-size:12.5px;font-weight:600;background:rgba(15,118,110,.1);border:1px solid rgba(15,118,110,.2);color:${VERDE}}
.pasos .rey{height:42px}
.leg{font-size:9.6px;line-height:12.5px;border-top:1px solid rgba(20,18,15,.07);padding-top:5px}`);
