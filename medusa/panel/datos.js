// Datos de ejemplo. Todo sale de una sola lista de pedidos, así los números de una pantalla cuadran con los de otra.
export const PIEDRAS = {
  macael: {n: 'Blanco Macael', l: 'Almería', q: .33, f: ['#23382d', '#070d0a'], t: '#e9e4d8', a: '#7fe3a6', o: 1, bloques: 6},
  marquina: {n: 'Negro Marquina', l: 'Bizkaia', q: .26, f: ['#cfc8ba', '#8d8577'], t: '#15140f', a: '#f4efe4', o: 0, bloques: 4},
  serpentina: {n: 'Verde Serpentina', l: 'Granada', q: .18, f: ['#dcd9c9', '#9a9c88'], t: '#12382a', a: '#8affc0', o: 0, bloques: 1},
  marfil: {n: 'Crema Marfil', l: 'Alicante', q: .13, f: ['#3a2c20', '#0f0b08'], t: '#eadbc2', a: '#ffe1a8', o: 1, bloques: 5},
  alicante: {n: 'Rojo Alicante', l: 'Alicante', q: .10, f: ['#e2d3c2', '#a98f7a'], t: '#5d1a12', a: '#ffd2b0', o: 0, bloques: 3},
};
export const BASE = {42: 3400, 48: 3900, 56: 4600}, EXTRA = {macael: 0, marquina: 250, alicante: 180, serpentina: 420, marfil: 0};
export const GRIFO = {laton: 'grifo de latón', negro: 'grifo negro', niquel: 'grifo de níquel'};
export const ETAPAS = ['Nuevo', 'Talla', 'Pulido', 'Embalaje', 'Enviado'], PLAZO = 14;
const GENTE = [['Carmen Ruiz', 'Sevilla'], ['Andrés Molina', 'Madrid'], ['Lucía Ferrer', 'Valencia'], ['Iker Zabala', 'Bilbao'], ['Marta Soler', 'Girona'], ['Pablo Vidal', 'Palma'], ['Nuria Campos', 'Zaragoza'], ['Hugo Serra', 'Barcelona'], ['Elena Prieto', 'Málaga'], ['Tomás Rey', 'Vigo'], ['Sara Pons', 'Mahón'], ['Óscar León', 'Murcia'], ['Inés Cano', 'Granada'], ['Rubén Gil', 'Burgos'], ['Alba Nieto', 'Cádiz'], ['Dani Roca', 'Tarragona'], ['Vera Luna', 'Toledo'], ['Bruno Sáez', 'Logroño']];

const azar = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const elige = (r, L) => { let x = r(); for (const [k, p] of L) if ((x -= p) < 0) return k; return L[0][0]; };
const RITMO = [2, 1, 1, 2, 1, 1, 1, 1, 1, 2, 1, 0, 1, 1]; // las dos últimas semanas, de hoy hacia atrás
export const DIAS = [], PEDIDOS = [];
const HACE = 730;
for (let k = 0; k < HACE; k++) {
  const r = azar(4021 + k * 131), media = (1.12 - .62 * k / HACE) * (1 + .2 * Math.cos((k + 18) / 365 * 6.283));
  const n = k < RITMO.length ? RITMO[k] : Math.floor(media + r() * 1.15), L = [];
  for (let i = 0; i < n; i++) {
    const piedra = elige(r, Object.entries(PIEDRAS).map(([a, b]) => [a, b.q])), tam = elige(r, [['48', .52], ['42', .27], ['56', .21]]), metal = elige(r, [['laton', .58], ['negro', .27], ['niquel', .15]]);
    L.push({k, piedra, tam, metal, precio: BASE[tam] + EXTRA[piedra]});
  }
  DIAS.push({k, pedidos: L, euros: L.reduce((t, p) => t + p.precio, 0), visitas: Math.round((132 - 58 * k / HACE) * (.74 + r() * .5) + n * 17)});
  PEDIDOS.push(...L);
}
PEDIDOS.forEach((p, i) => { [p.cliente, p.ciudad] = GENTE[i * 5 % GENTE.length]; p.id = 'M-' + (1000 + PEDIDOS.length - i); p.etapa = p.k < 2 ? 0 : p.k < 7 ? 1 : p.k < 11 ? 2 : p.k < 13 ? 3 : 4; });

export const HOY = new Date(); HOY.setHours(12, 0, 0, 0);
export const fecha = k => { const d = new Date(HOY); d.setDate(d.getDate() - k); return d; };
const f = o => new Intl.DateTimeFormat('es', o);
const F = {largo: f({weekday: 'long', day: 'numeric', month: 'long'}), dia: f({weekday: 'long', day: 'numeric'}), corto: f({day: 'numeric', month: 'short'}), letra: f({weekday: 'short'}), mes: f({month: 'long', year: 'numeric'}), mesc: f({month: 'short'}), sem: f({weekday: 'long'})};
export const di = (q, d) => F[q].format(d).replace('.', '');
export const mayus = s => s[0].toUpperCase() + s.slice(1);
export const euros = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, '.') + ' €';
export const miles = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, '.');
export const breve = n => n >= 1e6 ? (n / 1e6).toFixed(2).replace('.', ',') + ' M€' : euros(n);

// tres periodos: cada uno con sus columnas y con el periodo anterior para comparar
export const PERIODOS = {semana: {n: 7, t: 'Semana', d: 'los 7 días anteriores', u: 'Últimos 7 días'}, mes: {n: 30, t: 'Mes', d: 'los 30 días anteriores', u: 'Últimos 30 días'}, ano: {n: 365, t: 'Año', d: 'el año anterior', u: 'Últimos 12 meses'}};
const suma = (a, b, q) => DIAS.slice(a, b).reduce((t, d) => t + (q === 'pedidos' ? d.pedidos.length : d[q]), 0);
export function resumen(p) {
  const {n} = PERIODOS[p]; let B = [];
  if (p === 'ano') { // por meses de calendario
    const M = new Map(); for (let k = 0; k < 400; k++) { const d = fecha(k), c = d.getFullYear() * 12 + d.getMonth(); if (!M.has(c)) { if (M.size === 12) break; M.set(c, {d, a: k, b: k}); } M.get(c).b = k + 1; }
    B = [...M.values()].reverse().map(m => ({a: m.a, b: m.b, eje: di('mesc', m.d), nom: mayus(di('mes', m.d))}));
  } else for (let k = n - 1; k >= 0; k--) { const d = fecha(k); B.push({a: k, b: k + 1, eje: p === 'semana' ? (k ? mayus(di('letra', d)) : 'Hoy') : (k ? k % 7 === 0 ? di('corto', d) : '' : 'Hoy'), nom: k ? mayus(di(p === 'semana' ? 'dia' : 'largo', d)) : 'Hoy'}); }
  for (const b of B) { b.euros = suma(b.a, b.b, 'euros'); b.pedidos = suma(b.a, b.b, 'pedidos'); b.visitas = suma(b.a, b.b, 'visitas'); }
  const fin = p === 'ano' ? B[0].b : n, ahora = {}, antes = {}; for (const q of ['euros', 'pedidos', 'visitas']) { ahora[q] = suma(0, fin, q); antes[q] = suma(fin, Math.min(HACE, fin * 2), q); }
  ahora.medio = ahora.euros / Math.max(1, ahora.pedidos); antes.medio = antes.euros / Math.max(1, antes.pedidos);
  const piedras = Object.keys(PIEDRAS).map(k => ({k, n: DIAS.slice(0, fin).reduce((t, d) => t + d.pedidos.filter(x => x.piedra === k).length, 0)})).sort((a, b) => b.n - a.n);
  return {B, ahora, antes, piedras};
}

export const CHARLAS = [
  {quien: 'Carmen Ruiz', color: '#c98d6b', nuevo: 1, hora: '18:42', M: [[0, 'Hola. ¿El de 48 cabe en un mueble de 50 de fondo?', '18:20'], [1, 'Sí, entra justo. Si prefieres aire alrededor, mejor el de 42.', '18:31'], [0, 'Pues el de 42. ¿Me enseñas la veta antes de tallarlo?', '18:42']], R: ['Claro, mañana te mando la foto del bloque', 'Te lo cambio al de 42 ahora mismo', '¿Te viene bien que te llame?']},
  {quien: 'Leire Arana', color: '#6f93a8', nuevo: 1, hora: '16:05', M: [[0, '¿Lo hacéis en Negro Marquina con el grifo negro?', '16:05']], R: ['Sí, y queda precioso', 'Te preparo una imagen con ese grifo']},
  {quien: 'Elena Prieto', color: '#8a9a6b', nuevo: 0, hora: 'Ayer', M: [[1, 'Elena, tu lavabo sale hoy del taller.', 'Ayer, 9:10'], [0, '¡Qué ganas! Aviso al fontanero.', 'Ayer, 9:26']], R: ['Mándanos una foto cuando esté puesto', 'Llega el jueves por la mañana']},
  {quien: 'Pablo Vidal', color: '#a58abb', nuevo: 0, hora: 'Mar', M: [[0, '¿Enviáis a Palma?', 'Mar, 11:02'], [1, 'Sí. Va en caja de madera y tarda una semana.', 'Mar, 11:20'], [0, 'Perfecto, gracias.', 'Mar, 11:24']], R: ['A ti, Pablo']},
];
const listo = PEDIDOS.find(p => p.etapa === 3), pulido = PEDIDOS.find(p => p.etapa === 2);
export const AGENDA = [{h: '9:30', q: 'Llega un bloque de Blanco Macael', ok: 1}, {h: '12:00', q: 'Foto de la veta para Carmen', charla: 'Carmen Ruiz', ok: 0}, {h: '16:30', q: 'Recogen el lavabo de ' + listo.cliente.split(' ')[0], pedido: listo.id, ok: 0}, {h: '18:00', q: 'Revisar el pulido de ' + pulido.cliente.split(' ')[0], pedido: pulido.id, ok: 0}];
