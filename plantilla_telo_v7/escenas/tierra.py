import math
HOOK_KEYS = ['tierra', 'girar', 'golpe']
ASK = '¿DÓNDE TE METES?'
BTN = ['BÚNKER', 'MONTAÑA']
NUM = 6
SHARE = 'quien cree que la Tierra gira despacio'
FIX = {'1': '1.670', '.670': ''}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[1], S[2], S[3], S[4], S[5], O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[0] + 1.8, 'point'], [S[1], S[2], 'wow'], [S[2], S[3], 'nope'],
            [S[3], S[4], 'nope'], [S[4], S[5], 'wow'], [S[5], O, 'think'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, '1.670 km/h', '#ffd23f', '#0a0f1f', 62),
    pill(1, '¡STOP!', '#ff3b4e', '#fff', 62),
    pill(2, 'EL AIRE SIGUE', '#4fd8ff', '#0a0f1f', 50),
    pill(3, 'MÁS QUE UN HURACÁN', '#ff6a3d', '#0a0f1f', 46),
    pill(4, 'EL MAR SIGUE', '#4fd8ff', '#0a0f1f', 50),
    pill(5, 'UN DÍA = UN AÑO', '#ffd23f', '#0a0f1f', 52)])
CSS = r"""
#cj { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 34px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; z-index:5; }
#share { font-size:40px !important; }
#yesno div { width:350px !important; font-size:42px !important; }
"""
JS = r"""
var $ = function (id) { return document.getElementById(id); };
var C = __CUTS__, END = T.duration;
var cv = $('cj'), cx = cv.getContext('2d');
function hs(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
function lerp(a, b, k) { return a + (b - a) * k; }
function pw(x, p) { return x > 0 ? Math.pow(x, p) : 0; }
function wt(re, after) {
  for (var i = 0; i < T.words.length; i++) { var w = T.words[i]; if (w[1] >= after - 0.05 && re.test(w[0].toLowerCase().replace(/[^a-z0-9áéíóúñ]/g, ''))) return w[1]; }
  return null;
}
var J = wt(/^frena$/, C[2]); if (J === null) J = C[2] + 1.0;
var D0 = C[3] - 0.15, GY = 1450;

function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
pillT(0, C[1] + 0.3, C[2] - 0.1);
pillT(1, J + 0.1, C[3] - 0.05);
pillT(2, C[3] + 0.3, C[4] - 0.1);
pillT(3, C[4] + 0.3, C[5] - 0.1);
pillT(4, C[5] + 0.15, C[6] - 0.1);
pillT(5, C[6] + 0.4, C[7] - 0.1);
[1, 2, 3, 4, 5, 6, 7].forEach(function (i) { tl.fromTo('#flash', { opacity: i === 5 ? 0.8 : 0.4 }, { opacity: 0, duration: i === 5 ? 0.4 : 0.18, immediateRender: false }, C[i]); });
tl.fromTo('#flash', { opacity: 0.9 }, { opacity: 0, duration: 0.35, immediateRender: false }, J);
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
function bigText(txt, x, y, size, col, sc, a) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.globalAlpha = a; cx.font = '900 ' + size + 'px "Archivo Black", Impact, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  cx.lineJoin = 'round'; cx.lineWidth = size * 0.16; cx.strokeStyle = 'rgba(5,8,18,0.92)'; cx.strokeText(txt, 0, 0); cx.fillStyle = col; cx.fillText(txt, 0, 0); cx.restore();
}

function stars(t, a) {
  for (var i = 0; i < 80; i++) { var x = hs(i) * 1080, y = 20 + hs(i + 99) * 1800, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); cx.fillStyle = 'rgba(255,255,255,' + (a * (0.3 + 0.5 * tw)).toFixed(2) + ')'; cx.fillRect(x, y, 3, 3); }
}
// ---------- planeta que gira
var BL = [[0.2, 0.55, 0.5, 0.26], [0.45, 0.35, 0.34, 0.22], [-0.7, 0.45, 0.5, 0.3], [-0.5, -0.4, 0.3, 0.34], [0.5, -0.25, 0.34, 0.3], [1.6, 0.6, 0.6, 0.25], [2.2, 0.2, 0.4, 0.3], [2.6, -0.45, 0.4, 0.2], [-2.2, 0.3, 0.45, 0.3], [-1.6, -0.1, 0.3, 0.25], [3.0, 0.5, 0.35, 0.2]];
function globe(x, y, R, rot, lit) {
  var g = cx.createRadialGradient(x, y, R * 1.0, x, y, R * 1.18); g.addColorStop(0, 'rgba(120,210,255,0.5)'); g.addColorStop(1, 'rgba(120,210,255,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(x, y, R * 1.18, 0, 6.283); cx.fill();
  cx.beginPath(); cx.arc(x, y, R, 0, 6.283); var gg = cx.createRadialGradient(x - R * 0.35, y - R * 0.35, R * 0.1, x, y, R); gg.addColorStop(0, '#4aa3f5'); gg.addColorStop(1, '#10408f'); cx.fillStyle = gg; cx.fill();
  cx.save(); cx.beginPath(); cx.arc(x, y, R, 0, 6.283); cx.clip();
  BL.forEach(function (b) {
    var lon = b[0] + rot, lat = b[1] * 0.9 - 0.0; var cl = Math.cos(lon); if (cl < 0.02) return;
    cx.fillStyle = '#3ddc84'; cx.beginPath(); cx.ellipse(x + R * Math.cos(lat) * Math.sin(lon), y - R * Math.sin(lat) * 0.9, b[2] * R * 0.45 * cl, b[3] * R * 0.4, 0, 0, 6.283); cx.fill();
  });
  cx.restore(); cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.beginPath(); cx.arc(x, y, R, 0, 6.283); cx.stroke();
}
function spaceScene(t, k) {
  cx.fillStyle = '#060b1c'; cx.fillRect(0, 0, 1080, 1920); stars(t, 1);
  var R = lerp(360, 440, k), gx = 540, gy = 1390, rot = t * 1.1;
  globe(gx, gy, R, rot, 1);
  // persona en el ecuador y flecha de velocidad
  cx.fillStyle = '#ffd23f'; cx.beginPath(); cx.arc(gx, gy, 16 + 4 * Math.sin(t * 8), 0, 6.283); cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.strokeStyle = '#ffd23f'; cx.lineWidth = 12; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(gx + 40, gy); cx.lineTo(gx + 180, gy); cx.moveTo(gx + 150, gy - 28); cx.lineTo(gx + 182, gy); cx.lineTo(gx + 150, gy + 28); cx.stroke();
  if (k > 0.05) { cx.strokeStyle = 'rgba(255,255,255,0.6)'; cx.lineWidth = 5; for (var i = 0; i < 10; i++) { var yy = gy - 60 + (i - 5) * 26 + 100, xx = (hs(i) * 600 + t * 900) % 1300 - 100; cx.beginPath(); cx.moveTo(xx, yy); cx.lineTo(xx + 90 + 80 * hs(i + 3), yy); cx.stroke(); } }
  bigText('ECUADOR', gx, gy + 70, 38, '#ffffff', 1, 1);
}
// ---------- vista del suelo
function skyG(t, dust) {
  var g = cx.createLinearGradient(0, 300, 0, GY); g.addColorStop(0, '#2f7fd8'); g.addColorStop(1, '#c4eaff'); cx.fillStyle = g; cx.fillRect(-100, -100, 1300, GY + 120);
  var sg = cx.createRadialGradient(880, 880, 10, 880, 880, 240); sg.addColorStop(0, 'rgba(255,247,190,0.95)'); sg.addColorStop(1, 'rgba(255,247,190,0)'); cx.fillStyle = sg; cx.beginPath(); cx.arc(880, 880, 240, 0, 6.283); cx.fill();
  cx.fillStyle = '#fff6c2'; cx.beginPath(); cx.arc(880, 880, 62, 0, 6.283); cx.fill();
  var sp = t < D0 ? 10 : 10 + 1800 * pw(t - D0, 1.3) / 3;
  for (var i = 0; i < 7; i++) {
    var cxp = ((hs(i + 20) * 1500 + (t < D0 ? t * (10 + 5 * hs(i)) : D0 * 12 + (t - D0) * (sp * 0.4))) % 1500) - 210, cyp = 820 + hs(i + 31) * 380, sz = 0.8 + hs(i + 41) * 0.7;
    cx.fillStyle = 'rgba(255,255,255,0.92)'; cx.beginPath();
    cx.ellipse(cxp, cyp, 120 * sz, 44 * sz, 0, 0, 6.283); cx.ellipse(cxp - 80 * sz, cyp + 12 * sz, 80 * sz, 36 * sz, 0, 0, 6.283); cx.ellipse(cxp + 85 * sz, cyp + 10 * sz, 90 * sz, 38 * sz, 0, 0, 6.283); cx.fill();
  }
  cx.fillStyle = '#6fbf73'; cx.fillRect(-100, GY, 1300, 600); cx.fillStyle = '#58a85e'; cx.fillRect(-100, GY, 1300, 18);
}
var HC = ['#f2d8b0', '#e8b48a', '#f7e4c4', '#d9c2a0', '#cfe3f0'];
var HX = [110, 310, 520, 730, 930], HH = [230, 300, 250, 320, 240], HW = [170, 180, 170, 180, 160];
function houseDay(i, D) {
  var x = HX[i], h = HH[i], w = HW[i];
  var rd = D - 0.3 - 0.14 * i, wd = D - 1.8 - 0.2 * i;
  var wdx = 1700 * pw(wd, 1.9), rdx = 1500 * pw(rd, 1.7), rdy = -300 * pw(rd, 1.25), rrot = 2.2 * pw(rd, 1.2);
  var al = x + wdx > 1250 ? 0 : 1; if (al === 0 && rdx + x > 1400) return;
  cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.lineJoin = 'round';
  if (al) {
    cx.save(); cx.translate(wdx, 0); cx.fillStyle = HC[i % 5]; cx.fillRect(x - w / 2, GY - h, w, h); cx.strokeRect(x - w / 2, GY - h, w, h);
    cx.fillStyle = '#5b3a29'; cx.fillRect(x - 20, GY - 74, 40, 74); cx.fillStyle = '#7fc6ff'; for (var r = 0; r < Math.floor(h / 110); r++) { cx.fillRect(x - w / 2 + 20, GY - h + 24 + r * 100, 34, 46); cx.fillRect(x + w / 2 - 54, GY - h + 24 + r * 100, 34, 46); }
    cx.restore();
  }
  cx.save(); cx.translate(x + wdx * (rd > 0 ? 0 : 1) + rdx, GY - h + rdy); cx.rotate(rrot); cx.fillStyle = '#b5533c'; cx.beginPath(); cx.moveTo(-w / 2 - 14, 0); cx.lineTo(0, -w * 0.38); cx.lineTo(w / 2 + 14, 0); cx.closePath(); cx.fill(); cx.stroke(); cx.restore();
}
function treeDay(x, D, i) {
  var d = D - 0.6 - 0.25 * i, dx = 1400 * pw(d, 1.6), dy = -200 * pw(d, 1.3), rot = 3 * pw(d, 1.2);
  if (x + dx > 1300) return;
  cx.save(); cx.translate(x + dx, GY + dy); cx.rotate(rot); cx.fillStyle = '#6b4226'; cx.fillRect(-14, -130, 28, 130); cx.fillStyle = '#2f9e57'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 8; cx.beginPath(); cx.arc(0, -190, 100, 0, 6.283); cx.fill(); cx.stroke(); cx.fillStyle = '#38b866'; cx.beginPath(); cx.arc(-40, -225, 52, 0, 6.283); cx.fill(); cx.restore();
}
function people(t, D) {
  for (var i = 0; i < 5; i++) {
    var x0 = 180 + i * 190, d = D - 0.15 - 0.1 * i, dx = 1800 * pw(d, 1.8), dy = -260 * Math.sin(Math.min(1, pw(d, 0.9)) * 1.6), rot = 4 * pw(d, 1.2);
    if (x0 + dx > 1250) continue;
    var stop = t >= J && D < 0 ? 1 : 0, wob = stop ? 0.4 * Math.sin((t - J) * 18 + i) : 0;
    cx.save(); cx.translate(x0 + dx, GY + 60 + dy); cx.rotate(rot + wob * 0.15);
    fig(0, 0, 0.9, 0.1 + (stop ? 0.3 : 0.05 * Math.sin(t * 2 + i)), D > 0 ? 0.8 : (stop ? 0.5 : 0), SHIRT[i % 6], SKIN[i % 5], t >= J ? 1 : 0, hs(i) + t * 0.3);
    cx.restore();
  }
}
function debris(t, D) {
  if (D < 0.2) return;
  for (var i = 0; i < 46; i++) {
    var st = 0.2 + hs(i) * 5.0; if (D < st) continue; var a = D - st, sp = 1500 + 1500 * hs(i + 5);
    var x = -150 + a * sp, y = 700 + hs(i + 9) * 800 - a * 60 * hs(i + 2); if (x > 1250) continue;
    var kind = i % 3; cx.save(); cx.translate(x, y); cx.rotate(a * 12 * (hs(i + 4) - 0.5));
    cx.fillStyle = kind === 0 ? '#b5533c' : kind === 1 ? '#c8a26a' : '#8a8f9a'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 5;
    var w = 30 + 60 * hs(i + 6), h = 14 + 24 * hs(i + 7); cx.fillRect(-w / 2, -h / 2, w, h); cx.strokeRect(-w / 2, -h / 2, w, h); cx.restore();
  }
}
function windLines(t, D) {
  var a = ss(0.1, 1.0, D); if (a < 0.01) return;
  cx.lineCap = 'round';
  for (var i = 0; i < 44; i++) { var y = 600 + hs(i) * 1000, x = ((hs(i + 5) * 1500 + t * (2600 + 1800 * hs(i + 2))) % 1900) - 300, L = 160 + 260 * hs(i + 8); cx.strokeStyle = 'rgba(255,255,255,' + (a * (0.35 + 0.4 * hs(i + 3))).toFixed(2) + ')'; cx.lineWidth = 5 + 5 * hs(i + 4); cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + L, y); cx.stroke(); }
}
function waveR(t) {
  var u = cl((t - C[5]) / (C[6] - C[5]), 0, 1), hw = 1250 * ss(0, 0.45, u) + 60, y0 = GY - hw, xf = lerp(-420, 1560, ss(0.05, 0.92, u)), wob = 8 * Math.sin(t * 9);
  cx.save(); cx.translate(xf, 0); cx.scale(-1, 1);
  var g = cx.createLinearGradient(0, y0, 0, 1920); g.addColorStop(0, '#5fb6ff'); g.addColorStop(0.35, '#2a7fd0'); g.addColorStop(1, '#0b2b66');
  cx.fillStyle = g; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 8; cx.lineJoin = 'round';
  cx.beginPath(); cx.moveTo(1800, 1920); cx.lineTo(0, 1920); cx.lineTo(-20, y0 + 340);
  cx.bezierCurveTo(-30, y0 + 140, -90, y0 + 10, -230, y0 + 20 + wob); cx.bezierCurveTo(-110, y0 + 60, -70, y0 + 120, 10, y0 + 200); cx.lineTo(1800, y0 + 130); cx.closePath(); cx.fill(); cx.stroke();
  cx.strokeStyle = 'rgba(255,255,255,0.9)'; cx.lineWidth = 12; cx.beginPath(); cx.moveTo(-230, y0 + 20 + wob); cx.bezierCurveTo(-90, y0 + 10, -30, y0 + 140, -20, y0 + 340); cx.stroke();
  for (var i = 0; i < 18; i++) { var fx = -200 + hs(i) * 330, fy = y0 + 10 + hs(i + 9) * 260; cx.fillStyle = 'rgba(255,255,255,' + (0.5 * hs(i + 2)).toFixed(2) + ')'; cx.beginPath(); cx.arc(fx + 14 * Math.sin(t * 8 + i), fy, 6 + 10 * hs(i + 4), 0, 6.283); cx.fill(); }
  cx.restore();
}
function sunScene(t) {
  var tt = t - C[6], dur = C[7] - C[6], m = 12 * cl(tt / (dur - 0.4), 0, 1), th = 6.283 * m / 12, sx = 540, sy = 1150, R = 330;
  cx.fillStyle = '#060b1c'; cx.fillRect(0, 0, 1080, 1920); stars(t, 0.8);
  var g = cx.createRadialGradient(sx, sy, 20, sx, sy, 230); g.addColorStop(0, 'rgba(255,230,120,0.9)'); g.addColorStop(1, 'rgba(255,200,60,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(sx, sy, 230, 0, 6.283); cx.fill();
  cx.fillStyle = '#ffd23f'; cx.beginPath(); cx.arc(sx, sy, 80, 0, 6.283); cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.setLineDash([14, 14]); cx.lineWidth = 4; cx.strokeStyle = 'rgba(190,200,220,0.5)'; cx.beginPath(); cx.arc(sx, sy, R, 0, 6.283); cx.stroke(); cx.setLineDash([]);
  var ex = sx + R * Math.cos(th), ey = sy + R * Math.sin(th), er = 66;
  cx.beginPath(); cx.arc(ex, ey, er, 0, 6.283); cx.fillStyle = '#2f7fe0'; cx.fill();
  cx.fillStyle = '#3ddc84'; [[-0.3, -0.2, 0.35], [0.25, 0.3, 0.3], [-0.1, 0.45, 0.22]].forEach(function (b) { cx.beginPath(); cx.arc(ex + b[0] * er, ey + b[1] * er, b[2] * er * 0.7, 0, 6.283); cx.fill(); });
  var ps = Math.atan2(sy - ey, sx - ex);
  cx.fillStyle = 'rgba(4,8,24,0.7)'; cx.beginPath(); cx.moveTo(ex, ey); cx.arc(ex, ey, er, ps + Math.PI / 2, ps + 1.5 * Math.PI); cx.closePath(); cx.fill();
  cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.beginPath(); cx.arc(ex, ey, er, 0, 6.283); cx.stroke();
  fig(ex, ey - er + 4, 0.42, 0, 0, '#ff6a3d', '#ffd9b3', 0, 0.3);
  var day = Math.sin(th) > 0;
  bigText(day ? 'DE DÍA' : 'DE NOCHE', 540, 1560, 64, day ? '#ffd23f' : '#7fb0ff', 1, 1);
  bigText('MES ' + Math.min(12, Math.floor(m + 0.001)), 540, 1690, 62, '#ffffff', 1, 1);
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  if (t < C[2]) { spaceScene(t, ss(C[1], C[2], t)); return; }
  if (t >= C[6] && t < C[7]) { sunScene(t); return; }
  var D = t - D0;
  cx.save(); var sh = 0;
  if (t >= J && t < J + 0.9) sh = 26 * Math.exp(-(t - J) * 2.2);
  if (D > 0 && t < C[6]) sh = Math.max(sh, 9 + 8 * ss(0, 4, D));
  if (sh) cx.translate(sh * Math.sin(t * 83), sh * 0.8 * Math.sin(t * 71 + 2));
  skyG(t, D);
  for (var i = 0; i < 5; i++) houseDay(i, Math.max(0, D));
  [60, 420, 640, 1040].forEach(function (x, i) { treeDay(x, Math.max(0, D), i); });
  people(t, D);
  debris(t, D); windLines(t, D);
  var dust = ss(0, 1.5, D) * 0.4; if (dust > 0.01) { cx.fillStyle = 'rgba(170,110,60,' + dust.toFixed(2) + ')'; cx.fillRect(-100, -100, 1300, 2100); }
  if (t >= C[5]) waveR(t);
  if (t >= J && t < J + 0.9) bigText('¡STOP!', 540, 1000, 230, '#ff3b4e', 1 + 0.25 * Math.max(0, 1 - (t - J) * 4), 1 - ss(J + 0.5, J + 0.9, t));
  cx.restore();
};
"""
MODULE = ''
