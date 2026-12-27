// ¿da saltos el recorrido? recorre s en pasos finos sin dibujar y busca tirones en la cabeza (en pantalla) y en la cámara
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
  for (const [w, h] of [[390, 844], [960, 540]]) {
    const p = await b.newPage({viewport: {width: w, height: h}}); p.on('pageerror', e => console.log('ERR', e.message));
    await p.goto(`http://localhost:${s.address().port}/prueba_viaje.html?px=1&s=1`); await p.waitForFunction('window.listo', null, {timeout: 50000});
    const R = await p.evaluate(() => {
      const {escena, P, X} = T.prueba, S = T.S, c = T.c, H = T.H, v = X.cabeza.clone(), W = S.W, A = S.H, d = .01, F = [];
      S.quieto = true; let ymin = 9, ys = 0;
      for (let s = 1.55; s <= 10.1; s += d) {
        S.s = s; escena(); v.copy(X.cabeza).project(c); const cb = [(v.x * .5 + .5) * W, (.5 - v.y * .5) * A]; let q = 1e9;
        for (let i = 0; i < 513; i++) { if (P[i * 3 + 1] < q) q = P[i * 3 + 1]; } if (q < ymin) { ymin = q; ys = s; }
        // distancia entre muestras vecinas: la serpiente no se estira ni se rompe
        let mx = 0; for (let i = 1; i < 513; i++) { const e = Math.hypot(P[i * 3] - P[i * 3 - 3], P[i * 3 + 1] - P[i * 3 - 2], P[i * 3 + 2] - P[i * 3 - 1]); if (i < 200 && e > mx) mx = e; }
        F.push({s, x: cb[0], y: cb[1], cx: c.position.x, cy: c.position.y, cz: c.position.z, mx});
      }
      const tir = [], n = F.length; let fuera = [];
      for (let i = 2; i < n; i++) { const a = F[i - 2], q = F[i - 1], z = F[i], ac = Math.hypot(z.x - 2 * q.x + a.x, z.y - 2 * q.y + a.y), ca = Math.hypot(z.cx - 2 * q.cx + a.cx, z.cy - 2 * q.cy + a.cy, z.cz - 2 * q.cz + a.cz); tir.push([+z.s.toFixed(2), +ac.toFixed(1), +(ca * 1000).toFixed(1), +Math.hypot(z.x - q.x, z.y - q.y).toFixed(1)]); if ((z.x < 0 || z.x > W || z.y < 0 || z.y > A) && z.s > 2) fuera.push(+z.s.toFixed(2)); }
      const g = X.malla.geometry, tri = m => (m.geometry.index ? m.geometry.index.count : m.geometry.attributes.position.count) / 3; let tt = 0; T.e.traverse(o => { if (o.isMesh && o.geometry) tt += tri(o); });
      return {tirones: tir.sort((a, b) => b[1] - a[1]).slice(0, 8), camara: [...tir].sort((a, b) => b[2] - a[2]).slice(0, 5), rapido: [...tir].sort((a, b) => b[3] - a[3]).slice(0, 5), fuera: fuera.length ? [fuera[0], fuera.at(-1), fuera.length] : 0, ymin: [ymin.toFixed(4), ys.toFixed(2)], paso: [Math.max(...F.map(f => f.mx)).toFixed(5)], triangulos: tt, serpiente: tri(X.malla)};
    });
    console.log(w + 'x' + h, JSON.stringify(R)); await p.close();
  }
  await b.close(); s.close();
})();
