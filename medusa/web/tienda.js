// La tienda: los otros lavabos, el encargo a medida, la bolsa y la compra de prueba. Nada se envía ni se guarda.
import {PIEDRAS} from './heroe.js';
import {GRIFOS} from './pieza.js';
import {ACABADOS, peso} from './medida.js';
const $ = (s, d = document) => d.querySelector(s), $$ = (s, d = document) => [...d.querySelectorAll(s)];
const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const euros = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, '.') + ' €';
export const BASE = {42: 3400, 48: 3900, 56: 4600}, EXTRA = {macael: 0, marquina: 250, alicante: 180, serpentina: 420, marfil: 0};
export const OBRAS = {
  esteno: {n: 'Esteno', p: 4200, d: 'Dos serpientes trenzadas hacen el borde.', m: '46 cm de diámetro y 16 de alto', kg: 48, alt: 'Lavabo redondo con dos serpientes trenzadas en el borde'},
  euriale: {n: 'Euríale', p: 3700, d: 'Escamas por fuera, liso por dentro.', m: '62 × 40 cm y 15 de alto', kg: 47, alt: 'Lavabo ovalado con escamas talladas por fuera'},
  egida: {n: 'Égida', p: 3200, d: 'Ancho y bajo, como el escudo de Atenea.', m: '60 cm de diámetro y 9 de alto', kg: 44, alt: 'Lavabo redondo, ancho y bajo, con acanaladuras'},
  perseo: {n: 'Perseo', p: 6900, d: 'Roca rota por fuera y un corte limpio arriba.', m: '45 × 40 cm y 88 de alto, de pie', kg: 240, alt: 'Lavabo de pie tallado en un bloque de roca'},
};
const foto = (o, k) => `img/${o}-${k}.webp`, limpio = t => String(t).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);

export function tienda({estado, precioGorgona}) {
  /* ---------- la familia: una foto por piedra; al cambiarla, la nueva se abre desde la muestra que has tocado ---------- */
  const caja = $('#obras'); let piedra = estado.piedra;
  for (const [k, o] of Object.entries(OBRAS)) {
    const a = document.createElement('article'); a.className = 'obra ' + k; a.dataset.obra = k;
    a.innerHTML = `<div class="foto"><img src="${foto(k, piedra)}" alt="${o.alt}" width="1024" height="1280" loading="lazy" decoding="async"></div>
      <div class="datos"><h3>${o.n}</h3><p class="precio"></p><p class="que">${o.d}</p><p class="mide">${o.m}. Pesa unos ${o.kg} kg.</p><button class="segundo">Añadir <span class="oculto">${o.n}</span> a la bolsa</button></div>`;
    $('button', a).onclick = () => mete({obra: k, n: o.n, piedra: estado.piedra, l: [PIEDRAS[estado.piedra].n, o.m], precio: o.p + EXTRA[estado.piedra], foto: foto(k, estado.piedra), kg: o.kg, dias: 14});
    caja.append(a);
  }
  const precios = () => $$('.obra').forEach(a => { $('.precio', a).textContent = euros(OBRAS[a.dataset.obra].p + EXTRA[estado.piedra]); });
  async function cambia(k, x, y) {
    piedra = k; precios();
    for (const a of $$('.obra')) {
      const f = $('.foto', a), r = f.getBoundingClientRect(), ve = r.bottom > -80 && r.top < innerHeight + 80, n = new Image(1024, 1280); n.alt = ''; n.decoding = 'async'; n.src = foto(a.dataset.obra, k);
      if (!ve) { const i = $('img', f); $$('img', f).slice(1).forEach(e => e.remove()); i.loading = 'lazy'; i.src = n.src; continue; }
      n.decode().catch(() => {}).then(() => {
        if (piedra !== k) return; const v = $$('img', f); if (quieto) { v[0].src = n.src; return; }
        const cx = x - r.left, cy = y - r.top, R = Math.hypot(Math.max(cx, r.width - cx), Math.max(Math.abs(cy), Math.abs(r.height - cy))) + 40; n.className = 'nueva'; f.append(n);
        const m = n.animate([{clipPath: `circle(0px at ${cx}px ${cy}px)`}, {clipPath: `circle(${R}px at ${cx}px ${cy}px)`}], {duration: 900, easing: 'cubic-bezier(.45,.05,.2,1)', fill: 'forwards'});
        m.onfinish = () => { if (!n.isConnected) return; v[0].src = n.src; v[0].decode().catch(() => {}).then(() => n.remove()); };
      });
    }
  }

  /* ---------- a medida ---------- */
  const Q = {forma: 'ovalado', an: 60, fo: 40, al: 14, acabado: 'pulido'}, LIM = {an: [36, 120], fo: [30, 60], al: [10, 24]}; let M = null;
  const datos = () => ({forma: Q.forma, a: Q.an / 200, b: (Q.forma === 'redondo' ? Q.an : Q.fo) / 200, h: Q.al / 100, acabado: Q.acabado});
  const litros = () => Q.an * (Q.forma === 'redondo' ? Q.an : Q.fo) * Q.al / 1000;
  const coste = () => Math.round((1100 + litros() * 52 + (Q.acabado === 'abujardado' ? 160 : 0) + EXTRA[estado.piedra] * litros() / 34) / 10) * 10;
  function pintaMedida() {
    const red = Q.forma === 'redondo'; $('#regFo').hidden = red; $('#rotAn').textContent = red ? 'Diámetro' : 'Ancho';
    LIM.an[1] = red ? 60 : 120; $('#rAn').max = LIM.an[1]; if (Q.an > LIM.an[1]) Q.an = LIM.an[1]; if (!red && Q.fo > Q.an) Q.fo = Math.min(Q.fo, Q.an);
    for (const [k, id] of [['an', 'rAn'], ['fo', 'rFo'], ['al', 'rAl']]) { const e = $('#' + id), [a, b] = [+e.min, +e.max]; e.value = Q[k]; e.style.setProperty('--v', (Q[k] - a) / (b - a)); e.setAttribute('aria-valuetext', Q[k] + ' centímetros'); $('#o' + id.slice(1)).textContent = Q[k] + ' cm'; }
    $$('[data-forma]').forEach(b => b.setAttribute('aria-pressed', b.dataset.forma === Q.forma)); $$('[data-acabado]').forEach(b => b.setAttribute('aria-pressed', b.dataset.acabado === Q.acabado));
    const kg = Math.round(peso(datos())), fm = (red ? Q.an : Q.fo) + 8; $('#mPrecio').textContent = euros(coste()); $('#mPeso').textContent = `Pesa unos ${kg} kg. Pide una encimera de al menos ${fm} cm de fondo.`;
    if (M) Object.assign(M.Q, datos());
  }
  $$('[data-forma]').forEach(b => b.onclick = () => { Q.forma = b.dataset.forma; pintaMedida(); }); $$('[data-acabado]').forEach(b => b.onclick = () => { Q.acabado = b.dataset.acabado; pintaMedida(); });
  for (const [k, id] of [['an', 'rAn'], ['fo', 'rFo'], ['al', 'rAl']]) $('#' + id).oninput = e => { Q[k] = +e.target.value; if (k === 'an' && Q.forma !== 'redondo' && Q.fo > Q.an) Q.fo = Q.an; if (k === 'fo' && Q.fo > Q.an) Q.an = Q.fo; pintaMedida(); };
  const cotas = $('#cotas'), G = {}; for (const k of ['an', 'fo', 'al']) { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = '<path/><text/>'; cotas.append(g); G[k] = g; }
  function pintaCotas() {
    for (const c of M.cotas()) {
      const g = G[c.k], [x1, y1] = c.p, [x2, y2] = c.q, dx = x2 - x1, dy = y2 - y1, l = Math.hypot(dx, dy) || 1, nx = -dy / l * 5, ny = dx / l * 5; g.style.opacity = l < 14 ? 0 : 1;
      $('path', g).setAttribute('d', `M${x1} ${y1}L${x2} ${y2}M${x1 - nx} ${y1 - ny}L${x1 + nx} ${y1 + ny}M${x2 - nx} ${y2 - ny}L${x2 + nx} ${y2 + ny}`);
      const t = $('text', g), W = M.S.W, H = M.S.H; let ox = c.k === 'al' ? (x1 < W / 2 ? -12 : 12) : (x1 + x2) / 2 < W / 2 ? -14 : 14, oy = c.k === 'al' ? 5 : 22; t.textContent = c.t; t.setAttribute('text-anchor', c.k === 'al' ? (x1 < W / 2 ? 'end' : 'start') : 'middle'); t.setAttribute('x', Math.min(W - 22, Math.max(22, (x1 + x2) / 2 + ox))); t.setAttribute('y', Math.min(H - 8, (y1 + y2) / 2 + oy));
      if (c.k === 'al' && (x1 < 46 || x1 > W - 46)) { t.setAttribute('text-anchor', 'middle'); t.setAttribute('x', Math.min(W - 22, Math.max(22, x1))); t.setAttribute('y', Math.min(y1, y2) - 12); } // pegada al borde no cabe al lado: el número va encima
    }
  }

  /* ---------- bolsa y compra de prueba ---------- */
  const cajon = $('#cajon'), hoja = $('.hoja', cajon); let foco = null, paso = 'bolsa', entrega = 'calle', pago = 'tarjeta';
  const TITULO = {bolsa: 'Tu bolsa', entrega: '¿Dónde lo llevamos?', pago: 'La señal', hecho: 'Ya es tuyo'}, AVANCE = {bolsa: 0, entrega: 1, pago: 2, hecho: 3};
  const suma = () => estado.bolsa.reduce((s, p) => s + p.precio, 0), porte = () => entrega === 'casa' ? 120 : 0;
  function va(p, mueve = true) {
    paso = p; cajon.classList.toggle('compra', p !== 'bolsa'); $$('[data-paso]', cajon).forEach(e => e.hidden = e.dataset.paso !== p); $('#tCajon').textContent = TITULO[p]; $('#avance').style.setProperty('--a', AVANCE[p] / 3); $('#avance').hidden = p === 'bolsa' || p === 'hecho'; $('#atras').hidden = p === 'bolsa' || p === 'hecho';
    if (p === 'pago') { const t = suma() + porte(), s = Math.round(t / 2); $('#hoyPagas').textContent = euros(s); $('#luegoPagas').textContent = euros(t - s); $('#paga').textContent = `Pagar ${euros(s)} (de prueba)`; }
    hoja.scrollTop = 0; if (mueve) $('#tCajon').focus({preventScroll: true});
  }
  const abre = v => { cajon.classList.toggle('abre', v); cajon.inert = !v; cajon.setAttribute('aria-hidden', !v); document.body.style.overflow = v ? 'hidden' : ''; if (v) { foco = document.activeElement; if (paso === 'hecho') va('bolsa', false); $('#tCajon').focus({preventScroll: true}); } else foco?.focus({preventScroll: true}); };
  function mete(p) { estado.bolsa.push(p); if (paso !== 'bolsa') va('bolsa', false); pintaBolsa(); abre(true); const c = $('#cuenta'); if (!quieto) c.animate([{transform: 'scale(1)'}, {transform: 'scale(1.5)'}, {transform: 'scale(1)'}], {duration: 420, easing: 'ease-out'}); }
  function pintaBolsa() {
    $('#lineas').replaceChildren(...estado.bolsa.map((p, i) => { const li = document.createElement('li'); li.innerHTML = `<img alt="" src="${limpio(p.foto)}"><div><b>${limpio(p.n)}</b><p>${p.l.map(limpio).join('<br>')}</p><button>Quitar<span class="oculto"> ${limpio(p.n)}</span></button></div><span class="pr">${euros(p.precio)}</span>`; $('button', li).onclick = () => { estado.bolsa.splice(i, 1); pintaBolsa(); }; return li; }));
    const n = estado.bolsa.length; $('#cuenta').textContent = n; $('#abreBolsa').setAttribute('aria-label', `Abrir la bolsa, ${n} ${n === 1 ? 'pieza' : 'piezas'}`); $('#vacia').hidden = n > 0; $('#sigue').disabled = !n; $('#total').textContent = euros(suma());
  }
  $('#abreBolsa').onclick = () => abre(true); $$('[data-cierra]').forEach(b => b.onclick = () => abre(false)); addEventListener('keydown', e => e.key === 'Escape' && cajon.classList.contains('abre') && abre(false));
  $('#sigue').onclick = () => va('entrega'); $('#atras').onclick = () => va(paso === 'pago' ? 'entrega' : 'bolsa');
  $$('[name=entrega]').forEach(r => r.onchange = () => { entrega = r.value; }); $$('[name=pago]').forEach(r => r.onchange = () => { pago = r.value; });
  $('#fEntrega').onsubmit = e => { e.preventDefault(); let mal = null; for (const c of $$('#fEntrega input[required]')) { const ok = c.checkValidity(), a = $('#e-' + c.id); c.setAttribute('aria-invalid', !ok); a.hidden = ok; if (!ok && !mal) mal = c; } if (mal) mal.focus(); else va('pago'); };
  const dia = n => { const d = new Date(); d.setDate(d.getDate() + n); return new Intl.DateTimeFormat('es', {day: 'numeric', month: 'short'}).format(d).replace('.', ''); };
  $('#paga').onclick = () => {
    const D = Math.max(...estado.bolsa.map(p => p.dias)), E = [[0, 'Recibimos tu pedido'], [2, 'Te mandamos la foto del bloque y das el visto bueno'], [.5 * D, 'Sale de la talla'], [.8 * D, 'Sale del pulido'], [D, entrega === 'casa' ? 'Lo subimos a tu casa' : 'Lo llevamos a tu puerta']];
    $('#numero').textContent = 'M-' + (1000 + Math.floor(Math.random() * 900) + 90); $('#hitos').replaceChildren(...E.map(([n, t], i) => { const li = document.createElement('li'); li.innerHTML = `<b>${i ? dia(Math.round(n)) : 'Hoy'}</b><span>${t}</span>`; return li; }));
    estado.bolsa = []; pintaBolsa(); va('hecho');
  };
  $('#pideMedida').onclick = () => { const red = Q.forma === 'redondo'; mete({obra: 'medida', n: 'A medida', piedra: estado.piedra, l: [PIEDRAS[estado.piedra].n + ', ' + ACABADOS[Q.acabado].n.toLowerCase(), red ? `${Q.an} cm de diámetro y ${Q.al} de alto` : `${Q.an} × ${Q.fo} cm y ${Q.al} de alto`], precio: coste(), foto: api.retrato?.() || `img/m_${estado.piedra}.jpg`, kg: Math.round(peso(datos())), dias: 28}); };
  $('#anade').onclick = () => mete({obra: 'gorgona', n: 'Gorgona', piedra: estado.piedra, l: [`${PIEDRAS[estado.piedra].n}, ${estado.tam} cm`, GRIFOS[estado.metal].n], precio: precioGorgona(estado), foto: api.retratoGorgona?.() || `img/m_${estado.piedra}.jpg`, kg: 41, dias: 14});

  const api = {cambia, pintaCotas, pintaMedida, abre, pon(m) { M = m; Object.assign(M.Q, datos()); }, piedra() { precios(); pintaMedida(); }, retrato: null, retratoGorgona: null,
    guarda: () => ({Q: {...Q}, bolsa: estado.bolsa, paso, abierto: cajon.classList.contains('abre'), entrega, pago, campos: Object.fromEntries($$('#fEntrega .campo input').map(c => [c.id, c.value]))}),
    repon(d) {
      for (const k in Q) if (typeof d.Q?.[k] === typeof Q[k]) Q[k] = d.Q[k]; pintaMedida(); if (Array.isArray(d.bolsa)) { estado.bolsa = d.bolsa.filter(p => p?.n && p.precio > 0 && Array.isArray(p.l)); pintaBolsa(); }
      for (const k in d.campos) { const c = document.getElementById(k); if (c) c.value = d.campos[k]; }
      for (const [n, v] of [['entrega', d.entrega], ['pago', d.pago]]) { const r = $$(`[name=${n}]`).find(e => e.value === v); if (r) { r.checked = true; r.onchange(); } }
      if (d.abierto && Object.hasOwn(TITULO, d.paso) && (estado.bolsa.length || d.paso === 'bolsa')) { va(d.paso, false); abre(true); }
    }};
  precios(); pintaMedida(); pintaBolsa(); va('bolsa', false); return api;
}
