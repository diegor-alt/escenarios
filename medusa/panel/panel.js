// Medusa: panel de la tienda. Secciones, gráficos, pedidos, taller y mensajes. Los datos son de ejemplo (datos.js).
import {IC} from './iconos.js';
import {PIEDRAS, BASE, EXTRA, GRIFO, ETAPAS, PLAZO, DIAS, PEDIDOS, PERIODOS, CHARLAS, AGENDA, resumen, fecha, di, mayus, euros, miles, breve} from './datos.js';

const $ = (s, d = document) => d.querySelector(s), $$ = (s, d = document) => [...d.querySelectorAll(s)];
const ic = (n, t = 20) => `<svg viewBox="0 0 24 24" width="${t}" height="${t}" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[n]}</svg>`;
const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches, limpia = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const nombre = p => p.cliente.split(' ')[0], siglas = n => n.split(' ').map(x => x[0]).slice(0, 2).join(''), busca = id => PEDIDOS.find(p => p.id === id);
const TONOS = ['#c98d6b', '#6f93a8', '#8a9a6b', '#a58abb', '#c7a15a', '#7f9f98', '#b57f86'];
const tono = n => CHARLAS.find(c => c.quien === n)?.color || TONOS[[...n].reduce((t, c) => t + c.charCodeAt(0), 0) % TONOS.length];
const cara = n => `<span class="cara" style="--c:${tono(n)}" aria-hidden="true">${siglas(n)}</span>`;
const S = {vista: 'inicio', periodo: 'semana', tabla: false, filtro: 'todos', texto: '', charla: 0, enCharla: false, cuantos: 12};
const vista = $('#vista'), globo = $('#globo'), cajon = $('#cajon');

/* ---------- navegación ---------- */
const SECC = {inicio: ['casa', 'Inicio'], pedidos: ['pedidos', 'Pedidos'], taller: ['taller', 'Taller'], mensajes: ['mensajes', 'Mensajes'], piedras: ['piedras', 'Piedras']};
$('#campana').innerHTML = ic('campana') + '<b class="punto"></b>';
$('#muelle').innerHTML = '<i class="aqui" aria-hidden="true"></i>' + Object.entries(SECC).map(([k, [i, t]]) => `<button data-ir="${k}">${ic(i, 21)}<span>${t}</span></button>`).join('');
const sinLeer = () => CHARLAS.reduce((t, c) => t + (c.nuevo ? 1 : 0), 0);
function marca() {
  $$('#muelle [data-ir]').forEach((b, i) => { const si = b.dataset.ir === S.vista; b.toggleAttribute('aria-current', si); if (si) { b.setAttribute('aria-current', 'page'); $('.aqui').style.setProperty('--n', i); } });
  const m = $('#muelle [data-ir=mensajes]'), n = sinLeer(); m.classList.toggle('avisa', n > 0); m.setAttribute('aria-label', n ? `Mensajes, ${n} sin leer` : 'Mensajes');
}
function ve(k, o = {}) {
  if (k === S.vista && !o.fuerza) { scrollTo({top: 0, behavior: 'smooth'}); return; }
  Object.assign(S, {vista: k, enCharla: false}, o); marca(); cierraAvisos(); escondeGlobo();
  const pon = () => { pinta(true); scrollTo(0, 0); };
  if (quieto) pon(); else { vista.classList.add('sale'); setTimeout(() => { vista.classList.remove('sale'); pon(); }, 150); }
}

/* ---------- piezas comunes ---------- */
const tarjeta = (cl, i, h, et = 'section', at = '') => `<${et} class="tarjeta vidrio entra ${cl}" style="--i:${i}" ${at}><div class="nitido">${h}</div></${et}>`;
const cambio = (a, b) => { const v = b ? Math.round((a / b - 1) * 100) : 0, s = v > 0 ? 'sube' : v < 0 ? 'baja' : 'igual'; return `<span class="cambio ${s}">${s === 'igual' ? '' : ic(s === 'sube' ? 'sube' : 'baja', 15)}${v > 0 ? '+' : v < 0 ? '−' : ''}${Math.abs(v)} %</span>`; };
const agrupa = (B, q, n = 12) => { const g = Math.max(1, Math.round(B.length / n)), r = []; for (let i = B.length; i > 0; i -= g) r.unshift(B.slice(Math.max(0, i - g), i).reduce((t, b) => t + b[q], 0)); if (q === 'medio') return r; return B.length % g ? r.slice(1) : r; };
const hilo = v => { const a = Math.min(...v), b = Math.max(...v), P = v.map((y, i) => [4 + i / (v.length - 1) * 84, 27 - (y - a) / Math.max(1, b - a) * 20]), d = P.map((p, i) => (i ? 'L' : 'M') + p.map(n => n.toFixed(1)).join(' ')), z = P.length - 1; return `<svg class="hilo" viewBox="0 0 92 34" width="92" height="34" aria-hidden="true"><path d="${d.join('')}"/><path class="fin" d="M${P[z - 1].map(n => n.toFixed(1)).join(' ')}L${P[z].map(n => n.toFixed(1)).join(' ')}"/><circle cx="${P[z][0]}" cy="${P[z][1].toFixed(1)}" r="3.6"/></svg>`; };
const foto = (p, cl = 'mini') => `<img class="${cl}" src="img/${p.piedra}.webp" alt="" width="96" height="96" decoding="async">`;
const estado = p => `<span class="estado e${p.etapa}"><i></i>${ETAPAS[p.etapa]}</span>`;
const pasos = p => `<span class="pasos" role="img" aria-label="Paso ${p.etapa + 1} de 5">${ETAPAS.map((_, i) => `<i class="${i < p.etapa ? 'hecho' : i === p.etapa ? 'va' : ''}"></i>`).join('')}</span>`;
const sale = p => { const q = PLAZO - 1 - p.k; return p.etapa === 4 ? 'Enviado' : q <= 0 ? 'Sale hoy' : q === 1 ? 'Sale mañana' : q < 7 ? 'Sale el ' + di('sem', fecha(-q)) : 'Sale el ' + di('corto', fecha(-q)); };
const saludo = () => { const h = new Date().getHours(); return h < 6 || h > 20 ? 'Buenas noches' : h < 14 ? 'Buenos días' : 'Buenas tardes'; };
const periodos = () => `<div class="elige" role="group" aria-label="Periodo">${Object.entries(PERIODOS).map(([k, p]) => `<button data-periodo="${k}" aria-pressed="${S.periodo === k}">${p.t}</button>`).join('')}</div>`;

/* ---------- gráfico de ventas ---------- */
const tope = m => { const e = 10 ** Math.floor(Math.log10(m)); return [1, 1.5, 2, 3, 4, 5, 6, 8, 10].map(x => x * e).find(x => x >= m); };
const eje = n => n >= 1000 ? miles(n / 1000) + ' mil' : miles(n);
function grafico(R) {
  const m = tope(Math.max(...R.B.map(b => b.euros))), z = R.B.length - 1;
  if (S.tabla) return `<div class="tabla" tabindex="0"><table><thead><tr><th>${S.periodo === 'ano' ? 'Mes' : 'Día'}</th><th>Pedidos</th><th>Ventas</th></tr></thead><tbody>${[...R.B].reverse().map(b => `<tr><td>${b.nom}</td><td>${b.pedidos}</td><td>${euros(b.euros)}</td></tr>`).join('')}</tbody></table></div>`;
  return `<div class="plano"><div class="rejas" aria-hidden="true">${[1, .5, 0].map(q => `<p style="--y:${q}"><span>${eje(m * q)}</span></p>`).join('')}</div>
  <div class="barras n${R.B.length}" role="group" aria-label="Ventas ${PERIODOS[S.periodo].u.toLowerCase()}. Muévete con las flechas.">${R.B.map((b, i) => `<button class="barra${i === z ? ' hoy' : ''}" tabindex="${i === z ? 0 : -1}" style="--h:${(b.euros / m).toFixed(4)};--k:${i / R.B.length}" data-nom="${b.nom}" data-val="${euros(b.euros)}" data-sub="${b.pedidos} ${b.pedidos === 1 ? 'pedido' : 'pedidos'}" aria-label="${b.nom}: ${euros(b.euros)}, ${b.pedidos} ${b.pedidos === 1 ? 'pedido' : 'pedidos'}"><i></i><span aria-hidden="true">${b.eje}</span></button>`).join('')}</div></div>`;
}

/* ---------- secciones ---------- */
const V = {
  inicio() {
    const R = resumen(S.periodo), {ahora: a, antes: b} = R, P = PERIODOS[S.periodo], hoy = DIAS[0], mx = Math.max(...R.piedras.map(x => x.n));
    const dato = (i, t, v, q, x, y) => tarjeta('dato', i, `<h2>${t}</h2><p class="valor">${v}</p><div class="pie">${cambio(x, y)}${hilo(q)}</div>`);
    const marcha = PEDIDOS.filter(p => p.etapa > 0 && p.etapa < 4).sort((x, y) => y.k - x.k).slice(0, 3), L = CHARLAS.slice(0, 3);
    return `<div class="cabeza entra" style="--i:0"><div><h1>${saludo()}, Julia</h1><p>${mayus(di('largo', fecha(0)))}. ${hoy.pedidos.length === 1 ? 'Un pedido nuevo' : `${hoy.pedidos.length} pedidos nuevos`}.</p></div>${periodos()}</div>
    <div class="datos">${dato(1, 'Ventas', breve(a.euros), agrupa(R.B, 'euros'), a.euros, b.euros)}${dato(2, 'Pedidos', miles(a.pedidos), agrupa(R.B, 'pedidos'), a.pedidos, b.pedidos)}${dato(3, 'Media por pedido', euros(a.medio), agrupa(R.B, 'euros').map((e, i) => e / Math.max(1, agrupa(R.B, 'pedidos')[i])), a.medio, b.medio)}${dato(4, 'Visitas a la web', miles(a.visitas), agrupa(R.B, 'visitas'), a.visitas, b.visitas)}</div>
    <div class="reja">${tarjeta('ventas', 5, `<header><div><h2>Ventas ${S.periodo === 'ano' ? 'por mes' : 'por día'}</h2><p class="sub">${P.u}</p></div><button class="boton" data-tabla aria-pressed="${S.tabla}">${ic(S.tabla ? 'barras' : 'tabla', 17)}${S.tabla ? 'Ver gráfico' : 'Ver tabla'}</button></header>${grafico(R)}`)}
    ${tarjeta('agenda', 6, `<header><h2>Hoy</h2><p class="sub">${AGENDA.filter(x => x.ok).length} de ${AGENDA.length}</p></header><ul>${AGENDA.map((x, i) => `<li class="${x.ok ? 'ok' : ''}"><button class="visto" data-visto="${i}" aria-pressed="${!!x.ok}" aria-label="${x.q}: ${x.ok ? 'hecho' : 'pendiente'}">${ic('ok', 14)}</button><div><b>${x.q}</b><span>${x.h}</span></div>${x.charla ? `<button class="redondo peq" data-charlacon="${x.charla}" aria-label="Escribir a ${x.charla}">${ic('mensajes', 17)}</button>` : x.pedido ? `<button class="redondo peq" data-pedido="${x.pedido}" aria-label="Ver el pedido ${x.pedido}">${ic('der', 17)}</button>` : ''}</li>`).join('')}</ul>`)}
    ${tarjeta('losas', 7, `<header><h2>Qué piedra se vende más</h2></header><ul>${R.piedras.map(x => `<li><span>${PIEDRAS[x.k].n}</span><i class="losa" style="--w:${mx ? x.n / mx : 0};background-image:url(img/m_${x.k}.webp)"></i><b>${x.n}</b></li>`).join('')}</ul>`)}
    ${tarjeta('marcha', 8, `<header><h2>En el taller</h2><button class="boton" data-ir="taller">Ver todo</button></header><ul>${marcha.map(p => `<li><button class="fila" data-pedido="${p.id}">${foto(p)}<span class="tx"><b>${p.cliente}</b><span>${ETAPAS[p.etapa]}. ${sale(p)}</span></span>${pasos(p)}</button></li>`).join('')}</ul>`)}
    ${tarjeta('correo', 9, `<header><h2>Mensajes</h2><button class="boton" data-ir="mensajes">Ver todo</button></header><ul>${L.map(c => `<li><button class="fila" data-charlacon="${c.quien}">${cara(c.quien)}<span class="tx"><b>${c.quien}</b><span>${limpia(c.M[c.M.length - 1][1])}</span></span>${c.nuevo ? '<i class="punto" aria-label="Sin leer"></i>' : ''}</button></li>`).join('')}</ul>`)}</div>`;
  },
  pedidos() {
    const F = {todos: ['Todos', () => 1], nuevos: ['Nuevos', p => p.etapa === 0], taller: ['En el taller', p => p.etapa > 0 && p.etapa < 4], enviados: ['Enviados', p => p.etapa === 4]}, T = PEDIDOS.slice(0, 60);
    const n = S.texto.trim().toLowerCase(), L = T.filter(F[S.filtro][1]).filter(p => !n || (p.id + ' ' + p.cliente + ' ' + p.ciudad + ' ' + PIEDRAS[p.piedra].n).toLowerCase().includes(n)), M = L.slice(0, S.cuantos);
    return `<div class="cabeza entra" style="--i:0"><h1>Pedidos</h1><label class="lupa">${ic('lupa', 18)}<input type="search" id="texto" placeholder="Nombre, ciudad o piedra" aria-label="Buscar pedidos" value="${limpia(S.texto)}" autocomplete="off"></label></div>
    <div class="elige suelto entra" style="--i:1" role="group" aria-label="Estado">${Object.entries(F).map(([k, [t, f]]) => `<button data-filtro="${k}" aria-pressed="${S.filtro === k}">${t}<b>${T.filter(f).length}</b></button>`).join('')}</div>
    ${tarjeta('lista', 2, M.length ? `<ul>${M.map(p => `<li><button class="fila pedido" data-pedido="${p.id}">${foto(p)}<span class="tx"><b>${p.cliente}</b><span>${p.id} · ${p.ciudad}</span></span><span class="col piedra"><i style="background-image:url(img/m_${p.piedra}.webp)"></i>${PIEDRAS[p.piedra].n}, ${p.tam} cm</span><span class="col">${estado(p)}</span><span class="col fecha">${p.k ? p.k === 1 ? 'Ayer' : di('corto', fecha(p.k)) : 'Hoy'}</span><b class="col dinero">${euros(p.precio)}</b></button></li>`).join('')}</ul>${L.length > M.length ? `<button class="boton mas" data-mas>Ver más pedidos</button>` : ''}` : `<p class="nada">No hay pedidos con «${limpia(S.texto)}».</p>`)}`;
  },
  taller() {
    return `<div class="cabeza entra" style="--i:0"><div><h1>Taller</h1><p>${PEDIDOS.filter(p => p.etapa < 4).length} lavabos en marcha</p></div></div><div class="tablero">${ETAPAS.slice(0, 4).map((e, i) => { const L = PEDIDOS.filter(p => p.etapa === i).sort((a, b) => b.k - a.k); return tarjeta('columna', i + 1, `<header><h2>${e}</h2><p class="sub">${L.length}</p></header><ul>${L.map(p => `<li class="pieza" data-id="${p.id}"><button class="ver" data-pedido="${p.id}" aria-label="${p.cliente}, ${PIEDRAS[p.piedra].n}">${foto(p, 'grande')}<span class="tx"><b>${p.cliente}</b><span>${PIEDRAS[p.piedra].n}, ${p.tam} cm</span><span class="${PLAZO - 1 - p.k <= 1 ? 'urge' : ''}">${sale(p)}</span></span></button><button class="redondo peq" data-sigue="${p.id}" aria-label="Pasar el de ${p.cliente} a ${ETAPAS[i + 1]}">${ic(i === 3 ? 'camion' : 'der', 18)}</button></li>`).join('') || '<li class="nada">Nada por ahora</li>'}</ul>`, 'section', `data-etapa="${i}"`); }).join('')}</div>`;
  },
  mensajes() {
    const c = CHARLAS[S.charla]; if (innerWidth > 860 || S.enCharla) c.nuevo = 0;
    return `<div class="cabeza entra" style="--i:0"><h1>Mensajes</h1></div><div class="charlas ${S.enCharla ? 'dentroo' : ''}">${tarjeta('gente', 1, `<ul>${CHARLAS.map((x, i) => `<li><button class="fila" data-charla="${i}" ${i === S.charla ? 'aria-current="true"' : ''}>${cara(x.quien)}<span class="tx"><b>${x.quien}</b><span>${limpia(x.M.length ? x.M[x.M.length - 1][1] : 'Escríbele el primero')}</span></span><span class="hora">${x.hora}${x.nuevo ? '<i class="punto" aria-label="Sin leer"></i>' : ''}</span></button></li>`).join('')}</ul>`)}
    ${tarjeta('hablar', 2, `<header><button class="redondo atras" data-atras aria-label="Volver a los mensajes">${ic('der', 20)}</button>${cara(c.quien)}<h2>${c.quien}</h2>${PEDIDOS.find(p => p.cliente === c.quien) ? `<button class="boton" data-pedido="${PEDIDOS.find(p => p.cliente === c.quien).id}" aria-label="Ver su pedido"><span class="largo">Ver su pedido</span><span class="corto">Pedido</span></button>` : ''}</header><ol class="hilera" id="hilera">${c.M.map(m => burbuja(m)).join('')}</ol><div class="atajos">${c.R.map(r => `<button data-responde>${r}</button>`).join('')}</div><form class="escribe" id="escribe"><input id="nuevo" autocomplete="off" placeholder="Escribe a ${c.quien.split(' ')[0]}" aria-label="Mensaje para ${c.quien}"><button class="redondo lleno" aria-label="Enviar">${ic('envia', 19)}</button></form>`)}</div>`;
  },
  piedras() {
    const v = k => PEDIDOS.filter(p => p.k < 30 && p.piedra === k).length;
    return `<div class="cabeza entra" style="--i:0"><div><h1>Piedras</h1><p>Lo que cambies aquí se ve en la web.</p></div></div><div class="canteras">${Object.entries(PIEDRAS).map(([k, p], i) => tarjeta('cantera' + (p.oculta ? ' oculta' : ''), i + 1, `<img src="img/${k}.webp" alt="Lavabo Gorgona en ${p.n}" width="480" height="480"><div class="cuerpo"><h2>${p.n}</h2><p class="sub">${p.l}. Desde ${euros(BASE[42] + EXTRA[k])}</p><div class="linea"><span>Vendidos este mes</span><b>${v(k)}</b></div><div class="linea"><span>${p.bloques < 2 ? `<em class="ojo">${ic("caja", 16)}Pide más</em>` : 'Bloques'}</span><span class="sumas"><button class="redondo peq" data-bloque="${k},-1" aria-label="Quitar un bloque de ${p.n}" ${p.bloques ? '' : 'disabled'}>${ic('menos', 16)}</button><b>${p.bloques}</b><button class="redondo peq" data-bloque="${k},1" aria-label="Añadir un bloque de ${p.n}">${ic('mas', 16)}</button></span></div><div class="linea"><span>En la web</span><button class="llave" role="switch" aria-checked="${!p.oculta}" aria-label="${p.n} en la web" data-oculta="${k}"><i></i></button></div></div>`)).join('')}</div>`;
  },
};
const burbuja = ([mio, t, h], nueva) => `<li class="${mio ? 'mio' : ''}${nueva ? ' nueva' : ''}"><p>${limpia(t)}</p><time>${h}</time></li>`;
function pinta(entra) {
  vista.className = 'v-' + S.vista + (entra ? ' llega' : ''); vista.innerHTML = V[S.vista]();
  if (S.vista === 'mensajes') { const h = $('#hilera'); h.scrollTop = h.scrollHeight; marca(); }
}

/* ---------- pedido abierto: la pieza de verdad en 3D ---------- */
let T3 = null, abierto = null, cargando = null, giro = 0, vel = 0, vuelve = null;
const cv = document.createElement('canvas'); cv.className = 'pieza3d'; cv.setAttribute('aria-label', 'La pieza del pedido en 3D. Arrastra para girarla.'); cv.setAttribute('role', 'img');
function ficha(p) {
  const P = PIEDRAS[p.piedra], sig = ETAPAS[p.etapa + 1];
  $('#pedido').innerHTML = `<div class="escena" style="--f1:${P.f[0]};--f2:${P.f[1]}"><img src="img/${p.piedra}.webp" alt=""><button class="redondo cierra" data-cierra aria-label="Cerrar">${ic('x', 20)}</button></div>
  <div class="ficha"><div class="titulo"><div><h2 id="tituloPedido">${p.cliente}</h2><p class="sub">${p.id} · ${p.ciudad}</p></div><b>${euros(p.precio)}</b></div>
  <dl><div><dt>Piedra</dt><dd>${P.n}</dd></div><div><dt>Tamaño</dt><dd>${p.tam} cm</dd></div><div><dt>Grifo</dt><dd>${mayus(GRIFO[p.metal].replace(/^grifo (de )?/, ''))}</dd></div><div><dt>Entrega</dt><dd>${sale(p)}</dd></div></dl>
  <ol class="ruta">${ETAPAS.map((e, i) => `<li class="${i < p.etapa ? 'hecho' : i === p.etapa ? 'va' : ''}" ${i === p.etapa ? 'aria-current="step"' : ''}><i>${i < p.etapa || p.etapa === 4 ? ic('ok', 13) : ''}</i>${e}</li>`).join('')}</ol>
  <div class="manda">${sig ? `<button class="principal" data-sigue="${p.id}">${p.etapa === 3 ? 'Marcar como enviado' : 'Pasar a ' + sig.toLowerCase()}</button>` : ''}<button class="segundo" data-charlacon="${p.cliente}">Escribir a ${nombre(p)}</button></div></div>`;
  $('.escena').prepend(cv); cv.classList.remove('ya');
}
async function abre(id) {
  const p = busca(id); if (!p) return; abierto = p; if (cajon.inert) vuelve = document.activeElement; ficha(p); cajon.inert = false; cajon.classList.add('si'); cajon.setAttribute('aria-hidden', 'false'); document.documentElement.classList.add('quieta'); [vista, $('#muelle'), $('.alto')].forEach(e => e.inert = true); $('.cierra', cajon).focus({preventScroll: true});
  try {
    cargando ||= import('./pieza.js').then(m => m.taller(cv, {piedras: PIEDRAS, k: p.piedra, px: Math.min(devicePixelRatio, 2), base: 'img3d/'}));
    T3 = await cargando; if (abierto !== p) return;
    T3.mide(); await T3.piedra(p.piedra); T3.S.mz = 1; T3.grifo(p.metal); T3.S.laton.copy(T3.S.lat2); Object.assign(T3.S, {k: 1, pet: 1, agua: 0, cam: 1, acer: {42: 1.14, 48: 1.22, 56: 1.32}[p.tam], sub: -.03}); giro = -.9; vel = 1.5; T3.paso(0); T3.pinta(); cv.classList.add('ya'); bucle();
  } catch (e) { console.warn('sin 3D', e?.message); }
}
let ult = 0, vivo = 0;
function bucle() { if (vivo) return; vivo = 1; ult = performance.now(); const f = t => { if (!abierto) { vivo = 0; return; } const d = Math.min(.05, (t - ult) / 1000); ult = t; if (!cogido) { vel += ((quieto ? 0 : .28) - vel) * Math.min(1, d * 2.2); giro += vel * d; } T3.S.giro = giro; T3.paso(d); T3.pinta(); requestAnimationFrame(f); }; requestAnimationFrame(f); }
let cogido = 0, px0 = 0; cv.addEventListener('pointerdown', e => { cogido = 1; px0 = e.clientX; cv.setPointerCapture(e.pointerId); }); cv.addEventListener('pointermove', e => { if (!cogido) return; const d = (e.clientX - px0) * .011; px0 = e.clientX; giro -= d; vel = -d * 40; }); for (const n of ['pointerup', 'pointercancel']) cv.addEventListener(n, () => { cogido = 0; vel = Math.max(-5, Math.min(5, vel)); });
function cierra() { if (cajon.inert) return; abierto = null; cajon.classList.remove('si'); cajon.inert = true; cajon.setAttribute('aria-hidden', 'true'); document.documentElement.classList.remove('quieta'); [vista, $('#muelle'), $('.alto')].forEach(e => e.inert = false); (vuelve?.isConnected ? vuelve : vista).focus({preventScroll: true}); }

/* ---------- pasar una pieza a la siguiente etapa, con vuelta atrás ---------- */
let reloj = 0;
function di$(t, deshacer) { const d = $('#dicho'); d.innerHTML = ''; const s = document.createElement('span'); s.textContent = t; d.append(s); if (deshacer) { const b = document.createElement('button'); b.textContent = 'Deshacer'; b.onclick = () => { deshacer(); d.classList.remove('si'); }; d.append(b); } d.classList.add('si'); clearTimeout(reloj); reloj = setTimeout(() => d.classList.remove('si'), 4600); }
function mueve(id, a) {
  const p = busca(id), de = p.etapa; if (a === de || a > 4) return; const antes = new Map($$('.pieza').map(e => [e.dataset.id, e.getBoundingClientRect()]));
  const pon = v => { p.etapa = v; if (abierto === p) { const c = cv.classList.contains('ya'); ficha(p); if (c) cv.classList.add('ya'); } if (S.vista !== 'mensajes') pinta(); if (quieto) return; $$('.pieza').forEach(e => { const r0 = antes.get(e.dataset.id), r = e.getBoundingClientRect(); if (r0 && (Math.abs(r0.x - r.x) > 1 || Math.abs(r0.y - r.y) > 1)) e.animate([{transform: `translate(${r0.x - r.x}px,${r0.y - r.y}px)`, zIndex: 3}, {transform: 'none', zIndex: 3}], {duration: e.dataset.id === id ? 460 : 300, easing: 'cubic-bezier(.2,.8,.2,1)'}); }); };
  pon(a); di$(a === 4 ? `El lavabo de ${nombre(p)} ya va de camino.` : `El lavabo de ${nombre(p)} pasa a ${ETAPAS[a].toLowerCase()}.`, () => pon(de));
}

/* ---------- arrastrar en el taller (con ratón) ---------- */
let ar = null;
vista.addEventListener('pointerdown', e => { const li = e.pointerType === 'mouse' && e.button === 0 && e.target.closest('.pieza'); if (!li || e.target.closest('[data-sigue]')) return; const r = li.getBoundingClientRect(); ar = {li, x: e.clientX, y: e.clientY, r, va: 0}; });
addEventListener('pointermove', e => {
  if (!ar) return; const dx = e.clientX - ar.x, dy = e.clientY - ar.y; if (!ar.va && Math.hypot(dx, dy) < 6) return;
  if (!ar.va) { ar.va = 1; ar.li.classList.add('en-mano'); document.body.classList.add('arrastra'); }
  ar.li.style.transform = `translate(${dx}px,${dy}px) rotate(${Math.max(-4, Math.min(4, dx * .02))}deg)`; ar.li.style.pointerEvents = 'none'; const c = document.elementFromPoint(e.clientX, e.clientY)?.closest('[data-etapa]'); $$('.columna').forEach(x => x.classList.toggle('recibe', x === c)); ar.c = c;
});
addEventListener('pointerup', () => { if (!ar) return; const {li, va, c} = ar; ar = null; if (!va) return; document.body.classList.remove('arrastra'); $$('.columna').forEach(x => x.classList.remove('recibe')); const no = x => { x.stopPropagation(); x.preventDefault(); }; addEventListener('click', no, {capture: true, once: true}); setTimeout(() => removeEventListener('click', no, true), 60); const a = c ? +c.dataset.etapa : -1, id = li.dataset.id; if (a >= 0 && a !== busca(id).etapa) mueve(id, a); else { li.style.transition = 'transform .28s cubic-bezier(.2,.8,.2,1)'; li.style.transform = ''; li.style.pointerEvents = ''; setTimeout(() => { li.classList.remove('en-mano'); li.style.transition = ''; }, 290); } });

/* ---------- globo del gráfico ---------- */
function globoEn(b) { if (!b) return escondeGlobo(); $$('.barra.mira').forEach(x => x !== b && x.classList.remove('mira')); b.classList.add('mira'); globo.innerHTML = ''; for (const [e, t] of [['b', b.dataset.val], ['span', b.dataset.nom + ' · ' + b.dataset.sub]]) { const n = document.createElement(e); n.textContent = t; globo.append(n); } globo.hidden = false; const r = $('i', b).getBoundingClientRect(), g = globo.getBoundingClientRect(); globo.style.left = Math.max(10, Math.min(innerWidth - g.width - 10, r.x + r.width / 2 - g.width / 2)) + 'px'; globo.style.top = Math.max(8, r.y - g.height - 10) + 'px'; }
function escondeGlobo() { globo.hidden = true; $$('.barra.mira').forEach(x => x.classList.remove('mira')); }
vista.addEventListener('pointerover', e => { if (e.pointerType === 'mouse') globoEn(e.target.closest('.barra')); });
vista.addEventListener('pointerleave', escondeGlobo); vista.addEventListener('focusin', e => e.target.matches('.barra:focus-visible') && globoEn(e.target)); vista.addEventListener('focusout', e => e.target.matches('.barra') && escondeGlobo());
vista.addEventListener('keydown', e => { const b = e.target.closest('.barra'), d = {ArrowLeft: 'previousElementSibling', ArrowRight: 'nextElementSibling'}[e.key]; if (b && d && b[d]) { b.tabIndex = -1; b[d].tabIndex = 0; b[d].focus(); e.preventDefault(); } });
addEventListener('scroll', escondeGlobo, {passive: true});

/* ---------- avisos ---------- */
const av = $('#avisos'), cp = $('#campana');
function cierraAvisos() { av.hidden = true; cp.setAttribute('aria-expanded', 'false'); }
cp.onclick = () => { if (!av.hidden) return cierraAvisos(); const n = PEDIDOS[0], L = [['pedidos', `Pedido nuevo de ${n.cliente}`, euros(n.precio), `data-pedido="${n.id}"`], ['mensajes', 'Carmen pregunta por la veta', '18:42', 'data-charlacon="Carmen Ruiz"'], ['caja', 'Queda 1 bloque de Verde Serpentina', 'Pide otro', 'data-ir="piedras"']]; av.innerHTML = `<h2>Avisos</h2><ul>${L.map(([i, t, s, d]) => `<li><button class="fila" ${d}><span class="ico">${ic(i, 18)}</span><span class="tx"><b>${t}</b><span>${s}</span></span></button></li>`).join('')}</ul>`; av.hidden = false; cp.setAttribute('aria-expanded', 'true'); cp.classList.add('leido'); };

/* ---------- todos los toques ---------- */
document.addEventListener('click', e => {
  const b = e.target.closest('button,[data-cierra]'); if (!av.hidden && !e.target.closest('#avisos,#campana')) cierraAvisos(); if (!b) return; const d = b.dataset;
  if ('cierra' in d) cierra();
  else if (d.sigue) mueve(d.sigue, busca(d.sigue).etapa + 1);
  else if (d.pedido) { cierraAvisos(); abre(d.pedido); }
  else if (d.charlacon) { cierra(); let i = CHARLAS.findIndex(c => c.quien === d.charlacon); if (i < 0) { CHARLAS.unshift({quien: d.charlacon, color: tono(d.charlacon), nuevo: 0, hora: 'Ahora', M: [], R: ['Hola, tu lavabo va según lo previsto', '¿Te viene bien que te llame?']}); i = 0; } ve('mensajes', {charla: i, enCharla: true, fuerza: true}); }
  else if (d.ir) ve(d.ir);
  else if (d.periodo) { S.periodo = d.periodo; pinta(); }
  else if ('tabla' in d) { S.tabla = !S.tabla; pinta(); $('[data-tabla]').focus({preventScroll: true}); }
  else if (d.visto) { AGENDA[d.visto].ok ^= 1; const y = scrollY; pinta(); scrollTo(0, y); $(`[data-visto="${d.visto}"]`).focus({preventScroll: true}); }
  else if (d.filtro) { S.filtro = d.filtro; S.cuantos = 12; pinta(); $(`[data-filtro="${d.filtro}"]`).focus({preventScroll: true}); }
  else if ('mas' in d) { S.cuantos += 12; pinta(); }
  else if (d.charla) { S.charla = +d.charla; S.enCharla = true; pinta(); if (innerWidth <= 860) scrollTo(0, 0); }
  else if ('atras' in d) { S.enCharla = false; pinta(); }
  else if ('responde' in d) manda(b.textContent);
  else if (d.bloque) { const [k, n] = d.bloque.split(','); PIEDRAS[k].bloques = Math.max(0, PIEDRAS[k].bloques + +n); pinta(); ($(`[data-bloque="${d.bloque}"]:not(:disabled)`) || $(`[data-bloque="${k},1"]`)).focus({preventScroll: true}); }
  else if (d.oculta) { const p = PIEDRAS[d.oculta]; p.oculta = !p.oculta; b.setAttribute('aria-checked', !p.oculta); b.closest('.cantera').classList.toggle('oculta', p.oculta); di$(p.oculta ? `${p.n} deja de verse en la web.` : `${p.n} vuelve a la web.`); }
  else if (b.matches('.barra')) globoEn(b);
});
function manda(t) { t = t.trim(); if (!t) return; const c = CHARLAS[S.charla], n = new Date(), h = n.getHours() + ':' + String(n.getMinutes()).padStart(2, '0'); c.M.push([1, t, h]); c.hora = h; const o = $('#hilera'); o.insertAdjacentHTML('beforeend', burbuja([1, t, h], 1)); o.scrollTo({top: o.scrollHeight, behavior: quieto ? 'auto' : 'smooth'}); const f = $(`.gente [data-charla="${S.charla}"]`); if (f) { $('.tx span', f).textContent = t; $('.hora', f).textContent = h; } }
document.addEventListener('submit', e => { e.preventDefault(); const i = $('#nuevo'); manda(i.value); i.value = ''; i.focus(); });
document.addEventListener('input', e => { if (e.target.id !== 'texto') return; S.texto = e.target.value; const q = e.target.selectionStart; pinta(); const n = $('#texto'); n.focus({preventScroll: true}); try { n.setSelectionRange(q, q); } catch {} });
addEventListener('keydown', e => { if (e.key === 'Escape') { cierra(); cierraAvisos(); escondeGlobo(); } });

/* ---------- profundidad: la foto se mueve un poco contra el ratón ---------- */
if (matchMedia('(hover:hover) and (pointer:fine)').matches && !quieto) { const i = $('.fondo i'); let x = 0, y = 0, a = 0, b = 0, va = 0; const f = () => { a += (x - a) * .06; b += (y - b) * .06; i.style.transform = `translate3d(${a.toFixed(2)}px,${b.toFixed(2)}px,0) scale(1.03)`; if (Math.abs(x - a) + Math.abs(y - b) > .05) requestAnimationFrame(f); else va = 0; }; addEventListener('pointermove', e => { x = (.5 - e.clientX / innerWidth) * 18; y = (.5 - e.clientY / innerHeight) * 12; if (!va) { va = 1; requestAnimationFrame(f); } }, {passive: true}); }
marca(); pinta(true); document.documentElement.classList.add('lista');
if (location.hash.slice(1) in SECC) ve(location.hash.slice(1));
