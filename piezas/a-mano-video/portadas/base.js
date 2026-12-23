// node piezas/a-mano-video/portadas/base.js <vídeo> <segundo> : la escena como foto fija a 2160×3840, en base-<vídeo>.jpg
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'); const [, , v, t] = process.argv, D = path.join(__dirname, '../3d');
const tipo = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.ttf': 'font/ttf' };
(async () => {
  const s = http.createServer((q, r) => fs.readFile(path.join(D, decodeURIComponent(q.url.split('?')[0])), (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': tipo[path.extname(q.url.split('?')[0])] || 'application/octet-stream' }); r.end(b); })).listen(0);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage(); p.on('pageerror', e => { console.log('ERROR', e.message); process.exit(1); });
  await p.goto(`http://localhost:${s.address().port}/index.html?v=${v}`); await p.waitForFunction(() => window.listo, null, { timeout: 90000 });
  const u = await p.evaluate(t => window.portada(t), +t); fs.writeFileSync(path.join(__dirname, `base-${v}.jpg`), Buffer.from(u.split(',')[1], 'base64')); await b.close(); s.close();
})();
