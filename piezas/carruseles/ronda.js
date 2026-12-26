// «Cosas que no sabías de…» 1: Ronda. La cárcel de dentro del Puente Nuevo.
//   node piezas/carruseles/ronda.js [01 08 …]     (desde la raíz del repo; necesita Playwright y ffmpeg)
// Los datos y las fuentes, en piezas/carruseles/README.md. Las fotos, en banco/fotos/creditos.json.
const { VERDE, circ, flecha, trazo, foto, mano, firma, montar } = require('./estilo-a-mano');
const ROJO = '#D6382E', sombra = (a, b, h) => `<div class="s" style="${a}:0;height:${h}px;background:linear-gradient(to ${a === 'top' ? 'bottom' : 'top'},rgba(12,10,8,${b}),rgba(12,10,8,0))"></div>`;
const T = {
  '01': foto('f-ronda-abajo') + sombra('bottom', .78, 720) + mano(70, 52, 62, 'cosas que no sabías de Ronda', -2)
    + trazo(circ(618, 320, 60, 76) + flecha(420, 352, 466, 280, 540, 304)) + mano(296, 350, 84, 'aquí', -5)
    + mano(62, 1030, 128, 'dentro de este puente', -2) + mano(62, 1156, 128, 'hubo una cárcel', -2),
  '02': foto('f-ronda-ventana') + sombra('bottom', .8, 640)
    + trazo(circ(535, 490, 104, 136)) + mano(62, 980, 138, 'la celda estaba aquí', -2) + mano(64, 1130, 92, 'el puente mide 98 metros', -2) + mano(64, 1232, 92, 'vistas no les faltaban', -2),
  '03': foto('f-ronda-arcos') + sombra('bottom', .72, 620)
    + trazo(circ(226, 596, 66, 84) + flecha(520, 860, 470, 720, 316, 640)) + mano(400, 872, 118, 'luego, un mesón', -3)
    + mano(62, 1086, 96, 'donde nadie quería entrar,', -2) + mano(62, 1188, 96, 'la gente pedía mesa', -2),
  '04': foto('f-ronda-aire') + sombra('bottom', .82, 760) + sombra('top', .4, 300)
    + mano(62, 896, 122, 'y éste es el segundo', -2) + mano(64, 1036, 92, 'el primero se cayó en 1741,', -2) + mano(64, 1134, 92, 'a los seis años', -2) + mano(64, 1232, 92, 'murieron unas 50 personas', -2),
  '05': foto('f-ronda-lado') + sombra('top', .45, 640)
    + mano(62, 74, 98, 'con el nuevo no hubo prisa:', -2) + mano(62, 194, 158, '34 años de obras', -3) + trazo(flecha(700, 420, 712, 520, 628, 612)),
  '06': foto('f-ronda-tajo') + sombra('bottom', .82, 700)
    + mano(62, 70, 96, 'dicen que el arquitecto', -2) + mano(62, 170, 96, 'se cayó desde aquí', -2) + mano(560, 300, 210, 'no', -8, 'roja')
    + mano(62, 1090, 100, 'murió en Málaga,', -2) + mano(62, 1196, 100, 'nueve años después', -2),
  '07': foto('f-ronda-ventana', 'object-position:50% 100%;filter:brightness(.55)') + mano(62, 84, 128, 'y la celda se visita', -2)
    + `<div class="app" style="zoom:2.55;left:28px;top:118px;width:368px">
      <div class="tarj"><i class="nodo">1</i><div><b>La celda</b><p>Se llama Centro de Interpretación del Puente Nuevo. Se entra desde arriba.</p></div></div>
      <div class="tarj"><i class="nodo">2</i><div><b>El pie del puente</b><p>Se baja por el Desfiladero del Tajo.</p></div></div>
      <div class="tarj"><i class="nodo">3</i><div><b>Antes de ir</b><p>Horarios y precios, en turismoderonda.es.</p></div></div></div>` + mano(62, 1206, 92, 'guárdalo para cuando vayas', -2),
  '08': foto('f-ronda-valle') + sombra('top', .5, 700) + sombra('bottom', .5, 400)
    + mano(62, 96, 170, '¿y tu pueblo?', -3) + mano(66, 300, 96, 'dinos cuál es:', -2) + mano(66, 400, 96, 'contamos uno cada semana', -2) + firma('Lo que hay detrás de cada sitio'),
};
module.exports = T;
montar('ronda', T, `.s{position:absolute;left:0;right:0}.m.roja{color:${ROJO}}
.app .tarj{margin-bottom:11px;align-items:flex-start;gap:12px;padding:15px 16px 16px}.app b{display:block;font-size:19px;line-height:24px}.app p{font-size:15.5px;line-height:21px;margin-top:3px}`);
