// la página usada con el dedo de verdad: node uso.js parte   (partes: baja | gira | medida | quieto | sinwebgl)
const {chromium} = require('playwright');
const fs = require('fs'), http = require('http'), path = require('path');
const D = '/home/user/medusa/web', S = '/tmp/claude-0/s/805329790446/scratchpad/w/', T0 = {'.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.png': 'image/png', '.css': 'text/css', '.webp': 'image/webp'};
const parte = process.argv[2], t0 = Date.now(), di = (...a) => console.log(((Date.now() - t0) / 1000).toFixed(1), ...a);
(async () => {
  const s = http.createServer((q, r) => {
    const f = path.join(D, decodeURIComponent(q.url.split('?')[0]));
    if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, {'content-type': T0[path.extname(f)] || 'application/octet-stream'}); fs.createReadStream(f).pipe(r);
  }).listen(0);
  const args = parte === 'sinwebgl' ? ['--disable-gpu', '--disable-3d-apis'] : ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
  const b = await chromium.launch({args}), p = await b.newPage({viewport: {width: 390, height: 760}, deviceScaleFactor: 1, hasTouch: true, isMobile: true, reducedMotion: parte === 'quieto' ? 'reduce' : 'no-preference'});
  p.on('console', m => /error|warn/i.test(m.type()) && !/GPU stall/.test(m.text()) && di(m.text().slice(0, 300))); p.on('pageerror', e => di('ERR', e.message, e.stack?.slice(0, 200))); p.on('response', r => r.status() > 399 && di(r.status(), r.url()));
  await p.goto(`http://localhost:${s.address().port}/index.html`); await p.waitForFunction('window.listo', null, {timeout: 50000}); di('listo');
  const cdp = await p.context().newCDPSession(p), foto = n => p.screenshot({path: S + 'u_' + parte + n + '.png'}), espera = ms => p.waitForTimeout(ms);
  const dedo = async (x, y, dx, dy, ms = 500, n = 10) => { const m = (type, x, y) => cdp.send('Input.dispatchTouchEvent', {type, touchPoints: type === 'touchEnd' ? [] : [{x, y}]}); await m('touchStart', x, y); for (let i = 1; i <= n; i++) { await m('touchMove', x + dx * i / n, y + dy * i / n); await espera(ms / n); } await m('touchEnd'); };
  const est = () => p.evaluate(() => { const S = window.listo.S; return S ? {y: Math.round(scrollY), s: +S.s.toFixed(2), mira: S.mirada.map(v => +v.toFixed(2)), giro: +S.giro.toFixed(2), alt: +S.alt.toFixed(2), acer: +S.acer.toFixed(2), foco: +S.foco.toFixed(2), piedra: S.piedra} : {y: scrollY}; });
  const va = u => p.evaluate(u => { const a = document.querySelector('.fijo').clientHeight; scrollTo({top: u * a, behavior: 'instant'}); }, u);
  if (parte === 'baja') {
    di('inicio', JSON.stringify(await est())); await p.touchscreen.tap(200, 330); await espera(700); await foto(0);
    for (let i = 0; i < 5; i++) { await dedo(120 + i * 40, 620, 0, -520, 350, 6); await espera(500); di('arrastre', i, JSON.stringify(await est())); } await foto(1);
    await va(2.9); await espera(1500); await dedo(300, 420, -160, 0, 500, 5); di('mirando a la izquierda', JSON.stringify(await est())); await foto(2);
    await va(5.95); await espera(1500); di('casa', JSON.stringify(await est())); await p.evaluate(() => document.querySelector('#personaliza').click()); await espera(9500); di('tras Personalízala', JSON.stringify(await est())); await foto(3);
  }
  if (parte === 'gira') {
    await va(11.02); await espera(2500); di('ficha', JSON.stringify(await est())); await dedo(300, 250, -150, 0, 500, 6); await espera(900); di('girado', JSON.stringify(await est())); await foto(0);
    for (const v of ['arriba', 'grifo']) { await p.evaluate(v => document.querySelector(`[data-vista=${v}]`).click(), v); await espera(2600); di(v, JSON.stringify(await est())); await foto(v); }
    await p.evaluate(() => { document.querySelector('.ficha [data-metal=negro]').click(); document.querySelectorAll('.ficha .piedras button')[2].click(); document.querySelector('[data-tam="56"]').click(); }); await espera(3000); di('alicante, bronce, 56', JSON.stringify(await est()), await p.textContent('#precio')); await foto(3);
  }
  if (parte === 'medida') {
    await p.evaluate(() => document.querySelector('#medida').scrollIntoView({behavior: 'instant'})); await espera(3000); await foto(0); di('mesa', await p.evaluate(() => document.querySelector('#taller').parentElement.id));
    await p.evaluate(() => { const r = document.querySelector('#rAn'); r.value = 90; r.dispatchEvent(new Event('input', {bubbles: true})); document.querySelector('[data-forma=ovalado]').click(); }); await espera(2500); await foto(1);
    await va(5.95); await espera(3000); di('vuelta', await p.evaluate(() => document.querySelector('#taller').parentElement.id), JSON.stringify(await est())); await foto(2); await va(0); await espera(2500); di('arriba del todo', JSON.stringify(await est())); await foto(3);
  }
  if (parte === 'quieto' || parte === 'sinwebgl') { await foto(0); for (const [i, u] of [2.9, 5.95, 11.02].entries()) { await va(u); await espera(1500); di(u, JSON.stringify(await est())); await foto(i + 1); } }
  await b.close(); s.close(); di('fin');
})().catch(e => { console.log('FALLO', e.message); process.exit(1); });
