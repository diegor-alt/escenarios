// compra de prueba en la página real: node compra.js ancho alto dpr salida
const {chromium} = require('playwright');
const fs = require('fs'), http = require('http'), path = require('path');
const D = '/home/user/medusa/web', T = {'.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.png': 'image/png', '.css': 'text/css', '.webp': 'image/webp'};
(async () => {
  const s = http.createServer((q, r) => {
    const f = path.join(D, decodeURIComponent(q.url.split('?')[0]));
    if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, {'content-type': T[path.extname(f)] || 'application/octet-stream'}); fs.createReadStream(f).pipe(r);
  }).listen(0);
  const [w, h, d, o] = process.argv.slice(2), mv = +w < 800;
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  const p = await b.newPage({viewport: {width: +w, height: +h}, deviceScaleFactor: +d, hasTouch: mv, isMobile: mv});
  p.on('console', m => /error|warn/i.test(m.type()) && !/GPU stall/.test(m.text()) && console.log(m.text().slice(0, 500)));
  p.on('pageerror', e => console.log('ERR', e.message)); p.on('response', r => r.status() > 399 && console.log(r.status(), r.url()));
  await p.goto(`http://localhost:${s.address().port}/index.html`); await p.waitForFunction('window.listo', null, {timeout: 50000});
  await p.evaluate(() => { const a = document.querySelector('.fijo').clientHeight; scrollTo({top: 11.02 * a, behavior: 'instant'}); });
  await p.waitForTimeout(2500); await p.screenshot({path: o + '0.png'});
  const pasos = ['#anade', '#sigue', '#fEntrega .principal', '#paga'], pausa = [1600, 2200, 1200, 1200];
  for (let i = 0; i < 4; i++) { await p.evaluate(q => document.querySelector(q).click(), pasos[i]); await p.waitForTimeout(pausa[i]); await p.screenshot({path: o + (i + 1) + '.png'}); }
  await b.close(); s.close();
})();
