// Prueba la Central con datos inventados en una carpeta temporal: node prueba.mjs
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import http from 'node:http'; import assert from 'node:assert/strict';
const T = fs.mkdtempSync(path.join(os.tmpdir(), 'central-')); Object.assign(process.env, { CENTRAL_DATOS: path.join(T, 'datos'), CENTRAL_RAIZ: T, CENTRAL_PRUEBA: '1' });
fs.mkdirSync(process.env.CENTRAL_DATOS); fs.writeFileSync(path.join(T, 'datos/lista.tsv'), 'n\ts\td\tc\tt\tw\te\tp\nTaller <b>Uno</b>: "A/B"\tTalleres y coches\tCalle Falsa 1\t41001\t600000000\tno-existe.invalid\tcaida\t99\nBar Dos\tBares y cafés\tCalle Falsa 2\t41001\t\t\tsin\t40\n');
const { servidor, privada, mira, archivo } = await import('./central.mjs');
const web = http.createServer((q, r) => { if (q.url === '/va') { r.writeHead(302, { location: '/' }); return r.end(); } r.end('<title>Hola</title><meta name=viewport><a href="tel:1">x</a><p>© 2019 Aviso legal Privacidad</p>'); }).listen(0, '127.0.0.1');
await new Promise(r => servidor.listen(0, '127.0.0.1', r)); const P = servidor.address().port, B = 'http://localhost:' + P;
const post = (a, o, h = {}) => fetch(`http://127.0.0.1:${P}/api/${a}`, { method: 'POST', headers: { 'content-type': 'application/json', origin: B, ...h }, body: JSON.stringify(o) }), pide = async (a, o) => { const r = await post(a, o); return [r.status, await r.json()]; };
let n = 0; const ok = (t, f) => Promise.resolve(f()).then(() => { n++; console.log('bien ·', t); });
try {
  const D = await (await fetch(`http://127.0.0.1:${P}/api/todo`)).json(), [a] = D.empresas;
  await ok('lee la lista', () => assert.equal(D.empresas.length, 2));
  await ok('rechaza otras páginas', async () => { assert.equal((await post('cambia', { id: a.id }, { origin: 'https://malo.example' })).status, 403); const s = await new Promise(r => http.get({ port: P, host: '127.0.0.1', path: '/api/todo', headers: { host: 'malo.example' } }, x => { x.resume(); r(x.statusCode); })); assert.equal(s, 403); });
  await ok('guarda estado, nota e historial', async () => { const [c, s] = await pide('cambia', { id: a.id, estado: 'visitada', fecha: '2027-01-05', paso: 'Volver', notas: 'ñ' }); assert.equal(c, 200); assert.equal(s.hist.length, 1); const f = fs.readdirSync(path.join(T, 'Memoria/Empresas')); assert.equal(f.length, 1); assert.match(fs.readFileSync(path.join(T, 'Memoria/Empresas', f[0]), 'utf8'), /siguiente: 2027-01-05[\s\S]*ñ/); });
  await ok('rechaza estados, fechas e importes malos', async () => { for (const m of [{ estado: 'x' }, { fecha: 'mañana' }, { valor: -1 }]) assert.equal((await pide('cambia', { id: a.id, ...m }))[0], 400); });
  await ok('propuesta con total y texto protegido', async () => { const [c, r] = await pide('propuesta', { id: a.id, piezas: [{ t: 'Página web', precio: 1200 }, { t: 'Mantenimiento', mes: 25.5 }], visto: '<script>x', necesito: 'Logo', entrega: '2027-02-01', rev: 2, pago: 'Al entregar' }); assert.equal(c, 200, JSON.stringify(r)); const h = await (await fetch(`http://127.0.0.1:${P}/propuesta/${encodeURIComponent(r.archivo)}`)).text(); assert.match(h, /1\.200 €/); assert.match(h, /25,50 € al mes/); assert.ok(!h.includes('<script>x')); const s = (await (await fetch(`http://127.0.0.1:${P}/api/todo`)).json()).seg[a.id]; assert.equal(s.estado, 'propuesta'); assert.equal(s.valor, 1200); });
  await ok('propuesta sin precio o sin fecha: avisa', async () => { assert.equal((await pide('propuesta', { id: a.id, piezas: [{ t: 'Web' }], entrega: '2027-02-01' }))[0], 400); assert.equal((await pide('propuesta', { id: a.id, piezas: [{ t: 'Web', precio: 1 }] }))[0], 400); });
  await ok('no sale de la carpeta de propuestas', async () => assert.equal((await fetch(`http://127.0.0.1:${P}/propuesta/..%2f..%2fdatos%2fseguimiento.json`)).status, 404));
  await ok('revisa una web y sigue redirecciones', async () => { const [, r] = await pide('revisa', { web: `http://127.0.0.1:${web.address().port}/va` }); assert.equal(r.vive, true); assert.ok(r.puntos.some(p => !p.ok && /2019/.test(p.t))); assert.ok(r.puntos.some(p => p.ok && /pulsa/.test(p.t))); });
  await ok('web muerta', async () => { const [, r] = await pide('revisa', { web: 'no-existe.invalid' }); assert.equal(r.vive, false); });
  await ok('direcciones internas', () => { for (const i of ['127.0.0.1', '10.1.1.1', '192.168.1.1', '172.20.0.1', '::1', 'fd00::1', '::ffff:127.0.0.1']) assert.ok(privada(i), i); for (const i of ['8.8.8.8', '172.32.0.1', '2606:4700::1']) assert.ok(!privada(i), i); });
  await ok('añadir y no repetir', async () => { assert.equal((await pide('nueva', { n: 'Nueva' }))[0], 200); assert.equal((await pide('nueva', { n: 'Nueva' }))[0], 400); });
  await ok('copia de seguridad del día', () => assert.ok(fs.readdirSync(path.join(T, 'datos/copias')).length));
  await ok('nombres de archivo válidos en Windows', () => assert.equal(archivo('A/B: "c"? '), 'A B c'));
  console.log(`\n${n} de 13 pruebas bien`);
} finally { web.close(); web.closeAllConnections(); servidor.close(); servidor.closeAllConnections(); fs.rmSync(T, { recursive: true }); }
