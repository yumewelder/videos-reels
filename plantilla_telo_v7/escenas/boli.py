import math
HOOK_KEYS = ['agujerito', 'tapa', 'vida']
ASK = '¿TÚ LO MUERDES?'
BTN = ['MUERDO', 'PIERDO']
NUM = 3
SHARE = 'quien muerde el boli'
FIX = {'bolly': 'boli', 'bolly,': 'boli,', 'bolly.': 'boli.'}
HOOKFIX = {'bolly': 'boli'}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[0] + 2.0, S[1], S[1] + 2.2, S[2], S[3], S[4], S[4] + 3.0, O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.4, 1.6, 'wow'], [S[0] + 0.2, S[0] + 1.9, 'point'], [S[0] + 2.1, S[1], 'wow'], [S[1], S[1] + 2.1, 'think'], [S[1] + 2.3, S[2], 'nope'],
            [S[2], S[3], 'wow'], [S[3], S[4], 'nope'], [S[4], S[4] + 2.9, 'happy'], [S[4] + 3.0, O, 'point'], [O, T['duration'], 'happy']]

F = 'font-family="Archivo Black"'
def SH(i, inner=''): return f'<g id="s{i}" opacity="0"><g id="c{i}">{inner}</g></g>'
def pill(i, txt, bg='#ffd23f', fg='#0a0f1f', fs=48):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:640px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'
def capTop(cx, cy, r, col, i):
    return (f'<g id="ct{i}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r*.72:.0f}" fill="none" stroke="#fff" stroke-width="10" opacity=".35"/>'
            f'<circle id="hr{i}" cx="{cx}" cy="{cy}" r="34" fill="none" stroke="#ffd23f" stroke-width="10"/><circle cx="{cx}" cy="{cy}" r="22" fill="#0a0f1f"/></g>')
def tube(cx, y0, y1, w=300):
    return f'<path d="M{cx-w/2} {y0} V{y1} M{cx+w/2} {y0} V{y1}" stroke="#ff9aa5" stroke-width="20" fill="none" stroke-linecap="round"/>'

shots = []
for i in (0, 1, 3): shots.append(SH(i))
shots.append(None)
# 2: tapas vistas desde arriba
shots[2:2] = []
shots = [SH(0), SH(1),
  SH(2, capTop(200, 1180, 140, '#2a74d6', 0) + capTop(540, 1180, 140, '#e8344a', 1) + capTop(880, 1180, 140, '#3ddc84', 2)),
  SH(3),
  SH(4, f'<text x="540" y="1060" text-anchor="middle" {F} font-size="200" fill="#fff">¿FALLO?</text><g id="xf"><line x1="150" y1="940" x2="930" y2="1090" stroke="#ff3b4e" stroke-width="30" stroke-linecap="round"/></g>'
        f'<g id="pr"><text x="540" y="1340" text-anchor="middle" {F} font-size="130" fill="#3ddc84">A PROPÓSITO</text></g>'),
  SH(5, f'<g id="pen"><rect x="560" y="1020" width="560" height="62" rx="26" fill="#2a74d6" transform="rotate(-14 800 1050)"/><rect x="520" y="1030" width="150" height="76" rx="26" fill="#e8344a" transform="rotate(-14 800 1050)"/></g>'
        f'<ellipse cx="400" cy="1330" rx="280" ry="190" fill="#e8344a"/><ellipse cx="400" cy="1340" rx="210" ry="110" fill="#2a0d14"/><path d="M200 1260 q200 -60 400 0 v36 h-400 Z" fill="#fff"/><path d="M200 1420 q200 60 400 0 v-36 h-400 Z" fill="#fff"/>'
        f'<g id="bite"><text x="240" y="1010" {F} font-size="130" fill="#ffd23f">¡CRAC!</text></g>'),
  SH(6, tube(540, 820, 1560) + f'<ellipse cx="540" cy="1180" rx="140" ry="52" fill="#2a74d6"/><g id="ar6">' + ''.join(f'<path d="M{440+j*100} 880 v170" stroke="#ff3b4e" stroke-width="18" stroke-linecap="round" marker-end="none"/>' for j in range(3)) + '</g>'
        f'<g id="xs6"><circle cx="540" cy="1380" r="120" fill="none" stroke="#ff3b4e" stroke-width="22"/><line x1="470" y1="1310" x2="610" y2="1450" stroke="#ff3b4e" stroke-width="24" stroke-linecap="round"/><line x1="610" y1="1310" x2="470" y2="1450" stroke="#ff3b4e" stroke-width="24" stroke-linecap="round"/></g>'
        f'<text x="540" y="1680" text-anchor="middle" {F} font-size="76" fill="#ff3b4e">SIN AGUJERO</text>'),
  SH(7, tube(540, 820, 1560) + f'<ellipse cx="540" cy="1180" rx="140" ry="52" fill="#2a74d6"/><circle cx="540" cy="1180" r="24" fill="#0a0f1f"/><g id="ar7">' + ''.join(f'<path d="M540 {860+j*70} v50" stroke="#3ddc84" stroke-width="18" stroke-linecap="round" opacity="0"/>' for j in range(4)) + '</g>'
        f'<g id="ar7b">' + ''.join(f'<path d="M540 {1260+j*70} v50" stroke="#3ddc84" stroke-width="14" stroke-linecap="round"/>' for j in range(3)) + '</g>'
        f'<text x="540" y="1680" text-anchor="middle" {F} font-size="76" fill="#3ddc84">CON AGUJERO</text>'),
  SH(8, f'<g id="iso"><circle cx="540" cy="1180" r="270" fill="#0d1b12" stroke="#3ddc84" stroke-width="22"/><circle cx="540" cy="1180" r="225" fill="none" stroke="#3ddc84" stroke-width="6"/>'
        f'<text x="540" y="1160" text-anchor="middle" {F} font-size="150" fill="#fff">ISO</text><text x="540" y="1300" text-anchor="middle" {F} font-size="130" fill="#ffd23f">11540</text></g>'
        '<g id="ok8"><circle cx="840" cy="900" r="90" fill="#3ddc84" stroke="#fff" stroke-width="10"/><path d="M802 900 l28 30 l54 -64" stroke="#0a0f1f" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'),
  SH(9)]
HTML = '<svg id="sv" viewBox="0 0 1080 1920">' + ''.join(shots) + '</svg><canvas id="c3d" width="1080" height="1920"></canvas>' + ''.join([
    pill(1, 'EL AGUJERITO'), pill(2, 'TODAS LO LLEVAN'), pill(3, 'UN CONDUCTO DE AIRE', '#4fd8ff'), pill(5, 'SE LAS LLEVAN A LA BOCA', '#ffd23f', '#0a0f1f', 42),
    pill(6, 'SI SE ATASCA…', '#ff3b4e', '#fff'), pill(7, 'EL AIRE SIGUE PASANDO', '#3ddc84', '#0a0f1f', 44), pill(8, 'LA NORMA LO EXIGE', '#ffd23f')])
CSS = r"""
#sv { position:absolute; left:0; top:0; width:1080px; height:1920px; }
#c3d { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 30px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; z-index:5; }
#share { font-size:44px !important; }
#yesno div { width:330px !important; font-size:46px !important; }
"""
JS = r"""
var $ = function (id) { return document.getElementById(id); };
var C = __CUTS__, END = T.duration, NSH = C.length;
function sEnd(i) { return i + 1 < NSH ? C[i + 1] : END; }
for (var i = 0; i < NSH; i++) {
  tl.set('#s' + i, { opacity: 0 }, 0); tl.set('#s' + i, { opacity: 1 }, C[i]);
  if (i > 0) { tl.fromTo('#s' + i, { x: 120 }, { x: 0, duration: 0.2, ease: 'power3.out', immediateRender: false }, C[i]); tl.fromTo('#flash', { opacity: 0.45 }, { opacity: 0, duration: 0.18, immediateRender: false }, C[i]); }
  tl.set('#s' + i, { opacity: 0 }, sEnd(i));
}
function pp(id, t, ox, oy, d) { tl.fromTo('#' + id, { scale: 0.3, opacity: 0, svgOrigin: ox + ' ' + oy }, { scale: 1, opacity: 1, svgOrigin: ox + ' ' + oy, duration: d || 0.3, ease: 'back.out(2.4)', immediateRender: false }, t); }
function pill(i) { tl.set('#pl' + i, { xPercent: -50 }, 0); tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, C[i] + 0.15); tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, sEnd(i) - 0.15); }
[1, 2, 3, 5, 6, 7, 8].forEach(pill);
for (var j = 0; j < 3; j++) pp('ct' + j, C[2] + 0.2 + j * 0.25, 200 + j * 340, 1180, 0.3);
tl.fromTo('#xf', { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C[4] + 0.5);
pp('pr', C[4] + 1.2, 540, 1300, 0.3);
tl.fromTo('#pen', { x: 500 }, { x: 0, duration: 0.8, ease: 'power3.out', immediateRender: false }, C[5] + 0.1);
pp('bite', C[5] + 1.2, 340, 980, 0.2);
pp('xs6', C[6] + 1.6, 540, 1380, 0.25);
pp('iso', C[8] + 0.2, 540, 1180, 0.4); pp('ok8', C[8] + 1.2, 840, 900, 0.3);
tl.to('#sv', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[9]);
host.vis3d = function (t) {
  var v = (t < C[2] ? 1 : 0) + (t >= C[3] && t < C[4] ? 1 : 0);
  if (t >= C[9]) v = 0.4;
  return Math.min(1, v);
};
var last = 0;
host.update = function (t) {
  for (var i = 0; i < NSH; i++) {
    if (t >= C[i] && t < sEnd(i)) {
      var u = (t - C[i]) / (sEnd(i) - C[i]), z = i % 2 ? 1.07 - 0.07 * u : 1 + 0.07 * u, dx = (i % 2 ? 1 : -1) * 18 * (u - 0.5);
      $('c' + i).setAttribute('transform', 'translate(' + (540 + dx) + ' 1150) scale(' + z.toFixed(4) + ') translate(-540 -1150)');
    }
  }
  var v = host.vis3d(t); $('c3d').style.opacity = v.toFixed(3);
  for (var k = 0; k < 3; k++) { var e = $('hr' + k); e.setAttribute('r', (34 + 14 * Math.abs(Math.sin(t * 4 + k))).toFixed(1)); }
  var ar = ((t - C[6]) * 1.5) % 1; $('ar6').setAttribute('transform', 'translate(0 ' + (ar * 150).toFixed(1) + ')'); $('ar6').setAttribute('opacity', t > C[6] + 1.3 ? 0 : 1);
  var f = (t * 2) % 1;
  var A = $('ar7').children; for (var m = 0; m < A.length; m++) { var q = (f + m / 4) % 1; A[m].setAttribute('transform', 'translate(0 ' + (q * 90).toFixed(1) + ')'); A[m].setAttribute('opacity', (t > C[7] + 0.3 ? Math.sin(Math.PI * q) : 0).toFixed(2)); }
  var B = $('ar7b').children; for (var n = 0; n < B.length; n++) { var q2 = (f + n / 3) % 1; B[n].setAttribute('transform', 'translate(0 ' + (q2 * 100).toFixed(1) + ')'); B[n].setAttribute('opacity', (t > C[7] + 0.5 ? Math.sin(Math.PI * q2) * 0.8 : 0).toFixed(2)); }
  $('iso').setAttribute('transform', t > C[8] + 0.5 ? 'rotate(' + (Math.sin(t * 5) * 2).toFixed(1) + ' 540 1180)' : '');
};
"""
MODULE = r"""
<script type="module">
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.184.0/+esm";
import { RoomEnvironment } from "https://cdn.jsdelivr.net/npm/three@0.184.0/examples/jsm/environments/RoomEnvironment.js/+esm";
const host = window.__scene, ss = window.__ss;
const T = window.__T, S = window.__S, O = T.outro[0];
const C = [0, S[0], S[0] + 2.0, S[1], S[1] + 2.2, S[2], S[3], S[4], S[4] + 3.0, O];
const cv = document.getElementById('c3d');
const R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(1080, 1920, false); R.setClearColor(0x000000, 0);
R.toneMapping = THREE.ACESFilmicToneMapping; R.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
const pm = new THREE.PMREMGenerator(R); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
const cam = new THREE.PerspectiveCamera(34, 1080 / 1920, 0.1, 100);
const d1 = new THREE.DirectionalLight(0xffffff, 2.2); d1.position.set(3, 5, 4); scene.add(d1);
const d2 = new THREE.DirectionalLight(0x4fd8ff, 1.6); d2.position.set(-4, 2, -3); scene.add(d2);
const pts = [[0.09, 1.7], [0.3, 1.68], [0.44, 1.5], [0.5, 1.2], [0.5, -1.6], [0.42, -1.6], [0.42, 1.16], [0.36, 1.42], [0.27, 1.6], [0.09, 1.62], [0.09, 1.7]].map(p => new THREE.Vector2(p[0], p[1]));
const mat = new THREE.MeshPhysicalMaterial({ color: 0x2a74d6, roughness: 0.25, metalness: 0.0, clearcoat: 1, clearcoatRoughness: 0.15, side: THREE.DoubleSide, transparent: true, opacity: 1 });
const cap = new THREE.Group(); scene.add(cap);
const body = new THREE.Mesh(new THREE.LatheGeometry(pts, 72), mat); cap.add(body);
const clip = new THREE.Mesh(new THREE.BoxGeometry(0.1, 2.2, 0.3), new THREE.MeshPhysicalMaterial({ color: 0x2a74d6, roughness: 0.25, clearcoat: 1 })); clip.position.set(0.56, 0.5, 0); cap.add(clip);
const hole = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.03, 12, 48), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false }));
hole.rotation.x = Math.PI / 2; hole.position.y = 1.74; cap.add(hole);
const NP = 160, pos = new Float32Array(NP * 3), seed = [];
let s0 = 11; const rnd = () => (s0 = (s0 * 16807) % 2147483647) / 2147483647;
for (let i = 0; i < NP; i++) seed.push([rnd(), rnd() * 6.283, 0.05 + rnd() * 0.33, 0.7 + rnd() * 0.6]);
const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
const air = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xbff2ff, size: 0.07, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }));
cap.add(air);
const lerp = (a, b, k) => a + (b - a) * k;
host.render3d = function (t) {
  const vis = host.vis3d(t); if (vis <= 0.001) return;
  // pose de la tapa y cámara según el plano
  let rotY = t * 1.1, tiltX = 0.28, tiltZ = 0.1, cp = [0, 0.6, 9.2], lk = [0, 0.5, 0], op = 1;
  const z1 = ss(C[1] - 0.2, C[1] + 0.9, t);
  if (t >= C[1] && t < C[2]) { rotY = lerp(rotY, 0.5, z1); tiltX = lerp(0.28, 0.75, z1); cp = [lerp(0, 0.4, z1), lerp(0.6, 2.7, z1), lerp(9.2, 4.2, z1)]; lk = [0, lerp(0.5, 1.5, z1), 0]; }
  if (t >= C[3] && t < C[4]) { rotY = 0.7 + (t - C[3]) * 0.25; tiltX = 0; tiltZ = 0; cp = [1.5, 0.4, 8.0]; lk = [0, 0.2, 0]; op = 0.32; }
  if (t >= C[9]) { rotY = t * 0.8; cp = [0, 0.6, 10]; lk = [0, 0.4, 0]; }
  cap.rotation.set(tiltX, rotY, tiltZ); mat.opacity = op;
  cam.position.set(cp[0], cp[1], cp[2]); cam.lookAt(lk[0], lk[1], lk[2]);
  hole.material.opacity = 0.5 + 0.4 * Math.sin(t * 6);
  const on = t >= C[3] && t < C[4];
  for (let i = 0; i < NP; i++) {
    const s = seed[i], u = (s[0] + t * 0.35 * s[3]) % 1, y = -1.55 + u * 3.9;
    const f = y > 0.9 ? Math.max(0.12, 1 - (y - 0.9) / 0.85) : 1, r = s[2] * f;
    pos[i * 3] = Math.cos(s[1] + t * 0.8) * r; pos[i * 3 + 1] = y; pos[i * 3 + 2] = Math.sin(s[1] + t * 0.8) * r;
  }
  pg.attributes.position.needsUpdate = true; air.material.opacity = on ? 0.95 : 0;
  R.render(scene, cam);
};
host.ready();
</script>
"""
