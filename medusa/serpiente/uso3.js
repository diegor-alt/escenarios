// uso real de la web nueva: node uso3.js raton|compra|movil
const {chromium} = require('playwright'), fs = require('fs'), http = require('http'), path = require('path');
const D = process.env.D || '/home/user/medusa/web', S = '/tmp/claude-0/s/805329790446/scratchpad/w/', modo = process.argv[2];
(async () => {
  const T = {'.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp'};
  const s = http.createServer((q, r) => { const f = path.join(D, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { console.log('404', q.url); r.writeHead(404); return r.end(); } r.writeHead(200, {'content-type': T[path.extname(f)] || 'application/octet-stream'}); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}), mov = modo === 'movil';
  const p = await b.newPage({viewport: mov ? {width: 390, height: 780} : {width: 1100, height: 660}, hasTouch: mov, isMobile: mov});
  let mal = 0; p.on('console', m => { if (/error|warn/i.test(m.type()) && !/GPU stall/.test(m.text())) { mal++; console.log(m.text().slice(0, 300)); } }); p.on('pageerror', e => { mal++; console.log('ERR', e.message); });
  await p.goto(`http://localhost:${s.address().port}/index.html`); await p.waitForFunction('window.listo', null, {timeout: 60000});
  const foto = n => p.screenshot({path: `${S}${modo}_${n}.png`}), va = async (k, n = 90) => { await p.evaluate(([k, n]) => { scrollTo({top: k * document.querySelector('.fijo').clientHeight, behavior: 'instant'}); for (let i = 0; i < n; i++) listo.paso(.04); }, [k, n]); await p.waitForTimeout(500); };
  const cabeza = () => p.evaluate(() => { const v = listo.S.suelta.cabeza.clone().project(listo.c); return [Math.round((v.x * .5 + .5) * innerWidth), Math.round((.5 - v.y * .5) * innerHeight)]; });
  if (modo === 'raton') {
    await p.evaluate(() => { for (let i = 0; i < 150; i++) listo.paso(.04); }); await p.mouse.move(850, 420); await p.waitForTimeout(700); await p.evaluate(() => { for (let i = 0; i < 150; i++) listo.paso(.04); }); await p.waitForTimeout(500);
    console.log('ratón 850,420 → cabeza', await cabeza()); await p.mouse.move(180, 330); await p.waitForTimeout(400);
    for (const t of [.5, 1, 2, 3.5]) { await p.evaluate(n => { for (let i = 0; i < n; i++) listo.paso(.04); }, t === .5 ? 12 : t === 1 ? 12 : t === 2 ? 25 : 37); console.log('  ratón 180,330, a los', t, 's', await cabeza()); if (t === 1 || t === 3.5) { await p.waitForTimeout(500); await foto(t === 1 ? 0 : 1); } }
    await p.mouse.move(900, 150); await p.waitForTimeout(300); await p.evaluate(() => { for (let i = 0; i < 110; i++) listo.paso(.04); }); await p.waitForTimeout(500); console.log('ratón 900,150 →', await cabeza()); await foto(2);
    await va(10.4); await p.waitForTimeout(2500); await p.mouse.move(300, 600); await p.waitForTimeout(400); await p.evaluate(() => { listo.S.mirada = [-.5, .8]; }); await p.waitForTimeout(1800); await foto(3);
  } else if (modo === 'compra') {
    for (const [i, k] of ['marquina', 'serpentina'].entries()) { await va(0, 20); await p.click(`#pieHeroe [data-k=${k}]`); await p.waitForTimeout(700); await va(0, 60); await foto(i); }
  } else if (modo === 'pedido') {
    await p.click('.barra nav a[href="#familia"]'); await p.waitForTimeout(1500); await foto(0);
    await p.click('.barra nav a[data-ir=ficha]'); await p.waitForTimeout(2500); await p.click('[data-metal=negro]'); await p.click('[data-tam="56"]'); await p.waitForTimeout(1200); await foto(1);
    await p.click('#anade'); await p.waitForTimeout(900); await foto(2); await p.click('#sigue'); await p.waitForTimeout(1300); await foto(3); await p.click('#fEntrega .principal'); await p.click('#paga'); await p.waitForTimeout(500);
    console.log('pedido', (await p.textContent('.numero')).trim(), 'bolsa', await p.textContent('#cuenta')); await p.keyboard.press('Escape');
    await p.click('.barra nav a[href="#obrador"]'); await p.waitForTimeout(700); console.log('taller arriba', await p.evaluate(() => Math.round(document.querySelector('#obrador').getBoundingClientRect().top)));
  } else {
    await va(0, 170); await foto(0); console.log('ancho', await p.evaluate(() => [document.documentElement.scrollWidth, innerWidth])); await p.click('#abreMenu'); await p.waitForTimeout(700); await foto(1); await p.click('.menu a[href="#familia"]'); await p.waitForTimeout(900); await foto(2);
    await p.click('#abreMenu'); await p.click('.menu a[href="#obrador"]'); await p.waitForTimeout(2600); await foto(3); await p.click('#abreMenu'); await p.click('.menu a[href="#dudas"]'); await p.waitForTimeout(900); await foto(4);
    await p.click('#abreMenu'); await p.click('.menu a[data-ir=ficha]'); await p.waitForTimeout(1800); await p.click('#anade'); await p.waitForTimeout(800); await p.click('#sigue'); await p.waitForTimeout(1200); await foto(5);
  }
  console.log(modo, 'errores', mal); await b.close(); s.close();
})();
