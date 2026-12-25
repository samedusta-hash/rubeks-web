// Rubeks ana sayfa: 3D makine vitrini.
// Işık ve gölge modellere önceden işlendi (img/vitrin/*.webp); sahne yalnız bir şey hareket edince çizilir.
import * as THREE from 'three';
import { GLTFLoader } from './three/GLTFLoader.js';
import { MeshoptDecoder } from './three/meshopt_decoder.module.js';
import { Reflector } from './three/Reflector.js';

const kok = document.getElementById('vitrin'), $ = s => kok.querySelector(s);
const { makineler: M } = JSON.parse($('.vt-veri').textContent);
const DOSYA = kok.dataset.kok, sagdan = getComputedStyle(kok).direction === 'rtl', sahneEl = $('.vt-sahne'), tuval = $('canvas');
const sakin = matchMedia('(prefers-reduced-motion: reduce)').matches, dokun = matchMedia('(pointer: coarse)').matches;
const { PI, sin, cos, min, max, abs, exp } = Math, V3 = THREE.Vector3;
const kis = (v, a, b) => min(b, max(a, v)), yum = t => t * t * (3 - 2 * t);
// başlangıç açısı (yatay, dikey) ve hattın akış yönü
const ACI = { ekstruder: [-.50, .26], kafa: [-.62, .24], firin: [-.62, .30], havuz: [-.60, .32], kesme: [-.58, .24] };

// 3D desteklemeyen tarayıcı: makinenin resmi gösterilir, düğmeler yine çalışır
if (!document.createElement('canvas').getContext('webgl2')) {
  const im = new Image(), goster = i => { const m = M[i]; im.src = `${DOSYA}k-${m.id}.webp`; im.alt = m.ad; $('.vt-no').textContent = `${i + 1} / ${M.length}`; $('.vt-ad').textContent = m.ad; $('.vt-metin').textContent = m.metin; $('.vt-link').href = m.link; kok.querySelectorAll('.vt-serit button').forEach((b, j) => b.setAttribute('aria-pressed', j === i)); };
  im.className = 'vt-yedek'; tuval.replaceWith(im); sahneEl.classList.remove('yuk'); $('.vt-cal').hidden = $('.vt-ipucu').hidden = true;
  kok.querySelectorAll('.vt-serit button').forEach((b, i) => b.addEventListener('click', () => goster(i))); goster(0); throw new Error('WebGL yok, resimle devam');
}
const r = new THREE.WebGLRenderer({ canvas: tuval, antialias: true, alpha: true, powerPreference: 'high-performance' });
r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = .98;
const sahne = new THREE.Scene(), kam = new THREE.PerspectiveCamera(22, 1, .1, 100);

// ---- metalin yansıttığı stüdyo: modellere işlenen ışıklarla aynı yerde
{
  const s = new THREE.Scene(), g = new THREE.SphereGeometry(30, 48, 24), c = [], p = g.attributes.position, a = new THREE.Color(.05, .07, .10), b = new THREE.Color(.42, .48, .56);
  for (let i = 0; i < p.count; i++) { const q = a.clone().lerp(b, THREE.MathUtils.smoothstep(p.getY(i) / 30, -.1, .75)); c.push(q.r, q.g, q.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); s.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: 2 })));
  const isik = (x, y, z, w, h, k, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(...k).multiplyScalar(i), side: 2 })); m.position.set(x, y, z).multiplyScalar(4); m.lookAt(0, 0, 0); s.add(m); };
  const B = [1, 1, 1];
  isik(0, 2.4, .3, 13, 4, B, 5); isik(-2, 1, 2.2, 5, 6, B, 4); isik(2.3, .8, 1.8, 3, 7, [.85, .92, 1], 3.2); isik(2.4, 1, -1.6, 2.5, 8, [.75, .87, 1], 6); isik(-2.4, 1, -1.6, 2.5, 8, [.65, .82, 1], 6); isik(0, .5, 3, 12, .5, B, 2.5); isik(0, -.1, 3.2, 14, 4, B, .8); isik(0, 0, -3.4, 14, 4, [.8, .9, 1], .5);
  sahne.environment = new THREE.PMREMGenerator(r).fromScene(s, .012).texture;
}

// ---- dokular
const doku = (w, h, f, renk) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; if (renk) t.colorSpace = THREE.SRGBColorSpace; return t; };
const firca = doku(512, 512, (g, w, h) => { g.fillStyle = '#808080'; g.fillRect(0, 0, w, h); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${Math.random() < .5 ? '0,0,0' : '255,255,255'},${Math.random() * .22})`; g.fillRect(Math.random() * w - 80, Math.random() * h, 60 + Math.random() * 380, 1); } }); firca.repeat.set(1.6, 5);
const baklava = doku(256, 256, (g, w) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, w); g.fillStyle = '#fff'; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.save(); g.translate(i * 64 + 32, j * 64 + 32); g.rotate((i + j) % 2 ? PI / 4 : -PI / 4); g.beginPath(); g.ellipse(0, 0, 25, 6, 0, 0, 7); g.fill(); g.restore(); } }); baklava.repeat.set(8, 8);
const dalga = doku(256, 256, (g, w) => { const d = g.createImageData(w, w); for (let y = 0; y < w; y++) for (let x = 0; x < w; x++) { const u = x / w * 2 * PI, v = y / w * 2 * PI, k = 128 + 40 * sin(3 * u + 2 * sin(v)) + 34 * sin(5 * v + 2 * cos(2 * u)) + 24 * sin(7 * u - 4 * v), i = (y * w + x) * 4; d.data[i] = d.data[i + 1] = d.data[i + 2] = k; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); }); dalga.repeat.set(2.2, 2.2);
const ekranT = doku(512, 320, (g, w, h) => {
  g.fillStyle = '#0b2036'; g.fillRect(0, 0, w, h); g.fillStyle = '#123a63'; g.fillRect(0, 0, w, 46); g.fillStyle = '#fff'; g.font = '700 26px Archivo,Arial'; g.fillText('RUBEKS', 18, 33); g.fillStyle = '#43d17c'; g.beginPath(); g.arc(w - 30, 23, 9, 0, 7); g.fill();
  for (let i = 0; i < 3; i++) { g.fillStyle = '#16304c'; g.fillRect(16 + i * 164, 62, 152, 84); g.fillStyle = '#8fb4d9'; g.fillRect(28 + i * 164, 76, 70, 9); g.fillStyle = '#fff'; g.fillRect(28 + i * 164, 100, 96, 24); }
  g.fillStyle = '#0f2a45'; g.fillRect(16, 160, w - 32, 144); g.strokeStyle = '#1f4a73'; g.lineWidth = 2; for (let i = 1; i < 5; i++) { g.beginPath(); g.moveTo(16, 160 + i * 29); g.lineTo(w - 16, 160 + i * 29); g.stroke(); }
  g.lineWidth = 5; for (const [c, k] of [['#f2a900', 0], ['#4fb3ff', 26]]) { g.strokeStyle = c; g.beginPath(); for (let x = 16; x < w - 16; x += 6) g.lineTo(x, 262 - k - 70 * (1 - exp(-(x - 16) / 90)) + 5 * sin(x / 21 + k)); g.stroke(); }
}, true); ekranT.flipY = false;
const cizgi = doku(64, 256, (g, w, h) => { g.fillStyle = '#1b1b1d'; g.fillRect(0, 0, w, h); g.fillStyle = '#e9edf0'; g.fillRect(4, 0, 5, h * .34); g.fillRect(36, 0, 5, h * .34); g.fillStyle = '#f2a900'; g.fillRect(4, h * .42, 5, h * .06); g.fillRect(36, h * .42, 5, h * .06); }, true);
const resim = (u, renk) => new THREE.TextureLoader().loadAsync(u).then(t => { t.flipY = false; if (renk) { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; } return t; });
const isikDoku = u => resim(u).then(t => { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.channel = 1; return t; });

// ---- malzeme: dağınık ışık işlenmiş haritadan, parlaklık stüdyodan gelir
const HARITA = `vec4 lightMapTexel=texture2D(lightMap,vLightMapUv);vec3 lmE=lightMapTexel.rgb*lightMapTexel.rgb*3.5;lmE=max(lmE,vec3(1.,.70,.50)*uAc);irradiance+=lmE*PI;
float kap=smoothstep(.0,.5,dot(lmE,vec3(.3,.5,.2)));radiance+=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness)*(.22+.78*kap);`;
function malzeme(m, lm, ac = { value: 0 }) { // ac: kapak açılınca içine giren ışık
  m.lightMap = lm; m.lightMapIntensity = 1; m.side = THREE.FrontSide;
  const n = m.name;
  if (n === 'celik') { m.bumpMap = firca; m.bumpScale = .3; }
  if (n === 'paslanmaz') { m.bumpMap = firca; m.bumpScale = .09; m.roughness = .34; m.color.setRGB(.80, .82, .85); m.envMapIntensity = 1.4; }
  if (n === 'beyaz') m.color.multiplyScalar(.84);
  if (n === 'sac') { m.bumpMap = baklava; m.bumpScale = 1.6; }
  m.onBeforeCompile = s => { s.uniforms.uAc = ac; s.fragmentShader = 'uniform float uAc;\n' + s.fragmentShader.replace('#include <lights_fragment_maps>', HARITA); };
  m.customProgramCacheKey = () => 'vt'; return m;
}

// ---- modeller
const yukleyici = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder), bekle = {}, logo = resim(DOSYA + 'logo-a.png', 1);
const al = i => bekle[i] ??= getir(i).catch(e => { delete bekle[i]; throw e; });
async function getir(i) {
  const id = M[i].id, [bilgi, lm, zm, la] = await Promise.all([fetch(DOSYA + id + '.json').then(q => q.json()), isikDoku(DOSYA + id + '.webp'), resim(DOSYA + id + '-z.webp'), logo]), g = await yukleyici.parseAsync(Uint8Array.from(atob(bilgi.model), c => c.charCodeAt(0)).buffer, '');
  const q = { id, w: new THREE.Group(), d: {}, a: 0, t: 0 }, ek = new Map();
  const { mn, mx, F } = bilgi, X = (mn[0] + mx[0]) / 2, Zz = -(mn[1] + mx[1]) / 2;
  g.scene.position.set(-X, -mn[2], -Zz); q.w.add(g.scene); q.boy = [mx[0] - mn[0], mx[2] - mn[2], mx[1] - mn[1]];
  g.scene.traverse(o => { if (!o.isMesh) return;
    const m = o.material, n = m.name; let y = ek.get(m);
    if (!y) {
      if (n === 'logo_a' || n === 'logo_k') y = new THREE.MeshBasicMaterial({ map: la, transparent: true, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4, color: n === 'logo_a' ? 0xd8dde2 : 0x0c0d0f });
      else if (n === 'ekran') y = new THREE.MeshBasicMaterial({ map: ekranT });
      else if (n === 'kor') y = q.kor = new THREE.MeshBasicMaterial({ color: 0x3a0f06, toneMapped: false });
      else if (n === 'cam') y = new THREE.MeshStandardMaterial({ color: 0x9db4c8, metalness: 0, roughness: .04, transparent: true, opacity: .16, envMapIntensity: 1.4 });
      else if (n === 'su') y = q.su = new THREE.MeshStandardMaterial({ color: 0x2f7fae, emissive: 0x0d5f94, emissiveIntensity: .55, metalness: 0, roughness: .05, transparent: true, opacity: .72, bumpMap: dalga, bumpScale: 2.4 });
      else y = malzeme(m, lm); y.name = n; ek.set(m, y);
    } o.material = y; });
  g.scene.updateMatrixWorld(true);
  // canlanan parçalar: kendi dönme merkezine bağlı kap
  const kap = (ad, x, y, z) => { const L = []; g.scene.traverse(o => { if (o !== g.scene && (o.name === ad || o.name === ad + '_d') ) L.push(o); }); if (!L.length) return null; const k = new THREE.Group(); k.position.set(x, z, -y); g.scene.add(k); k.updateMatrixWorld(true); L.forEach(o => k.attach(o)); return k; };
  const malz = (k, f) => k?.traverse(o => { if (o.isMesh) o.material = f(o.material); });
  const profil = kap('profil', 0, 0, 0);
  if (profil) { const t = q.akis = cizgi.clone(); t.repeat.set(1 / .16, 1 / .5); t.needsUpdate = true; malz(profil, m => { const y = m.clone(); y.map = t; y.color.set(0xffffff); return malzeme(y, lm); }); }
  if (id === 'ekstruder') { q.vida = kap('vida', 0, 0, 1.13); q.vida.visible = false; const kv = kap('kovan', 0, 0, 0); q.kovan = []; q.fan = [0, 1, 2, 3].map(i => kap('fan' + i, 1.86 + .34 * i, 0, .317));
    malz(kv, m => { let y = q.kovan.find(k => k.asil === m); if (!y) { y = malzeme(m.clone(), lm); y.asil = m; y.transparent = true; q.kovan.push(y); } return y; }); }
  if (id === 'firin') { q.kapak = [0, 1, 2, 3].map(i => kap('kapak' + i, 0, .45, 1.0)); q.ic = { value: 0 }; const y = new Map(); q.kapak.forEach(c => malz(c, m => { if (!y.has(m)) y.set(m, malzeme(Object.assign(m.clone(), { color: m.name === 'beyaz' ? m.color.clone().multiplyScalar(1 / .84) : m.color.clone() }), lm, q.ic)); return y.get(m); })); }
  if (id === 'kesme') { q.bicak = kap('bicak', .16, 0, 1.17); const pm = new THREE.MeshStandardMaterial({ color: 0x232326, roughness: .6, transparent: true }); q.parca = [0, 1].map(() => { const o = new THREE.Mesh(new THREE.CylinderGeometry(.024, .024, .16, 28).rotateZ(PI / 2), pm.clone()); o.visible = false; g.scene.add(o); return o; }); q.iz = new THREE.HemisphereLight(0xffffff, 0x223040, 1.2); q.w.add(q.iz); }
  if (id === 'havuz') { const t = q.damla = doku(32, 128, (c, w, h) => { c.clearRect(0, 0, w, h); for (let i = 0; i < 34; i++) { c.fillStyle = `rgba(225,242,255,${.25 + Math.random() * .6})`; c.fillRect(Math.random() * w, Math.random() * h, 1.4, 8 + Math.random() * 22); } }, 1); t.repeat.set(2, 1);
    const m = q.fis = new THREE.MeshBasicMaterial({ map: t, transparent: true, opacity: 0, depthWrite: false, side: 2 }), k = new THREE.CylinderGeometry(.016, .055, .30, 24, 1, true); for (let i = 0; i < 6; i++) { const o = new THREE.Mesh(k, m); o.position.set(.75 + i * .46, 1.32, 0); g.scene.add(o); } }
  // zemin: işlenmiş gölge + yansıma
  const zem = new THREE.Mesh(new THREE.PlaneGeometry(2 * F, 2 * F).rotateX(-PI / 2), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: { value: zm } }, vertexShader: 'varying vec2 u;void main(){u=vec2(uv.x,1.-uv.y);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `uniform sampler2D t;varying vec2 u;void main(){vec3 e=texture2D(t,u).rgb;e=e*e*4.;float d=length(u-.5)*2.;float a=smoothstep(1.,.25,d);gl_FragColor=vec4(e*vec3(.030,.044,.066),a);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` })); zem.position.y = -.002; zem.renderOrder = -2; q.w.add(zem);
  const yan = q.yan = new Reflector(new THREE.PlaneGeometry(2 * F, 2 * F), { textureWidth: dokun ? 768 : 1280, textureHeight: dokun ? 512 : 800, clipBias: .001, multisample: 0, shader: { name: 'yansima', uniforms: { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null } },
    vertexShader: 'uniform mat4 textureMatrix;varying vec4 p;varying vec2 u;void main(){u=uv;p=textureMatrix*vec4(position,1.);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `uniform sampler2D tDiffuse;varying vec4 p;varying vec2 u;void main(){vec2 q=p.xy/p.w;vec4 c=vec4(0.);float s=0.;for(int i=-2;i<=2;i++)for(int j=-3;j<=3;j++){float w=exp(-float(i*i)*.3-float(j*j)*.16);c+=texture2D(tDiffuse,q+vec2(float(i)*.0016,float(j)*.0030))*w;s+=w;}c/=s;float a=smoothstep(1.,.35,length(u-.5)*2.);gl_FragColor=vec4(c.rgb,c.a)*.15*a;
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` } });
  Object.assign(yan.material, { transparent: true, depthWrite: false, premultipliedAlpha: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor }); yan.rotation.x = -PI / 2; yan.position.y = -.001; yan.renderOrder = -1; q.w.add(yan);
  { const f = yan.onBeforeRender; yan.onBeforeRender = (...a) => { zem.visible = false; f.apply(yan, a); zem.visible = true; }; }
  q.w.visible = false; sahne.add(q.w); try { await r.compileAsync(q.w, kam, sahne); } catch {} [lm, zm].forEach(t => r.initTexture(t)); return q;
}

// ---- çalışma: k 0→1 devreye girme, dt saniye
const YON = { kafa: 1, firin: -1, havuz: -1, kesme: 1 };
function calistir(q, k, dt) {
  q.t += dt * k; const t = q.t;
  if (q.akis) q.akis.offset.y -= dt * k * .55 * (YON[q.id] || 1);
  if (q.vida) { q.vida.visible = k > .01; q.vida.rotation.x -= dt * k * 2.6; q.fan.forEach(f => { if (f) f.rotation.z -= dt * k * 9; }); for (const m of q.kovan) { m.opacity = 1 - .86 * k; m.depthWrite = k < .02; } }
  if (q.kapak) { q.kapak.forEach((c, i) => { c.rotation.x = -1.12 * yum(kis(k * 1.9 - i * .3, 0, 1)); }); q.ic.value = .42 * k; q.ust = .62 * k; q.kor.color.setRGB(.05 + .95 * k, .012 + .20 * k, .006 + .015 * k); }
  if (q.fis) { q.fis.opacity = .75 * k; q.damla.offset.y += dt * k * 1.7; dalga.offset.set(t * .05, t * .035); }
  if (q.bicak) { q.bicak.rotation.z -= dt * k * 11; q.parca.forEach((o, i) => { const f = (t * .62 + i * .5) % 1; o.visible = k > .5; const u = kis(f / .5, 0, 1), d = kis((f - .5) / .42, 0, 1); o.position.set(-.33 - .22 * u - .10 * d, 1.20 - 1.05 * d * d, 0); o.rotation.z = d * .9; o.material.opacity = f < .5 ? 1 : 1 - yum(kis((d - .72) / .28, 0, 1)); }); }
}

// ---- kamera
let W = 1, H = 1, sec = -1, istek = 0, q = null, az = 0, el = .25, vaz = 0, vel = 0, gecis = 1, gir = 0, acik = false, k = 0, gor = false, son = 0, iz = 0;
const kose = new V3(), yonV = new V3();
function kadraj() {
  const [bx, by0, bz] = q.boy, by = by0 + (q.ust || 0), genis = innerWidth > 900, sol = genis ? min(430, W * .34) : 0, alt = genis ? 128 : 0;
  const P = { t: genis ? 30 : 10, b: alt + (genis ? 14 : 14), l: sol + (genis ? 18 : 12), r: genis ? 34 : 12 }; if (sagdan) [P.l, P.r] = [P.r, P.l]; const th = Math.tan(kam.fov * PI / 360);
  kam.aspect = W / H; const ax = th * kam.aspect * (W - P.l - P.r) / W, ay = th * (H - P.t - P.b) / H; yonV.set(sin(az) * cos(el), sin(el), cos(az) * cos(el));
  // kadraj sabit açılardan hesaplanır: çevirirken yaklaşıp uzaklaşma olmaz
  let D = 0; const h = by * .5; for (const a of [-1.1, -.75, -.4, 0, .4, .75]) { const d = new V3(sin(a) * cos(.28), sin(.28), cos(a) * cos(.28)), rt = new V3(cos(a), 0, -sin(a)), up = d.clone().cross(rt); for (let i = 0; i < 8; i++) { kose.set((i & 1 ? .5 : -.5) * bx, i & 2 ? by - h : -h, (i & 4 ? .5 : -.5) * bz); const z = kose.dot(d); D = max(D, z + abs(kose.dot(rt)) / ax, z + abs(kose.dot(up)) / ay); } }
  D *= 1.0 + .10 * (1 - gir); kam.position.copy(yonV).multiplyScalar(D); kam.position.y += h; kam.lookAt(0, h, 0);
  kam.setViewOffset(W, H, -(P.l - P.r) / 2, -(P.t - P.b) / 2, W, H); kam.near = max(.1, D - 6); kam.far = D + 14; kam.updateProjectionMatrix();
}
function ciz() { if (!q) return; kadraj(); r.render(sahne, kam); }
function dongu(t) {
  iz = 0; const dt = min(.05, (t - son) / 1000 || .016); son = t; let devam = false;
  if (gir < 1) { gir = min(1, gir + dt / .9); const e = 1 - (1 - gir) ** 3; if (!tut) { az = hedef[0] - .38 * (1 - e); el = hedef[1]; } sahneEl.style.setProperty('--gor', e); devam = true; }
  if (!tut && (abs(vaz) > .002 || abs(vel) > .002)) { az = kis(az + vaz * dt, -1.75, 1.75); el = kis(el + vel * dt, .06, .85); const s = exp(-dt * 4.2); vaz *= s; vel *= s; devam = true; }
  const h = acik ? 1 : 0; if (k !== h) { k = h ? min(1, k + dt / 1.1) : max(0, k - dt / .8); devam = true; }
  if (q && (k > 0 || devam)) calistir(q, yum(k), dt); if (k > 0) devam = true;
  ciz(); if (devam && gor) uyan();
}
const uyan = () => { if (!iz && gor) iz = requestAnimationFrame(dongu); };
const hareket = () => { if (!iz) { son = performance.now(); uyan(); } };
let hedef = [0, .25];

// ---- seçim
const kart = [...kok.querySelectorAll('.vt-serit button')], calBtn = $('.vt-cal'), bilgi = $('.vt-bilgi');
function yaz(i) { const m = M[i]; $('.vt-no').textContent = `${i + 1} / ${M.length}`; $('.vt-ad').textContent = m.ad; $('.vt-metin').textContent = m.metin; $('.vt-link').href = m.link; kart.forEach((b, j) => b.setAttribute('aria-pressed', j === i)); const s = $('.vt-serit'), b = kart[i].getBoundingClientRect(), k = s.getBoundingClientRect(); s.scrollBy({ left: b.left + b.width / 2 - k.left - k.width / 2, behavior: sakin ? 'auto' : 'smooth' }); }
function calis(v) { acik = v; calBtn.setAttribute('aria-pressed', v); hareket(); }
async function secim(i) {
  if (i === istek && q) return; istek = i; calis(false); yaz(i); bilgi.classList.remove('gel'); void bilgi.offsetWidth; bilgi.classList.add('gel');
  sahneEl.classList.add('yuk'); let n; try { [n] = await Promise.all([al(i), q && !sakin ? new Promise(o => { sahneEl.style.setProperty('--gor', 0); setTimeout(o, 200); }) : 0]); } catch (e) { console.error(e); sahneEl.classList.remove('yuk'); sahneEl.classList.add('hata'); return; }
  if (istek !== i) return; if (q) { calistir(q, 0, 0); q.w.visible = false; } q = n; q.w.visible = true; k = 0; calistir(q, 0, 0); hedef = ACI[q.id]; [az, el] = hedef; vaz = vel = 0; gir = sakin ? 1 : 0; sahneEl.style.setProperty('--gor', sakin ? 1 : 0); sahneEl.classList.remove('yuk', 'hata'); hareket();
}
kart.forEach((b, i) => b.addEventListener('click', () => secim(i)));
calBtn.addEventListener('click', () => calis(!acik));

// ---- parmak / fare
let tut = null; const ipucu = $('.vt-ipucu');
sahneEl.addEventListener('pointerdown', e => { if (!q || e.button) return; tut = { x: e.clientX, y: e.clientY, t: performance.now(), id: e.pointerId }; vaz = vel = 0; if (gir < 1) gir = .999; sahneEl.setPointerCapture(e.pointerId); });
sahneEl.addEventListener('pointermove', e => { if (!tut || e.pointerId !== tut.id) return; const t = performance.now(), dx = e.clientX - tut.x, dy = e.clientY - tut.y, d = max(4, t - tut.t) / 1000, o = 3.4 / max(420, W * .75);
  const a = -dx * o, b = e.pointerType === 'mouse' ? dy * o * .7 : 0; az = kis(az + a, -1.75, 1.75); el = kis(el + b, .06, .85); vaz = vaz * .6 + a / d * .4; vel = vel * .6 + b / d * .4; tut.x = e.clientX; tut.y = e.clientY; tut.t = t; ipucu.classList.add('gizli'); hareket(); });
const birak = () => { if (!tut) return; if (performance.now() - tut.t > 90) vaz = vel = 0; vaz = kis(vaz, -5, 5); vel = kis(vel, -2, 2); tut = null; if (sakin) vaz = vel = 0; hareket(); };
sahneEl.addEventListener('pointerup', birak); sahneEl.addEventListener('pointercancel', birak);
tuval.addEventListener('keydown', e => { const a = { ArrowLeft: -.15, ArrowRight: .15 }[e.key]; if (a) { e.preventDefault(); az = kis(az + a, -1.75, 1.75); hareket(); } });

function boyut() { W = sahneEl.clientWidth; H = sahneEl.clientHeight; if (!W || !H) return; r.setPixelRatio(min(devicePixelRatio, dokun ? 1.75 : 2)); r.setSize(W, H, false); if (gor && q) { cancelAnimationFrame(iz); iz = 0; dongu(performance.now()); } }
new ResizeObserver(boyut).observe(sahneEl); boyut();
new IntersectionObserver(([e]) => { gor = e.isIntersecting; if (gor) hareket(); }).observe(sahneEl);
yaz(0); secim(0).then(async () => { for (let i = 1; i < M.length; i++) { await new Promise(o => (window.requestIdleCallback || setTimeout)(o, { timeout: 2500 })); await al(i).catch(() => {}); } });
kok.vitrin = { al, sahne, kam, r, get q() { return q; }, secim, calis };
