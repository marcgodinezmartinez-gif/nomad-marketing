// node portada-hd.js <vídeo> <salida.jpg> : la portada en foto fija, a 2160×3840 (la función `portada` de cada vídeo).
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'); const [, , v, f] = process.argv;
const tipo = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.ttf': 'font/ttf' };
(async () => {
  const s = http.createServer((q, r) => { const g = path.join(__dirname, decodeURIComponent(q.url.split('?')[0])); fs.readFile(g, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': tipo[path.extname(g)] || 'application/octet-stream' }); r.end(b); }); }).listen(0), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage(); p.on('pageerror', e => { console.log('ERROR', e.message); process.exit(1); });
  await p.goto(`http://localhost:${s.address().port}/index.html?v=${v}`); for (let i = 0; i < 600 && !(await p.evaluate(() => window.listo)); i++) await p.waitForTimeout(100);
  const u = await p.evaluate(v => import(`./${v}.js`).then(m => m.portada()), v); fs.writeFileSync(f, Buffer.from(u.split(',')[1], 'base64')); console.log(f, fs.statSync(f).size); await b.close(); s.close();
})();
