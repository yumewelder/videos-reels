// kit3d.js: piezas 3D comunes (Three.js) para las escenas híbridas 2D + 3D v9 (pelota, voyager, estacion).
// Se incluye dentro del <script type="module"> después de importar THREE y RoomEnvironment.
const host = window.__scene, ss = window.__ss, cl = window.__cl;
const T = window.__T, C = window.__C;
const cv3 = document.getElementById('c3d');
const R = new THREE.WebGLRenderer({ canvas: cv3, antialias: true, alpha: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(1080, 1920, false); R.setClearColor(0x000000, 0);
R.toneMapping = THREE.ACESFilmicToneMapping; R.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
const pm = new THREE.PMREMGenerator(R); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.3;
const cam = new THREE.PerspectiveCamera(34, 1080 / 1920, 0.05, 4000);
const key = new THREE.DirectionalLight(0xffffff, 2.1); key.position.set(4, 5, 6); scene.add(key);
const rim = new THREE.DirectionalLight(0x4fd8ff, 2.0); rim.position.set(-5, 2, -4); scene.add(rim);
const amb = new THREE.AmbientLight(0x8090b0, 0.35); scene.add(amb);
let seed3 = 7; const rnd3 = () => (seed3 = (seed3 * 16807) % 2147483647) / 2147483647;
const lerp3 = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
function ctex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h); const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 4; return tx; }
// ---- continentes (lat, lon) para la textura de la Tierra
const CONTS = [
  [[70, -160], [65, -110], [72, -80], [60, -62], [47, -53], [30, -80], [25, -97], [18, -95], [10, -83], [20, -105], [32, -117], [48, -125], [60, -145]],
  [[12, -72], [5, -52], [-8, -35], [-23, -42], [-38, -57], [-55, -68], [-40, -73], [-18, -71], [-5, -81]],
  [[36, -6], [37, 10], [31, 32], [12, 44], [10, 51], [-12, 40], [-34, 25], [-34, 18], [-17, 12], [5, 9], [5, -8], [15, -17], [28, -13]],
  [[71, 25], [72, 70], [77, 105], [70, 160], [62, 178], [52, 142], [40, 130], [30, 122], [22, 108], [8, 105], [15, 80], [24, 68], [26, 56], [13, 45], [30, 33], [37, 27], [44, 8], [36, -9], [43, -9], [48, -4], [58, 5], [70, 18]],
  [[-12, 131], [-11, 142], [-25, 153], [-38, 146], [-35, 117], [-21, 114]],
  [[78, -70], [82, -35], [76, -18], [66, -38], [60, -45], [70, -55]],
  [[8, 95], [-8, 106], [-8, 120], [0, 118], [5, 100]], [[-1, 131], [-9, 141], [-6, 148], [-2, 138]], [[-12, 49], [-25, 47], [-16, 44]], [[50, -5], [58, -3], [56, -6]], [[45, 141], [35, 140], [33, 131], [40, 140]]
];
function earthTex() {
  return ctex(2048, 1024, (g, W, H) => {
    const og = g.createLinearGradient(0, 0, 0, H); og.addColorStop(0, '#0a2e70'); og.addColorStop(0.5, '#1560c8'); og.addColorStop(1, '#0a2e70');
    g.fillStyle = og; g.fillRect(0, 0, W, H);
    const P = (la, lo) => [(lo + 180) / 360 * W, (90 - la) / 180 * H];
    CONTS.forEach((pl, ci) => {
      g.beginPath(); pl.forEach((q, j) => { const p = P(q[0], q[1]); j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]); }); g.closePath();
      g.fillStyle = ci === 5 ? '#eef6ff' : '#3aa75c'; g.fill(); g.lineWidth = 6; g.strokeStyle = 'rgba(120,200,255,0.5)'; g.stroke();
      if (ci !== 5) { g.save(); g.clip(); for (let k = 0; k < 40; k++) { const p = P(-60 + rnd3() * 140, -180 + rnd3() * 360); g.fillStyle = rnd3() < 0.5 ? 'rgba(214,180,110,0.55)' : 'rgba(30,110,50,0.5)'; g.beginPath(); g.ellipse(p[0], p[1], 30 + rnd3() * 90, 15 + rnd3() * 40, rnd3() * 3, 0, 6.283); g.fill(); } g.restore(); }
    });
    g.fillStyle = '#f2f8ff'; g.fillRect(0, H * 0.93, W, H * 0.07); g.fillRect(0, 0, W, H * 0.035);
  });
}
function cloudTex() {
  return ctex(1024, 512, (g, W, H) => {
    g.clearRect(0, 0, W, H);
    for (let k = 0; k < 34; k++) { const x = rnd3() * W, y = H * (0.15 + rnd3() * 0.7), r = 12 + rnd3() * 34; g.fillStyle = 'rgba(255,255,255,' + (0.25 + rnd3() * 0.3).toFixed(2) + ')'; for (let j = 0; j < 4; j++) { g.beginPath(); g.ellipse(x + j * r * 0.8, y + (rnd3() - 0.5) * r * 0.4, r * 1.4, r * 0.45, 0, 0, 6.283); g.fill(); } }
  });
}
function ballTex() {
  return ctex(1024, 512, (g, W, H) => {
    const cols = ['#ff3b4e', '#ffffff', '#ffd23f', '#2f8cff', '#ffffff', '#3ddc84'];
    for (let i = 0; i < 6; i++) { g.fillStyle = cols[i]; g.fillRect(i * W / 6, 0, W / 6 + 1, H); }
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, W, H * 0.07); g.fillRect(0, H * 0.93, W, H * 0.07);
    g.fillStyle = 'rgba(0,0,0,0.12)'; for (let i = 0; i < 6; i++) g.fillRect(i * W / 6 - 2, 0, 4, H);
  });
}
function glowTex(c0, c1) { return ctex(256, 256, (g) => { const r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, c0); r.addColorStop(0.35, c1); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256); }); }
function sprite(tex, s, col) { const m = new THREE.SpriteMaterial({ map: tex, color: col || 0xffffff, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }); const sp = new THREE.Sprite(m); sp.scale.set(s, s, 1); return sp; }
// ---- Tierra (radio r) con nubes y halo; opcional capa de pelota de playa (ballK 0..1)
function makeEarth(r, withBall) {
  const g = new THREE.Group();
  const et = earthTex();
  const mat = new THREE.MeshPhysicalMaterial({ map: et, roughness: 0.7, metalness: 0, clearcoat: 0.15, clearcoatRoughness: 0.4, emissive: 0xffffff, emissiveMap: et, emissiveIntensity: 0.12 });
  const body = new THREE.Mesh(new THREE.SphereGeometry(r, 96, 64), mat); g.add(body);
  const cm = new THREE.MeshStandardMaterial({ map: cloudTex(), transparent: true, depthWrite: false, roughness: 1, opacity: 0.8 });
  const clouds = new THREE.Mesh(new THREE.SphereGeometry(r * 1.012, 72, 48), cm); g.add(clouds);
  const halo = sprite(glowTex('rgba(120,200,255,0.0)', 'rgba(110,190,255,0.35)'), r * 2.9); g.add(halo);
  g.userData = { body, clouds, halo, mat };
  if (withBall) {
    const bm = new THREE.MeshPhysicalMaterial({ map: ballTex(), transparent: true, opacity: 0, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.08, emissive: 0x222222, depthWrite: false });
    const ball = new THREE.Mesh(new THREE.SphereGeometry(r * 1.02, 96, 64), bm); g.add(ball);
    const valve = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.06, r * 0.07, r * 0.08, 24), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.3, clearcoat: 1, transparent: true, opacity: 0 }));
    valve.position.y = r * 1.03; g.add(valve);
    g.userData.ball = ball; g.userData.valve = valve;
  }
  g.userData.setBall = (k) => { if (!g.userData.ball) return; g.userData.ball.material.opacity = k; g.userData.valve.material.opacity = Math.min(1, k * 1.5); g.userData.clouds.visible = k < 0.6; g.userData.halo.visible = k < 0.6; };
  return g;
}
function makeStars(n, rad) {
  const pos = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const u = rnd3() * 2 - 1, a = rnd3() * 6.283, s = Math.sqrt(1 - u * u); pos[i * 3] = Math.cos(a) * s * rad; pos[i * 3 + 1] = u * rad; pos[i * 3 + 2] = Math.sin(a) * s * rad; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  return new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0.85, depthWrite: false }));
}
function makeMoon(r) {
  const tx = ctex(1024, 512, (g, W, H) => { g.fillStyle = '#9a9a9e'; g.fillRect(0, 0, W, H); for (let k = 0; k < 160; k++) { const x = rnd3() * W, y = rnd3() * H, rr = 4 + rnd3() * 28; g.fillStyle = rnd3() < 0.5 ? 'rgba(70,70,78,0.45)' : 'rgba(200,200,205,0.35)'; g.beginPath(); g.ellipse(x, y, rr * 1.4, rr, 0, 0, 6.283); g.fill(); } });
  return new THREE.Mesh(new THREE.SphereGeometry(r, 64, 48), new THREE.MeshStandardMaterial({ map: tx, roughness: 0.95, emissive: 0x222226, emissiveIntensity: 0.6 }));
}
function makeSun(r) {
  const g = new THREE.Group();
  const tx = ctex(512, 256, (c, W, H) => { c.fillStyle = '#ffd24a'; c.fillRect(0, 0, W, H); for (let k = 0; k < 220; k++) { c.fillStyle = rnd3() < 0.5 ? 'rgba(255,140,30,0.35)' : 'rgba(255,250,200,0.35)'; c.beginPath(); c.arc(rnd3() * W, rnd3() * H, 3 + rnd3() * 14, 0, 6.283); c.fill(); } });
  g.add(new THREE.Mesh(new THREE.SphereGeometry(r, 64, 48), new THREE.MeshBasicMaterial({ map: tx })));
  g.add(sprite(glowTex('rgba(255,240,180,0.95)', 'rgba(255,170,40,0.45)'), r * 4.2));
  g.add(sprite(glowTex('rgba(255,200,90,0.35)', 'rgba(255,120,20,0.12)'), r * 9));
  return g;
}
function makeNeptune(r) {
  const tx = ctex(1024, 512, (g, W, H) => { const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#2c5fd6'); gr.addColorStop(0.5, '#4f86ff'); gr.addColorStop(1, '#2a4fc0'); g.fillStyle = gr; g.fillRect(0, 0, W, H); for (let k = 0; k < 14; k++) { g.fillStyle = 'rgba(160,200,255,' + (0.1 + rnd3() * 0.2).toFixed(2) + ')'; g.fillRect(0, rnd3() * H, W, 6 + rnd3() * 20); } g.fillStyle = 'rgba(20,30,110,0.6)'; g.beginPath(); g.ellipse(W * 0.4, H * 0.62, 60, 28, 0, 0, 6.283); g.fill(); });
  return new THREE.Mesh(new THREE.SphereGeometry(r, 64, 48), new THREE.MeshPhysicalMaterial({ map: tx, roughness: 0.5, clearcoat: 0.5, emissive: 0x1a3a9a, emissiveIntensity: 0.35 }));
}
// ---- Voyager simplificada: antena parabólica (mira a +Z), bus de 10 lados, mástil del magnetómetro, brazo de los RTG
function makeVoyager() {
  const g = new THREE.Group();
  const white = new THREE.MeshPhysicalMaterial({ color: 0xf2f4f8, roughness: 0.35, clearcoat: 0.8, side: THREE.DoubleSide, emissive: 0x30343c, emissiveIntensity: 0.5 });
  const gold = new THREE.MeshPhysicalMaterial({ color: 0xd8a640, roughness: 0.3, metalness: 0.85, emissive: 0x3a2808, emissiveIntensity: 0.6 });
  const grey = new THREE.MeshPhysicalMaterial({ color: 0x8a909c, roughness: 0.4, metalness: 0.6, emissive: 0x15181e, emissiveIntensity: 0.6 });
  const dark = new THREE.MeshPhysicalMaterial({ color: 0x2a2e36, roughness: 0.5, metalness: 0.5, emissive: 0x101216, emissiveIntensity: 0.6 });
  const pts = []; for (let i = 0; i <= 24; i++) { const rr = 1.85 * i / 24; pts.push(new THREE.Vector2(rr, 0.16 * rr * rr)); }
  const dish = new THREE.Mesh(new THREE.LatheGeometry(pts, 72), white); dish.rotation.x = -Math.PI / 2; g.add(dish);
  const rimR = new THREE.Mesh(new THREE.TorusGeometry(1.85, 0.04, 8, 72), grey); rimR.position.z = 0.548; g.add(rimR);
  for (let k = 0; k < 3; k++) { const a = k * 2.094; const st = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.6, 8), grey); st.position.set(Math.cos(a) * 0.75, Math.sin(a) * 0.75, 0.95); st.lookAt(0, 0, 1.7); st.rotateX(Math.PI / 2); g.add(st); }
  const feed = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.35, 16), grey); feed.rotation.x = -Math.PI / 2; feed.position.z = 1.65; g.add(feed);
  const bus = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 0.55, 10), gold); bus.rotation.x = Math.PI / 2; bus.position.z = -0.35; g.add(bus);
  const mag = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 7.5, 6), grey); mag.rotation.z = Math.PI / 2 - 0.25; mag.position.set(-3.9, 0.9, -0.5); g.add(mag);
  const rtgArm = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 8), grey); rtgArm.rotation.z = Math.PI / 2 + 0.35; rtgArm.position.set(1.9, -0.45, -0.5); g.add(rtgArm);
  for (let k = 0; k < 3; k++) { const rt = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.45, 12), dark); rt.rotation.z = Math.PI / 2 + 0.35; rt.position.set(2.2 + k * 0.42, -0.58 - k * 0.15, -0.5); g.add(rt); for (let f = 0; f < 6; f++) { const fin = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.02, 0.18), dark); fin.rotation.z = Math.PI / 2 + 0.35; fin.rotateY(f * 1.047); fin.position.copy(rt.position); fin.translateZ(0.22); g.add(fin); } }
  const sci = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.4, 8), grey); sci.rotation.z = -0.4; sci.position.set(-0.6, -1.6, -0.5); g.add(sci);
  const box = new THREE.Mesh(new THREE.BoxGeometry(0.45, 0.35, 0.4), gold); box.position.set(-1.1, -2.65, -0.5); g.add(box);
  return g;
}
// ---- Estación Espacial simplificada: viga, 8 paneles solares, módulos presurizados y radiadores
function makeISS() {
  const g = new THREE.Group();
  const solar = ctex(256, 512, (c, W, H) => { c.fillStyle = '#c99a3a'; c.fillRect(0, 0, W, H); c.fillStyle = '#1c2f6e'; for (let y = 0; y < 16; y++) for (let x = 0; x < 4; x++) c.fillRect(6 + x * 62, 6 + y * 31.5, 56, 27); c.fillStyle = 'rgba(120,170,255,0.25)'; c.fillRect(0, 0, W, H * 0.4); });
  const pm2 = new THREE.MeshPhysicalMaterial({ map: solar, roughness: 0.3, metalness: 0.4, clearcoat: 1, side: THREE.DoubleSide, emissive: 0x18306a, emissiveIntensity: 0.5 });
  const white = new THREE.MeshPhysicalMaterial({ color: 0xeef1f6, roughness: 0.45, clearcoat: 0.5, emissive: 0x2a2e36, emissiveIntensity: 0.5 });
  const grey = new THREE.MeshPhysicalMaterial({ color: 0x9aa2b0, roughness: 0.4, metalness: 0.6, emissive: 0x15181e, emissiveIntensity: 0.6 });
  const truss = new THREE.Mesh(new THREE.BoxGeometry(11, 0.32, 0.32), grey); g.add(truss);
  for (const sx of [-1, 1]) for (const k of [0, 1]) for (const sy of [-1, 1]) {
    const p = new THREE.Mesh(new THREE.BoxGeometry(1.05, 3.4, 0.03), pm2); p.position.set(sx * (3.9 + k * 1.3), sy * 1.95, 0); g.add(p);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 3.6, 6), grey); m.position.copy(p.position); g.add(m);
  }
  const mods = [[0, 0, 0.9, 0.33, 1.6], [0, 0, -0.6, 0.33, 1.4], [0, 0, -1.9, 0.3, 1.2], [0, 0, 2.2, 0.3, 1.1], [0.95, 0, 2.2, 0.27, 1.6], [-0.95, 0, 2.2, 0.27, 1.6]];
  mods.forEach((m, i) => { const cy = new THREE.Mesh(new THREE.CylinderGeometry(m[3], m[3], m[4], 24), white); if (i >= 4) cy.rotation.z = Math.PI / 2; else cy.rotation.x = Math.PI / 2; cy.position.set(m[0], m[1] - 0.45, m[2]); g.add(cy); });
  for (const sx of [-1, 1]) { const rd = new THREE.Mesh(new THREE.BoxGeometry(0.03, 1.4, 2.4), white); rd.position.set(sx * 1.9, -0.9, 0); g.add(rd); }
  return g;
}
// ---- interior de un módulo (cilindro visto desde dentro) con paneles y anillos
function makeModule() {
  const g = new THREE.Group();
  const tx = ctex(1024, 512, (c, W, H) => {
    c.fillStyle = '#dfe4ec'; c.fillRect(0, 0, W, H);
    for (let y = 0; y < 4; y++) for (let x = 0; x < 8; x++) { const X = x * 128, Y = y * 128; c.fillStyle = '#c9cfda'; c.fillRect(X + 6, Y + 6, 116, 116); c.fillStyle = ['#2f8cff', '#ffd23f', '#3ddc84', '#ff6a3d', '#8a95a8'][(x * 3 + y * 7) % 5]; c.fillRect(X + 20, Y + 22, 30, 14); c.fillStyle = '#5a6272'; for (let k = 0; k < 3; k++) c.fillRect(X + 20, Y + 50 + k * 18, 80, 8); }
    c.fillStyle = '#ffd23f'; for (let x = 0; x < W; x += 256) c.fillRect(x + 120, 0, 10, H);
  });
  tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(2, 3);
  const tube = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, 16, 48, 1, true), new THREE.MeshStandardMaterial({ map: tx, side: THREE.BackSide, roughness: 0.7, emissive: 0x555a66, emissiveIntensity: 0.55, emissiveMap: tx }));
  tube.rotation.x = Math.PI / 2; g.add(tube);
  for (let k = 0; k < 6; k++) { const ring = new THREE.Mesh(new THREE.TorusGeometry(2.36, 0.07, 8, 48), new THREE.MeshStandardMaterial({ color: 0xaab2c0, roughness: 0.5, metalness: 0.5 })); ring.position.z = -7 + k * 2.8; g.add(ring); }
  const hatch = new THREE.Mesh(new THREE.CircleGeometry(1.2, 40), new THREE.MeshBasicMaterial({ color: 0x0a1230 })); hatch.position.z = -7.9; g.add(hatch);
  const win = new THREE.Mesh(new THREE.CircleGeometry(0.85, 40), new THREE.MeshBasicMaterial({ color: 0x3a7fd8 })); win.position.z = -7.88; g.add(win);
  const lamp = new THREE.PointLight(0xffffff, 18, 30, 1.2); lamp.position.set(0, 1.5, 2); g.add(lamp);
  return g;
}
// ---- báscula de baño (la pantalla queda en userData.disp para proyectar el número 2D)
function makeScale() {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.BoxGeometry(3.2, 0.32, 3.2), new THREE.MeshPhysicalMaterial({ color: 0xf4f6fa, roughness: 0.25, clearcoat: 1, emissive: 0x30343c, emissiveIntensity: 0.4 })); g.add(body);
  const glass = new THREE.Mesh(new THREE.BoxGeometry(3.0, 0.05, 3.0), new THREE.MeshPhysicalMaterial({ color: 0x1a2a44, roughness: 0.05, clearcoat: 1, transparent: true, opacity: 0.55 })); glass.position.y = 0.18; g.add(glass);
  const disp = new THREE.Mesh(new THREE.BoxGeometry(1.5, 0.06, 0.55), new THREE.MeshBasicMaterial({ color: 0x0a1a12 })); disp.position.set(0, 0.2, 1.15); g.add(disp);
  const anchor = new THREE.Object3D(); anchor.position.set(0, 0.24, 1.15); g.add(anchor); g.userData.disp = anchor;
  return g;
}
// ---- proyección a píxeles de pantalla (para colocar personajes 2D encima del 3D)
const _v = new THREE.Vector3(), _u = new THREE.Vector3();
function proj(obj, off) {
  if (obj.isVector3) _v.copy(obj); else { obj.updateWorldMatrix(true, false); _v.setFromMatrixPosition(obj.matrixWorld); }
  if (off) _v.add(off);
  const w = _v.clone(); _v.project(cam);
  const x = (_v.x + 1) / 2 * 1080, y = (1 - _v.y) / 2 * 1920;
  _u.set(0, 1, 0).applyQuaternion(cam.quaternion); const w2 = w.clone().add(_u).project(cam);
  const ppu = Math.abs((1 - w2.y) / 2 * 1920 - y);
  return { x, y, ppu, z: _v.z };
}
function look(p, l) { cam.position.set(p[0], p[1], p[2]); cam.lookAt(l[0], l[1], l[2]); cam.updateMatrixWorld(true); }
function shotOf(t) { let i = 0; for (let k = 0; k < C.length; k++) if (t >= C[k]) i = k; const a = C[i], b = i + 1 < C.length ? C[i + 1] : T.duration; return { i, a, b, u: cl((t - a) / (b - a), 0, 1), lt: t - a }; }
