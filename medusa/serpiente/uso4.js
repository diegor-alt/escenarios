// comprobaciones ligeras: node uso4.js pago|quieto|sin3d|vuelve
const {chromium} = require('playwright'), fs = require('fs'), http = require('http'), path = require('path');
const D = process.env.D || '/home/user/medusa/web', S = '/tmp/claude-0/s/805329790446/scratchpad/w/', modo = process.argv[2];
(async () => {
  const T = {'.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp'};
  const s = http.createServer((q, r) => { const f = path.join(D, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { if (!/favicon/.test(q.url)) console.log('404', q.url); r.writeHead(404); return r.end(); } r.writeHead(200, {'content-type': T[path.extname(f)] || 'application/octet-stream'}); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch({args: modo === 'sin3d' ? ['--disable-gpu', '--disable-3d-apis'] : ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  const p = await b.newPage({viewport: {width: 1000, height: 620}, reducedMotion: modo === 'quieto' ? 'reduce' : 'no-preference'});
  p.on('console', m => { if (/error|warn/i.test(m.type()) && !/GPU stall|favicon/.test(m.text())) console.log(modo, m.text().slice(0, 200)); }); p.on('pageerror', e => console.log(modo, 'ERR', e.message));
  if (modo === 'vuelve') await p.addInitScript(() => { window.claude = {hot: {snapshot: f => { window.foto_ = f; }, ready: f => f({y: 14.78, piedra: 'alicante', tam: '56', metal: 'negro'}), data: null}}; });
  await p.goto(`http://localhost:${s.address().port}/index.html`); await p.waitForFunction('window.listo', null, {timeout: 60000});
  const foto = n => p.screenshot({path: `${S}${modo}_${n}.png`});
  if (modo === 'pago') {
    await p.evaluate(() => scrollTo({top: 1e6, behavior: 'instant'})); await p.waitForTimeout(500); await p.evaluate(() => document.querySelector('.obra button').click()); await p.waitForTimeout(700); await p.click('#sigue'); await p.fill('#cCorreo', 'mal'); await p.click('#fEntrega .principal');
    console.log('error visible', await p.isVisible('#e-cCorreo')); await p.fill('#cCorreo', 'a@b.es'); await p.click('#fEntrega .principal'); await p.waitForTimeout(500); await foto(0); await p.click('#paga'); await p.waitForTimeout(500); await foto(1); console.log((await p.textContent('.numero')).trim(), 'bolsa', await p.textContent('#cuenta')); await p.keyboard.press('Escape'); await p.waitForTimeout(600); console.log('cerrado', !(await p.isVisible('.hoja')));
  } else if (modo === 'vuelve') { await p.waitForTimeout(800); console.log(await p.evaluate(() => JSON.stringify([foto_().y, foto_().piedra, foto_().tam, foto_().metal]))); await foto(0); await foto(1); } else { await p.waitForTimeout(1200); await foto(0); await p.evaluate(m => scrollTo({top: innerHeight * (m === 'sin3d' ? 1 : 13.8), behavior: 'instant'}), modo); await p.waitForTimeout(1500); await foto(1); }
  console.log(modo, 'fin'); await b.close(); s.close();
})();
