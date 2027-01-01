// Plantas del patio: se eligen por lugar y se guardan en el navegador.
// Los modelos y su luz vienen en plantas.json / plantas.bin.
import * as T from 'three';

// j: [cuántas, escala] en jardinera · c: en la jardinera chica · m: escala en maceta (sin m = no cabe)
// perros: 'toxica' | 'irrita' | 'ok' (toxicidad: lista de ASPCA para perros)
export const PLANTAS = {
  bugambilia: { nombre: 'Bugambilia', j: [1, .85], c: [1, .55], m: .32, flor: 1, cuida: 'Sol pleno, poca agua', perros: 'ok', nota: 'tiene espinas' },
  rosal: { nombre: 'Rosal', j: [2, .95], c: [1, .8], m: .42, flor: 1, cuida: 'Sol, agua regular', perros: 'ok', nota: 'tiene espinas' },
  cempasuchil: { nombre: 'Cempasúchil', j: [4, 1], c: [2, .95], m: .62, flor: 1, cuida: 'Sol, agua regular, florece en otoño', perros: 'irrita' },
  girasol: { nombre: 'Girasol', j: [2, .95], c: [1, .75], flor: 1, cuida: 'Sol pleno, agua regular', perros: 'ok' },
  lavanda: { nombre: 'Lavanda', j: [2, .95], c: [1, .85], m: .5, flor: 1, cuida: 'Sol pleno, poca agua', perros: 'toxica' },
  geranio: { nombre: 'Geranio', j: [3, 1.15], c: [2, 1], m: .78, flor: 1, cuida: 'Sol, agua regular', perros: 'toxica' },
  hortensia: { nombre: 'Hortensia', j: [2, 1], c: [1, .85], m: .48, flor: 1, cuida: 'Media sombra, mucha agua', perros: 'toxica' },
  alcatraz: { nombre: 'Alcatraz', j: [2, .95], c: [1, .85], flor: 1, cuida: 'Media sombra, mucha agua', perros: 'toxica' },
  nochebuena: { nombre: 'Nochebuena', j: [2, 1.1], c: [1, 1], m: .55, flor: 1, cuida: 'Sol suave, agua regular', perros: 'toxica' },
  agave: { nombre: 'Agave', j: [1, 1], c: [1, .62], m: .34, cuida: 'Sol pleno, muy poca agua', perros: 'irrita', nota: 'tiene puntas filosas' },
  limonero: { nombre: 'Limonero', j: [1, 1.15], c: [1, .85], cuida: 'Sol pleno, agua regular', perros: 'toxica' },
  helecho: { nombre: 'Helecho nido', j: [2, .8], c: [1, .62], m: .44, cuida: 'Sombra, mucha agua', perros: 'ok' },
  calatea: { nombre: 'Calatea', j: [3, 1.45], c: [2, 1.15], m: .85, cuida: 'Sombra, agua frecuente', perros: 'ok' },
  pachira: { nombre: 'Pachira', j: [1, .95], c: [1, .6], cuida: 'Media sombra, agua regular', perros: 'ok' },
};
const PERROS = { toxica: 'Tóxica para perros', irrita: 'Puede irritar a los perros', ok: 'Sin toxicidad conocida para perros' };
const COLORES = [['Rojo', '#C4202E'], ['Rosa', '#E0709C'], ['Magenta', '#C92A7E'], ['Naranja', '#F08A1C'], ['Amarillo', '#F5BE2A'], ['Blanco', '#FAF6EC'], ['Morado', '#7E5CB8'], ['Azul', '#7C93D6']];
// x, y, z del piso de tierra; v: desde dónde se ve [x, y, giro, inclinación]
export const LUGARES = [
  ...[2.62, 1.97, 1.3, .64].map((y, i) => ({ nombre: 'Jardinera ' + (i + 1), t: 'j', x: 3.5, y, z: .255, v: [1.5, y - .45, 76, -11] })),
  { nombre: 'Jardín chico', t: 'c', x: 3.48, y: 3.92, z: .255, v: [1.75, 3.0, 62, -11] },
  ...[2.4, 2.9, 3.4, 3.9].map((y, i) => ({ nombre: 'Pared ' + (i + 1), t: 'm', x: .13, y, z: 1.245, v: [2.3, 3.15, -88, -5] })),
  { nombre: 'Colgante 1', t: 'm', e: 1.15, x: .24, y: 5.12, z: 1.33, v: [2.05, 4.0, -58, -2] },
  { nombre: 'Colgante 2', t: 'm', e: 1.1, x: 1.76, y: 5.14, z: 1.57, v: [2.2, 3.6, -16, 4] },
];
const cabe = (id, l) => !id || !!PLANTAS[id][l.t];
const mezcla = s => s.split(' ').map(q => { if (q === '-') return null; const [e, c] = q.split(':'); return c ? [e, COLORES[c][1]] : [e]; });
// orden: jardineras 1 a 4, chica, pared 1 a 4, colgantes 1 y 2
const MEZCLAS = [
  ['Para los perros', mezcla('bugambilia rosal:1 girasol pachira helecho calatea rosal:0 helecho rosal:4 helecho calatea')],
  ['Mexicana', mezcla('bugambilia cempasuchil agave girasol nochebuena cempasuchil geranio cempasuchil bugambilia:3 bugambilia bugambilia:5')],
  ['Jardín romántico', mezcla('hortensia rosal:1 lavanda hortensia:1 alcatraz lavanda geranio:1 rosal:5 lavanda helecho geranio:5')],
  ['Poca agua', mezcla('lavanda agave bugambilia agave lavanda agave lavanda agave lavanda bugambilia:5 bugambilia')],
  ['Solo verde', mezcla('pachira helecho calatea pachira calatea helecho calatea helecho calatea helecho calatea')],
  ['Vacío', LUGARES.map(() => null)],
];

export async function crearJardin({ bajar, textura, conLuz, raiz, reflejos, redibujar, mirar, guardar, leer, alAbrir }) {
  const $ = id => document.getElementById(id);
  const [J, bin] = await Promise.all([bajar('plantas.json').then(b => JSON.parse(new TextDecoder().decode(b))), bajar('plantas.bin')]);
  const tex = {}; await Promise.all([...new Set(J.especies.flatMap(e => e.partes.map(p => p.tex).filter(Boolean)))].map(async n => { tex[n] = await textura('t/' + n); }));
  const especies = {}, mats = new Map(), grupos = [], mallas = [];
  for (const e of J.especies) especies[e.id] = e.partes.map(p => {
    const g = new T.BufferGeometry(), at = (C, o, n, w, nm) => new T.InterleavedBufferAttribute(new T.InterleavedBuffer(new C(bin, o, p.n * w), w), n, 0, nm);
    g.setAttribute('position', at(Uint16Array, p.p, 3, 4, true)); g.setAttribute('normal', at(Int8Array, p.nr, 3, 4, true)); g.setAttribute('aIrr', at(Uint8Array, p.l, 3, 4, true));
    if (p.uv !== undefined) g.setAttribute('uv', new T.BufferAttribute(new Uint16Array(bin, p.uv, p.n * 2), 2, true));
    g.setIndex(new T.BufferAttribute(new Uint16Array(bin, p.i, p.ni), 1)); return { ...p, g };
  });
  const material = (p, c) => {
    const k = (p.tex || p.k) + c; let m = mats.get(k); if (m) return m;
    m = new T.MeshStandardMaterial({ color: c, roughness: p.k === 'limon' ? .4 : .62, side: T.DoubleSide });
    if (p.tex) { const t = tex[p.tex].clone(); t.repeat.set(p.us, p.us); t.needsUpdate = true; m.map = t; if (p.tex.endsWith('.webp')) m.alphaTest = .45; }
    conLuz(m, null, J.max); m.envMap = reflejos[0]?.envMap ?? null; reflejos.push(m); mats.set(k, m); return m;
  };
  const azar = n => { const s = Math.sin(n * 127.1 + 3.7) * 43758.5; return s - Math.floor(s); };
  let plantado = leer('casa-plantas'); const valida = (q, i) => q === null || (Array.isArray(q) && PLANTAS[q[0]] && especies[q[0]] && cabe(q[0], LUGARES[i]) && (q[1] === undefined || /^#[0-9a-f]{6}$/i.test(q[1])));
  if (!Array.isArray(plantado) || plantado.length !== LUGARES.length || !plantado.every(valida)) plantado = MEZCLAS[0][1].map(q => q && [...q]);

  function plantar(i) {
    const l = LUGARES[i], q = plantado[i]; let g = grupos[i];
    if (g) { raiz.remove(g); for (const m of g.children) mallas.splice(mallas.indexOf(m), 1); }
    g = grupos[i] = new T.Group(); raiz.add(g); if (!q) return;
    const P = PLANTAS[q[0]], [n, s] = l.t === 'm' ? [1, P.m * (l.e || 1)] : P[l.t], ancho = l.t === 'j' ? .33 : .26;
    for (let k = 0; k < n; k++) {
      const a = azar(i * 9 + k), dx = n > 1 ? (k % 2 ? .07 : -.07) : 0, dy = n > 1 ? ((k + .5) / n - .5) * 2 * ancho * .78 : 0, e = s * (.93 + .14 * azar(i * 5 + k * 3)), giro = (a - .5) * 1.3;
      for (const p of especies[q[0]]) {
        const o = new T.Mesh(p.g, material(p, p.k === 'flor' && P.flor && q[1] ? q[1] : p.c)), c = Math.cos(giro), sn = Math.sin(giro);
        o.position.set(l.x + dx + (p.lo[0] * c - p.lo[1] * sn) * e, l.y + dy + (p.lo[0] * sn + p.lo[1] * c) * e, l.z + p.lo[2] * e); o.rotation.z = giro; o.scale.setScalar(p.s * e); o.userData.lugar = i; g.add(o); mallas.push(o);
      }
    }
  }
  const aro = new T.Mesh(new T.RingGeometry(.86, 1, 40), new T.MeshBasicMaterial({ color: '#ffffff', side: T.DoubleSide, toneMapped: false, depthTest: false, transparent: true, opacity: .9 })); aro.renderOrder = 9; aro.visible = false; raiz.add(aro);

  // ---------- panel
  let sel = 0, todas = false; const panel = $('jardin');
  const boton = (t, a) => `<button type="button" ${a}>${t}</button>`;
  $('j-lugares').innerHTML = LUGARES.map((l, i) => boton(l.nombre, `data-i="${i}"`)).join('');
  $('j-mezclas').innerHTML = MEZCLAS.map((m, i) => boton(m[0], `data-i="${i}"`)).join('');
  $('j-plantas').innerHTML = boton('<i class="nada"></i>Nada', 'data-e=""') + Object.entries(PLANTAS).map(([id, p]) => boton(`<img src="p/${id}.webp" alt="" width="64" height="64" loading="lazy">${p.nombre}${p.perros === 'toxica' ? '<b>Tóxica</b>' : ''}`, `data-e="${id}"`)).join('');
  $('j-colores').innerHTML = boton('Natural', 'data-c=""') + COLORES.map(([n, c]) => boton('', `data-c="${c}" aria-label="${n}" title="${n}" style="--c:${c}"`)).join('');
  const centrar = b => b?.scrollIntoView({ inline: 'center', block: 'nearest' });
  function pintarPanel() {
    const l = LUGARES[sel], q = plantado[sel], P = q && PLANTAS[q[0]];
    [...$('j-lugares').children].forEach((b, i) => b.setAttribute('aria-pressed', i === sel));
    for (const b of $('j-plantas').children) { b.hidden = !cabe(b.dataset.e, l); b.setAttribute('aria-pressed', (q ? q[0] : '') === b.dataset.e); }
    $('j-colores').hidden = !P?.flor; for (const b of $('j-colores').children) b.setAttribute('aria-pressed', (q?.[1] || '') === b.dataset.c);
    $('j-info').textContent = P ? `${P.nombre}: ${P.cuida.toLowerCase()}. ${PERROS[P.perros]}${P.nota ? ', pero ' + P.nota : ''}.`.replace('perros, pero tiene puntas', 'perros y tiene puntas') : `${l.nombre}: sin planta.`;
    $('j-info').classList.toggle('ojo', P?.perros === 'toxica');
    aro.visible = !panel.hidden; aro.position.set(l.x, l.y, l.z + .012); const r = l.t === 'j' ? .3 : l.t === 'c' ? .24 : .12; aro.scale.set(r * (l.t === 'm' ? 1 : .85), r, 1);
    redibujar();
  }
  const cambio = () => { guardar('casa-plantas', plantado); pintarPanel(); };
  function elegir(i, ir = true) { sel = i; pintarPanel(); centrar($('j-lugares').children[i]); centrar($('j-plantas').querySelector('[aria-pressed=true]')); if (ir) mirar(LUGARES[i].v); }
  function abrir(i = sel, ir = true) { alAbrir(); panel.hidden = false; document.body.classList.add('jardin'); $('b-plantas').setAttribute('aria-pressed', true); elegir(i, ir); }
  function cerrar() { panel.hidden = true; document.body.classList.remove('jardin'); $('b-plantas').setAttribute('aria-pressed', false); aro.visible = false; redibujar(); }
  const toca = (id, f) => { $(id).onclick = e => { const b = e.target.closest('button'); if (b) f(b.dataset); }; };
  toca('j-lugares', d => elegir(+d.i));
  toca('j-plantas', d => { const c = plantado[sel]?.[0] === d.e ? plantado[sel][1] : undefined; plantado[sel] = d.e ? (c ? [d.e, c] : [d.e]) : null; plantar(sel); cambio(); });
  toca('j-colores', d => { if (!plantado[sel]) return; plantado[sel] = d.c ? [plantado[sel][0], d.c] : [plantado[sel][0]]; plantar(sel); cambio(); });
  toca('j-mezclas', d => { plantado = MEZCLAS[d.i][1].map(q => q && [...q]); LUGARES.forEach((_, i) => plantar(i)); cambio(); mirar([1.95, .55, 22, -9]); });
  $('j-repetir').onclick = () => { const q = plantado[sel], t = LUGARES[sel].t; LUGARES.forEach((l, i) => { if ((l.t === 'm') === (t === 'm') && cabe(q?.[0], l)) { plantado[i] = q && [...q]; plantar(i); } }); cambio(); };
  $('b-plantas').onclick = () => { if (panel.hidden) abrir(); else cerrar(); }; $('j-listo').onclick = cerrar; $('b-plantas').disabled = false;
  LUGARES.forEach((_, i) => plantar(i)); redibujar();
  return { mallas, abrir, cerrar, abierto: () => !panel.hidden, estado: () => plantado };
}
