import math
HOOK_KEYS = ['humanos','ciudad','juntáramos','juntaramos','sola']
ASK = '¿QUÉ HABRÍAS DICHO?'
BTN = ['NO CABEMOS','SOBRA SITIO']
NUM = 12
SHARE = 'quien cree que no cabemos todos'
FIX = {}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0] + S + [O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[1], 'point'], [S[1], S[2], 'wow'], [S[2], S[3], 'think'], [S[3], S[4], 'wow'], [S[4], S[5], 'point'], [S[5], O, 'happy'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'
HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, '<span id="cnt">0</span>', '#ffd23f', '#0a0f1f', 66),
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, '≈ 1.500 KM²', '#ffd23f', '#0a0f1f', 60),
    pill(4, 'EL RESTO, VACÍO', '#4fd8ff', '#0a0f1f', 52),
    pill(5, 'MENOS DEL 0,001 %', '#3ddc84', '#0a0f1f', 52)])
CSS = r"""
#cj { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 34px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; z-index:5; }
#share { font-size:40px !important; }
#yesno div { width:350px !important; font-size:44px !important; }
"""
JS = r"""
var $ = function (id) { return document.getElementById(id); };
var C = __CUTS__, END = T.duration;
var cv = $('cj'), cx = cv.getContext('2d');
function hs(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
function lerp(a, b, k) { return a + (b - a) * k; }
var SHIRT = ['#ff6a3d', '#4fd8ff', '#3ddc84', '#ffd23f', '#c06bff', '#ff5c8a', '#6c8cff', '#ffffff'];
var SKIN = ['#ffd9b3', '#e8b48a', '#c98f63', '#8a5a3a', '#f5c9a0'];
function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
[1, 2, 3, 4, 5, 6, 7].forEach(function (i) { tl.fromTo('#flash', { opacity: (i === 3 || i === 2) ? 0.75 : 0.4 }, { opacity: 0, duration: 0.2, immediateRender: false }, C[i]); });
tl.to('#cj', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[7]);
function check(t0, t) {
  var ck = ss(t0, t0 + 0.3, t); if (ck <= 0) return;
  cx.save(); cx.globalAlpha = ck; cx.translate(540, 1500); cx.scale(0.6 + 0.4 * ck, 0.6 + 0.4 * ck); cx.fillStyle = '#3ddc84'; cx.beginPath(); cx.arc(0, 0, 100, 0, 6.283); cx.fill(); cx.lineWidth = 12; cx.strokeStyle = '#fff'; cx.stroke();
  cx.lineWidth = 24; cx.lineCap = 'round'; cx.lineJoin = 'round'; cx.strokeStyle = '#0a0f1f'; cx.beginPath(); cx.moveTo(-44, 4); cx.lineTo(-12, 38); cx.lineTo(46, -34); cx.stroke(); cx.restore();
}
function bigText(txt, x, y, size, col, sc, a) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.globalAlpha = a; cx.font = '900 ' + size + 'px "Archivo Black", Impact, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  cx.lineJoin = 'round'; cx.lineWidth = size * 0.16; cx.strokeStyle = 'rgba(5,8,18,0.92)'; cx.strokeText(txt, 0, 0); cx.fillStyle = col; cx.fillText(txt, 0, 0); cx.restore();
}
// ---- figura de palitos (coordenadas locales, 190 de alto aprox.)
function fig(x, y, s, crouch, up, tuck, col, skin, mouth, ph) {
  cx.save(); cx.translate(x, y); cx.scale(s, s); cx.lineCap = 'round'; cx.lineJoin = 'round';
  var hip = -(72 - 30 * crouch), neck = hip - 58 + 6 * crouch, head = neck - 30, foot = -36 * tuck, sp = 16 + 10 * crouch + 6 * tuck;
  var a = up > 0 ? 18 + 150 * up : 14 + 10 * Math.sin(ph * 6.283);
  var sy = neck + 16, ex = Math.sin(a * 0.01745) * 50, ey = Math.cos(a * 0.01745) * 50;
  cx.beginPath();
  for (var sd = -1; sd <= 1; sd += 2) { cx.moveTo(sd * 6, hip); cx.lineTo(sd * (sp + 14 * crouch + 10 * tuck), (hip + foot) / 2 - 6 * crouch); cx.lineTo(sd * sp, foot); }
  cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 27; cx.stroke(); cx.strokeStyle = '#26324f'; cx.lineWidth = 15; cx.stroke();
  cx.beginPath(); cx.moveTo(0, hip); cx.lineTo(0, neck + 8);
  for (sd = -1; sd <= 1; sd += 2) { cx.moveTo(0, sy); cx.lineTo(sd * ex, sy + ey); }
  cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 27; cx.stroke(); cx.strokeStyle = col; cx.lineWidth = 15; cx.stroke();
  cx.beginPath(); cx.arc(0, head, 27, 0, 6.283); cx.fillStyle = skin; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.fillStyle = '#0a0f1f'; cx.beginPath(); cx.arc(-9, head - 3, 3.6, 0, 6.283); cx.arc(9, head - 3, 3.6, 0, 6.283); cx.fill();
  cx.beginPath();
  if (mouth) cx.arc(0, head + 10, 6 + 3 * mouth, 0, 6.283); else cx.arc(0, head + 6, 9, 0.15 * Math.PI, 0.85 * Math.PI);
  cx.lineWidth = 3.5; if (mouth) { cx.fillStyle = '#0a0f1f'; cx.fill(); } else cx.stroke();
  cx.restore();
}


pillT(0, C[1] + 0.25, C[2] - 0.1); pillT(1, C[2] + 0.2, C[3] - 0.1); pillT(2, C[3] + 0.2, C[4] - 0.1); pillT(3, C[4] + 0.3, C[5] - 0.1); pillT(4, C[5] + 0.3, C[6] - 0.1); pillT(5, C[6] + 0.3, C[7] - 0.1);
var CONT = [[[-0.62, -0.55], [-0.35, -0.7], [-0.12, -0.6], [-0.2, -0.35], [-0.3, -0.2], [-0.45, -0.05], [-0.55, -0.25], [-0.7, -0.35]],
  [[-0.4, 0.05], [-0.2, 0.1], [-0.12, 0.35], [-0.25, 0.65], [-0.35, 0.45], [-0.45, 0.2]],
  [[0.1, -0.1], [0.35, -0.15], [0.5, 0.05], [0.38, 0.4], [0.22, 0.55], [0.12, 0.3], [0.05, 0.05]],
  [[0.08, -0.5], [0.3, -0.55], [0.4, -0.35], [0.18, -0.28], [0.02, -0.3]],
  [[0.45, -0.55], [0.75, -0.4], [0.8, -0.1], [0.6, -0.12], [0.5, -0.3]]];

function mix(a, b, k) { return 'rgb(' + [0, 1, 2].map(function (j) { return Math.round(a[j] + (b[j] - a[j]) * k); }).join(',') + ')'; }
function crowd(t, Z) {
  for (var r = 9; r >= 0; r--) {
    var k = 1 / (1 + 0.3 * r), sc = Z * k, sy = 1000 + 300 * Z * k;
    for (var c = -14; c <= 14; c++) {
      var i = r * 61 + c + 40, sx = 540 + (c * 90 + (r % 2) * 45 + (hs(i) - 0.5) * 20) * sc;
      if (sx < -90 || sx > 1170 || sy < 500) continue;
      if (sc < 0.06) { cx.fillStyle = SHIRT[i & 7]; var w = Math.max(1.6, 36 * sc); cx.fillRect(sx - w / 2, sy - 150 * sc, w, 150 * sc + 1); continue; }
      fig(sx, sy + 5 * sc * Math.sin(t * 3 + hs(i) * 6), sc, 0.08, 0.1 + 0.1 * Math.sin(t * 2 + hs(i + 3) * 6), 0, SHIRT[i & 7], SKIN[(i >> 3) % 5], 0, hs(i + 9) + t * 0.3);
    }
  }
}
function globe(t, R, cy, dots, glow) {
  cx.beginPath(); cx.arc(540, cy, R * 1.07, 0, 6.283); cx.fillStyle = 'rgba(79,216,255,0.16)'; cx.fill();
  cx.beginPath(); cx.arc(540, cy, R, 0, 6.283); var g = cx.createRadialGradient(540 - R * 0.35, cy - R * 0.35, R * 0.1, 540, cy, R); g.addColorStop(0, '#3096f0'); g.addColorStop(1, '#103c96'); cx.fillStyle = g; cx.fill();
  cx.lineWidth = 8; cx.strokeStyle = 'rgba(160,230,255,0.6)'; cx.stroke();
  cx.save(); cx.beginPath(); cx.arc(540, cy, R, 0, 6.283); cx.clip(); cx.fillStyle = '#3ddc84';
  CONT.forEach(function (p) { cx.beginPath(); p.forEach(function (q, j) { var X = 540 + q[0] * R, Y = cy + q[1] * R; if (j) cx.lineTo(X, Y); else cx.moveTo(X, Y); }); cx.closePath(); cx.fill(); });
  if (dots > 0) { for (var i = 0; i < dots; i++) { var an = hs(i) * 6.283, rr = Math.sqrt(hs(i + 7)) * R * 0.97; cx.fillStyle = SHIRT[i & 7]; cx.fillRect(540 + Math.cos(an) * rr - 3, cy + Math.sin(an) * rr - 3, 6, 6); } }
  cx.restore();
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  if (t < C[2]) {
    var Z = lerp(1.7, 0.55, ss(0, C[2] - 0.2, t));
    var g = cx.createLinearGradient(0, 400, 0, 1700); g.addColorStop(0, '#2f7fd8'); g.addColorStop(1, '#c4eaff'); cx.fillStyle = g; cx.fillRect(0, 0, 1080, 1920);
    cx.fillStyle = '#6b6f80'; cx.fillRect(0, 1000 + 300 * Z / 1.3, 1080, 920);
    crowd(t, Z);
    var el = $('cnt'); if (el) el.textContent = String(Math.round(8000000000 * ss(C[1] + 0.35, C[2] - 0.7, t))).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  } else if (t < C[3]) {
    cx.fillStyle = '#08102a'; cx.fillRect(0, 0, 1080, 1920);
    for (var s = 0; s < 70; s++) { cx.fillStyle = 'rgba(255,255,255,0.6)'; cx.fillRect(hs(s) * 1080, 600 + hs(s + 9) * 1200, 3, 3); }
    var f = ss(C[2], C[3] - 0.4, t);
    globe(t, 430, 1180, Math.floor(2600 * f), 0);
    cx.fillStyle = 'rgba(255,59,78,' + (0.1 + 0.06 * Math.sin(t * 20)).toFixed(3) + ')'; cx.fillRect(0, 0, 1080, 1920);
  } else if (t < C[4]) {
    cx.fillStyle = '#08102a'; cx.fillRect(0, 0, 1080, 1920);
    for (var s2 = 0; s2 < 70; s2++) { cx.fillStyle = 'rgba(255,255,255,0.6)'; cx.fillRect(hs(s2) * 1080, 600 + hs(s2 + 9) * 1200, 3, 3); }
    var u = ss(C[3] + 1.2, C[4] - 0.2, t), z = Math.exp(Math.log(1) + Math.log(14) * u);
    var DX = 540 + (-0.3) * 430, DY = 1180 + (-0.2) * 430;
    cx.save(); cx.translate(540, 1180); cx.scale(z, z); cx.translate(-DX * 0 - 540 + (540 - DX) * (1 - 1 / z) * 0 , -1180);
    cx.translate(0, 0); cx.restore();
    cx.save(); cx.translate(540, 1180); cx.scale(z, z); cx.translate(-(DX), -(DY)); cx.translate(0, 0);
    // dibujar globo en coordenadas con el punto de interés centrado
    cx.translate(DX - 540, DY - 1180); globe(t, 430, 1180, 0, 0); cx.restore();
    // punto rojo palpitante en el centro de la pantalla
    var pr = (7 + 3 * Math.sin(t * 8)) * (1 + 1.4 * u);
    cx.beginPath(); cx.arc(540, 1180, pr, 0, 6.283); cx.fillStyle = '#ff3b4e'; cx.fill(); cx.lineWidth = 4; cx.strokeStyle = '#fff'; cx.stroke();
    cx.beginPath(); cx.arc(540, 1180, pr * 2.6, 0, 6.283); cx.strokeStyle = 'rgba(255,255,255,0.7)'; cx.lineWidth = 3; cx.stroke();
    bigText('AQUÍ ESTAMOS TODOS', 540, 1700 , 50, '#fff', 1, ss(C[3] + 1.0, C[3] + 1.4, t));
  } else if (t < C[5]) {
    var uu = ss(0, 0.3, (t - C[4]) / (C[5] - C[4]));
    cx.fillStyle = '#0d1630'; cx.fillRect(0, 0, 1080, 1920);
    var side = 640, x0 = 540 - side / 2, y0 = 900;
    for (var gx = 0; gx < 64; gx++) for (var gy = 0; gy < 64; gy++) { var ii = gx * 64 + gy; if (hs(ii) > uu) continue; cx.fillStyle = SHIRT[ii & 7]; cx.fillRect(x0 + gx * 10 + 1, y0 + gy * 10 + 1, 7, 7); }
    cx.lineWidth = 8; cx.strokeStyle = '#ffd23f'; cx.strokeRect(x0 - 4, y0 - 4, side + 8, side + 8);
    cx.lineWidth = 6; cx.beginPath(); cx.moveTo(x0, y0 - 40); cx.lineTo(x0 + side, y0 - 40); cx.moveTo(x0 - 40, y0); cx.lineTo(x0 - 40, y0 + side); cx.stroke();
    bigText('≈ 38 KM', 540, y0 - 90, 44, '#ffd23f', 1, 1); bigText('38 KM', x0 - 100, y0 + side / 2, 36, '#ffd23f', 1, 1);
    bigText('LOS ÁNGELES', 540, y0 + side + 90, 56, '#fff', 1, 1);
  } else if (t < C[6]) {
    var w = (t - C[5]) / (C[6] - C[5]);
    cx.fillStyle = '#0d1630'; cx.fillRect(0, 0, 1080, 1920);
    var gs = 860, gx0 = 110, gy0 = 800; cx.fillStyle = '#1f6b57'; cx.fillRect(gx0, gy0, gs, gs);
    cx.strokeStyle = 'rgba(255,255,255,0.12)'; cx.lineWidth = 2; cx.beginPath(); for (var q = 1; q < 30; q++) { cx.moveTo(gx0 + q * gs / 30, gy0); cx.lineTo(gx0 + q * gs / 30, gy0 + gs); cx.moveTo(gx0, gy0 + q * gs / 30); cx.lineTo(gx0 + gs, gy0 + q * gs / 30); } cx.stroke();
    bigText('TODA LA TIERRA FIRME', 540, 750, 46, '#fff', 1, 1);
    var mk = ss(0.15, 0.4, w), px2 = gx0 + 250, py2 = gy0 + 330;
    cx.fillStyle = '#ff3b4e'; cx.fillRect(px2 - 8 * mk, py2 - 8 * mk, 16 * mk, 16 * mk); cx.lineWidth = 3; cx.strokeStyle = '#fff'; cx.strokeRect(px2 - 8 * mk, py2 - 8 * mk, 16 * mk, 16 * mk);
    cx.strokeStyle = '#ffd23f'; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(px2 + 20, py2 - 20); cx.lineTo(px2 + 200, py2 - 160); cx.stroke();
    bigText('AQUÍ ESTAMOS TODOS', px2 + 300, py2 - 190, 40, '#ffd23f', 1, mk);
    bigText('1 DE CADA 100.000', 540, 1730, 52, '#fff', 1, ss(0.45, 0.7, w));
  } else {
    var d = t - C[6]; cx.fillStyle = '#0d1630'; cx.fillRect(0, 0, 1080, 1920);
    bigText('< 0,001 %', 540, 1000, 170, '#3ddc84', 1 + 0.2 * Math.max(0, 1 - d * 3), 1);
    bigText('DE LA TIERRA FIRME', 540, 1180, 60, '#fff', 1, 1);
    check(C[6] + 1.2, t);
    if (t >= C[7] - 0.05) { cx.fillStyle = 'rgba(13,22,48,0.8)'; cx.fillRect(0, 0, 1080, 1920); }
  }
};
"""
MODULE = ''
