// Medusa: el dedo o la rueda mueven el recorrido (viaje.js); aquí van los textos, la bolsa y el configurador.
import {PIEDRAS} from './heroe.js';
import {viaje, linea} from './viaje.js';
import {medida} from './medida.js';
import {tienda, euros, BASE, EXTRA} from './tienda.js';

const $ = (s, d = document) => d.querySelector(s), $$ = (s, d = document) => [...d.querySelectorAll(s)];
const lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sua = (a, b, x) => { x = lim((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
const raiz = document.documentElement, barra = $('.barra'), portada = $('#portada');
const estado = {piedra: 'macael', tam: '48', metal: 'laton', bolsa: []};
const precio = e => BASE[e.tam] + EXTRA[e.piedra];
let H = null, T = null, M = null;
const tda = tienda({estado, precioGorgona: precio});
const avance = p => raiz.style.setProperty('--p', p);

/* ---------- mármol elegido: cambia ella, el lavabo y los colores de la página ---------- */
$$('[data-piedras]').forEach(c => { for (const k in PIEDRAS) { const b = document.createElement('button'); b.dataset.k = k; b.setAttribute('aria-label', PIEDRAS[k].n); b.style.backgroundImage = `url(img/m_${k}.jpg)`; b.onclick = e => { const r = b.getBoundingClientRect(); ponPiedra(k, false, e.clientX || r.left + r.width / 2, e.clientY || r.top + r.height / 2); }; c.append(b); } });
function ponPiedra(k, primera, x, y) {
  const p = PIEDRAS[k]; if (!primera && k === estado.piedra) return; estado.piedra = k; document.body.dataset.piedra = k;
  $$('[data-k]').forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k)); $$('[data-nombre]').forEach(e => e.textContent = p.n); 
  pinta$(); tda.piedra(); if (primera) return;
  tda.cambia(k, x, y); T?.piedra(k); M?.piedra(k); if (H && s < 1 && H.S.todo < .5) { const r = tallerCv.getBoundingClientRect(); H.toca(r.width * .5, r.height * .62); }
}
const pinta$ = () => { $('#precio').textContent = euros(precio(estado)); };
$$('[data-tam]').forEach(b => b.onclick = () => { estado.tam = b.dataset.tam; $$('[data-tam]').forEach(x => x.setAttribute('aria-pressed', x === b)); pinta$(); tamano = {42: .93, 48: 1, 56: 1.10}[estado.tam]; });
$$('[data-metal]').forEach(b => b.onclick = () => { estado.metal = b.dataset.metal; $$('[data-metal]').forEach(x => x.setAttribute('aria-pressed', x === b)); T?.grifo(estado.metal); $('#nMetal').textContent = b.getAttribute('aria-label'); });
let tamano = 1, tam0 = 1;

/* ---------- desplazamiento: s son pantallas recorridas, de 0 (Medusa viva) a FIN (el lavabo, listo para girarlo) ---------- */
let sy = scrollY, alto = innerHeight, tP = 0, tB = 0, s = 0, escenaVisible = true, fichaLista = false;
const tallerCv = $('#taller'), fijo = $('.fijo'), ficha = $('#ficha'), casa = $('#casa'), vistas = $('#vistas');
const seccion = $('#medida'); let tF = 0, tM = 0, aM = 0, ultY = 0, baja = false;
function mide() { alto = fijo.clientHeight; tP = portada.offsetTop; tB = tP + portada.offsetHeight - alto * 2; // las hojas se quedan pegadas al llegar: su sitio se suma, no se pregunta
  let y0 = tP + portada.offsetHeight - alto; hojas = $$('.hojaweb').map(e => { const h = {e, y: y0}; y0 += e.offsetHeight; return h; }); tF = hojas[0].y; tM = hojas[1].y; aM = seccion.offsetHeight; fichaAlto = ficha.offsetHeight; fijo.style.setProperty('--fa', fichaAlto + 'px'); }
const frase = (el, v, y = 0) => { el.style.opacity = v; el.style.transform = `translateY(${y}px)`; }, asoma = (a, b, c, d, x) => sua(a, b, x) * (1 - sua(c, d, x));

/* ---------- mirada: la cabeza y los ojos van detrás del dedo o del ratón; si no hay nadie, miran por su cuenta ---------- */
const mira = {x: 0, y: 0, hasta: 0, sac: 0, px: 0, py: 0, encima: false};
const mueve = (x, y, encima) => { mira.x = lim((x / innerWidth - .5) * 2, -1, 1); mira.y = lim((y / innerHeight - .5) * 2, -1, 1); mira.px = x; mira.py = y; mira.encima = encima; mira.hasta = performance.now() + 2600; };
let raton = false; // con ratón la serpiente se queda donde lo dejes
addEventListener('pointermove', e => { if (e.pointerType !== 'touch') { raton = true; mueve(e.clientX, e.clientY, e.target === tallerCv); } }, {passive: true});
for (const t of ['touchstart', 'touchmove']) addEventListener(t, e => { const d = e.touches[0]; mueve(d.clientX, d.clientY, e.target === tallerCv); frena(); }, {passive: true});
for (const t of ['touchend', 'touchcancel']) addEventListener(t, () => { mira.encima = false; mira.hasta = performance.now() + 1600; }, {passive: true});
document.documentElement.addEventListener('pointerleave', () => { mira.encima = false; raton = false; mira.hasta = performance.now() + 1500; });
tallerCv.addEventListener('pointerdown', e => { if (!H || enMesa || s > 1.4) return; const r = tallerCv.getBoundingClientRect(); H.toca(e.clientX - r.left, e.clientY - r.top); mueve(e.clientX, e.clientY, true); });

/* ---------- un solo lienzo 3D para dos sitios: la pieza y el lavabo a medida ---------- */
let enMesa = false; const mesa = $('#mesa'), sitio = $('#sitioPieza'), NOM = [tallerCv.getAttribute('aria-label'), 'Tu lavabo a medida en 3D, con el ancho, el fondo y el alto en centímetros. Se puede girar.'];
function muda(v) { if (enMesa === v || !T || (v && !M)) return; enMesa = v; (v ? mesa : sitio).prepend(tallerCv); tallerCv.setAttribute('aria-label', NOM[+v]); T.mide(v); if (v) { M.mide(); M.paso(1, true); } }

/* ---------- girar el lavabo ---------- */
let arr = null; const giro = {obj: 0, alt: 0, acer: 1, foco: 0};
tallerCv.addEventListener('pointerdown', e => { if (!enMesa && !fichaLista) return; arr = enMesa ? {x: e.clientX, y: e.clientY, g: M.S.vg, a: M.S.va} : {x: e.clientX, y: e.clientY, g: giro.obj, a: giro.alt}; tallerCv.setPointerCapture(e.pointerId); });
tallerCv.addEventListener('pointermove', e => { if (!arr) return; const dx = e.clientX - arr.x; if (enMesa) { M.S.vg = arr.g - dx * .0095; if (e.pointerType === 'mouse') M.S.va = lim(arr.a + (e.clientY - arr.y) * .004, .12, 1.2); return; } giro.obj = arr.g - dx * .0105; if (e.pointerType === 'mouse') giro.alt = lim(arr.a + (e.clientY - arr.y) * .004, -.30, .75); marca(null); });
const suelta = () => { arr = null; }; tallerCv.addEventListener('pointerup', suelta); tallerCv.addEventListener('pointercancel', suelta);
const VISTAS = {frente: [0, 0, 1], lado: [1.30, -.12, 1], arriba: [0, .78, 1.02], grifo: [-.35, -.22, 1.9, 1]};
const marca = v => $$('[data-vista]').forEach(b => b.setAttribute('aria-pressed', b.dataset.vista === v));
$$('[data-vista]').forEach(b => b.onclick = () => { $('#vistas').dataset.x = 1; const v = VISTAS[b.dataset.vista], v2 = Math.PI * 2; giro.obj = v[0] + Math.round((giro.obj - v[0]) / v2) * v2; giro.alt = v[1]; giro.acer = v[2]; giro.foco = v[3] || 0; marca(b.dataset.vista); });
// los saltos largos van directos: bajar diez pantallas con animación marea
let salto = false, hojas = [];
const salta = y => { salto = Math.abs(y - scrollY) > alto * 2.5; frena(); scrollTo({top: y, behavior: quieto || Math.abs(y - scrollY) > alto * 2.5 ? 'instant' : 'smooth'}); };
$$('[data-ir=ficha]').forEach(a => a.onclick = e => { e.preventDefault(); abreMenu(false); salta(tB); });
$('#marca').onclick = e => { e.preventDefault(); abreMenu(false); salta(0); };
// pasar la película sola: el botón hace por ti lo que haría el dedo; en cuanto tocas, mandas tú
let peli = 0; const frena = () => { peli++; };
function pasa(hasta, ms) { if (quieto) return scrollTo({top: hasta, behavior: 'instant'}); const yo = ++peli, y0 = scrollY, t0 = performance.now(), va = t => { if (yo !== peli) return; const k = lim((t - t0) / ms), e = k < .5 ? 2 * k * k : 1 - (2 - 2 * k) ** 2 / 2; scrollTo({top: y0 + (hasta - y0) * e, behavior: 'instant'}); if (k < 1) requestAnimationFrame(va); }; requestAnimationFrame(va); }
addEventListener('wheel', frena, {passive: true}); addEventListener('keydown', frena);
$('#personaliza').onclick = () => pasa(tB, 11000); $('#vuelve').onclick = () => pasa(0, 7000); $('#directo').onclick = () => pasa(tB, 26000);
$$('[data-zoom]').forEach(b => b.onclick = () => { giro.acer = lim(giro.acer * (b.dataset.zoom > 0 ? 1.22 : 1 / 1.22), .8, 2.4); });

/* ---------- las hojas entran con el filo ondulado de una serpiente ---------- */
const filo = $('#filo'), linea$ = $('path', filo); let filoVa = false;
function dientes(y) {
  let hay = null; const W = innerWidth;
  for (const h of hojas) { const k = (y - (h.y - alto)) / alto; if (k <= 0 || k >= 1 || quieto) { if (h.cl) { h.e.style.clipPath = ''; h.cl = false; } if (k <= 0 && !quieto) { h.e.style.clipPath = 'inset(100% 0 0 0)'; h.cl = true; } continue; }
    const a = Math.min(alto * .085, 90) * Math.sin(Math.PI * k) ** .7, n = 44, f = k * 5.2, top = (1 - k) * alto, L = []; for (let i = 0; i <= n; i++) { const x = i / n; L.push([x * W, a * (1 + .72 * Math.sin(x * 7.4 - f) + .28 * Math.sin(x * 13.1 + f * 1.3))]); }
    h.e.style.clipPath = `polygon(${L.map(([x, v]) => `${x.toFixed(1)}px ${v.toFixed(1)}px`).join(',')},${W}px 100%,0 100%)`; h.cl = true; hay = L.map(([x, v], i) => `${i ? 'L' : 'M'}${x.toFixed(1)} ${(v + top).toFixed(1)}`).join('');
  }
  if (hay) linea$.setAttribute('d', hay); if (!!hay !== filoVa) { filoVa = !!hay; filo.style.opacity = +filoVa; }
}

/* ---------- bucle ---------- */
let antes = 0, media = .016, cuadros = 0, probando = null, clavado = false, vaiven = 0, invitado = false;
function cuadro(ahora) {
  requestAnimationFrame(cuadro); if (document.hidden) { antes = ahora; return; }
  const real = Math.min(.25, (ahora - antes) / 1000 || .016), dt = Math.min(.05, real); antes = ahora; dientes(scrollY); const y = scrollY, meta = linea((y - tP) / alto);
  // la película va con calma: persigue a la rueda, no salta con ella
  s = quieto || salto || !escenaVisible ? meta : s + (meta - s) * (1 - Math.exp(-real * 3)); salto = false; if (Math.abs(meta - s) < .0004) s = meta;
  const estaba = escenaVisible; escenaVisible = y < tB + alto;
  // la barra cambia de tinta según lo que tenga debajo
  let tinta = s > 7.55 ? 'negra' : 'crema'; for (const h of hojas) if (y > h.y - 40) tinta = h.e.dataset.barra; if (barra.classList.contains('conmenu')) tinta = 'crema'; barra.dataset.tinta = tinta; barra.classList.toggle('raya', tinta === 'negra' && y < tF - alto * .98 && s > 9.2);
  if (T && (escenaVisible || estaba) && !enMesa) {
    const S = T.S, h = H.S; if (ahora > mira.hasta && !raton && ahora > mira.sac) { mira.sac = ahora + 3200 + Math.random() * 3600; const c = Math.random(); const v = innerWidth < innerHeight; mira.x = (v ? .16 : .56) + (Math.random() - .5) * .34; mira.y = (v ? .36 : .34) + (Math.random() - .5) * .36; if (c < .25 && !v) mira.x = -.62; }
    h.pm = quieto ? [0, 0] : [mira.x, mira.y]; S.mira = quieto ? [S.W < S.H ? .16 : .60, .36] : h.pm; if (quieto) h.vida = 9; S.s = s; h.todo = lim((s - .30) / 1.25); h.todo = h.todo * h.todo * (3 - 2 * h.todo);
    if (T.toca3 && s < 3.7 && mira.encima && (raton || ahora < mira.hasta)) { const r = tallerCv.getBoundingClientRect(); S.dedo = T.toca3(mira.px - r.left, mira.py - r.top); } else S.dedo = null;
    fichaLista = s > 9.5; const e = 1 - Math.exp(-dt * 7);
    // la primera vez se balancea un poco: así se entiende que se puede girar
    if (s > 9.9 && !invitado && !quieto) { invitado = true; vaiven = ahora + 500; } if (arr) vaiven = 0; const kv = vaiven ? (ahora - vaiven) / 2100 : 1, bal = kv > 0 && kv < 1 ? .34 * Math.sin(kv * Math.PI * 2) * (1 - kv) : 0; if (!fichaLista) { giro.obj *= 1 - e; giro.alt *= 1 - e; giro.acer += (1 - giro.acer) * e; giro.foco = 0; if (s < 9.4) marca('frente'); }
    tam0 += (tamano - tam0) * e; S.giro += (giro.obj + bal - S.giro) * e; S.alt += (giro.alt - S.alt) * e; S.acer += (giro.acer * tam0 * (S.W < S.H ? 1 : .93) - S.acer) * e; S.foco += (giro.foco - S.foco) * e; S.sub = S.W < S.H ? .5 - (alto - fichaAlto + 6) / 2 / alto : .02; S.lat = S.W < S.H ? 0 : .13;
    T.paso(quieto ? 0 : dt); T.pinta(); fijo.classList.toggle('gira', fichaLista);
    const pie = 1 - sua(.10, .42, s), P = $('#pieHeroe'); P.style.opacity = pie; P.style.visibility = pie > .02 ? 'visible' : 'hidden';
    frase($('#f1'), asoma(.62, .90, 1.75, 2.05, s), 0); frase($('#f2'), asoma(2.55, 2.85, 3.35, 3.60, s), 0);
    const c = asoma(5.45, 5.80, 6.42, 6.68, s); casa.style.opacity = c; casa.style.visibility = c > .02 ? 'visible' : 'hidden'; casa.style.transform = `translateY(${(1 - sua(5.45, 5.80, s)) * 26}px)`; casa.classList.toggle('abre', c > .5);
    const f = sua(9.36, 9.66, s); ficha.style.opacity = f; ficha.style.visibility = f > .02 ? 'visible' : 'hidden'; ficha.style.transform = `translateX(${(1 - f) * 34}px)`; vistas.style.opacity = f; vistas.style.visibility = f > .02 ? 'visible' : 'hidden';
  }
  if (M) {
    const ve = y > tM - alto * .995 && y < tM + aM; if (ve !== enMesa && (ve || y < tF + alto)) muda(ve);
    if (enMesa && y > tM - alto && y < tM + aM - 60) { if (!quieto && !arr && !girada) M.S.vg = .55 + .22 * Math.sin(ahora / 2600); if (arr) girada = true; M.paso(quieto ? 1 : dt, quieto); M.pinta(); tda.pintaCotas(); }
  }
  // si el móvil va justo, baja un poco la resolución; si eso no lo arregla (el modo ahorro va siempre a 30), se la devuelve
  media = media * .95 + real * .05;
  if (!clavado && !enMesa && T && ++cuadros > 50) {
    if (probando) { if (media > probando.m * .87) { nivel = probando.n; T.calidad(nivel); clavado = true; } probando = null; cuadros = 0; }
    else if (media > .027 && nivel > 1) { probando = {m: media, n: nivel}; nivel = Math.max(1, nivel - .35); T.calidad(nivel); cuadros = 0; }
  }
}
let fichaAlto = 0, girada = false;
let nivel = Math.min(devicePixelRatio || 1, 2);

/* ---------- fotos para la bolsa ---------- */
function retrato(x0, y0, l) { const c = document.createElement('canvas'); c.width = c.height = 240; const x = c.getContext('2d'), g = x.createRadialGradient(100, 80, 10, 120, 120, 190); g.addColorStop(0, '#a30d24'); g.addColorStop(1, '#3a0610'); x.fillStyle = g; x.fillRect(0, 0, 240, 240); x.drawImage(tallerCv, x0, y0, l, l, 0, 0, 240, 240); return c.toDataURL('image/jpeg', .86); }
tda.retratoGorgona = () => { if (!T?.pinta2 || enMesa || s < 9.4) return ''; T.pinta(); const w = tallerCv.width, h = tallerCv.height, v = T.S.W < T.S.H, l = v ? w : h; return retrato(v ? 0 : (w - l) * .22, 0, l); };
tda.retrato = () => { if (!M || !enMesa) return ''; M.pinta(); const w = tallerCv.width, h = tallerCv.height, l = Math.min(w, h); return retrato((w - l) / 2, (h - l) / 2, l); };

/* ---------- menú ---------- */
const menu = $('#menu'), bMenu = $('#abreMenu'), abreMenu = v => { menu.classList.toggle('abre', v); menu.inert = !v; bMenu.setAttribute('aria-expanded', v); bMenu.textContent = v ? 'Cerrar' : 'Menú'; document.body.style.overflow = v ? 'hidden' : ''; barra.classList.toggle('conmenu', v); };
bMenu.onclick = () => abreMenu(!menu.classList.contains('abre')); addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('abre')) { abreMenu(false); bMenu.focus(); } });
$$('.menu a, .barra nav a').forEach(a => { if (!a.dataset.ir) a.onclick = e => { e.preventDefault(); abreMenu(false); salta(hojas.find(h => '#' + h.e.id === a.getAttribute('href')).y); }; });

/* ---------- arranque: primero Medusa; la serpiente, el baño y lo demás llegan mientras la miras ---------- */
ponPiedra('macael', true); mide();
// si la página se renueva mientras alguien la usa, vuelve al mismo sitio, con la misma piedra, la bolsa y lo que había escrito
const hot = window.claude?.hot; let previo = {};
hot?.snapshot(() => ({y: scrollY / alto, piedra: estado.piedra, tam: estado.tam, metal: estado.metal, tienda: tda.guarda()}));
const repon = () => { const d = previo; if (d.tienda) tda.repon(d.tienda); $(`[data-tam="${+d.tam || 0}"]`)?.click(); if (d.y > 0) scrollTo({top: d.y * alto, behavior: 'instant'}); };
const repon3 = () => { const d = previo; if (d.piedra !== estado.piedra && Object.hasOwn(PIEDRAS, d.piedra ?? '')) ponPiedra(d.piedra, false, innerWidth / 2, innerHeight / 2); if (d.metal !== estado.metal) $$('[data-metal]').find(b => b.dataset.metal === d.metal)?.click(); };
const arranca = async d => {
  previo = d || {};
  try { T = await viaje(tallerCv, {piedras: PIEDRAS, k: estado.piedra, px: nivel}); H = T.H; T.S.quieto = quieto; } catch (e) { console.warn('portada sin WebGL', e); T = null; fijo.style.background = '#5a0a18 url(img/portada.jpg) 50% 0/cover'; tallerCv.style.display = 'none'; portada.classList.add('plana'); mide(); }
  avance(.7); mide(); repon(); requestAnimationFrame(cuadro); requestAnimationFrame(() => document.body.classList.add('lista'));
  setTimeout(async () => { try { await T.carga(); if (estado.piedra !== T.S.piedra) T.piedra(estado.piedra); mide(); M = await medida(T, {k: estado.piedra, piedras: PIEDRAS}); M.tinta('#fbefe1'); tda.pon(M); } catch (e) { console.warn('lavabo sin WebGL', e); } repon3(); $$('img[loading=lazy]').forEach(i => { i.loading = 'eager'; }); avance(1); window.listo = T || 1; }, 60);
  let q; addEventListener('resize', () => { clearTimeout(q); q = setTimeout(() => { mide(); T?.mide(enMesa); if (enMesa) M.mide(); }, 120); });
};
hot?.ready ? hot.ready(arranca) : arranca(hot?.data);
