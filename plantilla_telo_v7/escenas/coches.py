import math
HOOK_KEYS = ['coches', 'mundo', 'fila']
ASK = '¿CUÁNTAS VUELTAS?'
BTN = ['MÁS DE 100', 'MENOS DE 100']
NUM = 9
SHARE = 'quien cree que hay pocos coches'
FIX = {'para': 'parachoques', 'choques': ''}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[1], S[2], S[3], S[4], O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.3, 1.6, 'wow'], [S[0], S[1], 'wow'], [S[1], S[2], 'point'], [S[2], S[3], 'wow'],
            [S[3], S[4], 'wow'], [S[4], O, 'happy'], [O, T['duration'], 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(0, 'UNOS 1.500 MILLONES', '#ffd23f', '#0a0f1f', 54),
    pill(1, 'PARACHOQUES CON PARACHOQUES', '#4fd8ff', '#0a0f1f', 38),
    pill(2, '≈ 170 VUELTAS A LA TIERRA', '#ffd23f', '#0a0f1f', 44),
    pill(3, 'HASTA LA LUNA Y MÁS', '#4fd8ff', '#0a0f1f', 52),
    pill(4, '≈ 17 VIAJES A LA LUNA', '#3ddc84', '#0a0f1f', 52)])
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
function fmt(n) { return Math.floor(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }

function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
pillT(0, C[1] + 0.3, C[2] - 0.1);
pillT(1, C[2] + 0.3, C[3] - 0.1);
pillT(2, C[3] + 0.3, C[4] - 0.1);
pillT(3, C[4] + 0.3, C[5] - 0.1);
pillT(4, C[5] + 0.3, C[6] - 0.1);
[1, 2, 3, 4, 5, 6].forEach(function (i) { tl.fromTo('#flash', { opacity: i === 3 ? 0.85 : 0.4 }, { opacity: 0, duration: i === 3 ? 0.4 : 0.18, immediateRender: false }, C[i]); });
tl.to('#cj', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[6]);

function bigText(txt, x, y, size, col, sc, a) {
  cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.globalAlpha = a; cx.font = '900 ' + size + 'px "Archivo Black", Impact, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  cx.lineJoin = 'round'; cx.lineWidth = size * 0.16; cx.strokeStyle = 'rgba(5,8,18,0.92)'; cx.strokeText(txt, 0, 0); cx.fillStyle = col; cx.fillText(txt, 0, 0); cx.restore();
}

var CARS = ['#ff3b4e', '#4fd8ff', '#ffd23f', '#3ddc84', '#c06bff', '#ff8a1e', '#e8eef8', '#2f7fe0'];
var VPY = 820, PXU = 500, NC = 90;

function roadScene(t) {
  var g = cx.createLinearGradient(0, 300, 0, VPY + 60); g.addColorStop(0, '#3a8fe0'); g.addColorStop(1, '#cfeaff'); cx.fillStyle = g; cx.fillRect(-100, -100, 1300, VPY + 160);
  cx.fillStyle = '#5a6272'; cx.fillRect(-100, VPY, 1300, 1200);
  var gp = lerp(3.2, 0.12, ss(C[2], C[2] + 1.8, t)), L = 4.5, sp = L + gp, off = t * 9;
  // bordes y rayas de carril
  function gy(Z) { return VPY + 1500 / Z; }
  cx.fillStyle = '#e8eef8';
  for (var m = 0; m < 40; m++) { var Zm = 2.2 + ((m * 3 - off * 0.9) % 120 + 120) % 120; var Zn = Zm + 1.2; if (Zn > 120) continue; var y1 = gy(Zm), y2 = gy(Zn), w1 = 22 / Zm, w2 = 22 / Zn; cx.beginPath(); cx.moveTo(540 - w1, y1); cx.lineTo(540 + w1, y1); cx.lineTo(540 + w2, y2); cx.lineTo(540 - w2, y2); cx.closePath(); cx.fill(); }
  cx.strokeStyle = '#e8eef8'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(540 - 330, VPY + 1500 / 2.2); cx.lineTo(540 - 6, VPY + 1500 / 118); cx.moveTo(540 + 330, VPY + 1500 / 2.2); cx.lineTo(540 + 6, VPY + 1500 / 118); cx.stroke();
  var list = [];
  for (var i = 0; i < NC; i++) { var Z = 2.5 + (((i * sp - off) % (NC * sp)) + NC * sp) % (NC * sp); list.push([Z, i]); }
  list.sort(function (a, b) { return b[0] - a[0]; });
  list.forEach(function (it) {
    var Zn = it[0], i = it[1], Zf = Zn + 4.5, pn = PXU / Zn, pf = PXU / Zf, col = CARS[i % 8];
    var al = Zn > NC * sp * 0.9 ? 1 - (Zn - NC * sp * 0.9) / (NC * sp * 0.1) : 1; if (al <= 0) return;
    var yb = VPY + 1500 / Zn, yfb = VPY + 1500 / Zf, wn = 0.95 * pn, wf = 0.95 * pf, hn = 1.5 * pn, hf = 1.5 * pf;
    cx.save(); cx.globalAlpha = al; cx.lineJoin = 'round'; cx.lineWidth = Math.max(1.2, Math.min(5, pn * 0.025));
    cx.strokeStyle = '#0a0f1f'; cx.fillStyle = col;
    // techo (hacia el fondo)
    cx.beginPath(); cx.moveTo(540 - wn, yb - hn); cx.lineTo(540 + wn, yb - hn); cx.lineTo(540 + wf, yfb - hf); cx.lineTo(540 - wf, yfb - hf); cx.closePath(); cx.fillStyle = col; cx.fill(); cx.stroke();
    // trasera
    cx.fillStyle = col; cx.fillRect(540 - wn, yb - hn, 2 * wn, hn); cx.strokeRect(540 - wn, yb - hn, 2 * wn, hn);
    // luneta
    cx.fillStyle = '#16203a'; cx.fillRect(540 - wn * 0.78, yb - hn * 0.92, wn * 1.56, hn * 0.38);
    // luces y matrícula
    cx.fillStyle = '#ff2a2a'; cx.fillRect(540 - wn * 0.94, yb - hn * 0.42, wn * 0.3, hn * 0.14); cx.fillRect(540 + wn * 0.64, yb - hn * 0.42, wn * 0.3, hn * 0.14);
    cx.fillStyle = '#f4f0d8'; cx.fillRect(540 - wn * 0.22, yb - hn * 0.3, wn * 0.44, hn * 0.14);
    // ruedas
    cx.fillStyle = '#0a0f1f'; cx.fillRect(540 - wn * 0.9, yb - hn * 0.14, wn * 0.26, hn * 0.14); cx.fillRect(540 + wn * 0.64, yb - hn * 0.14, wn * 0.26, hn * 0.14);
    cx.restore();
  });
  if (t >= C[1] && t < C[3]) {
    var n = 1.5e9 * ss(C[1] + 0.3, C[1] + 2.6, t), a = ss(C[1], C[1] + 0.3, t) * (1 - ss(C[2] + 1.6, C[3] - 0.1, t));
    bigText(fmt(n), 540, 772, 90, '#ffd23f', 1, a); bigText('COCHES', 540, 852, 46, '#ffffff', 1, a);
  }
}
var BLOB = [[-0.45, -0.2, 0.22], [0.45, 0.05, 0.26], [-0.05, 0.5, 0.2]];
function stars(t) {
  cx.fillStyle = '#060b1c'; cx.fillRect(-100, -100, 1300, 2100);
  for (var i = 0; i < 70; i++) { cx.fillStyle = 'rgba(255,255,255,' + (0.3 + 0.5 * (0.5 + 0.5 * Math.sin(t * 2 + i))).toFixed(2) + ')'; cx.beginPath(); cx.arc(hs(i) * 1080, 100 + hs(i + 99) * 1700, 2.2, 0, 6.283); cx.fill(); }
}
function earth(x, y, R, lw) {
  var pg = cx.createRadialGradient(x - R * 0.3, y - R * 0.4, R * 0.1, x, y, R); pg.addColorStop(0, '#47b0f5'); pg.addColorStop(1, '#0d4a96');
  cx.fillStyle = pg; cx.beginPath(); cx.arc(x, y, R, 0, 6.283); cx.fill(); cx.lineWidth = lw; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.fillStyle = '#3ddc84'; BLOB.forEach(function (b) { cx.beginPath(); cx.arc(x + b[0] * R, y + b[1] * R, b[2] * R, 0, 6.283); cx.fill(); });
}
function ringScene(t) {
  stars(t);
  var cxc = 540, cyc = 1230, R = 230, n = Math.floor(1 + 169 * ss(C[3] + 0.5, C[4] - 0.7, t));
  function arcs(a0, a1) {
    cx.lineWidth = 1.7; cx.setLineDash([6, 2]);
    for (var k = 0; k < n; k++) { var rx = 250 + k * 1.4; cx.strokeStyle = CARS[k % 8]; cx.beginPath(); cx.ellipse(cxc, cyc, rx, rx * 0.3, 0, a0, a1); cx.stroke(); }
    cx.setLineDash([]);
  }
  arcs(Math.PI, 2 * Math.PI);
  earth(cxc, cyc, R, 8);
  arcs(0, Math.PI);
  var a = ss(C[3] + 0.2, C[3] + 0.6, t);
  bigText(String(n), 540, 770, 130, '#ffd23f', 1, a); bigText('VUELTAS', 540, 880, 52, '#ffffff', 1, a);
}
var DM = 2040;
function moonScene(t) {
  stars(t);
  var p = ss(C[4], C[5] - 0.5, t), cam = lerp(0, DM - 250, p), ex = 540 - cam, mx = 540 + DM - cam, Y = 1250;
  var grow = ss(C[4], C[4] + 2.6, t), endx = ex + 34 + (DM + 1400) * grow;
  // fila de coches
  for (var x = ex + 36; x < endx && x < 1100; x += 18) { if (x < -20) continue; cx.fillStyle = CARS[Math.floor((x - ex) / 18) % 8]; cx.fillRect(x, Y - 6, 15, 12); }
  earth(ex, Y, 34, 5);
  cx.beginPath(); cx.arc(mx, Y, 9.3, 0, 6.283); cx.fillStyle = '#f4efdc'; cx.fill(); cx.lineWidth = 4; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  if (mx > -40 && mx < 1120) bigText('LUNA', mx, Y - 52, 40, '#ffffff', 1, 1);
  if (ex > -60 && ex < 1140) bigText('TIERRA', ex, Y + 70, 36, '#ffffff', 1, 1);
  var km = 384400 * ss(C[4] + 0.2, C[4] + 2.8, t);
  bigText(fmt(km) + ' km', 540, 860, 72, '#ffd23f', 1, ss(C[4], C[4] + 0.4, t));
}
function tripsScene(t) {
  stars(t);
  var u = t - C[5] - 0.3, per = 0.15, cnt = Math.max(0, Math.min(17, Math.floor(u / per + 0.999)));
  cx.beginPath(); cx.arc(130, 780, 22, 0, 6.283); cx.fillStyle = '#2f7fe0'; cx.fill(); cx.lineWidth = 4; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.beginPath(); cx.arc(950, 780, 10, 0, 6.283); cx.fillStyle = '#f4efdc'; cx.fill(); cx.stroke();
  for (var i = 0; i < 17; i++) {
    var y = 840 + i * 44, p = Math.max(0, Math.min(1, (u - i * per) / per));
    cx.fillStyle = 'rgba(255,255,255,0.12)'; cx.fillRect(150, y, 800, 28);
    if (p > 0) { cx.fillStyle = CARS[i % 8]; cx.fillRect(150, y, 800 * p, 28); cx.lineWidth = 3; cx.strokeStyle = '#0a0f1f'; cx.strokeRect(150, y, 800 * p, 28); }
  }
  bigText(String(cnt), 540, 1700, 120, '#ffd23f', 1, 1);
  bigText('VIAJES', 760, 1710, 46, '#ffffff', 1, 1);
}
host.update = function (t) {
  cx.clearRect(0, 0, 1080, 1920);
  if (t >= C[5]) { tripsScene(t); return; }
  if (t >= C[4]) { moonScene(t); return; }
  if (t >= C[3]) { ringScene(t); return; }
  var zs = 1 + 0.04 * (t / END); cx.save(); cx.translate(540, 1100); cx.scale(zs, zs); cx.translate(-540, -1100);
  roadScene(t); cx.restore();
};
"""
MODULE = ''
