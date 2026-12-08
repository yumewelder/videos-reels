import math
HOOK_KEYS = ['oro', 'mundo', 'bloque']
ASK = '¿MÁS GRANDE?'
BTN = ['MÁS GRANDE', 'MÁS PEQUEÑO']
NUM = 10
SHARE = 'quien sueña con una montaña de oro'
FIX = {'Tu': 'Tú', 'tu': 'Tú'}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[1], S[2], S[3], S[4], O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[1], 'point'], [S[1], S[2], 'wow'], [S[2], S[3], 'happy'],
            [S[3], S[4], 'point'], [S[4], O, 'think'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, 'TODO EL ORO MINADO', '#ffd23f', '#0a0f1f', 52),
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, 'CUBO DE 22,6 m', '#ffd23f', '#0a0f1f', 58),
    pill(4, '7 PISOS', '#4fd8ff', '#0a0f1f', 60),
    pill(5, 'CASI TODO SIGUE AHÍ', '#3ddc84', '#0a0f1f', 48)])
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
var GY = 1560;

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


function bg(t) {
  var g = cx.createLinearGradient(0, 300, 0, 1920); g.addColorStop(0, '#1a1030'); g.addColorStop(0.6, '#2d1b4e'); g.addColorStop(1, '#120a22'); cx.fillStyle = g; cx.fillRect(-100, -100, 1300, 2100);
  var sp = cx.createRadialGradient(540, 1300, 40, 540, 1300, 700); sp.addColorStop(0, 'rgba(255,210,63,0.28)'); sp.addColorStop(1, 'rgba(255,210,63,0)'); cx.fillStyle = sp; cx.fillRect(0, 600, 1080, 1320);
  cx.fillStyle = '#1b1530'; cx.fillRect(-40, GY, 1200, 400); cx.fillStyle = '#2d2548'; cx.fillRect(-40, GY, 1200, 14);
}
function sparkle(x, y, r, a) {
  cx.save(); cx.translate(x, y); cx.globalAlpha = a; cx.fillStyle = '#fff8d0';
  cx.beginPath(); cx.moveTo(0, -r); cx.lineTo(r * 0.22, -r * 0.22); cx.lineTo(r, 0); cx.lineTo(r * 0.22, r * 0.22); cx.lineTo(0, r); cx.lineTo(-r * 0.22, r * 0.22); cx.lineTo(-r, 0); cx.lineTo(-r * 0.22, -r * 0.22); cx.closePath(); cx.fill(); cx.restore();
}
function goldG(y0, y1) { var g = cx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#ffe680'); g.addColorStop(0.5, '#ffc21a'); g.addColorStop(1, '#b07800'); return g; }
function bar(x, y, w, h, sc) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.lineJoin = 'round'; cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f';
  cx.fillStyle = goldG(-h, 0); cx.beginPath(); cx.moveTo(-w / 2, 0); cx.lineTo(w / 2, 0); cx.lineTo(w / 2 - h * 0.35, -h); cx.lineTo(-w / 2 + h * 0.35, -h); cx.closePath(); cx.fill(); cx.stroke();
  cx.fillStyle = 'rgba(255,255,255,0.45)'; cx.fillRect(-w / 2 + h * 0.5, -h + 8, w - h, 8);
  cx.font = '900 ' + Math.round(h * 0.42) + 'px "Archivo Black", sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillStyle = '#8a5a00'; cx.fillText('AU', 0, -h * 0.45);
  cx.restore();
}
function coin(x, y, r, sc) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.beginPath(); cx.arc(0, 0, r, 0, 6.283); cx.fillStyle = goldG(-r, r); cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.beginPath(); cx.arc(0, 0, r * 0.74, 0, 6.283); cx.lineWidth = 4; cx.strokeStyle = '#b07800'; cx.stroke();
  cx.font = '900 ' + Math.round(r * 0.7) + 'px "Archivo Black", sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillStyle = '#8a5a00'; cx.fillText('AU', 0, 2); cx.restore();
}
function ring(x, y, r, sc) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc);
  cx.beginPath(); cx.arc(0, 0, r, 0, 6.283); cx.lineWidth = r * 0.34; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.lineWidth = r * 0.2; cx.strokeStyle = '#ffc21a'; cx.stroke();
  cx.beginPath(); cx.moveTo(0, -r - 6); cx.lineTo(r * 0.3, -r - r * 0.35); cx.lineTo(0, -r - r * 0.7); cx.lineTo(-r * 0.3, -r - r * 0.35); cx.closePath(); cx.fillStyle = '#7fe8ff'; cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.restore();
}
function pile(x, y, sc, a) {
  cx.save(); cx.globalAlpha = a; var rows = [[0, 3], [1, 2], [2, 1]];
  rows.forEach(function (r) { for (var i = 0; i < r[1]; i++) bar(x + (i - (r[1] - 1) / 2) * 150 * sc, y - r[0] * 52 * sc, 140 * sc, 56 * sc, 1); });
  cx.restore();
}
function mountain(t, H, a) {
  var base = GY, pk = base - H;
  cx.save(); cx.globalAlpha = a; cx.lineJoin = 'round';
  cx.beginPath(); cx.moveTo(-120, base); cx.lineTo(170, base - H * 0.42); cx.lineTo(310, base - H * 0.5); cx.lineTo(430, base - H * 0.82); cx.lineTo(540, pk); cx.lineTo(650, base - H * 0.78); cx.lineTo(780, base - H * 0.46); cx.lineTo(900, base - H * 0.55); cx.lineTo(1200, base); cx.closePath();
  cx.fillStyle = goldG(pk, base); cx.fill(); cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.strokeStyle = 'rgba(138,90,0,0.55)'; cx.lineWidth = 4;
  for (var i = 0; i < 18; i++) { var x = 60 + hs(i) * 960, y = base - 30 - hs(i + 40) * H * 0.7; if (y < pk + 40) continue; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + 50 + 40 * hs(i + 7), y + 30 + 30 * hs(i + 8)); cx.lineTo(x + 20, y + 80); cx.stroke(); }
  cx.restore();
  if (a > 0.5) for (var j = 0; j < 9; j++) { var ph = (t * 1.3 + hs(j + 20) * 6) % 1; sparkle(120 + hs(j) * 840, base - 60 - hs(j + 50) * H * 0.75, 12 + 22 * Math.sin(Math.PI * ph), a * Math.sin(Math.PI * ph)); }
}
function gcube(x, y, s, t, a) {
  var d = s * 0.42, e = s * 0.3;
  cx.save(); cx.globalAlpha = a; cx.lineJoin = 'round'; cx.lineWidth = 7; cx.strokeStyle = '#0a0f1f';
  var gf = cx.createLinearGradient(x, y - s, x + s, y); gf.addColorStop(0, '#ffe680'); gf.addColorStop(0.5, '#ffc21a'); gf.addColorStop(1, '#c98a00');
  cx.fillStyle = gf; cx.fillRect(x, y - s, s, s); cx.strokeRect(x, y - s, s, s);
  cx.fillStyle = '#fff0a0'; cx.beginPath(); cx.moveTo(x, y - s); cx.lineTo(x + d, y - s - e); cx.lineTo(x + s + d, y - s - e); cx.lineTo(x + s, y - s); cx.closePath(); cx.fill(); cx.stroke();
  cx.fillStyle = '#a87000'; cx.beginPath(); cx.moveTo(x + s, y - s); cx.lineTo(x + s + d, y - s - e); cx.lineTo(x + s + d, y - e); cx.lineTo(x + s, y); cx.closePath(); cx.fill(); cx.stroke();
  cx.strokeStyle = 'rgba(138,90,0,0.4)'; cx.lineWidth = 3; for (var i = 1; i < 6; i++) { cx.beginPath(); cx.moveTo(x, y - s + i * s / 6); cx.lineTo(x + s, y - s + i * s / 6); cx.stroke(); }
  var sw = ((t * 0.5) % 1.6) * (s + 200) - 100; cx.save(); cx.beginPath(); cx.rect(x, y - s, s, s); cx.clip(); cx.fillStyle = 'rgba(255,255,255,0.35)'; cx.beginPath(); cx.moveTo(x + sw, y - s); cx.lineTo(x + sw + 60, y - s); cx.lineTo(x + sw - 40, y); cx.lineTo(x + sw - 100, y); cx.closePath(); cx.fill(); cx.restore();
  cx.restore();
}
var SH = ['#ff6a3d', '#4fd8ff', '#3ddc84'];
function building(x, y, w, h, t, lit) {
  cx.save(); cx.lineJoin = 'round'; cx.lineWidth = 7; cx.strokeStyle = '#0a0f1f'; cx.fillStyle = '#6c7fa8'; cx.fillRect(x, y - h, w, h); cx.strokeRect(x, y - h, w, h);
  var fl = h / 7;
  for (var f = 0; f < 7; f++) {
    var fy = y - (f + 1) * fl, on = lit > f;
    cx.fillStyle = on ? 'rgba(79,216,255,0.55)' : 'rgba(0,0,0,0)'; if (on) cx.fillRect(x + 4, fy + 4, w - 8, fl - 8);
    cx.lineWidth = 4; cx.strokeStyle = '#0a0f1f'; cx.beginPath(); cx.moveTo(x, fy); cx.lineTo(x + w, fy); cx.stroke();
    for (var c = 0; c < 3; c++) { cx.fillStyle = on ? '#ffe680' : '#2a3558'; cx.fillRect(x + 24 + c * (w - 60) / 2.6, fy + fl * 0.28, 26, fl * 0.44); }
  }
  cx.restore();
}
function scaleView(k, f) { cx.save(); cx.translate(540, GY); cx.scale(k, k); cx.translate(-540, -GY); f(); cx.restore(); }

host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  var imag = t >= C[2] && t < C[3];
  var zs = 1 + 0.04 * (t / END); cx.save(); cx.translate(540, 1100); cx.scale(zs, zs); cx.translate(-540, -1100);
  if (imag) { var sh = 6 + 12 * ss(0, 1, (t - C[2]) / (C[3] - C[2])); cx.translate(sh * Math.sin(t * 83), sh * 0.8 * Math.sin(t * 71 + 2)); }
  bg(t);
  if (t < C[1]) {
    pile(540, GY, 1.2, 1); for (var i = 0; i < 7; i++) { var ph = (t * 1.1 + hs(i + 3) * 5) % 1; sparkle(300 + hs(i) * 480, GY - 40 - hs(i + 9) * 170, 14 + 22 * Math.sin(Math.PI * ph), Math.sin(Math.PI * ph)); }
  } else if (t < C[2]) {
    var u = t - C[1];
    var cue = [wt(/^anillos$/, C[1]), wt(/^monedas$/, C[1]), wt(/^lingotes$/, C[1]), wt(/^reservas$/, C[1])];
    for (var k = 0; k < 4; k++) if (cue[k] === null) cue[k] = C[1] + 0.9 + k * 0.9;
    var P = [[270, 1050], [810, 1050], [270, 1330], [810, 1330]], conv = ss(C[2] - 0.7, C[2] - 0.1, t);
    for (var k2 = 0; k2 < 4; k2++) {
      var sc = ss(cue[k2] - 0.05, cue[k2] + 0.3, t) * (1 + 0.15 * Math.sin(Math.min(1, (t - cue[k2]) * 4) * 3.14)); if (sc <= 0.01) continue;
      var px = lerp(P[k2][0], 540, conv), py = lerp(P[k2][1], 1220, conv), s2 = sc * (1 - 0.6 * conv);
      if (k2 === 0) ring(px, py, 60, s2); if (k2 === 1) coin(px, py, 90, s2); if (k2 === 2) bar(px, py + 30, 220, 90, s2); if (k2 === 3) pile(px, py + 60, 0.85 * s2, 1);
    }
    var lab = ['ANILLOS', 'MONEDAS', 'LINGOTES', 'RESERVAS'];
    for (var k3 = 0; k3 < 4; k3++) { var a3 = ss(cue[k3], cue[k3] + 0.3, t) * (1 - conv); if (a3 > 0.01) bigText(lab[k3], P[k3][0], P[k3][1] + 120, 40, '#ffffff', 1, a3); }
    if (conv > 0.5) { var gl = cx.createRadialGradient(540, 1220, 10, 540, 1220, 260); gl.addColorStop(0, 'rgba(255,230,128,' + (0.8 * (conv - 0.5) * 2).toFixed(2) + ')'); gl.addColorStop(1, 'rgba(255,230,128,0)'); cx.fillStyle = gl; cx.beginPath(); cx.arc(540, 1220, 260, 0, 6.283); cx.fill(); }
  } else if (imag) {
    mountain(t, 950 * ss(C[2], C[2] + 1.2, t), 1);
    for (var m = 0; m < 3; m++) fig(120 + m * 70, GY, 0.55, 0.05, 0, SHIRT[m * 2 % 6], SKIN[m], 1, hs(m) + t * 0.3);
    cx.fillStyle = 'rgba(255,59,78,' + (0.1 + 0.07 * Math.sin(t * 30)).toFixed(3) + ')'; cx.fillRect(-100, -100, 1300, 2100);
  } else {
    var back = ss(C[3], C[3] + 0.9, t), gh = lerp(0.35, 0.2, back);
    // fantasma de la montaña imaginada
    if (t < C[4] + 0.2) {
      cx.save(); cx.setLineDash([16, 12]); cx.globalAlpha = (1 - ss(C[4] - 0.4, C[4] + 0.2, t)) * gh * 1.6; cx.strokeStyle = '#ff3b4e'; cx.lineWidth = 6;
      cx.beginPath(); cx.moveTo(-120, GY); cx.lineTo(170, GY - 400); cx.lineTo(310, GY - 475); cx.lineTo(430, GY - 780); cx.lineTo(540, GY - 950); cx.lineTo(650, GY - 740); cx.lineTo(780, GY - 437); cx.lineTo(900, GY - 522); cx.lineTo(1200, GY); cx.stroke(); cx.restore();
    }
    var g = ss(C[3], C[3] + 0.8, t), kz = t < C[4] ? 1 : lerp(1, 0.7, ss(C[4], C[4] + 0.6, t));
    scaleView(kz, function () {
      gcube(330, GY, 500 * (0.2 + 0.8 * g), t, g);
      fig(290, GY, 0.2, 0.05, 0, '#ff6a3d', '#ffd9b3', 0, t * 0.3);
      if (t < C[4]) bigText('22,6 m', 330 + 250, GY - 250, 84, '#ffffff', 1, g * (1 - ss(C[4] - 0.4, C[4], t)));
      if (t >= C[4]) {
        var bh = ss(C[4], C[4] + 0.6, t), lit = Math.max(0, Math.min(7, Math.floor((t - C[4] - 0.3) / 0.33)));
        building(20, GY, 250, 500 * bh, t, lit);
        if (bh > 0.9 && lit > 0) bigText(String(lit), 145, GY - 520, 78, '#ffd23f', 1, 1);
      }
    });
    if (t >= C[5]) {
      var u2 = t - C[5], tx0 = 140, tx1 = 940, ty = 900;
      cx.fillStyle = 'rgba(10,15,31,0.0)';
      cx.strokeStyle = '#ffffff'; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(tx0, ty); cx.lineTo(tx1, ty); cx.stroke();
      var pr = ss(0.2, 2.6, u2);
      bigText('EGIPTO', tx0 + 30, ty - 60, 36, '#ffffff', 1, 1); bigText('HOY', tx1 - 10, ty - 60, 40, '#ffffff', 1, 1);
      for (var q = 0; q < 8; q++) { var cxq = lerp(tx0, tx1, q / 7), act = pr > q / 7; coin(cxq, ty, 20, act ? 1 : 0.0001); }
      var mx = lerp(tx0, tx1, pr); cx.save(); cx.shadowColor = '#ffd23f'; cx.shadowBlur = 24; coin(mx, ty, 30, 1); cx.restore();
      bigText('NO SE OXIDA', 540, 1750, 64, '#ffd23f', 1, ss(1.2, 1.7, u2));
    }
  }
  cx.restore();
};
"""
MODULE = ''
