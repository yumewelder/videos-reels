import math
HOOK_KEYS = ['luna', 'mitad', 'distancia']
ASK = '¿MÁS CERCA?'
BTN = ['MÁS CERCA', 'DONDE ESTÁ']
NUM = 5
SHARE = 'quien cree que la Luna es solo un adorno'
FIX = {}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[1], S[2], S[3], S[4], S[5], O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[0] + 1.6, 'point'], [S[1] + 1.2, S[2], 'wow'], [S[2], S[3], 'wow'],
            [S[3], S[4], 'think'], [S[4], S[5], 'happy'], [S[5], O, 'think'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, '384.000 km', '#ffd23f', '#0a0f1f', 62),
    pill(1, '192.000 km', '#ffd23f', '#0a0f1f', 62),
    pill(2, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(3, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(4, 'MAREAS ×8', '#4fd8ff', '#0a0f1f', 60),
    pill(5, 'EL MUNDO SIGUE EN PIE', '#3ddc84', '#0a0f1f', 44),
    pill(6, 'EL MES: 27 → 10 DÍAS', '#ffd23f', '#0a0f1f', 46)])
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
var MX = 735, MY = 1090, LAND = 1540, SEA0 = 1640, XQ = 610;

function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
pillT(0, C[1] + 0.3, C[2] - 0.1);
pillT(1, C[2] + 1.6, C[3] - 0.1);
pillT(2, C[3] + 0.3, C[4] - 0.1);
pillT(3, C[4] + 0.15, C[4] + 2.2);
pillT(4, C[4] + 2.3, C[5] - 0.1);
pillT(5, C[5] + 0.3, C[6] - 0.1);
pillT(6, C[6] + 0.3, C[7] - 0.1);
[1, 2, 3, 4, 5, 6, 7].forEach(function (i) { tl.fromTo('#flash', { opacity: i === 4 ? 0.85 : 0.4 }, { opacity: 0, duration: i === 4 ? 0.4 : 0.18, immediateRender: false }, C[i]); });
tl.to('#cj', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[7]);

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

function moonR(t) {
  if (t < C[2]) return 66 + 5 * Math.sin(t * 2.2);
  return lerp(70, 148, ss(C[2] + 0.4, C[2] + 2.3, t));
}
function moon(x, y, r, tint) {
  var g = cx.createRadialGradient(x, y, r * 0.9, x, y, r * 3.2); g.addColorStop(0, 'rgba(255,244,200,' + (0.4 + 0.1 * tint) + ')'); g.addColorStop(1, 'rgba(255,244,200,0)');
  cx.fillStyle = g; cx.beginPath(); cx.arc(x, y, r * 3.2, 0, 6.283); cx.fill();
  cx.beginPath(); cx.arc(x, y, r, 0, 6.283); cx.fillStyle = tint > 0 ? '#f6d2c4' : '#f4efdc'; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.fillStyle = 'rgba(150,140,120,0.45)';
  [[-0.35, -0.25, 0.22], [0.3, -0.4, 0.16], [0.25, 0.25, 0.26], [-0.3, 0.38, 0.14], [0.05, -0.02, 0.1], [-0.55, 0.05, 0.1]].forEach(function (c) { cx.beginPath(); cx.arc(x + c[0] * r, y + c[1] * r, c[2] * r, 0, 6.283); cx.fill(); });
}
function stars(t) {
  for (var i = 0; i < 70; i++) { var x = hs(i) * 1080, y = 20 + hs(i + 99) * 1150, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); cx.fillStyle = 'rgba(255,255,255,' + (0.3 + 0.5 * tw).toFixed(2) + ')'; cx.fillRect(x, y, 3, 3); }
}
function level(t) {
  if (t < C[4]) return 1;
  return lerp(1, 8, ss(C[4] + 0.3, C[5] + 0.6, t));
}
function seaY(t) { return SEA0 - 22 * level(t); }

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
function sea(t, ys, calm) {
  var g = cx.createLinearGradient(0, ys, 0, 1920); g.addColorStop(0, '#2a6fb0'); g.addColorStop(1, '#0d2a55');
  cx.fillStyle = g; cx.beginPath(); cx.moveTo(XQ - 40, 1920); cx.lineTo(XQ - 40, ys);
  for (var x = XQ - 40; x <= 1100; x += 20) cx.lineTo(x, ys + 6 * Math.sin(x * 0.025 + t * 2.2) + 4 * Math.sin(x * 0.06 - t * 3));
  cx.lineTo(1100, 1920); cx.closePath(); cx.fill();
  // reflejo de la Luna
  var mr = moonR(t);
  for (var i = 0; i < 16; i++) { var yy = ys + 18 + i * 22, ww = (mr * 0.9) * (1 - i / 22) * (0.6 + 0.4 * Math.sin(t * 3 + i)); if (yy > 1900) break; cx.fillStyle = 'rgba(255,244,200,' + (0.42 - i * 0.022).toFixed(2) + ')'; cx.fillRect(MX - ww, yy, ww * 2, 6); }
}
function drawGauge(t, ys) {
  var x = 985; cx.fillStyle = '#7a5a3c'; cx.fillRect(x - 10, 1360, 20, 560); cx.lineWidth = 4; cx.strokeStyle = '#0a0f1f'; cx.strokeRect(x - 10, 1360, 20, 560);
  for (var n = 1; n <= 8; n++) { var y = SEA0 - 22 * n; cx.fillStyle = n === 1 || n === 8 ? '#ffd23f' : '#fff'; cx.fillRect(x - 38, y - 2, 28, 5); }
  if (t >= C[4]) { cx.save(); cx.font = '900 38px "Archivo Black", sans-serif'; cx.textAlign = 'right'; cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.fillStyle = '#ffd23f';
    cx.strokeText('×1', x - 46, SEA0 - 22 + 12); cx.fillText('×1', x - 46, SEA0 - 22 + 12); var up = ss(C[4] + 1.5, C[5] + 0.4, t); if (up > 0.02) { cx.globalAlpha = up; cx.strokeText('×8', x - 46, SEA0 - 176 + 12); cx.fillText('×8', x - 46, SEA0 - 176 + 12); } cx.restore(); }
}
function viewers(t, sc) {
  [[250, 0], [330, 1], [405, 2]].forEach(function (p, i) {
    var up = (t > C[3] && t < C[4]) ? 0 : 0; var look = Math.sin(t * 2 + i) * 0.04;
    fig(p[0], LAND, sc, 0.05 + 0.05 * Math.sin(t * 2 + i), up, SHIRT[i * 2 % 6], SKIN[i], (t > C[3] && t < C[4]) ? 1 : 0, hs(i) + t * 0.3);
  });
}
function wave(t) {
  var u = cl((t - C[3]) / (C[4] - C[3]), 0, 1), hw = 1080 * ss(0, 0.65, u) + 40, y0 = SEA0 - hw, xf = lerp(1300, -260, ss(0.08, 0.95, u));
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
  var u = t - C[3];
  for (var i = 0; i < 6; i++) { var x = 440 - i * 70 - u * (170 + 30 * hs(i)); if (x < -80) continue; var b = Math.abs(Math.sin(u * 9 + i)); fig(x, LAND - 40 * b, 0.9, 0.3 * (1 - b), 0.7, SHIRT[i % 6], SKIN[i % 5], 1, hs(i) + u); }
}
function bigText(txt, x, y, size, col, sc, a) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.globalAlpha = a; cx.font = '900 ' + size + 'px "Archivo Black", Impact, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  cx.lineJoin = 'round'; cx.lineWidth = size * 0.16; cx.strokeStyle = 'rgba(5,8,18,0.92)'; cx.strokeText(txt, 0, 0); cx.fillStyle = col; cx.fillText(txt, 0, 0); cx.restore();
}
var CONT = [[[-0.62, -0.55], [-0.35, -0.7], [-0.12, -0.6], [-0.2, -0.35], [-0.3, -0.2], [-0.45, -0.05], [-0.55, -0.25], [-0.7, -0.35]],
  [[-0.4, 0.05], [-0.2, 0.1], [-0.12, 0.35], [-0.25, 0.65], [-0.35, 0.45], [-0.45, 0.2]],
  [[0.1, -0.1], [0.35, -0.15], [0.5, 0.05], [0.38, 0.4], [0.22, 0.55], [0.12, 0.3], [0.05, 0.05]]];
function orbits(t) {
  var tt = t - C[6], dur = C[7] - C[6], day = 27 * cl(tt / (dur - 0.3), 0, 1), cxc = 540, cyc = 1180;
  cx.fillStyle = '#060b1c'; cx.fillRect(0, 0, 1080, 1920); stars(t);
  var g = cx.createRadialGradient(cxc, cyc, 20, cxc, cyc, 140); g.addColorStop(0, 'rgba(79,216,255,0.5)'); g.addColorStop(1, 'rgba(79,216,255,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(cxc, cyc, 140, 0, 6.283); cx.fill();
  cx.setLineDash([14, 14]); cx.lineWidth = 4;
  cx.strokeStyle = 'rgba(190,200,220,0.5)'; cx.beginPath(); cx.arc(cxc, cyc, 340, 0, 6.283); cx.stroke();
  cx.strokeStyle = 'rgba(255,210,63,0.85)'; cx.beginPath(); cx.arc(cxc, cyc, 170, 0, 6.283); cx.stroke(); cx.setLineDash([]);
  cx.beginPath(); cx.arc(cxc, cyc, 72, 0, 6.283); cx.fillStyle = '#2f7fe0'; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.fillStyle = '#3ddc84'; CONT.forEach(function (p) { cx.beginPath(); p.forEach(function (q, j) { var X = cxc + q[0] * 72, Y = cyc + q[1] * 72; if (j) cx.lineTo(X, Y); else cx.moveTo(X, Y); }); cx.closePath(); cx.fill(); });
  var a1 = -1.2 + 6.283 * day / 27, a2 = -1.2 + 6.283 * day / 9.65;
  cx.beginPath(); cx.arc(cxc + Math.cos(a1) * 340, cyc + Math.sin(a1) * 340, 34, 0, 6.283); cx.fillStyle = 'rgba(190,196,210,0.85)'; cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.beginPath(); cx.arc(cxc + Math.cos(a2) * 170, cyc + Math.sin(a2) * 170, 46, 0, 6.283); cx.fillStyle = '#f4efdc'; cx.fill(); cx.stroke();
  bigText('ANTES: 27 DÍAS', 540, 800, 46, '#cfd6e8', 1, 1);
  bigText('AHORA: UNOS 10', 540, 1580, 52, '#ffd23f', 1, 1);
  bigText('DÍA ' + Math.floor(day + 0.001), 540, 1690, 62, '#ffffff', 1, 1);
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  if (t >= C[6] && t < C[7]) { orbits(t); return; }
  var zs = 1 + 0.05 * (t / END), pan = 10 * Math.sin(t * 0.5);
  cx.save(); cx.translate(540 + pan, 1100); cx.scale(zs, zs); cx.translate(-540, -1100);
  var imag = t >= C[3] && t < C[4], sh = imag ? 6 + 12 * ss(0, 1, (t - C[3]) / (C[4] - C[3])) : 0;
  if (sh) cx.translate(sh * Math.sin(t * 83), sh * 0.8 * Math.sin(t * 71 + 2));
  var sky = cx.createLinearGradient(0, 300, 0, 1500); sky.addColorStop(0, '#0a1030'); sky.addColorStop(0.6, '#2a2a66'); sky.addColorStop(1, '#6a5090'); cx.fillStyle = sky; cx.fillRect(-100, -100, 1300, 2100);
  stars(t);
  var mr = moonR(t), mx = MX, my = MY + (t >= C[2] ? 20 * ss(C[2], C[2] + 2.3, t) : 0);
  if (t >= C[2] && t < C[4]) { cx.setLineDash([12, 10]); cx.strokeStyle = 'rgba(255,255,255,0.7)'; cx.lineWidth = 4; cx.beginPath(); cx.arc(MX, MY, 70, 0, 6.283); cx.stroke(); cx.setLineDash([]); if (t < C[3]) bigText('ANTES', MX + 150, MY - 120, 36, '#ffffff', 1, ss(C[2] + 0.2, C[2] + 0.6, t)); }
  moon(mx, my, mr, imag ? 1 : 0);
  // mar, tierra
  var ys = imag ? SEA0 - 22 : seaY(t);
  sea(t, ys, 1);
  if (t >= C[4]) drawGauge(t, ys);
  cx.fillStyle = '#1b2336'; cx.fillRect(-40, LAND, XQ + 40, 480); cx.fillStyle = '#2b3550'; cx.fillRect(-40, LAND, XQ + 40, 16);
  cx.fillStyle = '#1b2336'; cx.fillRect(XQ - 30, LAND, 40, 480);
  town();
  if (!imag) viewers(t, 0.9);
  if (imag) { runners(t); var xf = wave(t); }
  // agua sobre la tierra cuando sube mucho
  if (!imag && ys < LAND) { cx.fillStyle = 'rgba(52,118,190,0.55)'; cx.fillRect(-40, ys + 6 * Math.sin(t * 2.2), 1200, 1920 - ys); }
  if (imag) { cx.fillStyle = 'rgba(255,59,78,' + (0.1 + 0.07 * Math.sin(t * 30)).toFixed(3) + ')'; cx.fillRect(-100, -100, 1300, 2100); }
  cx.restore();
};
"""
MODULE = ''
