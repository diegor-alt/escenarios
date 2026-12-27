// a qué velocidad va la cabeza en pantalla (altos de pantalla por pantalla recorrida) en cada décima del recorrido
const {chromium} = require('playwright');
const fs = require('fs'), http = require('http'), path = require('path');
const D = '/home/user/medusa/web', T0 = {'.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.png': 'image/png', '.css': 'text/css', '.webp': 'image/webp'};
(async () => {
  const s = http.createServer((q, r) => {
    const f = path.join(D, decodeURIComponent(q.url.split('?')[0]));
    if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, {'content-type': T0[path.extname(f)] || 'application/octet-stream'}); fs.createReadStream(f).pipe(r);
  }).listen(0);
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  await Promise.all([[390, 844], [960, 540]].map(async ([w, h]) => {
    const p = await b.newPage({viewport: {width: w, height: h}}); p.on('pageerror', e => console.log('ERR', e.message));
    await p.goto(`http://localhost:${s.address().port}/prueba_viaje.html?px=1&s=1`); await p.waitForFunction('window.listo', null, {timeout: 50000});
    const R = await p.evaluate(() => {
      const {escena, X} = T.prueba, S = T.S, c = T.c, v = X.cabeza.clone(), o = []; S.quieto = true; let a = null, ac = 0, n = 0;
      for (let i = 155; i <= 1010; i++) { S.s = i / 100; escena(); v.copy(X.cabeza).project(c); const q = [v.x * .5 * S.W / S.H, v.y * .5]; if (a) { ac += Math.hypot(q[0] - a[0], q[1] - a[1]); n++; } a = q; if (i % 10 === 0) { o.push([(i / 100).toFixed(1), (ac / n * 100).toFixed(1)].join(':')); ac = n = 0; } }
      return o.join(' ');
    });
    console.log(w + 'x' + h, R); await p.close();
  }));
  await b.close(); s.close();
})();
