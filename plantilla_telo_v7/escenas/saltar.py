import math
HOOK_KEYS = ['todos', 'saltáramos', 'saltaramos', 'vez']
ASK = '¿QUÉ HABRÍAS DICHO?'
BTN = ['TEMBLARÍA', 'NADA']
NUM = 4
SHARE = 'quien cree que la Tierra temblaría'
FIX = {}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[1], S[2], S[3], S[4], S[5], S[6], O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[0] + 1.6, 'point'], [S[1] + 1.4, S[2], 'wow'], [S[2], S[3], 'wow'], [S[3], S[4], 'nope'],
            [S[4], S[5], 'think'], [S[5], S[6], 'wow'], [S[6], O, 'happy'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, '<span id="cnt">0</span>', '#ffd23f', '#0a0f1f', 70),
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, 'UNA MOTA DE POLVO', '#4fd8ff', '#0a0f1f', 48),
    pill(4, 'MENOS QUE UN ÁTOMO', '#ffd23f', '#0a0f1f', 48),
    pill(5, 'SE QUEDA EN SU SITIO', '#3ddc84', '#0a0f1f', 46)])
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
var R0 = 6000, REND = 380, YG = 1700, ZJ = 0.9;
function hs(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
function lerp(a, b, k) { return a + (b - a) * k; }
function wt(re, after) {
  for (var i = 0; i < T.words.length; i++) { var w = T.words[i]; if (w[1] >= after - 0.05 && re.test(w[0].toLowerCase().replace(/[^a-z0-9áéíóúñ]/g, ''))) return w[1]; }
  return null;
}
var J = wt(/^saltan/, C[2]); if (J === null) J = C[2] + 0.6 * (C[3] - C[2]);
var CDW = [wt(/^(tres|3)$/, C[2]), wt(/^(dos|2)$/, C[2]), wt(/^(uno|1)$/, C[2])];
for (var q = 0; q < 3; q++) if (CDW[q] === null) CDW[q] = J - 1.2 + q * 0.4;
var LAND = J + 0.75;
var SHIRT = ['#ff6a3d', '#4fd8ff', '#3ddc84', '#ffd23f', '#c06bff', '#ff5c8a', '#6c8cff', '#ffffff'];
var SKIN = ['#ffd9b3', '#e8b48a', '#c98f63', '#8a5a3a', '#f5c9a0'];

// ---- pills y flashes
function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
pillT(0, C[1] + 0.25, C[2] - 0.1);
pillT(1, C[3] + 0.5, C[4] - 0.1);
pillT(2, C[4] + 0.15, C[5] - 0.1);
pillT(3, C[5] + 0.2, C[6] - 0.1);
pillT(4, C[6] + 1.5, C[7] - 0.1);
pillT(5, C[7] + 0.2, C[8] - 0.1);
[1, 2, 4, 5, 6, 7, 8].forEach(function (i) { tl.fromTo('#flash', { opacity: i === 4 ? 0.8 : 0.4 }, { opacity: 0, duration: i === 4 ? 0.35 : 0.18, immediateRender: false }, C[i]); });
tl.fromTo('#flash', { opacity: 0.7 }, { opacity: 0, duration: 0.25, immediateRender: false }, C[6] + 1.0);
tl.to('#cj', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[8]);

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

// ---- estado de cada persona en el tiempo
function pstate(i, t) {
  var h = hs(i), tj = J + h * 0.05, st = { c: 0, up: 0, tuck: 0, lift: 0, m: 0 };
  if (t < tj - 0.3) { st.c = (t < C[2] ? 0.5 + 0.5 * Math.sin(t * 7 + h * 6.28) : 0.12 + 0.1 * Math.sin(t * 3 + h * 6)) * (t < C[1] ? 0.55 : 0.4); st.up = t < C[1] ? 0.15 + 0.2 * Math.max(0, Math.sin(t * 7 + h * 6.28)) : 0; }
  else if (t < tj) { var u = (t - (tj - 0.3)) / 0.3; st.c = ss(0, 1, u); }
  else if (t < tj + 0.75) { var p = (t - tj) / 0.75; st.lift = 4 * p * (1 - p); st.up = ss(0, 0.25, p) * (1 - ss(0.85, 1, p)); st.tuck = Math.sin(Math.PI * p) * 0.8; st.m = 1; }
  else if (t < tj + 1.1) { st.c = 1 - ss(0, 1, (t - tj - 0.75) / 0.35); }
  return st;
}
var H = 300;
function crowd(t, ox, oy, Zc) {
  for (var r = 8; r >= 0; r--) {
    var k = 1 / (1 + 0.3 * r), sc = Zc * k, sy = oy + 300 * Zc * k;
    var age = (t - LAND) / 0.9;
    for (var c = -24; c <= 24; c++) {
      var i = r * 61 + c + 40, xw = c * 100 + (r % 2) * 50 + (hs(i) - 0.5) * 30, sx = ox + xw * sc;
      if (sx < -90 || sx > 1170) continue;
      if (sc < 0.05) { cx.fillStyle = SHIRT[i & 7]; var w = Math.max(1.6, 36 * sc); cx.fillRect(sx - w / 2, sy - 150 * sc, w, 150 * sc + 1); continue; }
      var st = pstate(i, t);
      if (r < 3 && age > 0 && age < 1 && sc > 0.25) { cx.fillStyle = 'rgba(210,225,255,' + (0.45 * (1 - age)).toFixed(2) + ')'; cx.beginPath(); cx.ellipse(sx, sy, (30 + 110 * age) * sc, (10 + 22 * age) * sc, 0, 0, 6.283); cx.fill(); }
      fig(sx, sy - st.lift * H * sc, sc, st.c, st.up, st.tuck, SHIRT[i & 7], SKIN[(i >> 3) % 5], st.m || (t >= C[2] && t < J - 0.2 ? 0.6 : 0), hs(i + 9) + t * 0.4);
    }
  }
}

var CONT = [[[-0.62, -0.55], [-0.35, -0.7], [-0.12, -0.6], [-0.2, -0.35], [-0.3, -0.2], [-0.45, -0.05], [-0.55, -0.25], [-0.7, -0.35]],
  [[-0.4, 0.05], [-0.2, 0.1], [-0.12, 0.35], [-0.25, 0.65], [-0.35, 0.45], [-0.45, 0.2]],
  [[0.1, -0.1], [0.35, -0.15], [0.5, 0.05], [0.38, 0.4], [0.22, 0.55], [0.12, 0.3], [0.05, 0.05]],
  [[0.08, -0.5], [0.3, -0.55], [0.4, -0.35], [0.18, -0.28], [0.02, -0.3]],
  [[0.45, -0.55], [0.75, -0.4], [0.8, -0.1], [0.6, -0.12], [0.5, -0.3]]];
function mix(a, b, k) { return 'rgb(' + [0, 1, 2].map(function (j) { return Math.round(a[j] + (b[j] - a[j]) * k); }).join(',') + ')'; }

function world(t) {
  var w = { k: 0, R: R0, Z: 1, yh: 0, zoom: 1 };
  if (t < C[1]) w.Z = 1.75 + 0.12 * (t / C[1]);
  else if (t < C[2]) w.Z = lerp(1.87, ZJ, ss(C[1] + 0.2, C[2] - 0.8, t));
  else if (t < C[3]) w.Z = ZJ;
  else if (t < C[4]) {
    w.k = ss(C[3] + 0.15, C[4] - 1.3, t);
    w.R = R0 * Math.pow(REND / R0, w.k); w.Z = ZJ * Math.pow(w.R / R0, 1.4);
  } else { w.k = 1; w.R = REND; w.Z = ZJ * Math.pow(REND / R0, 1.4); }
  w.yh = w.k > 0 ? lerp(YG - 300 * ZJ, 810, w.k) : YG - 300 * w.Z;
  if (t >= C[4] && t >= C[5] && w.k === 1) w.yh = 810;
  if (t >= C[6] && t < C[6] + 1.35) { var u = (t - C[6]) / 1.35; w.zoom = Math.exp(Math.log(70) * ss(0, 1, u)); }
  return w;
}
function shakeAmp(t) {
  if (t < J) return 1.5 * (t > J - 0.6 ? 1 : 0);
  if (t < C[4]) return t < LAND ? 4 : 30 * Math.exp(-(t - LAND) * 0.12);
  return 0;
}
function stars(t, a) {
  if (a < 0.02) return;
  for (var i = 0; i < 80; i++) { var x = hs(i) * 1080, y = 20 + hs(i + 99) * 1700, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); cx.fillStyle = 'rgba(255,255,255,' + (a * (0.35 + 0.5 * tw)).toFixed(2) + ')'; cx.fillRect(x, y, 3, 3); }
}
var HC = ['#f2d8b0', '#e8b48a', '#f7e4c4', '#d9c2a0', '#ffd9b3', '#e0a38a', '#cfe3f0'];
function house(x, w, h, col) {
  cx.lineWidth = 9; cx.strokeStyle = '#0a0f1f'; cx.lineJoin = 'round';
  cx.fillStyle = col; cx.fillRect(x - w / 2, -h, w, h); cx.strokeRect(x - w / 2, -h, w, h);
  cx.fillStyle = '#b5533c'; cx.beginPath(); cx.moveTo(x - w / 2 - 14, -h); cx.lineTo(x, -h - w * 0.38); cx.lineTo(x + w / 2 + 14, -h); cx.closePath(); cx.fill(); cx.stroke();
  cx.fillStyle = '#5b3a29'; cx.fillRect(x - 20, -74, 40, 74);
  cx.fillStyle = '#7fc6ff'; var ny = Math.max(1, Math.floor(h / 150));
  for (var r = 0; r < ny; r++) { cx.fillRect(x - w / 2 + 24, -h + 30 + r * 120, 36, 52); cx.fillRect(x + w / 2 - 60, -h + 30 + r * 120, 36, 52); }
}
function town(ox, oy, Zc, a) {
  var sc = Zc * 0.34; if (a < 0.01 || sc < 0.02) return;
  cx.save(); cx.globalAlpha = a; cx.translate(ox, oy + 4); cx.scale(sc, sc);
  cx.fillStyle = 'rgba(95,170,120,0.6)'; cx.beginPath(); cx.moveTo(-3200, 0);
  for (var x = -3200; x <= 3200; x += 100) cx.lineTo(x, -(300 + 130 * Math.sin(x * 0.0021 + 1.3) + 70 * Math.sin(x * 0.0057)));
  cx.lineTo(3200, 0); cx.closePath(); cx.fill();
  for (var i = -14; i <= 14; i++) { if (i === -3) continue; var h = hs(i + 50); house(i * 260 + (h - 0.5) * 40, 190 + h * 80, 260 + hs(i + 7) * 230, HC[(i + 20) % 7]); }
  // iglesia
  cx.lineWidth = 9; cx.strokeStyle = '#0a0f1f'; cx.fillStyle = '#f2e6cf'; cx.fillRect(-865, -780, 180, 780); cx.strokeRect(-865, -780, 180, 780);
  cx.fillStyle = '#7c4a3a'; cx.beginPath(); cx.moveTo(-885, -780); cx.lineTo(-775, -1010); cx.lineTo(-665, -780); cx.closePath(); cx.fill(); cx.stroke();
  cx.fillStyle = '#2b2f45'; cx.beginPath(); cx.arc(-775, -690, 42, Math.PI, 0); cx.lineTo(-733, -620); cx.lineTo(-817, -620); cx.closePath(); cx.fill();
  cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(-775, -540, 40, 0, 6.283); cx.fill(); cx.stroke();
  cx.lineWidth = 6; cx.beginPath(); cx.moveTo(-775, -540); cx.lineTo(-775, -566); cx.moveTo(-775, -540); cx.lineTo(-756, -532); cx.stroke();
  [-1350, 760, 1500].forEach(function (tx) { cx.fillStyle = '#6b4226'; cx.fillRect(tx - 14, -130, 28, 130); cx.fillStyle = '#2f9e57'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 8; cx.beginPath(); cx.arc(tx, -190, 100, 0, 6.283); cx.fill(); cx.stroke(); cx.fillStyle = '#38b866'; cx.beginPath(); cx.arc(tx - 40, -225, 52, 0, 6.283); cx.fill(); });
  cx.restore();
}
function sky(t, oy, a) {
  if (a < 0.01) return;
  cx.save(); cx.globalAlpha = a;
  var g = cx.createLinearGradient(0, 300, 0, oy); g.addColorStop(0, '#2f7fd8'); g.addColorStop(1, '#c4eaff'); cx.fillStyle = g; cx.fillRect(-90, -90, 1260, oy + 130);
  var sg = cx.createRadialGradient(880, oy - 430, 10, 880, oy - 430, 260); sg.addColorStop(0, 'rgba(255,247,190,0.95)'); sg.addColorStop(1, 'rgba(255,247,190,0)'); cx.fillStyle = sg; cx.beginPath(); cx.arc(880, oy - 430, 260, 0, 6.283); cx.fill();
  cx.fillStyle = '#fff6c2'; cx.beginPath(); cx.arc(880, oy - 430, 62, 0, 6.283); cx.fill();
  for (var i = 0; i < 7; i++) {
    var cxp = ((hs(i + 20) * 1500 + t * (10 + 5 * hs(i))) % 1500) - 210, cyp = oy - 700 + hs(i + 31) * 420, sz = 0.8 + hs(i + 41) * 0.7;
    cx.fillStyle = 'rgba(255,255,255,0.93)'; cx.beginPath();
    cx.ellipse(cxp, cyp, 120 * sz, 44 * sz, 0, 0, 6.283); cx.ellipse(cxp - 80 * sz, cyp + 12 * sz, 80 * sz, 36 * sz, 0, 0, 6.283); cx.ellipse(cxp + 85 * sz, cyp + 10 * sz, 90 * sz, 38 * sz, 0, 0, 6.283); cx.ellipse(cxp + 10 * sz, cyp - 30 * sz, 80 * sz, 44 * sz, 0, 0, 6.283); cx.fill();
  }
  cx.restore();
}
function drawGlobe(t, w) {
  var ox = 540, oy = w.yh, R = w.R * w.zoom, Zc = w.Z * w.zoom, ccy = oy + R;
  var sh = shakeAmp(t), dx = sh * (Math.sin(t * 83) + 0.5 * Math.sin(t * 47 + 1)), dy = sh * 0.8 * Math.sin(t * 71 + 2);
  cx.save(); cx.translate(dx, dy);
  var skyA = 1 - ss(0.04, 0.6, w.k), gk = ss(0.12, 0.85, w.k), ocean = ss(0.55, 0.95, w.k);
  if (t < C[4]) sky(t, oy, skyA);
  stars(t, ss(0.25, 0.8, w.k) * (w.zoom > 1.5 ? 0 : 1));
  if (t >= C[3] && t < C[4]) {
    var sp = Math.sin(Math.PI * ss(C[3] + 0.1, C[4] - 1.0, t)) * 0.35;
    cx.strokeStyle = 'rgba(255,255,255,' + sp.toFixed(2) + ')'; cx.lineWidth = 5; cx.beginPath();
    for (var i = 0; i < 28; i++) { var an = hs(i + 3) * 6.283, r1 = 330 + hs(i) * 250, r2 = r1 + 260 + 280 * hs(i + 5); cx.moveTo(540 + Math.cos(an) * r1, 1200 + Math.sin(an) * r1 * 1.4); cx.lineTo(540 + Math.cos(an) * r2, 1200 + Math.sin(an) * r2 * 1.4); }
    cx.stroke();
  }
  if (R < 2500) { cx.beginPath(); cx.arc(540, ccy, R * 1.07, 0, 6.283); cx.fillStyle = 'rgba(79,216,255,' + (0.16 * ocean).toFixed(3) + ')'; cx.fill(); }
  cx.beginPath(); cx.arc(540, ccy, R, 0, 6.283);
  if (R < 2500) { var g = cx.createRadialGradient(540 - R * 0.35, ccy - R * 0.35, R * 0.1, 540, ccy, R); g.addColorStop(0, mix([222, 204, 172], [48, 150, 240], gk)); g.addColorStop(1, mix([160, 140, 108], [16, 60, 150], gk)); cx.fillStyle = g; }
  else cx.fillStyle = mix([196, 176, 142], [29, 111, 214], gk);
  cx.fill(); cx.lineWidth = 8; cx.strokeStyle = 'rgba(160,230,255,' + (0.1 + 0.55 * gk).toFixed(2) + ')'; cx.stroke();
  cx.save(); cx.beginPath(); cx.arc(540, ccy, R, 0, 6.283); cx.clip();
  // adoquines en perspectiva
  if (w.k < 0.4 && Zc > 0.3) {
    cx.strokeStyle = 'rgba(110,90,62,' + (0.35 * (1 - gk)).toFixed(2) + ')'; cx.lineWidth = 3; cx.beginPath();
    for (var q = -9; q <= 9; q++) { cx.moveTo(540, oy); cx.lineTo(540 + q * 330, 1990); }
    for (var rq = 0; rq < 9; rq++) { var yy = oy + 300 * Zc / (1 + 0.3 * rq); cx.moveTo(0, yy); cx.lineTo(1080, yy); }
    cx.stroke();
  }
  if (ocean > 0.02 && R < 2500) {
    cx.fillStyle = 'rgba(61,220,132,' + (0.9 * ocean).toFixed(2) + ')';
    CONT.forEach(function (p) { cx.beginPath(); p.forEach(function (q, j) { var X = 540 + q[0] * R, Y = ccy + q[1] * R; if (j) cx.lineTo(X, Y); else cx.moveTo(X, Y); }); cx.closePath(); cx.fill(); });
  }
  // ondas del temblor imaginado (desde el aterrizaje, se esparcen por el planeta)
  if (t > LAND && t < C[4]) {
    for (var n = 0; n < 7; n++) {
      var ag = t - LAND - n * 0.24; if (ag < 0) continue; var rr = ag * 650, al = Math.max(0, 0.95 - ag * 0.42);
      cx.lineWidth = Math.max(3, 17 - ag * 4.5);
      cx.strokeStyle = 'rgba(255,' + (59 + n * 22) + ',78,' + (al * (1 - ss(0.1, 0.35, w.k))).toFixed(2) + ')'; cx.beginPath(); cx.ellipse(540, oy + 300 * Zc * 0.5, rr * 1.35, rr * 0.3, 0, 0, 6.283); cx.stroke();
      cx.strokeStyle = 'rgba(255,' + (59 + n * 22) + ',78,' + (al * ss(0.1, 0.35, w.k)).toFixed(2) + ')'; cx.beginPath(); cx.arc(ox, oy, rr, 0, 6.283); cx.stroke();
    }
  }
  cx.restore();
  // pueblo y gente: desaparecen al alejarse
  town(ox, oy, Zc, 1 - ss(0.0, 0.3, w.k));
  var ca = 1 - ss(0.02, 0.2, w.k);
  if (ca > 0.01) { cx.save(); cx.globalAlpha = ca; crowd(t, ox, oy, Zc); cx.restore(); }
  cx.restore();
  return { ox: ox, oy: oy };
}
function pop(t0, t, d) { var u = cl((t - t0) / (d || 0.25), 0, 1); return u < 1 ? 1 + 0.6 * Math.sin(u * Math.PI) - 0.6 * u * 0 : 1; }
function bigText(txt, x, y, size, col, sc, a) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.globalAlpha = a; cx.font = '900 ' + size + 'px "Archivo Black", Impact, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  cx.lineJoin = 'round'; cx.lineWidth = size * 0.16; cx.strokeStyle = 'rgba(5,8,18,0.92)'; cx.strokeText(txt, 0, 0); cx.fillStyle = col; cx.fillText(txt, 0, 0); cx.restore();
}
function atomScene(t, u) {
  // fondo de átomo
  cx.fillStyle = 'rgba(8,14,32,0.92)'; cx.fillRect(0, 0, 1080, 1920);
  var ac = 1030, ar = 230, tt = t - C[6];
  var gr = cx.createRadialGradient(540, ac, 10, 540, ac, ar * 1.25); gr.addColorStop(0, 'rgba(79,216,255,0.75)'); gr.addColorStop(0.55, 'rgba(79,216,255,0.32)'); gr.addColorStop(1, 'rgba(79,216,255,0)');
  cx.fillStyle = gr; cx.beginPath(); cx.arc(540, ac, ar * 1.25, 0, 6.283); cx.fill();
  cx.setLineDash([14, 12]); cx.strokeStyle = 'rgba(255,255,255,0.45)'; cx.lineWidth = 4; cx.beginPath(); cx.arc(540, ac, ar * 0.8, 0, 6.283); cx.stroke(); cx.setLineDash([]);
  var an = tt * 5; cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(540 + Math.cos(an) * ar * 0.8, ac + Math.sin(an) * ar * 0.8, 15, 0, 6.283); cx.fill();
  cx.fillStyle = '#ff3b4e'; cx.beginPath(); cx.arc(540, ac, 18, 0, 6.283); cx.fill(); cx.lineWidth = 4; cx.strokeStyle = '#fff'; cx.stroke();
  bigText('ÁTOMO DE HIDRÓGENO', 540, 1325, 46, '#ffffff', 1, 1);
  // regla: ancho de 1 átomo
  cx.strokeStyle = '#ffd23f'; cx.lineWidth = 8; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(310, 1262); cx.lineTo(770, 1262); cx.moveTo(310, 1248); cx.lineTo(310, 1276); cx.moveTo(770, 1248); cx.lineTo(770, 1276); cx.stroke();
  // superficie de la Tierra que baja menos que el átomo
  var p = cl((t - (C[6] + 1.8)) / 1.5, 0, 1), d = 66 * Math.sin(Math.PI * p);
  cx.fillStyle = '#1f6b57'; cx.fillRect(0, 1530 + d, 1080, 400);
  cx.fillStyle = '#3ddc84'; cx.fillRect(0, 1530 + d, 1080, 12);
  cx.setLineDash([16, 12]); cx.strokeStyle = 'rgba(255,255,255,0.6)'; cx.lineWidth = 4; cx.beginPath(); cx.moveTo(0, 1530); cx.lineTo(1080, 1530); cx.stroke(); cx.setLineDash([]);
  if (d > 4) { cx.strokeStyle = '#ff3b4e'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(930, 1530); cx.lineTo(930, 1530 + d); cx.moveTo(914, 1530 + d); cx.lineTo(946, 1530 + d); cx.stroke(); bigText('BAJA ESTO', 930, 1500, 34, '#ff7a86', 1, 1); }
  bigText('LA TIERRA', 540, 1660, 54, '#ffffff', 1, 1); bigText('apenas se nota', 540, 1740, 38, '#cfe6ff', 1, 1);
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  var w = world(t);
  var inAtom = t >= C[6] + 1.0 && t < C[7];
  if (!inAtom) {
    var P = drawGlobe(t, w);
    // cuenta atrás y ¡YA!
    if (t >= C[2] && t < LAND) {
      var lab = ['3', '2', '1'];
      for (var n = 0; n < 3; n++) { var t0 = CDW[n], t1 = n < 2 ? CDW[n + 1] : J - 0.05; if (t >= t0 - 0.02 && t < t1) { var u = (t - t0) / 0.3; bigText(lab[n], 540, 1010, 420, '#ffd23f', 1 + 0.5 * Math.max(0, 1 - u * 3), 1); } }
      if (t >= J - 0.05 && t < J + 0.7) { bigText('¡YA!', 540, 1010, 300, '#ff6a3d', 1 + 0.25 * Math.max(0, 1 - (t - J) * 4), 1 - ss(J + 0.4, J + 0.7, t)); }
    }
    // destello rojo del temblor imaginado
    if (t > C[3] + 0.3 && t < C[4]) { cx.fillStyle = 'rgba(255,59,78,' + (0.1 + 0.07 * Math.sin(t * 30)).toFixed(3) + ')'; cx.fillRect(0, 0, 1080, 1920); }
    if (t > LAND && t < LAND + 0.25) { cx.fillStyle = 'rgba(255,255,255,' + (0.4 * (1 - (t - LAND) / 0.25)).toFixed(2) + ')'; cx.fillRect(0, 0, 1080, 1920); }
    // aviso sobre la mota
    if (t >= C[5] && t < C[6] + 1.0 && w.zoom < 1.5) {
      var uu = Math.max(0, t - C[5]), rr = 34 + 7 * Math.sin(t * 6); cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(P.ox, P.oy - 3, 3.5, 0, 6.283); cx.fill(); cx.strokeStyle = '#4fd8ff'; cx.lineWidth = 7; cx.beginPath(); cx.arc(P.ox, P.oy - 2, rr, 0, 6.283); cx.stroke();
      cx.beginPath(); cx.moveTo(540, 700); cx.lineTo(540, P.oy - rr - 6); cx.stroke();
    }
    if (t >= C[7] && t < C[8] + 3) { // visto bueno
      var ck = ss(C[7] + 0.3, C[7] + 0.6, t); cx.save(); cx.globalAlpha = ck; cx.translate(540, 1190); cx.scale(0.6 + 0.4 * ck, 0.6 + 0.4 * ck); cx.fillStyle = '#3ddc84'; cx.beginPath(); cx.arc(0, 0, 120, 0, 6.283); cx.fill(); cx.lineWidth = 12; cx.strokeStyle = '#fff'; cx.stroke();
      cx.lineWidth = 26; cx.lineCap = 'round'; cx.lineJoin = 'round'; cx.strokeStyle = '#0a0f1f'; cx.beginPath(); cx.moveTo(-52, 4); cx.lineTo(-14, 44); cx.lineTo(56, -40); cx.stroke(); cx.restore();
    }
    if (w.zoom > 1.01) { cx.fillStyle = 'rgba(255,255,255,' + (0.35 * ss(0.8, 1.35, t - C[6]) ).toFixed(2) + ')'; cx.fillRect(0, 0, 1080, 1920); }
  } else atomScene(t, 0);
  // contador de población
  var cn = ss(C[1] + 0.35, C[2] - 0.7, t), v = Math.round(8000000000 * cn);
  var el = $('cnt'); if (el) el.textContent = String(v).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
};
"""
MODULE = ''
