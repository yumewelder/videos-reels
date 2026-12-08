import math
HOOK_KEYS = ['hormiga', 'encogieras', 'tamaño', 'tamano']
ASK = '¿TE ENCOGERÍAS?'
BTN = ['ME ENCOJO', 'NO, GRACIAS']
NUM = 7
SHARE = 'quien se encogería sin pensarlo'
FIX = {'encogerías': 'encogería'}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[1], S[2], S[3], S[4], S[5], O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[1], 'wow'], [S[1], S[2], 'wow'], [S[2], S[3], 'happy'], [S[3], S[4], 'point'],
            [S[4], S[5], 'nope'], [S[5], O, 'nope'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, '5 MILÍMETROS', '#ffd23f', '#0a0f1f', 58),
    pill(1, 'SIN DAÑO', '#3ddc84', '#0a0f1f', 58),
    pill(2, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(3, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(4, 'EL AGUA TE ATRAPA', '#4fd8ff', '#0a0f1f', 50),
    pill(5, 'PIERDES CALOR RÁPIDO', '#ff6a3d', '#0a0f1f', 46)])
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
function wt(re, after) {
  for (var i = 0; i < T.words.length; i++) { var w = T.words[i]; if (w[1] >= after - 0.05 && re.test(w[0].toLowerCase().replace(/[^a-z0-9áéíóúñ]/g, ''))) return w[1]; }
  return null;
}
var GY = 1560, SH = 2.0, ZMAX = 12;
var HIT = wt(/^bomba$/, C[2]); if (HIT === null) HIT = C[2] + 2.5; HIT += 0.35;
var JMP = C[3] + 0.9, FALL = 1.5, LANDT = JMP + FALL;

function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
pillT(0, C[1] + 0.3, C[2] - 0.1);
pillT(1, LANDT + 0.15, C[4] - 0.1);
pillT(2, C[4] + 0.3, C[5] - 0.1);
pillT(3, C[5] + 0.15, C[5] + 1.7);
pillT(4, C[5] + 1.8, C[6] - 0.1);
pillT(5, C[6] + 0.3, C[7] - 0.1);
[1, 2, 3, 4, 5, 6, 7].forEach(function (i) { tl.fromTo('#flash', { opacity: i === 5 ? 0.85 : 0.4 }, { opacity: 0, duration: i === 5 ? 0.4 : 0.18, immediateRender: false }, C[i]); });
tl.fromTo('#flash', { opacity: 0.9 }, { opacity: 0, duration: 0.4, immediateRender: false }, SH);
tl.fromTo('#flash', { opacity: 0.6 }, { opacity: 0, duration: 0.25, immediateRender: false }, HIT);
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

function skyBg(dark) {
  var g = cx.createLinearGradient(0, 300, 0, GY); g.addColorStop(0, dark > 0 ? '#5b6a80' : '#2f7fd8'); g.addColorStop(1, dark > 0 ? '#aeb8c4' : '#c4eaff'); cx.fillStyle = g; cx.fillRect(-100, -100, 1300, GY + 120);
}
function sun(t) {
  var sg = cx.createRadialGradient(880, 850, 10, 880, 850, 240); sg.addColorStop(0, 'rgba(255,247,190,0.95)'); sg.addColorStop(1, 'rgba(255,247,190,0)'); cx.fillStyle = sg; cx.beginPath(); cx.arc(880, 850, 240, 0, 6.283); cx.fill();
  cx.fillStyle = '#fff6c2'; cx.beginPath(); cx.arc(880, 850, 62, 0, 6.283); cx.fill();
}
function clouds(t, a) {
  for (var i = 0; i < 6; i++) { var cxp = ((hs(i + 20) * 1500 + t * (14 + 6 * hs(i))) % 1500) - 210, cyp = 760 + hs(i + 31) * 380, sz = 0.8 + hs(i + 41) * 0.7;
    cx.fillStyle = 'rgba(' + (a > 0 ? '130,140,155' : '255,255,255') + ',0.92)'; cx.beginPath();
    cx.ellipse(cxp, cyp, 120 * sz, 44 * sz, 0, 0, 6.283); cx.ellipse(cxp - 80 * sz, cyp + 12 * sz, 80 * sz, 36 * sz, 0, 0, 6.283); cx.ellipse(cxp + 85 * sz, cyp + 10 * sz, 90 * sz, 38 * sz, 0, 0, 6.283); cx.fill(); }
}
function blade(x, h, w, bend, col) {
  cx.fillStyle = col; cx.beginPath(); cx.moveTo(x - w / 2, GY + 4); cx.quadraticCurveTo(x - w / 2 + bend * 0.3, GY - h * 0.5, x + bend, GY - h); cx.quadraticCurveTo(x + w / 2 + bend * 0.3, GY - h * 0.5, x + w / 2, GY + 4); cx.closePath(); cx.fill();
}
function worldDraw(t, Zw, camx) {
  cx.save(); cx.translate(540, GY); cx.scale(Zw, Zw); cx.translate(-540 - camx, -GY);
  var lw = Math.max(0.6, 8 / Zw);
  if (Zw < 5) {
    cx.lineWidth = lw; cx.strokeStyle = '#0a0f1f'; cx.lineJoin = 'round';
    cx.fillStyle = '#f2d8b0'; cx.fillRect(40, GY - 360, 300, 360); cx.strokeRect(40, GY - 360, 300, 360);
    cx.fillStyle = '#b5533c'; cx.beginPath(); cx.moveTo(20, GY - 360); cx.lineTo(190, GY - 520); cx.lineTo(360, GY - 360); cx.closePath(); cx.fill(); cx.stroke();
    cx.fillStyle = '#7fc6ff'; cx.fillRect(80, GY - 270, 60, 80); cx.fillRect(240, GY - 270, 60, 80); cx.fillStyle = '#5b3a29'; cx.fillRect(165, GY - 130, 50, 130);
    cx.fillStyle = '#6b4226'; cx.fillRect(886, GY - 160, 28, 160); cx.fillStyle = '#2f9e57'; cx.beginPath(); cx.arc(900, GY - 230, 110, 0, 6.283); cx.fill(); cx.stroke();
  }
  cx.fillStyle = '#6b4a30'; cx.fillRect(-4000, GY, 9000, 900); cx.fillStyle = '#58a85e'; cx.fillRect(-4000, GY, 9000, Math.max(4, 14));
  var half = 540 / Zw + 40, lo = 540 + camx - half, hi = 540 + camx + half;
  var cols = ['#4fa65a', '#3f9650', '#5cb866'];
  cx.strokeStyle = '#0a0f1f'; cx.lineWidth = lw * 0.6;
  for (var i = 0; i < 420; i++) {
    var wx = 540 - 630 + i * 3 + (hs(i) - 0.5) * 2; if (wx < lo || wx > hi) continue;
    var h = 30 + 62 * hs(i + 7), bend = 12 * Math.sin(t * 1.6 + i * 0.7) * (h / 60) + (hs(i + 3) - 0.5) * 20;
    blade(wx, h, 5 + 4 * hs(i + 5), bend, cols[i % 3]); cx.stroke();
  }
  if (Zw < 6) [[300, '#ffffff'], [760, '#ffe066']].forEach(function (f) { cx.strokeStyle = '#2f9e57'; cx.lineWidth = 5; cx.beginPath(); cx.moveTo(f[0], GY); cx.lineTo(f[0], GY - 70); cx.stroke(); cx.fillStyle = f[1]; for (var k = 0; k < 8; k++) { cx.beginPath(); cx.arc(f[0] + 18 * Math.cos(k * 0.785), GY - 70 + 18 * Math.sin(k * 0.785), 9, 0, 6.283); cx.fill(); } cx.fillStyle = '#ff9f1c'; cx.beginPath(); cx.arc(f[0], GY - 70, 9, 0, 6.283); cx.fill(); });
  cx.restore();
}
function ant(x, y, s, t) {
  cx.save(); cx.translate(x, y); cx.scale(s, s); cx.lineCap = 'round'; cx.lineJoin = 'round';
  cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 12;
  for (var k = 0; k < 3; k++) { var ph = Math.sin(t * 10 + k * 2.1) * 12; [[-1, 0], [1, 0]].forEach(function (d) { cx.beginPath(); cx.moveTo(-50 + k * 50, -10); cx.lineTo(-50 + k * 50 + d[0] * 30 + ph, 22); cx.lineTo(-50 + k * 50 + d[0] * 45 + ph, 48); cx.stroke(); }); }
  cx.fillStyle = '#4a2b1c'; cx.lineWidth = 8;
  [[-110, -28, 64, 50], [-30, -30, 44, 38], [-146 + 0, -28, 0, 0]].forEach(function (b) { if (b[2]) { cx.beginPath(); cx.ellipse(b[0], b[1], b[2], b[3], 0, 0, 6.283); cx.fill(); cx.stroke(); } });
  cx.beginPath(); cx.ellipse(60, -34, 40, 36, 0, 0, 6.283); cx.fill(); cx.stroke();
  cx.beginPath(); cx.moveTo(80, -60); cx.lineTo(120, -112); cx.moveTo(62, -66); cx.lineTo(80, -118); cx.stroke();
  cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(74, -42, 8, 0, 6.283); cx.fill();
  cx.restore();
}
function person(x, y, s, o) {
  o = o || {}; cx.save(); cx.translate(x, y); if (o.rot) cx.rotate(o.rot); if (o.sx) cx.translate(o.sx, 0);
  fig(0, 0, s, o.crouch || 0, o.up || 0, o.col || '#ff6a3d', o.skin || '#ffd9b3', o.mouth || 0, o.ph || 0); cx.restore();
}
function bladesFront(t, a) {
  cx.globalAlpha = a; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 10;
  [[40, 1250, 150, 40, '#2f8a46'], [180, 900, 100, -30, '#3f9650'], [1010, 1150, 140, -50, '#2f8a46'], [900, 800, 90, 30, '#3f9650']].forEach(function (b, i) { blade(b[0], b[1], b[2], b[3] + 18 * Math.sin(t * 1.4 + i), b[4]); cx.stroke(); });
  cx.globalAlpha = 1;
}
function rain(t, a) {
  cx.fillStyle = 'rgba(120,190,255,0.85)'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 5;
  for (var i = 0; i < 14; i++) { var st = C[2] + 0.2 + hs(i) * 3.4; if (t < st) continue; var u = (t - st) * (1.1 + 0.6 * hs(i + 2)); if (u > 1.2) continue; var r = 14 + 24 * hs(i + 4), x = 80 + hs(i + 6) * 920, y = -60 + u * (GY + 100); if (x > 640 && x < 880) continue; cx.beginPath(); cx.moveTo(x, y - r * 2.2); cx.quadraticCurveTo(x + r, y - r * 0.4, x, y + r); cx.quadraticCurveTo(x - r, y - r * 0.4, x, y - r * 2.2); cx.fill(); cx.stroke(); }
}
function heroDrop(t) {
  var s0 = HIT - 1.3; if (t < s0 || t > HIT + 1.2) return 0;
  var x = 800;
  if (t < HIT) { var u = (t - s0) / (HIT - s0), y = -150 + (GY - 80 + 150) * u * u, r = 90; cx.fillStyle = 'rgba(110,185,255,0.92)'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 8;
    cx.beginPath(); cx.moveTo(x, y - r * 2.4); cx.quadraticCurveTo(x + r * 1.05, y - r * 0.5, x, y + r); cx.quadraticCurveTo(x - r * 1.05, y - r * 0.5, x, y - r * 2.4); cx.fill(); cx.stroke();
    cx.fillStyle = 'rgba(255,255,255,0.8)'; cx.beginPath(); cx.ellipse(x - 28, y - 10, 14, 30, 0.3, 0, 6.283); cx.fill(); return 1; }
  var a = (t - HIT) / 1.0; if (a > 1) return 0.5;
  cx.strokeStyle = 'rgba(190,225,255,' + (0.9 * (1 - a)).toFixed(2) + ')'; cx.lineWidth = 18 * (1 - a) + 3;
  for (var k = 0; k < 3; k++) { var aa = Math.max(0, a - k * 0.12); cx.beginPath(); cx.ellipse(x, GY - 10, 60 + 700 * aa, 14 + 70 * aa, 0, 0, 6.283); cx.stroke(); }
  cx.fillStyle = 'rgba(150,205,255,' + (0.9 * (1 - a)).toFixed(2) + ')';
  for (var q = 0; q < 14; q++) { var an = -0.2 - hs(q) * 2.7, sp = 500 + 600 * hs(q + 3), px = x + Math.cos(an) * sp * a, py = GY - 20 + Math.sin(an) * sp * a + 900 * a * a; cx.beginPath(); cx.arc(px, py, 14 + 14 * hs(q + 6), 0, 6.283); cx.fill(); }
  return 2;
}
function hookScene(t) {
  var k = ss(SH, SH + 1.8, t), Zw = Math.exp(Math.log(ZMAX) * k);
  skyBg(0); sun(t); clouds(t, 0);
  worldDraw(t, Zw, 0);
  var sh = (t > SH && t < SH + 1.8) ? 8 : 0;
  person(540 + sh * Math.sin(t * 60), GY, 1.1, { crouch: 0.08 * Math.sin(t * 2), up: k > 0 && k < 1 ? 0.6 : 0, mouth: k > 0 ? 1 : 0, ph: t * 0.3 });
  if (t > SH && t < SH + 0.5) { cx.strokeStyle = 'rgba(255,255,255,' + (0.9 * (1 - (t - SH) / 0.5)).toFixed(2) + ')'; cx.lineWidth = 12; cx.beginPath(); cx.arc(540, GY - 110, 60 + 500 * (t - SH), 0, 6.283); cx.stroke(); }
}
function antScene(t) {
  var dark = t >= C[2] ? 1 : 0, ad = ss(C[2], C[2] + 0.8, t);
  skyBg(0); if (ad > 0) { cx.globalAlpha = ad; skyBg(1); cx.globalAlpha = 1; }
  if (!dark) sun(t); clouds(t, dark);
  var shake = (t > HIT && t < HIT + 0.9) ? 22 * Math.exp(-(t - HIT) * 3.5) : 0;
  cx.save(); if (shake) cx.translate(shake * Math.sin(t * 83), shake * 0.8 * Math.sin(t * 71 + 2));
  worldDraw(t, ZMAX, 8 * Math.sin(t * 0.3));
  if (t < C[2]) { var ax = 1500 - (t - C[1]) * 340; ant(ax, GY + 2, 1.0, t); }
  var push = (t > HIT) ? 40 * ss(HIT, HIT + 0.4, t) : 0, fl = (t > HIT && t < HIT + 0.8) ? 0.45 : 0;
  person(540 - push, GY, 1.1, { crouch: 0.05 + fl * 0.5, up: t < C[2] ? 0.2 : 0, mouth: t > HIT - 0.4 && t < HIT + 1.2 ? 1 : 0.5, ph: t * 0.4, rot: -push * 0.004 });
  if (t >= C[2]) rain(t, 1);
  heroDrop(t);
  bladesFront(t, 1);
  cx.restore();
}
function fallScene(t) {
  skyBg(0); sun(t); clouds(t, 0);
  var RY = 700;
  cx.fillStyle = '#6b4a30'; cx.fillRect(-100, GY, 1300, 400); cx.fillStyle = '#58a85e'; cx.fillRect(-100, GY, 1300, 14);
  cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.fillStyle = '#b5533c'; cx.fillRect(-60, RY, 460, GY - RY); cx.strokeRect(-60, RY, 460, GY - RY);
  cx.lineWidth = 3; cx.beginPath(); for (var r = 0; r < 9; r++) { cx.moveTo(-60, RY + 40 + r * 100); cx.lineTo(400, RY + 40 + r * 100); } cx.stroke();
  cx.fillStyle = '#7a3f2e'; cx.fillRect(-80, RY - 40, 520, 44); cx.lineWidth = 8; cx.strokeRect(-80, RY - 40, 520, 44);
  for (var i = 0; i < 30; i++) { var wx = 440 + i * 22 + (hs(i) - 0.5) * 8; if (wx > 1100) break; blade(wx, 40 + 40 * hs(i + 7), 12, 8 * Math.sin(t * 1.6 + i), '#4fa65a'); cx.lineWidth = 3; cx.stroke(); }
  var tj = t - JMP, x, y, o = {};
  if (tj < 0) { x = 340; y = RY - 40; o = { crouch: t > JMP - 0.5 ? 0.5 : 0.1, mouth: 0, ph: t * 0.3 }; }
  else if (tj < FALL) { var u = tj / FALL; x = 340 + 400 * (1 - Math.pow(1 - u, 1.5)) + 18 * Math.sin(tj * 5); y = (RY - 40) + (GY - RY + 40) * Math.pow(u, 1.15); o = { up: 0.5, mouth: 1, rot: 0.12 * Math.sin(tj * 5) }; }
  else { x = 340 + 400 + 18 * Math.sin(FALL * 5); y = GY; var l = t - LANDT; o = { crouch: l < 0.25 ? 0.7 * (1 - l / 0.25) : 0, up: l > 0.4 ? 0.9 : 0, mouth: l > 0.4 ? 0.5 : 0 };
    if (l < 0.6) { cx.fillStyle = 'rgba(220,200,170,' + (0.6 * (1 - l / 0.6)).toFixed(2) + ')'; cx.beginPath(); cx.ellipse(x, GY - 8, 40 + 220 * l, 14 + 24 * l, 0, 0, 6.283); cx.fill(); } }
  person(x, y, 1.1, o);
}
function heroScene(t) {
  var u = t - C[4];
  skyBg(0); cx.fillStyle = 'rgba(60,10,30,0.55)'; cx.fillRect(-100, -100, 1300, GY + 120);
  cx.save(); cx.translate(540, 1250); cx.rotate(u * 0.5);
  for (var i = 0; i < 18; i++) { cx.fillStyle = i % 2 ? 'rgba(255,106,61,0.42)' : 'rgba(255,210,63,0.30)'; cx.beginPath(); cx.moveTo(0, 0); cx.arc(0, 0, 1500, i * 0.349, i * 0.349 + 0.175); cx.closePath(); cx.fill(); }
  cx.restore();
  cx.fillStyle = '#6b4a30'; cx.fillRect(-100, GY, 1300, 400); cx.fillStyle = '#58a85e'; cx.fillRect(-100, GY, 1300, 14);
  var by = 1090 + 8 * Math.sin(u * 5), pulse = 1 + 0.03 * Math.sin(u * 7);
  cx.beginPath(); cx.moveTo(522, 1389); cx.quadraticCurveTo(700, 1360 + 30 * Math.sin(u * 6), 800 + 40 * Math.sin(u * 5), 1500 + 20 * Math.sin(u * 4 + 1)); cx.lineTo(560, 1500); cx.closePath(); cx.fillStyle = '#ff3b4e'; cx.fill(); cx.lineWidth = 7; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  person(540, GY, 1.5, { up: 1, mouth: 0, crouch: 0.05, ph: u });
  cx.save(); cx.translate(540, by); cx.scale(pulse, pulse); cx.fillStyle = '#8a8f9a'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 10; cx.beginPath(); cx.ellipse(0, 0, 250, 160, 0, 0, 6.283); cx.fill(); cx.stroke();
  cx.fillStyle = '#a7acb8'; cx.beginPath(); cx.ellipse(-70, -50, 90, 50, -0.3, 0, 6.283); cx.fill(); cx.fillStyle = '#6a6f7c'; cx.beginPath(); cx.ellipse(90, 40, 80, 50, 0.2, 0, 6.283); cx.fill(); cx.restore();
  for (var s = 0; s < 8; s++) { var sa = u * 3 + s * 0.8, sr = 330 + 40 * Math.sin(u * 4 + s); bigText('★', 540 + Math.cos(sa) * sr, 1180 + Math.sin(sa) * sr * 0.7, 46, '#ffd23f', 1, 0.8); }
}
function waterScene(t) {
  var u = t - C[5];
  skyBg(1); clouds(t, 1);
  cx.fillStyle = '#6b4a30'; cx.fillRect(-100, GY, 1300, 400); cx.fillStyle = '#58a85e'; cx.fillRect(-100, GY, 1300, 14);
  var struggle = Math.sin(u * 4.5);
  person(540 + 6 * Math.sin(u * 9), GY + 8, 1.35, { crouch: 0.2 + 0.2 * struggle, up: 0.4 + 0.4 * Math.max(0, struggle), mouth: 1, ph: u });
  var ry = 250 + 18 * Math.sin(u * 5), rx = 340 + 10 * Math.sin(u * 5 + 1);
  cx.beginPath(); cx.ellipse(540, GY + 20, rx, ry, 0, Math.PI, 0); cx.closePath();
  var g = cx.createRadialGradient(480, GY - ry * 0.7, 20, 540, GY, rx); g.addColorStop(0, 'rgba(160,215,255,0.55)'); g.addColorStop(1, 'rgba(60,140,235,0.55)'); cx.fillStyle = g; cx.fill();
  cx.lineWidth = 8; cx.strokeStyle = 'rgba(210,240,255,0.95)'; cx.stroke();
  cx.strokeStyle = 'rgba(255,255,255,0.85)'; cx.lineWidth = 12; cx.lineCap = 'round'; cx.beginPath(); cx.arc(540, GY + 20, rx * 0.8, Math.PI * 1.08, Math.PI * 1.35); cx.stroke();
  cx.strokeStyle = 'rgba(190,230,255,0.9)'; cx.lineWidth = 6; for (var k = -1; k <= 1; k += 2) { cx.beginPath(); cx.moveTo(540 + k * 70, GY - 250 - 30 * Math.max(0, struggle)); cx.quadraticCurveTo(540 + k * 120, GY - ry * 0.6, 540 + k * 160, GY - ry + 10); cx.stroke(); }
  bigText('TENSIÓN SUPERFICIAL', 540, 1745, 40, '#cfe6ff', 1, 1);
}
function coldScene(t) {
  var u = t - C[6];
  skyBg(1); cx.fillStyle = 'rgba(100,150,230,0.30)'; cx.fillRect(-100, -100, 1300, GY + 120); clouds(t, 1);
  cx.fillStyle = '#5d6f86'; cx.fillRect(-100, GY, 1300, 400); cx.fillStyle = '#cfe6f5'; cx.fillRect(-100, GY, 1300, 14);
  for (var i = 0; i < 40; i++) { var fx = ((hs(i) * 1200 + u * 40 * hs(i + 2)) % 1200) - 60, fy = ((hs(i + 8) * 1700 + u * (160 + 120 * hs(i + 3))) % 1700) - 100; cx.fillStyle = 'rgba(255,255,255,0.9)'; cx.beginPath(); cx.arc(fx, fy, 4 + 4 * hs(i + 4), 0, 6.283); cx.fill(); }
  var sx = 5 * Math.sin(u * 40);
  cx.lineWidth = 8; cx.lineCap = 'round';
  for (var h = 0; h < 12; h++) { var an = h * 0.52 + 0.3, ph = (u * 1.1 + hs(h)) % 1, r0 = 180 + 280 * ph; cx.strokeStyle = 'rgba(255,90,60,' + (0.85 * (1 - ph)).toFixed(2) + ')'; cx.beginPath(); for (var q = 0; q <= 8; q++) { var rr = r0 + q * 12, aw = an + 0.06 * Math.sin(q * 1.2 + u * 6); var px = 540 + Math.cos(aw) * rr, py = GY - 150 + Math.sin(aw) * rr * 0.85; if (q) cx.lineTo(px, py); else cx.moveTo(px, py); } cx.stroke(); }
  person(540 + sx, GY, 1.4, { crouch: 0.3, up: 0, mouth: 0.4 + 0.3 * Math.sin(u * 30), col: '#7aa8e8', skin: '#a9d2ff', ph: u });
  var th = 0.82 - 0.62 * ss(0, 2.8, u);
  if (t >= C[7]) return;
  cx.fillStyle = '#fff'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 8; cx.fillRect(900, 900, 40, 480); cx.strokeRect(900, 900, 40, 480); cx.beginPath(); cx.arc(920, 1410, 42, 0, 6.283); cx.fill(); cx.stroke();
  cx.fillStyle = '#ff3b4e'; cx.fillRect(908, 1380 - 470 * th, 24, 470 * th + 20); cx.beginPath(); cx.arc(920, 1410, 28, 0, 6.283); cx.fill();
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  if (t < C[1]) hookScene(t);
  else if (t < C[3]) antScene(t);
  else if (t < C[4]) fallScene(t);
  else if (t < C[5]) heroScene(t);
  else if (t < C[6]) waterScene(t);
  else coldScene(t);
};
"""
MODULE = ''
