// El plan de Londres en una imagen, para mandarla por mensaje a quien comente LONDRES en el carrusel.
//   node piezas/carruseles/plan-londres.js     → salida/carruseles/plan-londres/plan-londres.jpg (1080×2170)
// Sale del viaje listo de Londres ya contrastado (piezas/48-horas/londres/CONTRASTE.md, 15-dic; NOMAD, migración 20261218100100).
const { U, PAPEL, TINTA, GRIS, VERDE, FONDO, montar } = require('./estilo-a-mano');
const D = [
  ['Día 1', 'Westminster, el British y el Soho', [
    ['10:30', 'Paseo por Westminster', 'El centro, a pie', ''],
    ['13:15', 'Comida en Dishoom Covent Garden', 'A mediodía se entra sin reserva', '25 £'],
    ['15:00', 'British Museum', 'Mejor con la entrada reservada', 'Gratis'],
    ['18:00', 'Soho y Chinatown', 'Paseo de hora y media', ''],
    ['20:00', 'Cena en Hawksmoor Seven Dials', 'Carne a la parrilla', '50 £']]],
  ['Día 2', 'La Torre, San Pablo y la Tate · mejor si no es domingo', [
    ['9:30', 'Torre de Londres', 'Domingo y lunes abre a las 10:00', '38 £'],
    ['12:15', 'Tower Bridge y el Támesis', 'Por la orilla, hasta el mercado', ''],
    ['13:15', 'Comida en Borough Market', 'Fuera de diciembre cierra los lunes', '13 £'],
    ['14:45', 'Catedral de San Pablo', 'Última entrada a las 16:00. Domingos, no', '27 £'],
    ['16:30', 'Tate Modern', 'La colección es gratis', 'Gratis'],
    ['20:00', 'Cena en Bao Soho', 'Sin reservas y sólo con tarjeta', '24 £']]],
  ['Día 3', 'El V&A, Hyde Park y la National Gallery', [
    ['10:00', 'Victoria and Albert Museum', 'Sin reserva', 'Gratis'],
    ['12:30', 'Hyde Park', 'Se cruza andando', ''],
    ['14:00', 'Comida en Mercato Mayfair', 'Un mercado dentro de una iglesia', '17 £'],
    ['15:45', 'National Gallery', 'Los viernes, hasta las 21:00', 'Gratis'],
    ['18:15', 'Trafalgar Square y el Strand', 'Un paseo antes de cenar', ''],
    ['19:30', 'Cena en Flat Iron Covent Garden', 'El filete de la casa y patatas', '20 £']]],
];
const dia = ([t, s, f]) => `<div class="dia"><span class="serif">${t}</span><span class="cap">${s}</span></div><div class="caja">${f.map(([h, n, c, p]) => `<div class="pl"><span class="h serif">${h}</span><div style="flex:1;min-width:0"><b>${n}</b><div class="cap">${c}</div></div>${p ? `<span class="p ${p === 'Gratis' ? 'g' : ''}">${p}</span>` : ''}</div>`).join('')}</div>`;
montar('plan-londres', { 'plan-londres': `<div class="app" style="zoom:2.6866;left:0;top:0;width:402px;padding:16px 15px 0"><div class="fila" style="justify-content:space-between;align-items:baseline"><span class="serif" style="font-size:29px;line-height:31px">Londres en tres días</span><span class="cap">precios por persona</span></div>${D.map(dia).join('')}<div class="cap" style="margin:10px 2px 0;font-size:10.6px;line-height:14px">Precios y horarios mirados el 15 de diciembre de 2026; los de comer son aproximados. Confírmalos antes de ir.<br>Del 24 al 26 de diciembre cierran los museos.</div></div><div class="pie"><img src="${U}banco/marca/icono-app.png"><b>Nomad: guía de viajes</b></div>` }, `
body{height:2170px;background:${FONDO}}.dia{display:flex;align-items:baseline;gap:8px;margin:9px 2px 4px}.dia .serif{font-size:19px;line-height:21px}.dia .cap{font-size:11px;line-height:14px}
.caja{background:${PAPEL};border:1px solid rgba(20,18,15,.07);border-radius:15px;padding:3px 12px}.pl{display:flex;align-items:center;gap:9px;height:32.6px}.pl+.pl{border-top:1px solid rgba(20,18,15,.07)}.pl b{display:block;font-size:12.6px;line-height:15px;white-space:nowrap}.pl .cap{font-size:10.3px;line-height:12.5px;white-space:nowrap}.pl .h{width:39px;font-size:16.5px}
.p{height:19px;line-height:18.5px;border-radius:10px;padding:0 9px;font-size:11px;font-weight:600;background:rgba(20,18,15,.07);color:${TINTA}}.p.g{background:rgba(15,118,110,.12);color:${VERDE}}
.pie{position:absolute;right:44px;bottom:34px;display:flex;align-items:center;gap:14px;font-size:27px;color:${TINTA}}.pie img{width:52px;border-radius:12px}`, 2170);
