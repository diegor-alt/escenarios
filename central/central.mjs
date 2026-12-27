// Central Exorion: panel local de empresas. Sin dependencias. Solo escucha en este ordenador y nunca envía mensajes.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import dns from 'node:dns/promises';
import net from 'node:net';
import { fileURLToPath } from 'node:url';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const DATOS = process.env.CENTRAL_DATOS || path.join(AQUI, 'datos');
const RAIZ = process.env.CENTRAL_RAIZ || path.dirname(AQUI);
const PUERTO = +(process.env.CENTRAL_PUERTO || 4747);
const NOTAS = path.join(RAIZ, 'Memoria', 'Empresas'), PROP = path.join(RAIZ, 'Propuestas');
export const ESTADOS = { nueva: 'Sin empezar', visitar: 'Para visitar', visitada: 'Visitada', muestra: 'Con muestra', propuesta: 'Con propuesta', ganada: 'Cliente', no: 'No interesa' };
for (const d of [DATOS, NOTAS, PROP, path.join(DATOS, 'copias')]) fs.mkdirSync(d, { recursive: true });

const lee = (f, def) => { const p = path.join(DATOS, f); if (!fs.existsSync(p)) return def; return JSON.parse(fs.readFileSync(p, 'utf8').replace(/^\uFEFF/, '')); };
function guarda(f, o) {
  const p = path.join(DATOS, f), t = p + '.nuevo';
  if (fs.existsSync(p)) { const c = path.join(DATOS, 'copias', hoy() + '-' + f); if (!fs.existsSync(c)) fs.copyFileSync(p, c); }
  fs.writeFileSync(t, JSON.stringify(o, null, 1)); fs.renameSync(t, p);
}
const dos = n => String(n).padStart(2, '0');
export const hoy = (d = new Date()) => `${d.getFullYear()}-${dos(d.getMonth() + 1)}-${dos(d.getDate())}`;
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const limpio = (s, n = 400) => String(s ?? '').replace(/[\u0000-\u0008\u000b-\u001f]/g, '').slice(0, n);
export const archivo = s => limpio(s, 70).normalize('NFC').replace(/[<>:"/\\|?*#^\[\]\n\t]/g, ' ').replace(/\s+/g, ' ').replace(/[. ]+$/, '').trim() || 'Sin nombre';

// lista.tsv: nombre, sector, dirección, cp, teléfono, web, señal, puntos, posición
export function deTabla(t) {
  return t.replace(/^\uFEFF/, '').split(/\r?\n/).slice(1).filter(l => l.trim()).map(l => { const [n, s, dir, cp, tel, web, e, p, pos] = l.split('\t'); return { id: huella(n + '|' + dir), n, s, dir, cp, tel, web, e, p: +p || 0, pos: pos ? pos.split(',').map(Number) : null }; });
}
const huella = s => { let h = 2166136261; for (const c of s) { h ^= c.codePointAt(0); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); };
function empresas() {
  const p = path.join(DATOS, 'lista.tsv'), base = fs.existsSync(p) ? deTabla(fs.readFileSync(p, 'utf8')) : [];
  const ya = new Set(), r = []; for (const x of [...lee('propias.json', []), ...base]) if (!ya.has(x.id)) { ya.add(x.id); r.push(x); } return r;
}
const seg = () => lee('seguimiento.json', {});

function nota(x, s) {
  const nom = archivo(x.n) + ' · ' + x.id, h = (s.hist || []).map(e => `- ${e.f}: ${e.t}`).join('\n');
  fs.writeFileSync(path.join(NOTAS, nom + '.md'), `---\nsector: ${JSON.stringify(x.s || '')}\nestado: ${s.estado}\nsiguiente: ${s.fecha || ''}\ntags: [empresa]\n---\n# ${x.n}\n\n${[x.dir, x.cp].filter(Boolean).join(', ')}\n\n## Siguiente paso\n${s.paso || 'Sin definir'}\n\n## Notas\n${s.notas || 'Sin notas'}\n\n## Historial\n${h}\n\n> Esta nota la escribe la Central. Cambia los datos allí.\n`);
}
function cambia({ id, estado, paso, fecha, notas, valor }) {
  const x = empresas().find(e => e.id === id); if (!x) throw Error('No encuentro esa empresa');
  const T = seg(), s = T[id] || { estado: 'nueva', hist: [] };
  if (estado !== undefined) { if (!ESTADOS[estado]) throw Error('Estado desconocido'); if (estado !== s.estado) { s.hist.push({ f: hoy(), t: ESTADOS[estado], e: estado }); s.estado = estado; } }
  if (fecha !== undefined) { if (fecha && !/^\d{4}-\d\d-\d\d$/.test(fecha)) throw Error('Fecha no válida'); s.fecha = fecha; }
  if (paso !== undefined) s.paso = limpio(paso, 300); if (notas !== undefined) s.notas = limpio(notas, 5000);
  if (valor !== undefined) { const v = +valor; if (!(v >= 0 && v < 1e7)) throw Error('Importe no válido'); s.valor = v; }
  T[id] = s; guarda('seguimiento.json', T); nota(x, s); return s;
}
function nueva(o) {
  const n = limpio(o.n, 90).trim(); if (!n) throw Error('Falta el nombre');
  const P = lee('propias.json', []), x = { id: huella(n + '|' + (o.dir || '')), n, s: limpio(o.s, 40) || 'Otro', dir: limpio(o.dir, 140), cp: limpio(o.cp, 5), tel: limpio(o.tel, 20), web: limpio(o.web, 200), e: 'propia', p: 90 };
  if (empresas().some(e => e.id === x.id)) throw Error('Esa empresa ya está'); P.unshift(x); guarda('propias.json', P); return x;
}

// ---- revisor: abre una web pública y dice qué falla
export const privada = ip => { if (net.isIPv4(ip)) { const [a, b] = ip.split('.').map(Number); return a === 0 || a === 10 || a === 127 || a >= 224 || (a === 100 && b > 63 && b < 128) || (a === 169 && b === 254) || (a === 172 && b > 15 && b < 32) || (a === 192 && b === 168); } const v = ip.toLowerCase(); return v === '::' || v === '::1' || /^(fc|fd|fe[89ab]|ff)/.test(v) || (v.startsWith('::ffff:') && privada(v.slice(7))) ; };
async function abre(u) {
  const t0 = performance.now(); let url = u;
  for (let i = 0; i < 6; i++) {
    const h = new URL(url); if (!/^https?:$/.test(h.protocol)) throw Object.assign(Error('Dirección no válida'), { code: 'MAL' });
    const ips = await dns.lookup(h.hostname.replace(/^\[|\]$/g, ''), { all: true }); if (!process.env.CENTRAL_PRUEBA && ips.some(x => privada(x.address))) throw Object.assign(Error('Dirección interna'), { code: 'MAL' });
    const r = await fetch(url, { redirect: 'manual', signal: AbortSignal.timeout(15000), headers: { 'user-agent': 'Mozilla/5.0 (compatible; revisor-web)', 'accept-language': 'es' } });
    if (r.status > 299 && r.status < 400 && r.headers.get('location')) { url = new URL(r.headers.get('location'), url).href; continue; }
    const trozos = []; let n = 0; for await (const c of r.body ?? []) { n += c.length; trozos.push(c); if (n > 4e6) break; }
    return { url, status: r.status, ms: Math.round(performance.now() - t0), kb: Math.round(n / 1024), html: Buffer.concat(trozos).toString('utf8') };
  }
  throw Error('Demasiadas redirecciones');
}
export function mira(r) {
  const h = r.html, p = [], si = (ok, t, mal) => p.push({ ok, t: ok ? t : mal });
  const texto = h.replace(/<(script|style)[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' ');
  si(r.status < 400, 'La página se abre', `La página responde con el error ${r.status}`);
  si(/^https:/.test(r.url), 'Conexión segura', 'Sin conexión segura: el navegador avisa al cliente');
  si(r.ms < 3000, `Responde en ${(r.ms / 1000).toFixed(1).replace('.', ',')} s`, `Tarda ${(r.ms / 1000).toFixed(1).replace('.', ',')} s en responder`);
  si(/<meta[^>]+name=["']?viewport/i.test(h), 'Preparada para el móvil', 'Sin preparar para el móvil');
  si(/<title[^>]*>\s*[^<\s]/i.test(h), 'Tiene título en Google', 'Sin título para Google');
  si(/<meta[^>]+name=["']?description/i.test(h), 'Tiene descripción en Google', 'Sin descripción para Google');
  si(/wa\.me|api\.whatsapp|whatsapp:\/\//i.test(h), 'Botón de WhatsApp', 'No veo botón de WhatsApp');
  si(/href=["']?tel:/i.test(h), 'Teléfono que se pulsa', 'El teléfono no se puede pulsar');
  si(/aviso\s*legal|legal/i.test(texto) && /privacidad/i.test(texto), 'Aviso legal y privacidad', 'No veo aviso legal o privacidad');
  const a = [...texto.matchAll(/(?:©|copyright)\D{0,12}(20\d\d)(?:\s*[-–]\s*(20\d\d))?/gi)].map(m => +(m[2] || m[1])), m = Math.max(...a);
  if (a.length) si(new Date().getFullYear() - m < 2, `Pie de página de ${m}`, `El pie de página se quedó en ${m}`);
  if (/lorem ipsum|write your caption/i.test(texto)) p.push({ ok: false, t: 'Quedan textos de plantilla sin cambiar' });
  if (/domain (is )?for sale|dominio en venta|parked|buy this domain|está en venta/i.test(texto) && texto.length < 6000) p.unshift({ ok: false, t: 'Parece un dominio aparcado o en venta' });
  return p;
}
async function revisa(web) {
  web = limpio(web, 300).trim(); if (!web) throw Error('Escribe una dirección'); if (!/^https?:\/\//i.test(web)) web = 'https://' + web;
  let r, e; for (const u of web.startsWith('https:') ? [web, web.replace(/^https/, 'http')] : [web]) { try { r = await abre(u); break; } catch (x) { e = x; if (x.code === 'MAL' || x instanceof TypeError && x.code === 'ERR_INVALID_URL') throw Error('Esa dirección no vale'); } }
  if (r) return { vive: r.status < 400, url: r.url, kb: r.kb, f: hoy(), puntos: mira(r) };
  const c = e.cause?.code || e.code || '';
  const t = /ENOTFOUND/.test(c) ? 'El dominio no existe o no tiene ninguna web' : /EAI_AGAIN/.test(c) ? 'No hay conexión a internet ahora mismo' : /CERT|SSL|TLS/.test(c) ? 'El certificado de seguridad falla' : e.name === 'TimeoutError' ? 'No contesta en 15 segundos' : 'No se puede conectar con la web';
  return { vive: false, url: web, f: hoy(), nota: /EAI_AGAIN/.test(c), puntos: [{ ok: false, t }] };
}

// ---- propuesta en A4, para imprimir o guardar como PDF
const eur = n => { const [a, b] = (+n).toFixed(2).split('.'); return a.replace(/\B(?=(\d{3})+$)/g, '.') + (b === '00' ? '' : ',' + b) + ' €'; };
const fdia = f => { const [a, m, d] = f.split('-'); return `${+d} de ${['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'][m - 1]} de ${a}`; };
export function hoja(x, o) {
  const it = o.piezas, tot = it.reduce((s, i) => s + i.precio, 0), mes = it.reduce((s, i) => s + i.mes, 0), lista = s => limpio(s, 1500).split('\n').map(l => l.trim()).filter(Boolean).map(l => `<li>${esc(l)}</li>`).join('');
  return `<!DOCTYPE html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Propuesta ${esc(x.n)}</title><link href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@75..125,500..900&family=Hanken+Grotesk:wght@400..800&display=swap" rel="stylesheet">
<style>@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#d9dcea;color:#14163a;font:15px/1.5 "Hanken Grotesk",Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}main{width:210mm;max-width:100%;min-height:297mm;margin:20px auto;background:#fff;display:flex;flex-direction:column}h1,h2,b.g{font-family:Anybody,"Arial Black",sans-serif;font-weight:850;letter-spacing:-.02em;line-height:1.02;margin:0}header{background:#14163a;color:#fff;padding:14mm 16mm 12mm}header span{font:850 24px/1 Anybody,"Arial Black",sans-serif;font-stretch:115%}header i{display:inline-block;width:9px;height:9px;border-radius:50%;background:#ff6a13;margin-left:3px}h1{font-size:44px;margin-top:13mm;font-stretch:88%}header p{margin:10px 0 0;color:#cfd3ff}.c{padding:10mm 16mm;flex:1}h2{font-size:20px;margin:0 0 6px}section{margin-bottom:8mm;break-inside:avoid}ul{margin:0;padding-left:18px}table{width:100%;border-collapse:collapse}td{padding:8px 0;border-top:1px solid #cfd2e4;vertical-align:top}td+td{text-align:right;white-space:nowrap;font-weight:700;padding-left:16px}.t{display:flex;justify-content:space-between;align-items:center;gap:20px;background:#f9bd3c;padding:6mm 16mm}b.g{font-size:32px}.d{display:grid;grid-template-columns:1fr 1fr;gap:8mm}footer{padding:6mm 16mm;font-size:13px}button{position:fixed;right:20px;bottom:20px;font:700 16px Arial;padding:14px 20px;border:0;border-radius:12px;background:#ff6a13;cursor:pointer}@media print{body{background:#fff}main{margin:0}button{display:none}}</style>
<main><header><span>exorion<i></i></span><h1>${esc(x.n)}</h1><p>Propuesta del ${fdia(o.hoy)}. Válida hasta el ${fdia(o.vale)}.</p></header><div class="c">
${lista(o.visto) ? `<section><h2>Lo que hemos visto</h2><ul>${lista(o.visto)}</ul></section>` : ''}<section><h2>Lo que haríamos</h2><table>${it.map(i => `<tr><td>${esc(i.t)}</td><td>${[i.precio ? eur(i.precio) : '', i.mes ? eur(i.mes) + ' al mes' : ''].filter(Boolean).join(' y ')}</td></tr>`).join('')}</table></section>
<div class="d"><section><h2>Plazo y cambios</h2><p style="margin:0">Entrega: ${fdia(o.entrega)}, contando con tener tu material una semana antes. Incluye ${o.rev} ${o.rev === 1 ? 'ronda' : 'rondas'} de cambios.</p></section><section><h2>Qué necesito de ti</h2><ul>${lista(o.necesito)}</ul></section></div>
<section style="margin:0"><h2>Aparte</h2><p style="margin:0">El dominio, el alojamiento, la inversión en anuncios y las fotos de terceros se acuerdan antes, con su coste por escrito.</p></section></div>
<div class="t"><div><b class="g">${tot ? eur(tot) : eur(mes) + ' al mes'}</b>${tot && mes ? `<br>más ${eur(mes)} al mes` : ''}<br>IVA no incluido</div><div>Pago: ${esc(o.pago)}</div></div><footer>Exorion · WhatsApp 611 01 70 66 · No se empieza nada hasta que lo apruebes por escrito.</footer></main><button onclick="print()">Guardar como PDF</button></html>`;
}
function propuesta(o) {
  const x = empresas().find(e => e.id === o.id); if (!x) throw Error('No encuentro esa empresa');
  const num = v => { const n = +(v || 0); if (!(n >= 0 && n < 1e6)) throw Error('Precio no válido'); return Math.round(n * 100) / 100; };
  const piezas = (Array.isArray(o.piezas) ? o.piezas : []).slice(0, 20).map(i => ({ t: limpio(i.t, 160), precio: num(i.precio), mes: num(i.mes) })).filter(i => i.t);
  if (!piezas.length) throw Error('Marca al menos una pieza'); if (piezas.some(i => !i.precio && !i.mes)) throw Error('Pon precio a todas las piezas marcadas');
  if (!/^\d{4}-\d\d-\d\d$/.test(o.entrega || '')) throw Error('Pon la fecha de entrega');
  const v = new Date(); v.setDate(v.getDate() + 15);
  const f = `${archivo(x.n)} · ${hoy()} · ${x.id}.html`;
  fs.writeFileSync(path.join(PROP, f), hoja(x, { piezas, visto: o.visto, necesito: o.necesito, entrega: o.entrega, hoy: hoy(), vale: hoy(v), rev: Math.min(9, Math.max(0, Math.round(+o.rev || 0))), pago: limpio(o.pago, 160) }));
  const pr = lee('precios.json', {}); for (const i of piezas) pr[i.t] = { precio: i.precio, mes: i.mes }; guarda('precios.json', pr);
  cambia({ id: o.id, estado: ['ganada', 'propuesta'].includes(seg()[o.id]?.estado) ? undefined : 'propuesta', valor: piezas.reduce((s, i) => s + i.precio, 0) });
  return { archivo: f };
}

const manda = (r, c, b, t = 'application/json; charset=utf-8') => { r.writeHead(c, { 'content-type': t, 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', 'x-frame-options': 'DENY' }); r.end(typeof b === 'string' || Buffer.isBuffer(b) ? b : JSON.stringify(b)); };
const ACC = { cambia, nueva, propuesta, revisa: o => revisa(o.web) };
export const servidor = http.createServer(async (q, r) => {
  try {
    const casa = [`localhost:${servidor.address().port}`, `127.0.0.1:${servidor.address().port}`]; if (!casa.includes(q.headers.host)) return manda(r, 403, { error: 'No permitido' });
    const u = new URL(q.url, 'http://' + q.headers.host);
    if (q.method === 'GET' && u.pathname === '/') return manda(r, 200, fs.readFileSync(path.join(AQUI, 'panel.html')), 'text/html; charset=utf-8');
    if (q.method === 'GET' && u.pathname === '/api/todo') return manda(r, 200, { empresas: empresas(), seg: seg(), precios: lee('precios.json', {}), estados: ESTADOS, hoy: hoy() });
    if (q.method === 'GET' && u.pathname.startsWith('/propuesta/')) { const f = path.basename(decodeURIComponent(u.pathname.slice(11))), p = path.join(PROP, f); return f.endsWith('.html') && fs.existsSync(p) ? manda(r, 200, fs.readFileSync(p), 'text/html; charset=utf-8') : manda(r, 404, { error: 'No existe' }); }
    const a = u.pathname.replace('/api/', '');
    if (q.method === 'POST' && Object.hasOwn(ACC, a)) {
      if (!casa.some(c => q.headers.origin === 'http://' + c) || !/^application\/json/.test(q.headers['content-type'] || '')) return manda(r, 403, { error: 'No permitido' });
      let b = ''; for await (const c of q) { b += c; if (b.length > 1e5) return manda(r, 413, { error: 'Demasiado grande' }); }
      return manda(r, 200, await ACC[a](JSON.parse(b)));
    }
    manda(r, 404, { error: 'No existe' });
  } catch (e) { manda(r, 400, { error: e.message }); }
});
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  servidor.on('error', e => { console.log(e.code === 'EADDRINUSE' ? `La Central ya está abierta en http://localhost:${PUERTO}` : e.message); process.exit(e.code === 'EADDRINUSE' ? 0 : 1); });
  servidor.listen(PUERTO, '127.0.0.1', () => console.log(`Central Exorion abierta en http://localhost:${PUERTO}\nPara cerrarla, cierra esta ventana.`));
}
