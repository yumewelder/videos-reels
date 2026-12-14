import math
HOOK_KEYS = ['moneda','empire','state','dejas','caer']
ASK = '¿QUÉ HABRÍAS DICHO?'
BTN = ['MATARÍA','NO']
NUM = 11
SHARE = 'quien cree que una moneda podría matar'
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
    pill(0, '320 METROS', '#ffd23f', '#0a0f1f', 56),
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, '≈ 40-60 KM/H, NO MÁS', '#4fd8ff', '#0a0f1f', 44),
    pill(4, 'PARA ROMPER LA PIEL: ≈ 270', '#ffd23f', '#0a0f1f', 40),
    pill(5, 'UN GOLPECITO', '#3ddc84', '#0a0f1f', 56)])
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
var PX = 640, CY = 880;
function coin(x, y, r, rot) {
  var w = Math.max(0.12, Math.abs(Math.cos(rot))) * r;
  cx.save(); cx.translate(x, y); cx.beginPath(); cx.ellipse(0, 0, w, r, 0, 0, 6.283); cx.fillStyle = '#ffd23f'; cx.fill(); cx.lineWidth = 7; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.beginPath(); cx.ellipse(0, 0, w * 0.68, r * 0.68, 0, 0, 6.283); cx.lineWidth = 4; cx.strokeStyle = '#b8860b'; cx.stroke(); cx.restore();
}
function sky(a) {
  var g = cx.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#2f7fd8'); g.addColorStop(1, '#c4eaff'); cx.fillStyle = g; cx.fillRect(0, 0, 1080, 1920);
  for (var i = 0; i < 7; i++) { var yy = ((hs(i + 5) * 2400 + a * 9) % 2400) - 240, xx = hs(i + 15) * 1100; cx.fillStyle = 'rgba(255,255,255,0.85)'; cx.beginPath(); cx.ellipse(xx, yy, 110, 36, 0, 0, 6.283); cx.ellipse(xx - 70, yy + 10, 70, 30, 0, 0, 6.283); cx.ellipse(xx + 75, yy + 8, 80, 32, 0, 0, 6.283); cx.fill(); }
}
function tower(a, pxm) {
  var off = a * pxm, gy = CY + off + 150;
  cx.fillStyle = '#2b3350'; cx.fillRect(30, -100, 330, 2200); cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.strokeRect(30, -100, 330, 2200);
  for (var r = -8; r < 100; r++) { var y = ((r * 40 + off) % 4000); y = r * 40 + (off % 40) - 40 + 0; }
  var base = off % 44;
  for (var y = -60 + base; y < 1960; y += 44) { for (var x = 52; x < 340; x += 52) { cx.fillStyle = hs(Math.floor((y - base) / 44 + off / 44) * 7 + x) > 0.35 ? '#ffe9a8' : '#3d4770'; cx.fillRect(x, y, 26, 24); } }
  return gy;
}
function ground(gy) {
  if (gy > 1900) return;
  cx.fillStyle = '#5b6070'; cx.fillRect(0, gy, 1080, 1920 - gy); cx.fillStyle = '#3a3f4e'; cx.fillRect(0, gy, 1080, 14);
  for (var i = 0; i < 12; i++) { cx.fillStyle = '#e8eef8'; cx.fillRect(i * 110 + 20, gy + 120, 60, 10); }
}
function streaks(t, v, a) {
  cx.strokeStyle = 'rgba(255,255,255,' + (0.18 + 0.4 * v).toFixed(2) + ')'; cx.lineWidth = 4; cx.beginPath();
  for (var i = 0; i < 18; i++) { var x = 420 + hs(i + 3) * 640, y = ((hs(i) * 2000 - t * (700 + 900 * v) * (0.7 + hs(i + 9))) % 2000 + 2000) % 2000 - 40, L = 60 + 220 * v * hs(i + 2); cx.moveTo(x, y); cx.lineTo(x, y + L); }
  cx.stroke();
}
function speedTxt(txt, col, sz, y) { bigText(txt, 760, y, sz, col, 1, 1); }
function chart(t, u) {
  var x0 = 110, y0 = 1560, wd = 860, ht = 660;
  cx.fillStyle = 'rgba(8,14,32,0.92)'; cx.fillRect(0, 0, 1080, 1920);
  cx.strokeStyle = '#ffffff'; cx.lineWidth = 6; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(x0, y0 - ht); cx.lineTo(x0, y0); cx.lineTo(x0 + wd, y0); cx.stroke();
  bigText('VELOCIDAD ↑', 260, 860, 38, '#cfe6ff', 1, 1); bigText('CAÍDA →', 850, 1635, 40, '#cfe6ff', 1, 1);
  var k = ss(0, 0.8, u);
  cx.strokeStyle = '#ff3b4e'; cx.setLineDash([14, 12]); cx.lineWidth = 4; cx.beginPath(); cx.moveTo(x0, y0 - ht * 0.98); cx.lineTo(x0 + wd, y0 - ht * 0.98); cx.stroke(); cx.setLineDash([]);
  bigText('SIN AIRE (≈ 335 KM/H)', 700, y0 - ht * 0.98 - 34, 34, '#ff7a86', 1, 1);
  var pl = 0.12; cx.strokeStyle = '#4fd8ff'; cx.lineWidth = 12; cx.beginPath();
  for (var i = 0; i <= 80; i++) { var f = i / 80 * k; var X = x0 + wd * f, Y = y0 - ht * (f < pl ? 0.12 * (1 - Math.pow(1 - f / pl, 2)) : 0.12); if (i) cx.lineTo(X, Y); else cx.moveTo(X, Y); }
  cx.stroke();
  if (k > 0.5) { bigText('SE QUEDA AQUÍ', 620, y0 - ht * 0.12 - 54, 44, '#4fd8ff', 1, ss(0.5, 0.65, k)); }
}
function bars(t, u) {
  cx.fillStyle = 'rgba(8,14,32,0.92)'; cx.fillRect(0, 0, 1080, 1920);
  var k1 = ss(0, 0.3, u), k2 = ss(0.3, 0.85, u);
  bigText('TU MONEDA', 540, 800, 52, '#fff', 1, 1);
  cx.fillStyle = '#4fd8ff'; cx.fillRect(110, 850, 860 * (50 / 300) * k1, 90); bigText('≈ 50', 110 + 860 * (50 / 300) * k1 + 90, 895, 54, '#4fd8ff', 1, k1);
  bigText('PARA ROMPER LA PIEL', 540, 1100, 52, '#fff', 1, 1);
  cx.fillStyle = '#ff3b4e'; cx.fillRect(110, 1150, 860 * (270 / 300) * k2, 90); bigText('≈ 270', 110 + 860 * (270 / 300) * k2 - 150, 1195, 54, '#fff', 1, k2 > 0.4 ? 1 : 0);
  bigText('KM/H', 540, 1330, 42, '#cfe6ff', 1, 1);
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  var tH = C[3] - 0.5;
  if (t < C[2]) {
    // arriba del edificio
    var z = 1 + 0.05 * (t / C[2]); cx.save(); cx.translate(540, 1000); cx.scale(z, z); cx.translate(-540, -1000);
    sky(320); tower(0, 0); cx.fillStyle = '#6b7390'; cx.fillRect(30, 1130, 520, 26); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 6; cx.strokeRect(30, 1130, 520, 26);
    fig(430, 1130, 1.25, 0.05, 0, 0, '#ff6a3d', '#ffd9b3', t > C[1] + 1.2 ? 1 : 0, t * 0.5);
    var rel = C[1] + 1.2;
    if (t < rel) coin(560, 940 + 10 * Math.sin(t * 6), 44, t * 5);
    else { var dt = t - rel, yy = 940 + 900 * dt * dt; coin(560 + 40 * dt, yy, 44, t * 12); }
    cx.restore();
  } else if (t < C[3]) {
    var u = Math.min(1, (t - C[2]) / (tH - C[2])), a = 320 * (1 - u * u), v = u;
    var sh = t > tH ? 22 * Math.exp(-(t - tH) * 5) : 0; cx.save(); cx.translate(sh * Math.sin(t * 90), sh * Math.cos(t * 70));
    sky(a); var gy = tower(a, 7); streaks(t, v, a); ground(gy);
    var px = 640, pgy = Math.min(gy, 1700);
    if (t < tH) { // persona abajo
      fig(px, gy - 6, 1.0, 0.05, 0, 0, '#4fd8ff', '#e8b48a', 0, t);
      cx.save(); for (var i = 0; i < 7; i++) { var L = 90 + 160 * hs(i), x = px - 70 + hs(i + 1) * 140, y = CY + 40 + L * i * 0.5; cx.strokeStyle = 'rgba(255,90,60,' + (0.7 - i * 0.08).toFixed(2) + ')'; cx.lineWidth = 16 - i; cx.beginPath(); cx.moveTo(x, CY); cx.lineTo(x * 0.99 + (px - x) * 0.1, CY - 120 - 40 * i); cx.stroke(); } cx.restore();
      coin(px, CY, 44, t * 30);
      speedTxt(Math.round(1000 * v * v).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' KM/H', '#ff3b4e', 80, 800);
    } else {
      var d = t - tH; cx.fillStyle = '#2a2d3a'; cx.beginPath(); cx.ellipse(px, gy + 6, 120 + 40 * d, 26 + 10 * d, 0, 0, 6.283); cx.fill();
      var fx = px + d * 520, fy = gy - 6 - 360 * Math.sin(Math.min(1, d * 1.2) * 3.14);
      fig(fx, fy, 1.0, 0, 1, 0.4, '#4fd8ff', '#e8b48a', 1, t);
      bigText('¡PUM!', 540, 1000, 260, '#ff3b4e', 1 + 0.3 * Math.max(0, 1 - d * 3), 1 - ss(0.5, 1.2, d));
    }
    cx.restore();
    if (t > tH && t < tH + 0.3) { cx.fillStyle = 'rgba(255,255,255,' + (0.5 * (1 - (t - tH) / 0.3)).toFixed(2) + ')'; cx.fillRect(0, 0, 1080, 1920); }
    cx.fillStyle = 'rgba(255,59,78,' + (0.08 + 0.05 * Math.sin(t * 30)).toFixed(3) + ')'; cx.fillRect(0, 0, 1080, 1920);
  } else if (t < C[4]) {
    var u2 = (t - C[3]) / (C[4] - C[3]), a2 = 320 * (1 - u2 * 0.8);
    sky(a2); var gy2 = tower(a2, 7); streaks(t, 0.12, a2); ground(gy2);
    fig(PX, gy2 - 6, 1.0, 0.05, 0, 0, '#4fd8ff', '#e8b48a', 0, t);
    coin(PX + 30 * Math.sin(t * 2.2), CY + 6 * Math.sin(t * 5), 44, t * 7);
    speedTxt('≈ 40 KM/H', '#3ddc84', 80, 800);
    cx.strokeStyle = 'rgba(255,255,255,0.7)'; cx.lineWidth = 5; cx.beginPath(); for (var q = 0; q < 28; q++) { var an = q * 0.5 + t * 2; cx.lineTo(PX + 70 * Math.cos(an) * (0.4 + q / 28), CY + 120 - q * 8); } cx.stroke();
  } else if (t < C[5]) chart(t, (t - C[4]) / (C[5] - C[4]));
  else if (t < C[6]) bars(t, (t - C[5]) / (C[6] - C[5]));
  else {
    var d6 = t - C[6]; cx.fillStyle = '#5b6070'; cx.fillRect(0, 1380, 1080, 540); cx.fillStyle = '#3a3f4e'; cx.fillRect(0, 1380, 1080, 14);
    sky(0); cx.fillStyle = '#5b6070'; cx.fillRect(0, 1380, 1080, 540); cx.fillStyle = '#3a3f4e'; cx.fillRect(0, 1380, 1080, 14);
    var hit = 1.2, cyy = Math.min(1090, 400 + 1100 * d6 * d6);
    var hurt = d6 > hit ? 1 : 0;
    fig(540, 1380, 1.5, hurt ? 0.3 : 0, hurt ? 0.9 : 0, 0, '#4fd8ff', '#e8b48a', hurt ? 1 : 0, t);
    if (d6 < hit + 0.15) coin(540 + 20 * Math.sin(d6 * 9), d6 < hit ? 400 + 1100 * (d6 / hit) * (d6 / hit) * 0.64 : 1010, 40, d6 * 9);
    else coin(660, 1330 + 50 * Math.max(0, 1 - (d6 - hit - 0.15) * 3), 36, 0.6);
    if (d6 > hit) bigText('¡PIC!', 700, 900 - 30 * Math.min(1, (d6 - hit)), 150, '#ffd23f', 1 + 0.3 * Math.max(0, 1 - (d6 - hit) * 4), 1);
    if (t >= C[7] - 0.05) { cx.fillStyle = 'rgba(8,14,32,0.75)'; cx.fillRect(0, 0, 1080, 1920); }
  }
};
"""
MODULE = ''
