import math
HOOK_KEYS = ['mar', 'humanos', 'metiéramos', 'metieramos']
ASK = '¿TE METERÍAS?'
BTN = ['ME METO', 'NO, GRACIAS']
NUM = 8
SHARE = 'quien cree que el mar se desbordaría'
FIX = {}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[1], S[2], S[3], S[4], O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[1], 'wow'], [S[1], S[2], 'wow'], [S[2], S[3], 'happy'],
            [S[3], S[4], 'point'], [S[4], O, 'think'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, '8.000 MILLONES', '#ffd23f', '#0a0f1f', 58),
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, 'CUBO DE 770 m', '#ffd23f', '#0a0f1f', 60),
    pill(4, 'UN PUNTO EN EL OCÉANO', '#4fd8ff', '#0a0f1f', 46),
    pill(5, 'MENOS QUE UN PELO', '#3ddc84', '#0a0f1f', 54)])
CSS = r"""
#cj { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 34px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; z-index:5; }
#share { font-size:40px !important; }
#yesno div { width:350px !important; font-size:40px !important; }
"""
JS = r"""
var $ = function (id) { return document.getElementById(id); };
var C = __CUTS__, END = T.duration;
var cv = $('cj'), cx = cv.getContext('2d');
function hs(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
function lerp(a, b, k) { return a + (b - a) * k; }
function mixc(a, b, k) { return 'rgb(' + Math.round(lerp(a[0], b[0], k)) + ',' + Math.round(lerp(a[1], b[1], k)) + ',' + Math.round(lerp(a[2], b[2], k)) + ')'; }
var LAND = 1540, SEA0 = 1640, XQ = 610, SY = 1590;

function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
pillT(0, C[1] + 0.3, C[2] - 0.1);
pillT(1, C[2] + 0.3, C[3] - 0.1);
pillT(2, C[3] + 0.15, C[3] + 1.7);
pillT(3, C[3] + 1.8, C[4] - 0.1);
pillT(4, C[4] + 0.3, C[5] - 0.1);
pillT(5, C[5] + 0.3, C[6] - 0.1);
[1, 2, 3, 4, 5, 6].forEach(function (i) { tl.fromTo('#flash', { opacity: i === 3 ? 0.85 : 0.4 }, { opacity: 0, duration: i === 3 ? 0.4 : 0.18, immediateRender: false }, C[i]); });
tl.to('#cj', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[6]);

function fig(x, y, s, crouch, up, col, skin, mouth, ph) {
  cx.save(); cx.translate(x, y); cx.scale(s, s); cx.lineCap = 'round'; cx.lineJoin = 'round';
  var hip = -(72 - 30 * crouch), neck = hip - 58 + 6 * crouch, head = neck - 30, sp = 16 + 10 * crouch;
  var a = up > 0 ? 18 + 150 * up : 14 + 10 * Math.sin(ph * 6.283);
  var sy = neck + 16, ex = Math.sin(a * 0.01745) * 50, ey = Math.cos(a * 0.01745) * 50;
  cx.beginPath();
  for (var sd = -1; sd <= 1; sd += 2) { cx.moveTo(sd * 6, hip); cx.lineTo(sd * (sp + 14 * crouch), (hip) / 2 - 6 * crouch); cx.lineTo(sd * sp, 0); }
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
var SHIRT = ['#ff6a3d', '#4fd8ff', '#3ddc84', '#ffd23f', '#c06bff', '#ff5c8a'];
var SKIN = ['#ffd9b3', '#e8b48a', '#c98f63', '#8a5a3a', '#f5c9a0'];

function bigText(txt, x, y, size, col, sc, a) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.globalAlpha = a; cx.font = '900 ' + size + 'px "Archivo Black", Impact, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  cx.lineJoin = 'round'; cx.lineWidth = size * 0.16; cx.strokeStyle = 'rgba(5,8,18,0.92)'; cx.strokeText(txt, 0, 0); cx.fillStyle = col; cx.fillText(txt, 0, 0); cx.restore();
}

function houseN(x, w, h, col, lit) {
  cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.lineJoin = 'round';
  cx.fillStyle = col; cx.fillRect(x - w / 2, LAND - h, w, h); cx.strokeRect(x - w / 2, LAND - h, w, h);
  cx.fillStyle = '#3b2c4a'; cx.beginPath(); cx.moveTo(x - w / 2 - 12, LAND - h); cx.lineTo(x, LAND - h - w * 0.36); cx.lineTo(x + w / 2 + 12, LAND - h); cx.closePath(); cx.fill(); cx.stroke();
  var ny = Math.max(1, Math.floor(h / 110));
  for (var r = 0; r < ny; r++) for (var c = 0; c < 2; c++) { cx.fillStyle = hs(x + r * 3 + c) > 0.3 ? '#ffd86b' : '#3a4a6e'; cx.fillRect(x - w / 2 + 20 + c * (w - 76), LAND - h + 26 + r * 100, 36, 48); }
}
function town() {
  var xs = [60, 190, 330, 470], hh = [240, 330, 270, 210], ww = [120, 130, 120, 110], cols = ['#5a4b6e', '#6c5a7e', '#52607f', '#6a5a70'];
  for (var i = 0; i < 4; i++) houseN(xs[i], ww[i], hh[i], cols[i], 1);
}

function wave(t) {
  var u = cl((t - C[2]) / (C[3] - C[2]), 0, 1), hw = 1080 * ss(0, 0.65, u) + 40, y0 = SEA0 - hw, xf = lerp(1300, -260, ss(0.08, 0.95, u));
  var wob = 8 * Math.sin(t * 9);
  cx.save();
  var g = cx.createLinearGradient(0, y0, 0, 1920); g.addColorStop(0, '#5fb6ff'); g.addColorStop(0.35, '#2a7fd0'); g.addColorStop(1, '#0b2b66');
  cx.fillStyle = g; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 8; cx.lineJoin = 'round';
  cx.beginPath(); cx.moveTo(1400, 1920); cx.lineTo(xf, 1920); cx.lineTo(xf - 20, y0 + 340);
  cx.bezierCurveTo(xf - 30, y0 + 140, xf - 90, y0 + 10, xf - 230, y0 + 20 + wob);
  cx.bezierCurveTo(xf - 110, y0 + 60, xf - 70, y0 + 120, xf + 10, y0 + 200);
  cx.lineTo(1400, y0 + 130); cx.closePath(); cx.fill(); cx.stroke();
  cx.strokeStyle = 'rgba(255,255,255,0.9)'; cx.lineWidth = 12; cx.beginPath(); cx.moveTo(xf - 230, y0 + 20 + wob); cx.bezierCurveTo(xf - 90, y0 + 10, xf - 30, y0 + 140, xf - 20, y0 + 340); cx.stroke();
  for (var i = 0; i < 18; i++) { var fx = xf - 200 + hs(i) * 330, fy = y0 + 10 + hs(i + 9) * 260; cx.fillStyle = 'rgba(255,255,255,' + (0.5 * hs(i + 2)).toFixed(2) + ')'; cx.beginPath(); cx.arc(fx + 14 * Math.sin(t * 8 + i), fy, 6 + 10 * hs(i + 4), 0, 6.283); cx.fill(); }
  cx.restore();
  return xf;
}
function runners(t) {
  var u = t - C[2];
  for (var i = 0; i < 6; i++) { var x = 440 - i * 70 - u * (170 + 30 * hs(i)); if (x < -80) continue; var b = Math.abs(Math.sin(u * 9 + i)); fig(x, LAND - 40 * b, 0.9, 0.3 * (1 - b), 0.7, SHIRT[i % 6], SKIN[i % 5], 1, hs(i) + u); }
}


function sky() {
  var g = cx.createLinearGradient(0, 300, 0, 1500); g.addColorStop(0, '#3a8fe0'); g.addColorStop(1, '#bfe6ff'); cx.fillStyle = g; cx.fillRect(-100, -100, 1300, 1800);
  cx.fillStyle = '#fff5c2'; cx.beginPath(); cx.arc(880, 900, 70, 0, 6.283); cx.fill();
}
function sand() {
  cx.fillStyle = '#d9b36c'; cx.fillRect(-40, LAND, XQ + 40, 480); cx.fillStyle = '#c79d55'; cx.fillRect(-40, LAND, XQ + 40, 14); cx.fillRect(XQ - 30, LAND, 40, 480);
}
function sea(t, a) {
  var g = cx.createLinearGradient(0, SY, 0, 1920); g.addColorStop(0, 'rgba(47,155,232,' + a + ')'); g.addColorStop(1, 'rgba(13,59,122,' + a + ')');
  cx.fillStyle = g; cx.beginPath(); cx.moveTo(XQ - 40, 1920); cx.lineTo(XQ - 40, SY);
  for (var x = XQ - 40; x <= 1100; x += 20) cx.lineTo(x, SY + 6 * Math.sin(x * 0.025 + t * 2.2) + 4 * Math.sin(x * 0.06 - t * 3));
  cx.lineTo(1100, 1920); cx.closePath(); cx.fill();
}
var NP = 34, PX = [], PR = [], PS = [], PV = [], PT = [];
for (var q = 0; q < NP; q++) { PX[q] = 30 + hs(q) * 380; PR[q] = q % 3; PS[q] = 0.62 + 0.05 * (q % 3); PV[q] = 280 + 110 * hs(q + 5); PT[q] = C[1] + 0.15 + hs(q + 7) * 1.7; }
function crowd(t) {
  for (var r = 0; r < 3; r++) for (var i = 0; i < NP; i++) {
    if (PR[i] !== r) continue;
    var u = t - PT[i], x = PX[i], dep = 0, bob = 0, up = 0, mouth = 0, y = LAND + r * 20;
    if (u > 0) { x = PX[i] + PV[i] * u; bob = Math.abs(Math.sin(u * 9 + i)) * 34; up = 0.8; mouth = 1; if (x > XQ) dep = (x - XQ) * 0.6; }
    if (dep > 110) continue;
    fig(x, y - bob + dep, PS[i], u > 0 ? 0.2 : 0.05 + 0.05 * Math.sin(t * 2 + i), up, SHIRT[i % 6], SKIN[i % 5], mouth, hs(i) + t * 0.3);
  }
}
function splashes(t) {
  for (var i = 0; i < NP; i++) {
    var tc = PT[i] + (XQ - PX[i]) / PV[i];
    if (t > tc && t < tc + 0.7) {
      var p = (t - tc) / 0.7;
      for (var k = 0; k < 5; k++) { var x = XQ + 20 + (k - 2) * 14 + 60 * p * hs(i + k), y = SY - 140 * Math.sin(Math.PI * p) * (0.5 + hs(k + i)); cx.fillStyle = 'rgba(255,255,255,' + (1 - p).toFixed(2) + ')'; cx.beginPath(); cx.arc(x, y, 6, 0, 6.283); cx.fill(); }
    }
  }
}
function clouds(t) {
  cx.fillStyle = 'rgba(255,255,255,0.8)';
  [[200, 820, 1], [700, 760, 1.3], [450, 1000, 0.8]].forEach(function (c, i) {
    var x = c[0] + 20 * Math.sin(t * 0.4 + i) , y = c[1];
    cx.beginPath(); cx.ellipse(x, y, 90 * c[2], 34 * c[2], 0, 0, 6.283); cx.ellipse(x + 70 * c[2], y + 8, 70 * c[2], 28 * c[2], 0, 0, 6.283); cx.ellipse(x - 70 * c[2], y + 10, 60 * c[2], 26 * c[2], 0, 0, 6.283); cx.fill();
  });
}
function beach(t) {
  var zs = 1 + 0.05 * (t / END), pan = 10 * Math.sin(t * 0.5);
  cx.save(); cx.translate(540 + pan, 1100); cx.scale(zs, zs); cx.translate(-540, -1100);
  var imag = t >= C[2] && t < C[3], sh = imag ? 6 + 12 * ss(0, 1, (t - C[2]) / (C[3] - C[2])) : 0;
  if (sh) cx.translate(sh * Math.sin(t * 83), sh * 0.8 * Math.sin(t * 71 + 2));
  sky(); clouds(t); sand();
  if (!imag) { crowd(t); sea(t, 0.82); splashes(t); }
  else {
    sea(t, 1); town(); runners(t); wave(t);
    cx.fillStyle = 'rgba(255,59,78,' + (0.1 + 0.07 * Math.sin(t * 30)).toFixed(3) + ')'; cx.fillRect(-100, -100, 1300, 2100);
  }
  cx.restore();
}
function cube(x, y, s, cF, cT, cR, dots, k, a) {
  var d = s * 0.42, e = s * 0.3;
  cx.save(); cx.globalAlpha = a; cx.lineJoin = 'round'; cx.lineWidth = Math.max(2, 6 * k); cx.strokeStyle = '#0a0f1f';
  cx.fillStyle = cF; cx.fillRect(x, y - s, s, s); cx.strokeRect(x, y - s, s, s);
  cx.fillStyle = cT; cx.beginPath(); cx.moveTo(x, y - s); cx.lineTo(x + d, y - s - e); cx.lineTo(x + s + d, y - s - e); cx.lineTo(x + s, y - s); cx.closePath(); cx.fill(); cx.stroke();
  cx.fillStyle = cR; cx.beginPath(); cx.moveTo(x + s, y - s); cx.lineTo(x + s + d, y - s - e); cx.lineTo(x + s + d, y - e); cx.lineTo(x + s, y); cx.closePath(); cx.fill(); cx.stroke();
  if (dots) {
    for (var i = 0; i < 240; i++) { cx.fillStyle = SHIRT[i % 6]; cx.beginPath(); cx.arc(x + 8 * k + hs(i) * (s - 16 * k), y - s + 8 * k + hs(i + 50) * (s - 16 * k), Math.max(0.8, 3.4 * k), 0, 6.283); cx.fill(); }
    for (var j = 0; j < 90; j++) { cx.fillStyle = SHIRT[(j + 3) % 6]; var px = x + s + 6 * k + hs(j + 300) * (d - 12 * k), py = y - s - hs(j + 300) * e + 8 * k + hs(j + 400) * (s - 16 * k); cx.beginPath(); cx.arc(px, py, Math.max(0.8, 3 * k), 0, 6.283); cx.fill(); }
  }
  cx.restore();
}
function burj(bx, by, k, a) {
  var P = [[-38, 0], [38, 0], [30, -150], [22, -260], [14, -350], [8, -420], [3, -462], [-3, -462], [-8, -420], [-14, -350], [-22, -260], [-30, -150]];
  cx.save(); cx.globalAlpha = a; cx.setLineDash([14, 10]); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.fillStyle = 'rgba(255,255,255,0.35)';
  cx.beginPath(); P.forEach(function (p, i) { var X = bx + p[0] * k, Y = by + p[1] * k; if (i) cx.lineTo(X, Y); else cx.moveTo(X, Y); }); cx.closePath(); cx.fill(); cx.stroke(); cx.setLineDash([]); cx.restore();
}
var BLOB = [[-0.45, -0.2, 0.22], [0.45, 0.05, 0.26], [-0.05, 0.5, 0.2]];
function realScene(t) {
  var e = t < C[4] ? 0 : ss(C[4], C[4] + 2.6, t), g = ss(C[3], C[3] + 0.7, t);
  var top = lerp(1500, 790, e), R = lerp(1500, 360, e), cyp = top + R;
  cx.fillStyle = mixc([58, 143, 224], [6, 11, 28], ss(0, 0.8, e)); cx.fillRect(-100, -100, 1300, 2100);
  if (e < 0.9) { var sk = cx.createLinearGradient(0, 300, 0, 1500); sk.addColorStop(0, 'rgba(58,143,224,' + (1 - e).toFixed(2) + ')'); sk.addColorStop(1, 'rgba(191,230,255,' + (1 - e).toFixed(2) + ')'); cx.fillStyle = sk; cx.fillRect(-100, -100, 1300, 1700); }
  if (e > 0.1) { for (var i = 0; i < 60; i++) { cx.fillStyle = 'rgba(255,255,255,' + (0.8 * e * (0.4 + 0.5 * Math.sin(t * 2 + i))).toFixed(2) + ')'; cx.beginPath(); cx.arc(hs(i) * 1080, 200 + hs(i + 60) * 1100, 2.2, 0, 6.283); cx.fill(); } }
  var pg = cx.createRadialGradient(540, cyp - R * 0.5, R * 0.1, 540, cyp, R); pg.addColorStop(0, '#47b0f5'); pg.addColorStop(1, '#0d4a96');
  cx.fillStyle = pg; cx.beginPath(); cx.arc(540, cyp, R, 0, 6.283); cx.fill(); cx.lineWidth = Math.min(8, 8 * e * 3); cx.strokeStyle = '#0a0f1f'; cx.stroke();
  if (e > 0.4) { cx.fillStyle = 'rgba(61,220,132,' + ss(0.4, 0.9, e).toFixed(2) + ')'; BLOB.forEach(function (b) { cx.beginPath(); cx.arc(540 + b[0] * R, cyp + b[1] * R, b[2] * R, 0, 6.283); cx.fill(); }); }
  var ee = Math.pow(e, 0.6), s = t < C[4] ? 420 * g : lerp(420, 3, ee);
  var k = s / 420, x0 = 540 - 0.71 * s;
  if (e < 0.25) {
    burj(150, top, 1, g * (1 - ss(0, 0.25, e)));
    var la = g * (1 - ss(0, 0.25, e));
    bigText('BURJ KHALIFA', 150, top + 55, 30, '#ffffff', 1, la); bigText('828 m', 150, top + 92, 34, '#ffd23f', 1, la);
  }
  if (s > 3.5) { cube(x0, top, s, '#c9d4e8', '#e9f0fb', '#8e9ab8', true, k, 1); }
  else { cx.fillStyle = '#e9f0fb'; cx.fillRect(540 - 1.5, top - 3, 3, 3); }
  if (e < 0.3) bigText('770 m', x0 + s / 2, top - s / 2, 84, '#ffd23f', 1, g * (1 - ss(0, 0.3, e)));
  if (e > 0.75) {
    var rp = ss(0.75, 1, e), pul = 1 + 0.08 * Math.sin(t * 6);
    cx.lineWidth = 7; cx.strokeStyle = 'rgba(255,210,63,' + rp.toFixed(2) + ')'; cx.beginPath(); cx.arc(540, top - 2, 26 * pul, 0, 6.283); cx.stroke();
    bigText('TODA LA HUMANIDAD', 540, cyp + R + 70, 44, '#ffd23f', 1, rp);
  }
}
function hairScene(t) {
  var u = Math.max(0, t - C[5]);
  var g = cx.createLinearGradient(0, 600, 0, 1800); g.addColorStop(0, '#0a1030'); g.addColorStop(1, '#1b2a5a'); cx.fillStyle = g; cx.fillRect(-100, -100, 1300, 2100);
  var wA = ss(0.1, 1.0, u), w = 800 * wA;
  bigText('UN PELO', 540, 760, 66, '#ffffff', 1, ss(0, 0.4, u));
  if (w > 2) {
    var hg = cx.createLinearGradient(0, 820, 0, 960); hg.addColorStop(0, '#9a6a3c'); hg.addColorStop(0.5, '#6e4524'); hg.addColorStop(1, '#4a2c14');
    cx.fillStyle = hg; cx.fillRect(140, 820, w, 140); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.strokeRect(140, 820, w, 140);
    cx.strokeStyle = 'rgba(255,220,170,0.35)'; cx.lineWidth = 3; for (var i = 0; i < 4; i++) { cx.beginPath(); cx.moveTo(150, 850 + i * 30); cx.lineTo(130 + w, 850 + i * 30); cx.stroke(); }
  }
  bigText('≈ 0,07 mm', 540, 1030, 56, '#ffd23f', 1, ss(0.9, 1.4, u));
  var a2 = ss(1.6, 2.1, u);
  if (a2 > 0.01) {
    cx.save(); cx.globalAlpha = a2; cx.shadowColor = '#ff8a1e'; cx.shadowBlur = 28; cx.fillStyle = '#ff8a1e'; cx.fillRect(140, 1269, 800, 3); cx.restore();
    cx.save(); cx.globalAlpha = a2; cx.strokeStyle = '#ff8a1e'; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(540, 1360); cx.lineTo(540, 1296); cx.moveTo(522, 1314); cx.lineTo(540, 1294); cx.lineTo(558, 1314); cx.stroke(); cx.restore();
    bigText('SUBIDA DEL MAR', 540, 1190, 52, '#4fd8ff', 1, a2);
    bigText('≈ 0,001 mm', 540, 1430, 70, '#ffd23f', 1, a2);
  }
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  if (t >= C[5]) { hairScene(t); return; }
  if (t >= C[3]) { realScene(t); return; }
  beach(t);
};
"""
MODULE = ''
