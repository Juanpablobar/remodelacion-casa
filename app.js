// Recorrido 3D. El modelo (casa.glb) trae la geometría; la luz viene ya calculada:
// en los mapas luz-I.jpg / luz-P.jpg para muros y muebles grandes, y por vértice para lo demás.
// Los colores se aplican aquí, por eso se puede cambiar de paleta al momento.
import * as T from 'three';
import { PALETAS, EDITABLES } from './paletas.js?v=16';
import { crearJardin } from './jardin.js?v=16';

const $ = id => document.getElementById(id);
const quieto = matchMedia('(prefers-reduced-motion:reduce)').matches;
const tactil = matchMedia('(pointer:coarse)').matches;
document.body.classList.toggle('tactil', tactil);
const guardar = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
const leer = k => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } };

// ---------- escena
const lienzo = $('vista');
const R = new T.WebGLRenderer({ canvas: lienzo, antialias: true, powerPreference: 'high-performance' });
// AgX con algo más de contraste y saturación
T.ShaderChunk.tonemapping_pars_fragment = T.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }',
  'vec3 CustomToneMapping( vec3 color ) { vec3 c = pow(AgXToneMapping(color), vec3(1.16)) * 1.08; return saturate(mix(vec3(dot(c, vec3(.2126,.7152,.0722))), c, 1.22)); }');
R.toneMapping = T.CustomToneMapping; R.toneMappingExposure = 1.75;
R.localClippingEnabled = false;
const escena = new T.Scene(), cam = new T.PerspectiveCamera(60, 1, .05, 90);
cam.rotation.order = 'YXZ';
let nitidez = Math.min(devicePixelRatio || 1, 2), sucio = true;
let cielo; const fondo = new T.Color();
let cieloDia, cieloNoche;
{ // cielo
  const c = Object.assign(document.createElement('canvas'), { width: 4, height: 256 }), g = c.getContext('2d'), d = g.createLinearGradient(0, 0, 0, 256);
  d.addColorStop(0, '#5f95cf'); d.addColorStop(.42, '#a9cdea'); d.addColorStop(.5, '#dfeaf0'); d.addColorStop(1, '#cfcabf');
  g.fillStyle = d; g.fillRect(0, 0, 4, 256);
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.mapping = T.EquirectangularReflectionMapping;
  cielo = cieloDia = t;
  const k = Object.assign(document.createElement('canvas'), { width: 2048, height: 1024 }), h = k.getContext('2d'), e = h.createLinearGradient(0, 0, 0, 1024);
  e.addColorStop(0, '#0a1228'); e.addColorStop(.38, '#16223f'); e.addColorStop(.5, '#2b3350'); e.addColorStop(1, '#14161d'); h.fillStyle = e; h.fillRect(0, 0, 2048, 1024);
  for (let i = 0; i < 260; i++) { const a = Math.sin(i * 91.7) * 9999, b = Math.sin(i * 37.3) * 7777, y = (b - Math.floor(b)) * 450; h.fillStyle = `rgba(255,248,230,${.25 + (i % 7) * .09})`; h.fillRect((a - Math.floor(a)) * 2048, y, 1, 1); }
  cieloNoche = new T.CanvasTexture(k); cieloNoche.colorSpace = T.SRGBColorSpace; cieloNoche.mapping = T.EquirectangularReflectionMapping;
  escena.background = t; escena.backgroundIntensity = 1.1;
}

// ---------- carga
const PESO = 13.5e6; let bajado = 0;
const VERSION = new URL(import.meta.url).search; // evita mezclar archivos viejos guardados por el navegador
async function bajar(u) {
  const r = await fetch(u + VERSION); if (!r.ok) throw Error(u + ' ' + r.status);
  const l = r.body.getReader(), p = []; let n = 0;
  for (;;) { const { done, value } = await l.read(); if (done) break; p.push(value); n += value.length; bajado += value.length;
    $('barra').value = Math.min(97, bajado / PESO * 100); $('carga-texto').textContent = `Cargando la casa… ${(bajado / 1e6).toFixed(1)} MB`; }
  const o = new Uint8Array(n); let k = 0; for (const x of p) { o.set(x, k); k += x.length; } return o.buffer;
}
async function imagen(u) {
  const b = await bajar(u), i = new Image(); i.src = URL.createObjectURL(new Blob([b])); await i.decode(); return i;
}
const aniso = Math.min(8, R.capabilities.getMaxAnisotropy());
async function textura(u, lineal) {
  const t = new T.Texture(await imagen(u)); t.wrapS = t.wrapT = lineal ? T.ClampToEdgeWrapping : T.RepeatWrapping;
  t.colorSpace = lineal ? T.NoColorSpace : T.SRGBColorSpace; t.anisotropy = aniso; t.needsUpdate = true;
  if (lineal) { t.generateMipmaps = false; t.minFilter = T.LinearFilter; }
  return t;
}

// ---------- materiales
const uNoche = { value: 0 }, uMapaNoche = { value: new T.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1) }, uMaxNoche = { value: 1 }, uFocos = { value: Array.from({ length: 10 }, () => new T.Vector4(0, 0, 0, 0)) }; uMapaNoche.value.needsUpdate = true;
function conLuz(m, mapa, maximo, afuera) { // afuera: el patio y la calle cambian de noche
  m.onBeforeCompile = s => {
    s.uniforms.uMax = { value: maximo }; if (mapa) s.uniforms.uMapaLuz = { value: mapa };
    if (afuera) Object.assign(s.uniforms, { uNoche, uMapaNoche, uMaxNoche, uFocos });
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
      ${afuera ? 'varying vec3 vLugar;' : ''}
      ${mapa ? 'attribute vec2 aLuz; centroid varying vec2 vLuz;' : 'attribute vec3 aIrr; varying vec3 vIrr;'}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
      ${mapa ? 'vLuz = aLuz;' : 'vIrr = aIrr * aIrr;'} ${afuera ? 'vLugar = (modelMatrix * vec4(transformed, 1.)).xyz;' : ''}`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
      uniform float uMax; ${mapa ? 'uniform sampler2D uMapaLuz; centroid varying vec2 vLuz;' : 'varying vec3 vIrr;'}
      ${afuera ? 'uniform float uNoche; uniform float uMaxNoche; uniform sampler2D uMapaNoche; uniform vec4 uFocos[10]; varying vec3 vLugar;' : ''}`)
      .replace('#include <lights_fragment_maps>', `
      ${mapa ? 'vec3 luz = texture2D(uMapaLuz, vLuz).rgb; luz *= luz * uMax;' : 'vec3 luz = vIrr * uMax;'}
      luz = max(luz, vec3(.035,.033,.03));
      ${afuera ? `if (uNoche > .5) {
        vec3 foco = vec3(0.);
        ${mapa ? 'foco = texture2D(uMapaNoche, vLuz).rgb; foco *= foco * uMaxNoche;' : `for (int i = 0; i < 10; i++) {
          vec3 d = uFocos[i].xyz - vLugar; float q = dot(d, d); vec3 n = normalize((viewMatrix * vec4(d, 0.)).xyz);
          foco += vec3(1., .74, .46) * uFocos[i].w * clamp(dot(geometryNormal, n) * .7 + .3, 0., 1.) / (q + .05); }
          foco = min(foco, vec3(1.6)) * (.35 + .65 * clamp(dot(luz, vec3(.5)), 0., 1.));`}
        luz = luz * vec3(.040, .052, .085) + foco * 1.8;
      }` : ''}
      irradiance += luz * PI;
      #if defined(USE_ENVMAP) && defined(RE_IndirectSpecular)
        radiance += getIBLRadiance(geometryViewDir, geometryNormal, material.roughness) * clamp(dot(luz, vec3(.333)) * 1.6 + .12, 0., 1.);
      #endif`);
  };
  m.customProgramCacheKey = () => (mapa ? 'mapa' : 'vertice') + (afuera ? '-afuera' : '');
}
let raiz, jardin;
const piezas = []; // {mat, k, papel, fijo, arte}
const mallas = [], solidas = [], fuera = [], cuartosMat = [[], [], [], [], [], []];
const color = new T.Color();

// ideas intercambiables: la pared de la sala y el patio
const IDEAS = { p: { vista: [2.25, 1.35, -38, -17], todas: [
  ['p1', 'Abiertas', 'Su elección: mesa de pared de 1.36 × 0.60 m con 4 sillas. Abierta, ocupa 1.3 m desde la pared, contando las sillas.'],
  ['p2', 'Guardadas', 'La mesa baja contra la pared y las sillas se cuelgan de ganchos. Ocupa unos 10 cm y deja el patio libre.']] },
l: { vista: [1.6, .45, -6, -6], todas: [
  ['l2', 'Luz escondida', 'Su elección: unos 10 m de tira LED bajo la jardinera, detrás de la madera, bajo el escalón y sobre la fachada. Nada cuelga ni estorba.']] },
a: { vista: [1.85, 1.8, -126, -17], todas: [
  ['a1', 'En uso', 'Asador de carbón con ruedas, separado de la pared. Mide unos 1.1 m con la repisa abierta y 50 cm de fondo.'],
  ['a2', 'Guardado', 'Con la repisa abatida y su funda, pegado a la esquina. Se puede mover a donde quieran; dos ruedas llevan freno.']] },
s: { vista: [2.0, 9.0, -61, -16], todas: [
  ['s2', 'Abierto', 'Escritorio plegable, abierto: 61 cm de fondo. Sirve para tarea o computadora. A un lado, el espejo largo.'],
  ['s5', 'Cerrado', 'Cerrado sobresale 17 cm y el banco queda debajo. A un lado, el espejo largo.']] },
m: { vista: [1.35, 6.9, 22, -7], todas: [
  ['m0', 'Todas claras', 'Claras todas, con el acento de la escalera.'],
  ['m1', 'Sala: sillón', 'Color solo en la pared del sillón. Las demás quedan claras.', [1.0, 10.6, 148, -8]],
  ['m2', 'Comedor', 'Color solo en la pared de la banca. Separa el comedor sin poner nada en medio.', [2.1, 11.0, -33, -7]],
  ['m3', 'Pared larga', 'Un tono cálido en toda la pared de la pantalla, hasta el comedor. Alarga la casa.', [2.55, 7.1, -32, -6]],
  ['m4', 'Dos colores', 'Su elección: un color en la pared del sillón y el tono cálido en el comedor. Las demás, claras.', [1.0, 6.5, 14, -6]],
  ['m5', 'Media pared', 'Color de 1.10 m para abajo y claro arriba. Con pintura lavable aguanta mejor a los perros y las sillas.', [2.55, 7.1, -32, -8]],
  ['m6', 'Todas de color', 'Todas las paredes con un tono suave de la paleta.']] } };
const capas = []; let idea = { p: 'p1', l: 'l2', a: 'a1', s: 's2', m: 'm4', ...leer('casa-ideas') };
if (leer('casa-mezcla') !== 'm4') { idea.m = 'm4'; guardar('casa-mezcla', 'm4'); guardar('casa-ideas', idea); } // la que eligieron, una sola vez; después se respeta lo que cada quien pruebe
for (const k in IDEAS) if (!IDEAS[k].todas.some(t => t[0] === idea[k])) idea[k] = IDEAS[k].todas[0][0];
const APOYOS = { p1: [[.97, 2.72, .62, .6], [.97, 3.36, .62, .6], [.36, 2.04, .6, .6], [.36, 4.05, .6, .6], [.36, 3.04, .9, 1.7]], p3: [[.86, 2.32, .8, .8], [.86, 3.4, .8, .8], [1.42, 2.3, .62, .6], [1.42, 3.42, .62, .6], [.28, 2.85, .8, 3]], p4: [[.66, 2.5, .62, .62], [.66, 3.13, .62, .62], [.66, 3.76, .62, .62]], p5: [[1, 2.85, 1.5, 2.5], [1.66, 2.25, .62, .6], [1.66, 2.85, .62, .6], [1.66, 3.45, .62, .6], [.28, 2.85, .8, 3]], s2: [[.9, 10.02, .6, .6]], s5: [[.2, 10.02, .46, .5]], a1: [[.42, .85, .85, 1.4]], a2: [[.29, .55, .85, 1.15]] };
async function cargar() {
  raiz = new T.Group(); raiz.rotation.x = -Math.PI / 2; escena.add(raiz);
  const [bin, plano, luzI, luzP] = await Promise.all([bajar('casa.glb'), bajar('plano.json').then(b => JSON.parse(new TextDecoder().decode(b))), textura('luz-I.jpg', 1), textura('luz-P.jpg', 1)]);
  for (const t of [luzI, luzP]) t.flipY = true;
  armar = b => montar(b, luzI, luzP, plano); await armar(bin);
  sombras(plano); return plano;
}
let armar;
async function montar(bin, luzI, luzP, plano) { // lee un .glb y lo agrega a la casa
  const dv = new DataView(bin), nj = dv.getUint32(12, true), J = JSON.parse(new TextDecoder().decode(new Uint8Array(bin, 20, nj))), base = 28 + nj;
  const nombres = [...new Set(J.materials.map(m => m.extras.tex).filter(Boolean))], tex = {};
  await Promise.all(nombres.map(async n => { tex[n] = await textura('t/' + n); }));
  const artes = {};
  await Promise.all([...new Set(J.materials.map(m => m.extras.art).filter(Boolean))].map(async n => {
    const i = await imagen('t/' + n + '.png'), c = Object.assign(document.createElement('canvas'), { width: i.width, height: i.height }), g = c.getContext('2d', { willReadFrequently: true });
    g.drawImage(i, 0, 0); const d = g.getImageData(0, 0, i.width, i.height).data, e = new Uint8Array(i.width * i.height); for (let k = 0; k < e.length; k++) e[k] = d[k * 4];
    artes[n] = { w: i.width, h: i.height, e, hechas: new Map() };
  }));
  const TIPOS = { 5120: Int8Array, 5121: Uint8Array, 5123: Uint16Array, 5125: Uint32Array }, N = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 };
  const attr = i => {
    const a = J.accessors[i], v = J.bufferViews[a.bufferView], C = TIPOS[a.componentType], bs = v.byteStride || N[a.type] * C.BYTES_PER_ELEMENT, st = bs / C.BYTES_PER_ELEMENT;
    const arr = new C(bin, base + v.byteOffset, v.byteLength / C.BYTES_PER_ELEMENT);
    return st === N[a.type] ? new T.BufferAttribute(arr, st, !!a.normalized) : new T.InterleavedBufferAttribute(new T.InterleavedBuffer(arr, st), N[a.type], 0, !!a.normalized);
  };
  for (const n of J.nodes.slice(1)) {
    const me = J.meshes[n.mesh], p = me.primitives[0], M = J.materials[p.material], d = M.extras, x = me.extras, A = p.attributes, g = new T.BufferGeometry();
    g.setAttribute('position', attr(A.POSITION)); g.setAttribute('normal', attr(A.NORMAL)); g.setIndex(attr(p.indices));
    if (A.TEXCOORD_0 !== undefined) g.setAttribute('uv', attr(A.TEXCOORD_0));
    if (A.TEXCOORD_1 !== undefined) g.setAttribute('aLuz', attr(A.TEXCOORD_1));
    if (A.COLOR_0 !== undefined) g.setAttribute('aIrr', attr(A.COLOR_0));
    let m; const pz = { k: d.k || 1, papel: d.p ?? -1, fijo: d.c, arte: d.art && artes[d.art], uv: x.uv };
    if (d.e && M.name !== 'shade') { m = new T.MeshBasicMaterial(); pz.k = Math.min(d.e, 3.2); }
    else {
      m = new T.MeshStandardMaterial({ roughness: d.r, metalness: d.m || 0 });
      if (M.name === 'shade') { m.emissive.set('#ffd9a8'); m.emissiveIntensity = .9; }
      if (d.ds) { m.side = T.DoubleSide; }
      if (d.at) m.alphaTest = .45;
      if (d.a) { m.transparent = true; m.opacity = d.a; m.depthWrite = false; }
      conLuz(m, x.at === 0 ? luzI : x.at === 1 ? luzP : null, x.at === 0 ? plano.max.I : x.at === 1 ? plano.max.P : plano.max.V, x.at === 1 || x.room === 3 || x.room === 5);
      cuartosMat[x.room].push(m);
    }
    if (d.tex) { const t = tex[d.tex].clone(); t.repeat.set(x.uv[0], x.uv[0]); t.offset.set(x.uv[1], x.uv[2]); m.map = t; }
    if (M.name === 'espejo_largo') { m = azogue(); }
    pz.mat = m; const zn = M.name.match(/^white_(\w+)_([ab])$/); pz.muro = zn ? 0 : MUROS[M.name]; if (zn) pz.zona = [zn[1], zn[2]]; piezas.push(pz);
    const o = new T.Mesh(g, m); o.position.fromArray(n.translation); o.scale.setScalar(n.scale[0]); raiz.add(o); o.updateMatrixWorld(true); o.matrixAutoUpdate = false;
    mallas.push(o); if (x.at >= 0) solidas.push(o); else if (x.room === 5) fuera.push(o);
    o.userData = { cuarto: x.room, nombre: M.name, capa: x.capa }; if (x.capa) capas.push(o);
  }
}
function sombras(plano) { // sombra suave bajo los muebles de las ideas
  { const c = Object.assign(document.createElement('canvas'), { width: 64, height: 64 }), g = c.getContext('2d'), d = g.createRadialGradient(32, 32, 2, 32, 32, 32); d.addColorStop(0, 'rgba(0,0,0,.62)'); d.addColorStop(.45, 'rgba(0,0,0,.34)'); d.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = d; g.fillRect(0, 0, 64, 64);
    const m = new T.MeshBasicMaterial({ map: new T.CanvasTexture(c), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
    const s = m.clone(); s.opacity = .8; for (const k in APOYOS) for (const [x, y, w, h] of APOYOS[k]) { const o = new T.Mesh(new T.PlaneGeometry(w, h), s); o.position.set(x, y, (k[0] === 's' ? 0 : -.15) + .005); o.userData.capa = k; raiz.add(o); capas.push(o); } }
  // tapas de los muros cortados (solo en la maqueta)
  { const v = [], c = [], ix = []; plano.caps.forEach(([a, b, e, f, mat]) => { const i = v.length / 3, z = CORTE - .002 - i * .0001; v.push(a, b, z, e, b, z, e, f, z, a, f, z); const k = /white|cream|terra|sagewall|tw/.test(mat) ? [.09, .085, .08] : [.3, .22, .15]; for (let q = 0; q < 4; q++) c.push(...k); ix.push(i, i + 1, i + 2, i, i + 2, i + 3); });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setIndex(ix);
    tapas = new T.Mesh(g, new T.MeshBasicMaterial({ vertexColors: true, side: T.DoubleSide })); tapas.visible = false; raiz.add(tapas); }
}

// ---------- paletas
const TINTAS = p => [p[10], p[8], p[14], '#3e3a34', p[11], p[7], p[4], p[10]]; // colores de los cuadros y el tapete
function pintarArte(a, p) {
  const id = p.join(); let t = a.hechas.get(id);
  if (!t) {
    const c = Object.assign(document.createElement('canvas'), { width: a.w, height: a.h }), g = c.getContext('2d'), im = g.createImageData(a.w, a.h), u = new Uint32Array(im.data.buffer);
    const col = TINTAS(p).map(h => { const n = parseInt(h.slice(1), 16); return 0xff000000 | (n & 255) << 16 | (n & 0xff00) | n >> 16; });
    for (let i = 0; i < u.length; i++) u[i] = col[a.e[i]] ?? col[0];
    g.putImageData(im, 0, 0); t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = aniso;
    if (a.hechas.size > 11) { const [k, v] = a.hechas.entries().next().value; v.dispose(); a.hechas.delete(k); }
    a.hechas.set(id, t);
  }
  return t;
}
// ---------- espejo largo de la sala: refleja de verdad, dibujando la casa desde el otro lado
const ESPEJO = { x: .0225, y0: 10.55, y1: 11.0 }; let espejo = null, camEspejo, lienzoEspejo; const uEspejo = { mapa: { value: null }, mat: { value: new T.Matrix4() } };
function azogue() {
  lienzoEspejo = new T.WebGLRenderTarget(512, 1024, { type: T.HalfFloatType, samples: 4 }); uEspejo.mapa.value = lienzoEspejo.texture; camEspejo = new T.PerspectiveCamera();
  const m = new T.ShaderMaterial({ uniforms: uEspejo, vertexShader: 'uniform mat4 mat; varying vec4 vU; void main(){ vec4 q = modelMatrix * vec4(position, 1.); vU = mat * q; gl_Position = projectionMatrix * viewMatrix * q; }',
    fragmentShader: 'uniform sampler2D mapa; varying vec4 vU; void main(){ gl_FragColor = vec4(texture2DProj(mapa, vU).rgb * vec3(.90, .93, .92), 1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}' });
  m.color = new T.Color(); return m; // el color lo cambia la paleta y aquí no se usa
}
function reflejar() {
  espejo ||= mallas.find(o => o.userData.nombre === 'espejo_largo'); if (!espejo) return; const c = cam.position, y = -c.z;
  if (modo !== 'caminar' || c.x < ESPEJO.x + .05 || y < 5.7 || y > 14.2 || Math.hypot(c.x, y - 10.8) > 6) return;
  cam.updateMatrixWorld(); if (!new T.Frustum().setFromProjectionMatrix(new T.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)).intersectsObject(espejo)) return; // solo si se ve
  const v = camEspejo, f = new T.Vector3(0, 0, -1).applyQuaternion(cam.quaternion), u = new T.Vector3(0, 1, 0).applyQuaternion(cam.quaternion), inv = q => { q.x = -q.x; return q; };
  v.position.set(2 * ESPEJO.x - c.x, c.y, c.z); v.up.copy(inv(u)); v.lookAt(v.position.clone().add(inv(f))); v.updateMatrixWorld(); v.matrixWorldInverse.copy(v.matrixWorld).invert(); v.projectionMatrix.copy(cam.projectionMatrix);
  uEspejo.mat.value.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(v.projectionMatrix).multiply(v.matrixWorldInverse);
  // el plano cercano de la cámara se pega al espejo, para no dibujar el muro de atrás
  const pl = new T.Plane(new T.Vector3(1, 0, 0), -ESPEJO.x - .002).applyMatrix4(v.matrixWorldInverse), k = new T.Vector4(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant), e = v.projectionMatrix.elements;
  const q = new T.Vector4((Math.sign(k.x) + e[8]) / e[0], (Math.sign(k.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]); k.multiplyScalar(2 / k.dot(q)); e[2] = k.x; e[6] = k.y; e[10] = k.z + 1; e[14] = k.w; v.projectionMatrixInverse.copy(v.projectionMatrix).invert();
  espejo.visible = false; const t = R.getScissorTest(); R.setScissorTest(false); R.setRenderTarget(lienzoEspejo); R.render(escena, v); R.setRenderTarget(null); R.setScissorTest(t); espejo.visible = true;
}
let pintada = null;
// paredes de color: el tono de la pared de acento, aclarado; el patio toma el de la escalera
const mezclar = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * k + parseInt(b.slice(i, i + 2), 16) * (1 - k)).toString(16).padStart(2, '0')).join('');
const MUROS = { white: 0, tw: 1, cream: 1 };
// paredes interiores que se pintan aparte: 1 = color de acento, 2 = tono cálido de la escalera; 'b' = solo de 1.10 m para abajo
const MEZCLAS = { m1: { sofa: 1 }, m2: { comedor: 1 }, m3: { tele: 2, comedor: 2 }, m4: { sofa: 1, comedor: 2 }, m5: { tele: '1b', comedor: '1b', sofa: '1b', entrada: '1b', fondo: '1b' } };
const deZona = (z, p) => { const q = z && MEZCLAS[idea.m]?.[z[0]]; if (!q || (q === '1b' && z[1] === 'a')) return null; return q === 2 ? mezclar(p[2], p[0], .6) : p[1]; };
const muros = p => { const q = lista.find(l => l.c === p); return idea.m !== 'm6' || !q || q.id === 'tuya' ? [p[0], null] : [q.pared || mezclar(p[1], p[0], .62), mezclar(p[2], p[3], .5)]; };
function pintar(p) { // aplica los colores a los materiales
  if (pintada === p) return; pintada = p; const mu = muros(p);
  for (const z of piezas) {
    z.mat.color.copy(color.set(deZona(z.zona, p) || (z.muro !== undefined && mu[z.muro]) || (z.papel >= 0 ? p[z.papel] : z.fijo))).multiplyScalar(z.k);
    if (z.arte) { const t = pintarArte(z.arte, p), tenia = !!z.mat.map; if (!z.propia) z.propia = new Map(); let q = z.propia.get(t);
      if (!q) { q = t.clone(); q.repeat.set(z.uv[0], z.uv[0]); q.offset.set(z.uv[1], z.uv[2]); q.wrapS = q.wrapT = T.RepeatWrapping; q.needsUpdate = true; z.propia.set(t, q); }
      z.mat.map = q; if (!tenia) z.mat.needsUpdate = true; }
  }
}
// reflejos: una foto en 360° de cada cuarto
const SITIOS = [[1.7, 8.6, 1.4], [2.2, 12.8, 1.4], [2.1, 15.8, 1.3], [1.9, 2.4, 1.4], [3.3, 5.6, 1.3]];
let pmrem, cubos = [], colaReflejos = [];
function reflejo(i) {
  const [x, y, z] = SITIOS[i], rt = new T.WebGLCubeRenderTarget(128, { type: T.HalfFloatType, generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter }), c = new T.CubeCamera(.05, 60, rt);
  c.position.set(x, z, -y); const pl = R.clippingPlanes; R.clippingPlanes = []; escena.background = cielo; if (tapas) tapas.visible = false;
  c.update(R, escena); R.clippingPlanes = pl; if (tapas) tapas.visible = modo === 'maqueta';
  const e = pmrem.fromCubemap(rt.texture); rt.dispose();
  for (const m of cuartosMat[i]) { const antes = !!m.envMap; m.envMap = e.texture; if (!antes) m.needsUpdate = true; }
  cubos[i]?.dispose(); cubos[i] = e;
}

let paletaA = 0, paletaB = 1, lado = 'A', comparando = false, corte = .5;
const propia = leer('casa-paleta');
const lista = [...PALETAS, { id: 'tuya', nombre: 'Tu paleta', idea: 'Colores elegidos por ti', c: Array.isArray(propia) && propia.length === 20 ? propia : [...PALETAS[0].c] }];
const TUYA = lista.length - 1; const DECIDIDA = lista.findIndex(p => p.id === 'azul');
const claro = h => { color.set(h); return .2126 * color.r + .7152 * color.g + .0722 * color.b; };
function pintarInterfaz() {
  const act = comparando && lado === 'B' ? paletaB : paletaA, p = lista[act], s = document.documentElement.style;
  s.setProperty('--muro', p.c[0]); s.setProperty('--gabinete', p.c[4]); s.setProperty('--sobre', claro(p.c[4]) > .2 ? '#17160f' : '#fff');
  $('idea').textContent = p.idea;
  [...$('paletas').children].forEach((b, i) => b.setAttribute('aria-pressed', i === act));
  $('n-izq').textContent = lista[paletaA].nombre; $('n-der').textContent = lista[paletaB].nombre;
  $('n-izq').classList.toggle('activa', lado === 'A'); $('n-der').classList.toggle('activa', lado === 'B');
  dibujarPlano();
}
let hayPropia = !!propia;
function elegir(i, centrar = true) {
  if (i === TUYA && !hayPropia) { hayPropia = true; const de = lista[comparando && lado === 'B' ? paletaB : paletaA].c, mu = muros(de); lista[TUYA].c = [...de]; lista[TUYA].c[0] = mu[0]; if (mu[1]) lista[TUYA].c[3] = mu[1]; $('paletas').children[TUYA].firstChild.innerHTML = muestra(lista[TUYA].c); llenar(); } // parte de la que estás viendo
  if (comparando && lado === 'B') paletaB = i; else paletaA = i;
  $('editor').hidden = i !== TUYA; if (i === TUYA) $('ayuda').hidden = true;
  pintada = null; colaReflejos = [0, 1, 2, 3, 4]; sucio = true; pintarInterfaz(); guardar('casa-elegida', lista[paletaA].id);
  if (centrar) $('paletas').children[i].scrollIntoView({ inline: 'center', block: 'nearest', behavior: quieto ? 'auto' : 'smooth' });
}
const muestra = c => [muros(c)[0], c[4], c[12], c[8], c[2], c[5]].map(h => `<i style="background:${/^#[0-9a-f]{6}$/i.test(h) ? h : '#ccc'}"></i>`).join('');
$('paletas').innerHTML = lista.map((p, i) => `<button data-i="${i}"${i === DECIDIDA ? ' class="decidida"' : ''}><span>${muestra(p.c)}</span>${p.nombre}${i === DECIDIDA ? ' <em>Elegida</em>' : ''}</button>`).join('');
$('paletas').onclick = e => { const b = e.target.closest('button'); if (b) elegir(+b.dataset.i); };
const paredes = () => { $('b-paredes').textContent = 'Paredes: ' + IDEAS.m.todas.find(t => t[0] === idea.m)[1].toLowerCase(); };
function repintar() { // cambió la mezcla de paredes
  paredes(); pintada = null; sucio = true; colaReflejos = [0, 1]; lista.forEach((p, i) => { $('paletas').children[i].firstChild.innerHTML = muestra(p.c); });
}
$('b-paredes').onclick = () => { if ($('ideas').hidden) $('b-ideas').click(); temaIdeas('m'); }; paredes();
function verIdeas() { // muestra las ideas elegidas y marca lo que ocupan en el piso
  for (const o of capas) o.visible = o.userData.capa === idea[o.userData.capa[0]];
  for (let k = 0; k < G.length; k++) { if (G[k] === 4) G[k] = 2; if (G[k] === 5) G[k] = 0; }
  for (const k in idea) { const c = plano.capas[idea[k]]; if (c) { for (const i of c[1]) if (G[i] === 0) G[i] = 5; for (const i of c[0]) if (G[i] === 2 || G[i] === 3) G[i] = 4; } }
  fondoPlano = null; reubicar(); sucio = true;
}
const vista = k => IDEAS[k].todas.find(t => t[0] === idea[k])[3] || IDEAS[k].vista;
let deNoche = false; const mapasNoche = {};
async function verNoche(v = deNoche) { // de noche el patio se alumbra solo con la idea elegida
  deNoche = v; const b = $('i-noche'); b.setAttribute('aria-pressed', v); b.textContent = v ? 'Ver de día' : 'Ver de noche';
  if (v) { const k = idea.l; try { mapasNoche[k] ||= await textura(`luz-N${k.slice(1)}.jpg`, 1).then(t => { t.flipY = true; return t; }); } catch (e) { console.error(e); return; } if (!deNoche || idea.l !== k) return;
    uMapaNoche.value = mapasNoche[k]; uMaxNoche.value = plano.max.N; uFocos.value.forEach((q, i) => { const f = plano.focos[k][i]; if (f) q.set(f[0], f[2], -f[1], f[3]); else q.set(0, 0, 0, 0); }); }
  uNoche.value = v ? 1 : 0; cielo = v ? cieloNoche : cieloDia; document.body.classList.toggle('noche', v); colaReflejos = [0, 3, 4]; sucio = true;
}
$('i-noche').onclick = () => { verNoche(!deNoche); mirar(vista('l')); };
const centrar = b => b?.parentNode.scrollTo({ left: b.offsetLeft - b.parentNode.offsetLeft - (b.parentNode.clientWidth - b.offsetWidth) / 2 });
function temaIdeas(k) { // un tema a la vez
  $('ideas').dataset.de = k; for (const b of $('i-temas').children) b.setAttribute('aria-pressed', b.dataset.t === k); for (const q in IDEAS) $('g-' + q).hidden = q !== k; for (const q of ['temas', k]) centrar($('i-' + q).querySelector('[aria-pressed=true]')); mirar(vista(k));
}
$('i-temas').onclick = e => { const b = e.target.closest('button'); if (b) temaIdeas(b.dataset.t); };
function pintarIdeas() {
  for (const k in IDEAS) { [...$('i-' + k).children].forEach((b, i) => b.setAttribute('aria-pressed', IDEAS[k].todas[i][0] === idea[k])); $('i-' + k + '-info').textContent = IDEAS[k].todas.find(t => t[0] === idea[k])[2]; }
}
function cerrarIdeas() { $('ideas').hidden = true; document.body.classList.remove('jardin'); $('b-ideas').setAttribute('aria-pressed', false); sucio = true; }
for (const k in IDEAS) {
  $('i-' + k).innerHTML = IDEAS[k].todas.map(t => `<button type="button" data-i="${t[0]}">${t[1]}</button>`).join('');
  $('i-' + k).onclick = e => { const b = e.target.closest('button'); if (!b) return; idea[k] = b.dataset.i; guardar('casa-ideas', idea); verIdeas(); pintarIdeas(); b.scrollIntoView({ inline: 'center', block: 'nearest' }); colaReflejos = [0, 3]; if (k === 'l') verNoche(true); if (k === 'm') repintar(); mirar(vista(k)); };
}
$('b-ideas').onclick = () => {
  if (!$('ideas').hidden) return cerrarIdeas();
  const k = yo.y > 5.5 ? 'm' : 'p'; jardin?.cerrar(); $('ayuda').hidden = $('editor').hidden = true; if (comparando) $('b-comparar').click();
  $('ideas').hidden = false; document.body.classList.add('jardin'); $('b-ideas').setAttribute('aria-pressed', true); pintarIdeas(); temaIdeas(k);
};
$('i-listo').onclick = cerrarIdeas; pintarIdeas();
function reubicar() { // si lo nuevo cae donde estás parado, te mueve al lugar libre más cercano
  camino = null; if (!libre(yo.x, yo.y)) { const c = cercano(yo.x, yo.y); yo.x = (c[0] + .5) * .05; yo.y = (c[1] + .5) * .05; }
}
$('b-todas').onclick = () => {
  const v = document.body.classList.toggle('todas'); $('b-todas').textContent = v ? 'Ver menos' : `Ver las ${PALETAS.length} paletas`; $('b-todas').setAttribute('aria-expanded', v);
  $('paletas').querySelector('[aria-pressed=true]')?.scrollIntoView({ inline: 'center', block: 'nearest' });
};
$('b-todas').textContent = `Ver las ${PALETAS.length} paletas`;
// editor de "Tu paleta"
$('campos').innerHTML = EDITABLES.map(([n], i) => `<label><input type="color" id="color-${i}">${n}</label>`).join('');
const llenar = () => EDITABLES.forEach(([, r], i) => { $('color-' + i).value = lista[TUYA].c[r[0]].toLowerCase(); }); llenar();
$('campos').oninput = e => {
  const i = +e.target.id.slice(6), c = [...lista[TUYA].c]; for (const k of EDITABLES[i][1]) c[k] = e.target.value; lista[TUYA].c = c;
  $('paletas').children[TUYA].firstChild.innerHTML = muestra(c); guardar('casa-paleta', c); pintada = null; sucio = true; colaReflejos = [0, 1, 2, 3, 4]; pintarInterfaz();
};
$('editor').onsubmit = e => e.preventDefault();
$('b-copiar').onclick = async e => {
  const t = EDITABLES.map(([n, r]) => `${n}: ${lista[TUYA].c[r[0]].toUpperCase()}`).join('\n');
  try { await navigator.clipboard.writeText(t); e.target.textContent = 'Copiado'; } catch { e.target.textContent = 'No se pudo copiar'; }
  setTimeout(() => { e.target.textContent = 'Copiar colores'; }, 1800);
};

// ---------- caminar (coordenadas del plano: x a la derecha, y hacia el fondo)
const CORTE = 2.0; let tapas, plano, G, GX, GY;
const libre = (x, y) => { const i = Math.floor(x / .05), j = Math.floor(y / .05); return i >= 0 && j >= 0 && i < GX && j < GY && G[j * GX + i] === 2; };
const piso = y => y < 4.95 ? -.15 : y < 5.5 ? -.01 : y < 14.25 ? 0 : -.1;
const yo = { x: 2.25, y: 6.3, a: -6, b: -7, h: 1.5 }; // a: giro en grados (0 = hacia el fondo), b: arriba/abajo
const CUARTOS = [
  ['Patio', 1.95, .55, 3, -7, 3], ['Asador', 1.85, 1.8, -126, -17, 3], ['Sala', 1.95, 6.3, 9, -9, 0], ['TV y entrada', 1.75, 9.35, 180, -7, 0], ['Perros', 2.3, 8.95, 37, -29, 0],
  ['Comedor', 2.15, 11.5, -37, -12, 1], ['Cocina', 1.98, 13.3, innerWidth > innerHeight * 1.2 ? 100 : 74, innerWidth > innerHeight * 1.2 ? -11 : -17, 1], ['Electrodomésticos', 1.35, 15.35, 84, -14, 2], ['Cuarto exterior', 2.75, 14.75, -42, -9, 2], ['Filtro de agua', 2.35, 16.3, -147, -19, 2], ['Baño', 3.4, 6.35, 181, -14, 4]];
$('cuartos').innerHTML = CUARTOS.map((c, i) => `<button data-i="${i}">${c[0]}</button>`).join('');
$('cuartos').onclick = e => { const b = e.target.closest('button'); if (b) ir(+b.dataset.i); };
function cercano(x, y, max = 60) {
  const i0 = Math.floor(x / .05), j0 = Math.floor(y / .05); let m = null, d = 1e9;
  for (let j = j0 - max; j <= j0 + max; j++) for (let i = i0 - max; i <= i0 + max; i++) if (i >= 0 && j >= 0 && i < GX && j < GY && G[j * GX + i] === 2) { const q = (i - i0) ** 2 + (j - j0) ** 2; if (q < d) { d = q; m = [i, j]; } }
  return m;
}
let camino = null, vuelo = 0, modo = 'caminar';
function mirar([x, y, a, b]) { // mueve la vista con suavidad
  if (modo === 'maqueta') verMaqueta(false); camino = null; const c = cercano(x, y), d = { x: (c[0] + .5) * .05, y: (c[1] + .5) * .05, a, b }, o = { ...yo }, t0 = performance.now(), n = ++vuelo, lejos = quieto || Math.hypot(d.x - o.x, d.y - o.y) > 3.2;
  if (lejos) { Object.assign(yo, d); sucio = true; return; }
  const giro = ((d.a - o.a + 540) % 360 + 360) % 360 - 180;
  const paso = t => { if (n !== vuelo) return; const u = Math.min(1, Math.max(0, (t - t0) / 520)), s = u * u * (3 - 2 * u); yo.x = o.x + (d.x - o.x) * s; yo.y = o.y + (d.y - o.y) * s; yo.a = o.a + giro * s; yo.b = o.b + (d.b - o.b) * s; sucio = true; if (u < 1) requestAnimationFrame(paso); };
  requestAnimationFrame(paso);
}
function ir(i) {
  vuelo++; if (modo === 'maqueta') verMaqueta(false);
  const [, x, y, a, b] = CUARTOS[i], c = cercano(x, y); camino = null;
  yo.x = (c[0] + .5) * .05; yo.y = (c[1] + .5) * .05; yo.a = a; yo.b = b; sucio = true; if (!quieto) { lienzo.animate([{ opacity: .15 }, { opacity: 1 }], 350); }
}
function ruta(cx, cy) { // camino más corto evitando muebles
  const ini = cercano(yo.x, yo.y), fin = cercano(cx, cy); if (!ini || !fin) return;
  const n = GX * GY, de = new Int32Array(n).fill(-1), dist = new Float32Array(n).fill(1e9), cubo = [[ini[1] * GX + ini[0]]], F = fin[1] * GX + fin[0]; dist[cubo[0][0]] = 0;
  for (let q = 0; q < cubo.length; q++) for (const k of cubo[q] || []) { if (dist[k] < q - 1) continue; if (k === F) { q = 1e9; break; }
    const x = k % GX, y = k / GX | 0;
    for (let dy = -1; dy < 2; dy++) for (let dx = -1; dx < 2; dx++) { const u = x + dx, v = y + dy, w = v * GX + u; if (u < 0 || v < 0 || u >= GX || v >= GY || G[w] !== 2) continue; const c = dist[k] + (dx && dy ? 1.42 : 1); if (c < dist[w] - .001) { dist[w] = c; de[w] = k; (cubo[Math.ceil(c)] ||= []).push(w); } } }
  if (de[F] < 0) return; const p = []; for (let k = F; k >= 0; k = de[k]) p.push([(k % GX + .5) * .05, ((k / GX | 0) + .5) * .05]); p.reverse();
  const ve = (a, b) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]), m = Math.ceil(l / .03); for (let i = 1; i < m; i++) if (!libre(a[0] + (b[0] - a[0]) * i / m, a[1] + (b[1] - a[1]) * i / m)) return false; return true; };
  const r = []; let i = 0; while (i < p.length - 1) { let j = p.length - 1; while (j > i + 1 && !ve(p[i], p[j])) j = i + (j - i >> 1); r.push(p[j]); i = j; } camino = r;
}
const teclas = new Set(), pal = { x: 0, y: 0 };
const MOV = { KeyW: 1, ArrowUp: 1, KeyS: 1, ArrowDown: 1, KeyA: 1, KeyD: 1, ArrowLeft: 1, ArrowRight: 1, KeyQ: 1, KeyE: 1 };
addEventListener('keydown', e => {
  if (e.key === 'Escape') { $('ayuda').hidden = $('editor').hidden = true; if (jardin?.abierto()) jardin.cerrar(); if (!$('ideas').hidden) cerrarIdeas(); return; }
  if (!MOV[e.code] || e.ctrlKey || e.metaKey || e.altKey || /INPUT/.test(e.target.tagName) || e.target.id === 'divisor') return;
  e.preventDefault(); teclas.add(e.code); camino = null; sucio = true;
});
addEventListener('keyup', e => teclas.delete(e.code)); addEventListener('blur', () => teclas.clear());
function mover(dt) {
  const t = k => teclas.has(k) ? 1 : 0; let f = t('KeyW') + t('ArrowUp') - t('KeyS') - t('ArrowDown') - pal.y, s = t('KeyD') - t('KeyA') + pal.x; const g = t('ArrowRight') + t('KeyE') - t('ArrowLeft') - t('KeyQ');
  if (g) { yo.a += g * 85 * dt; sucio = true; }
  if (camino?.length && !f && !s) {
    const [x, y] = camino[0], dx = x - yo.x, dy = y - yo.y, l = Math.hypot(dx, dy), v = 2.1 * dt; if (l <= v) { yo.x = x; yo.y = y; camino.shift(); } else { yo.x += dx / l * v; yo.y += dy / l * v; }
    if (l > .12 && !arrastre) { let d = Math.atan2(dx, dy) * 180 / Math.PI - yo.a; d = ((d + 540) % 360) - 180; yo.a += d * Math.min(1, dt * 3.2); } sucio = true; return;
  }
  const l = Math.hypot(f, s); if (l < .05) return; camino = null; const v = 1.9 * Math.min(1, l) * dt / l, a = yo.a * Math.PI / 180, dx = (Math.sin(a) * f + Math.cos(a) * s) * v, dy = (Math.cos(a) * f - Math.sin(a) * s) * v;
  if (libre(yo.x + dx, yo.y + dy)) { yo.x += dx; yo.y += dy; } else if (libre(yo.x + dx, yo.y)) yo.x += dx; else if (libre(yo.x, yo.y + dy)) yo.y += dy; sucio = true;
}
// maqueta
const orb = { a: 212, b: 52, x: 1.9, y: 8.4, zoom: 1 };
function verMaqueta(v) {
  modo = v ? 'maqueta' : 'caminar'; document.body.classList.toggle('maqueta', v); $('b-maqueta').setAttribute('aria-pressed', v); camino = null;
  R.clippingPlanes = v ? [new T.Plane(new T.Vector3(0, -1, 0), CORTE)] : []; tapas.visible = v; for (const o of fuera) o.visible = !v; sucio = true;
  if (v) { orb.a = innerWidth > innerHeight ? 68 : 0; orb.b = 56; orb.zoom = 1; }
}
$('b-maqueta').onclick = () => { jardin?.cerrar(); cerrarIdeas(); verMaqueta(modo !== 'maqueta'); };

// ---------- mirar y tocar
let arrastre = null; const dedos = new Map(); let pellizco = 0;
lienzo.addEventListener('pointerdown', e => { lienzo.setPointerCapture(e.pointerId); dedos.set(e.pointerId, [e.clientX, e.clientY]); vuelo++; arrastre = { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: performance.now(), n: dedos.size }; lienzo.focus({ preventScroll: true }); });
lienzo.addEventListener('pointermove', e => {
  if (!dedos.has(e.pointerId)) return; dedos.set(e.pointerId, [e.clientX, e.clientY]);
  if (dedos.size === 2 && modo === 'maqueta') { const [p, q] = [...dedos.values()], d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (pellizco) orb.zoom = Math.min(3.5, Math.max(.6, orb.zoom * d / pellizco)); pellizco = d; arrastre.n = 2; sucio = true; return; }
  const dx = e.clientX - arrastre.x, dy = e.clientY - arrastre.y; arrastre.x = e.clientX; arrastre.y = e.clientY;
  if (modo === 'maqueta') { orb.a += dx * .35; orb.b = Math.min(89, Math.max(18, orb.b + dy * .25)); }
  else { const k = cam.fov / innerHeight * 1.15; yo.a -= dx * k; yo.b = Math.min(70, Math.max(-75, yo.b + dy * k)); }
  sucio = true;
});
const soltar = e => {
  if (!dedos.delete(e.pointerId)) return; pellizco = 0; const a = arrastre; if (!dedos.size) arrastre = null; else { const q = [...dedos.values()][0]; arrastre.x = q[0]; arrastre.y = q[1]; }
  if (e.type === 'pointerup' && a && a.n < 2 && Math.hypot(e.clientX - a.x0, e.clientY - a.y0) < 7 && performance.now() - a.t < 450) tocar(e.clientX, e.clientY);
};
lienzo.addEventListener('pointerup', soltar); lienzo.addEventListener('pointercancel', soltar);
lienzo.addEventListener('wheel', e => { e.preventDefault(); if (modo === 'maqueta') { orb.zoom = Math.min(3.5, Math.max(.6, orb.zoom * Math.exp(-e.deltaY * .001))); } else { zoom = Math.min(1.8, Math.max(1, zoom * Math.exp(-e.deltaY * .0008))); } sucio = true; }, { passive: false });
let zoom = 1; const rayo = new T.Raycaster();
function tocar(px, py) {
  const apuntar = (x, y) => rayo.setFromCamera(new T.Vector2(x / innerWidth * 2 - 1, 1 - y / innerHeight * 2), cam);
  apuntar(px, py); const h = rayo.intersectObjects(solidas, false).find(q => modo !== 'maqueta' || q.point.y < CORTE);
  if (jardin && modo !== 'maqueta' && yo.y < 5.5) for (const [u, v] of [[0, 0], [12, 0], [-12, 0], [0, 12], [0, -12]]) { // con margen: entre hoja y hoja hay huecos
    apuntar(px + u, py + v); const q = rayo.intersectObjects(jardin.mallas, false)[0]; if (q && (!h || q.distance < h.distance + .3) && q.distance < 6) { jardin.abrir(q.object.userData.lugar, false); return; } }
  if (!h) return;
  const x = h.point.x, y = -h.point.z;
  if (modo === 'maqueta') { const c = cercano(x, y); if (!c) return; yo.x = (c[0] + .5) * .05; yo.y = (c[1] + .5) * .05; yo.a = yo.y > 9 ? 180 : 0; yo.b = -7; verMaqueta(false); }
  else ruta(x, y);
  sucio = true;
}
// palanca táctil
{ const p = $('palanca'), i = p.firstElementChild; let id = null;
  const mv = e => { const r = p.getBoundingClientRect(); let x = (e.clientX - r.left - r.width / 2) / (r.width / 2), y = (e.clientY - r.top - r.height / 2) / (r.height / 2); const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } pal.x = x; pal.y = y; i.style.transform = `translate(${x * 34}px,${y * 34}px)`; sucio = true; };
  p.addEventListener('pointerdown', e => { id = e.pointerId; p.setPointerCapture(id); mv(e); }); p.addEventListener('pointermove', e => { if (e.pointerId === id) mv(e); });
  for (const t of ['pointerup', 'pointercancel']) p.addEventListener(t, () => { id = null; pal.x = pal.y = 0; i.style.transform = ''; }); }

// ---------- comparar
$('b-comparar').onclick = () => {
  jardin?.cerrar(); cerrarIdeas();
  comparando = !comparando; document.body.classList.toggle('comparando', comparando); $('comparador').hidden = !comparando; $('b-comparar').setAttribute('aria-pressed', comparando); lado = comparando ? 'B' : 'A';
  if (comparando && paletaB === paletaA) paletaB = (paletaA + 1) % PALETAS.length; pintada = null; sucio = true; pintarInterfaz();
};
$('n-izq').onclick = () => { lado = 'A'; pintarInterfaz(); }; $('n-der').onclick = () => { lado = 'B'; pintarInterfaz(); };
{ const d = $('divisor'), pon = v => { corte = Math.min(.95, Math.max(.05, v)); d.style.left = corte * 100 + '%'; d.setAttribute('aria-valuenow', Math.round(corte * 100)); sucio = true; }; let on = false;
  d.addEventListener('pointerdown', e => { on = true; d.setPointerCapture(e.pointerId); }); d.addEventListener('pointermove', e => { if (on) pon(e.clientX / innerWidth); }); for (const t of ['pointerup', 'pointercancel']) d.addEventListener(t, () => { on = false; });
  d.addEventListener('keydown', e => { const k = { ArrowLeft: -.03, ArrowRight: .03 }[e.key]; if (k) { e.preventDefault(); pon(corte + k); } }); }
$('b-ayuda').onclick = () => { jardin?.cerrar(); cerrarIdeas(); const a = $('ayuda'); a.hidden = !a.hidden; $('b-ayuda').setAttribute('aria-expanded', !a.hidden); if (!a.hidden) $('editor').hidden = true; };
document.querySelectorAll('.cerrar').forEach(b => { b.onclick = () => { b.closest('.panel').hidden = true; $('b-ayuda').setAttribute('aria-expanded', false); }; });

// ---------- plano chico
let fondoPlano;
function dibujarPlano() {
  if (!G) return; const c = $('plano'), g = c.getContext('2d'), k = c.width / GX, p = lista[paletaA].c;
  if (fondoPlano?.p !== p) { const f = Object.assign(document.createElement('canvas'), { width: GX, height: GY }), h = f.getContext('2d'); for (let j = 0; j < GY; j++) for (let i = 0; i < GX; i++) { const v = G[j * GX + i]; if (v === 1 || v === 5) { h.fillStyle = p[4]; h.fillRect(i, GY - 1 - j, 1, 1); } } f.p = p; fondoPlano = f; }
  g.clearRect(0, 0, c.width, c.height); g.imageSmoothingEnabled = false; g.globalAlpha = .55; g.drawImage(fondoPlano, 0, 0, c.width, c.height); g.globalAlpha = 1;
  const x = yo.x / .05 * k, y = c.height - yo.y / .05 * k, a = yo.a * Math.PI / 180;
  g.fillStyle = '#26231f'; g.globalAlpha = .22; g.beginPath(); g.moveTo(x, y); g.arc(x, y, 44, a - Math.PI / 2 - .55, a - Math.PI / 2 + .55); g.fill(); g.globalAlpha = 1; g.beginPath(); g.arc(x, y, 8, 0, 7); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 3; g.stroke();
}
$('plano').onclick = e => { const r = e.target.getBoundingClientRect(); ruta((e.clientX - r.left) / r.width * GX * .05, (1 - (e.clientY - r.top) / r.height) * GY * .05); sucio = true; };

// ---------- cuadro por cuadro
const enCuarto = () => { const { x, y } = yo; if (modo === 'maqueta') return 'Maqueta'; if (y < 5.5) return x > 2.9 && y > 4.3 ? 'Medio baño' : 'Patio delantero'; if (x > 2.95 && y < 6.6) return 'Medio baño'; if (y < 11.1) return x > 1.7 && y > 9.3 ? 'Rincón de los perros' : 'Sala'; return y < 14.25 ? 'Cocina' : 'Cuarto exterior'; };
let ancho = 0, alto = 0;
function medir() { ancho = innerWidth; alto = innerHeight; R.setPixelRatio(nitidez); R.setSize(ancho, alto, false); cam.aspect = ancho / alto; sucio = true; }
addEventListener('resize', medir);
function camara() {
  const as = ancho / alto, r = Math.PI / 180;
  const tapa = document.body.classList.contains('jardin') ? ($('ideas').hidden ? $('jardin') : $('ideas')) : null, angosto = tapa && tapa.offsetWidth > ancho * .8;
  cam.fov = as > 1 ? Math.min(60, 2 * Math.atan(Math.tan(37 * r) / as) / r + 6) : 70; cam.zoom = modo === 'maqueta' ? 1 : zoom;
  if (modo === 'maqueta') {
    const a = orb.a * r, b = orb.b * r, d = (as > 1 ? 14.2 : 13 / Math.max(as, .42) * .62) / orb.zoom; cam.fov = 45; const cx = orb.x, cz = -orb.y;
    cam.position.set(cx + Math.sin(a) * Math.cos(b) * d, Math.sin(b) * d, cz - Math.cos(a) * Math.cos(b) * d * -1); cam.lookAt(cx, .6, cz); cam.setViewOffset(ancho, alto, 0, alto * .06, ancho, alto);
  } else { if (tapa) cam.setViewOffset(ancho, alto, angosto ? 0 : 200, angosto ? tapa.offsetHeight * .42 : 0, ancho, alto); else cam.clearViewOffset(); const h = piso(yo.y) + yo.h; cam.position.set(yo.x, cam.userData.h = cam.userData.h === undefined ? h : cam.userData.h + (h - cam.userData.h) * .25, -yo.y); if (Math.abs(h - cam.userData.h) > .002) sucio = 2; cam.rotation.set(yo.b * r, -yo.a * r, 0); }
  cam.updateProjectionMatrix();
}
function fondear(i) { // en la maqueta el fondo es un tono oscuro de los gabinetes
  if (modo === 'maqueta') { escena.background = fondo.set(lista[i].c[4]).multiplyScalar(.42); } else escena.background = cielo;
}
function dibujar() {
  if (comparando) {
    const w = Math.round(ancho * corte); R.setScissorTest(true);
    fondear(paletaA); pintar(lista[paletaA].c); reflejar(); R.setScissor(0, 0, w, alto); R.render(escena, cam);
    fondear(paletaB); pintar(lista[paletaB].c); reflejar(); R.setScissor(w, 0, ancho - w, alto); R.render(escena, cam); R.setScissorTest(false);
  } else { fondear(paletaA); pintar(lista[paletaA].c); reflejar(); R.render(escena, cam); }
}
let antes = 0, lentos = 0, dicho = '';
function cuadro(t) {
  requestAnimationFrame(cuadro); const dt = Math.min(.05, (t - antes) / 1000), real = t - antes; antes = t;
  if (modo === 'caminar') mover(dt);
  if (colaReflejos.length && !arrastre) { pintar(lista[paletaA].c); reflejo(colaReflejos.shift()); sucio = true; }
  if (!sucio) { lentos = 0; return; }
  sucio = false; camara(); if (sucio === 2) sucio = true; dibujar(); if (modo === 'caminar') dibujarPlano();
  // si el equipo va lento, baja la nitidez
  if (real > 40 && real < 400) { if (++lentos > 25 && nitidez > .8) { nitidez = Math.max(.8, nitidez * .8); lentos = 0; medir(); } } else lentos = Math.max(0, lentos - 1);
  const l = enCuarto(); if (l !== dicho) { dicho = $('lugar').textContent = l; }
}

// ---------- arranque
try {
  plano = await cargar(); GY = plano.grid.length; GX = plano.grid[0].length; G = Uint8Array.from(plano.grid.join(''), Number); verIdeas();
  medir(); pmrem = new T.PMREMGenerator(R); const g = leer('casa-elegida'); paletaA = g === 10 ? TUYA : Number.isInteger(g) ? (lista[g] ? g : DECIDIDA) : lista.findIndex(p => p.id === g); // antes se guardaba el número
  if (paletaA < 0 || leer('casa-decidida') !== lista[DECIDIDA].id) { paletaA = DECIDIDA; guardar('casa-decidida', lista[DECIDIDA].id); guardar('casa-elegida', lista[DECIDIDA].id); } // la que eligieron en casa, una sola vez; después se respeta lo que cada quien pruebe
  const h = window.claude?.hot, inicio = d => { if (d?.yo) { Object.assign(yo, d.yo); if (lista[d.p]) paletaA = d.p; } };
  if (h?.ready) await h.ready(inicio); h?.snapshot?.(() => ({ yo: { ...yo }, p: paletaA }));
  if (!libre(yo.x, yo.y)) ir(1);
  pintar(lista[paletaA].c); for (let i = 0; i < 5; i++) reflejo(i);
  pintarInterfaz(); requestAnimationFrame(t => { antes = t; cuadro(t); $('carga').classList.add('fuera'); setTimeout(() => { $('carga').hidden = true; }, 700); });
  crearJardin({ bajar, textura, conLuz: (m, a, b) => conLuz(m, a, b, true), raiz, reflejos: cuartosMat[3], redibujar: () => { sucio = true; }, mirar, guardar, leer, alAbrir: () => { cerrarIdeas(); $('ayuda').hidden = $('editor').hidden = true; if (comparando) $('b-comparar').click(); } })
    .then(async j => { await bajar('capas.glb').then(b => armar(b)).then(() => { pintada = null; verIdeas(); colaReflejos.push(0); }).catch(e => { console.error(e); $('b-ideas').hidden = true; }); return j; })
    .then(j => { jardin = casa.jardin = j; colaReflejos.push(3); }).catch(e => { console.error(e); $('b-plantas').hidden = true; });
  window.casa = { yo, orb, ir, elegir, verMaqueta, lista, R, medir, escena }; // para pruebas
} catch (e) {
  console.error(e); $('barra').hidden = true;
  $('carga-texto').textContent = R?.getContext?.() ? 'No se pudo cargar la casa. Revisa tu conexión y vuelve a abrir la página.' : 'Este navegador no puede mostrar 3D. Prueba con Chrome, Edge o Safari actualizado.';
}
