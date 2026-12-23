// Las portadas de los reels, a mano sobre un fotograma sin rótulos. Desde la raíz del repo: node piezas/a-mano-video/portadas/portadas.js
// 2160×3840. En la cuadrícula del perfil se ve el centro (de y=240 a y=1680): todo el texto va dentro.
const { U, circ, flecha, mano, montar } = require('../../carruseles/estilo-a-mano');
const base = n => `<img class="f" src="${U}piezas/a-mano-video/portadas/base-${n}.jpg">`, trazo = s => `<svg viewBox="0 0 1080 1920" class="t">${s}</svg>`;
montar('portadas', {
  louvre: base('louvre') + '<div class="luz"></div>' + trazo(circ(497, 800, 150, 152, '#fff', 13) + flecha(858, 850, 800, 930, 668, 850, '#fff', 13))
    + mano(92, 292, 104, 'en el Louvre,', -3) + mano(82, 388, 202, 'date la vuelta', -3) + mano(734, 676, 78, 'todos<br>miran aquí', -3),
}, `body,.f,.t{height:1920px}.luz{position:absolute;inset:0;background:linear-gradient(#0b142a99,#0b142a55 34%,#0000 46%,#0000 74%,#0004)}`, 1920, 2);
