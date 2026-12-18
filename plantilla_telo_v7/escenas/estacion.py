import re
# Cosa nº 15: rompemitos. Los astronautas no flotan por falta de gravedad (multiplano en canvas)
# NASA "What Is Microgravity?": a la altura de la estación la gravedad es ~90 % de la de superficie; flotan porque están en
# caída libre; la estación va a 17.500 mph (≈28.000 km/h). Cálculo propio: 70 kg en el suelo -> ≈62 kg a 400 km (factor 0,885).
HOOK_KEYS = ['astronautas', 'no', 'flotan', 'gravedad']
ASK = '¿LO SABÍAS?'
BTN = ['🤯', '😎']
NUM = 15
SHARE = 'quien cree que en el espacio no hay gravedad'
FIX = {'90%.': '90 %.', 'Andáselo': 'Mándaselo', 'Pándaselo': 'Mándaselo', 'Bándaselo': 'Mándaselo', 'Onde': 'Donde'}

def _w(T, pat, after, fb):
    for w in T['words']:
        if w[1] >= after - 0.05 and re.fullmatch(pat, re.sub(r'[^\wáéíóúñ]', '', w[0].lower())): return w[1]
    return fb

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, _w(T, 'te', 2.4, T['intro'][1] - 1.5), S[0], _w(T, 'casi', S[0], S[0] + 1.9), S[1], _w(T, 'pesarías', S[1], S[1] + 3.0),
            S[2], _w(T, 'porque', S[2] + 0.4, S[2] + 1.0), S[3], _w(T, '28|veintiocho', S[3], S[3] + 1.5), S[4], _w(T, 'pero', S[4], S[4] + 1.6),
            S[5], _w(T, 'por', S[5] + 1.0, S[5] + 2.0), O]

def TIMING(T):
    O = T['outro'][0]; q = _w(T, 'lo', O + 0.5, O + 2.6)
    return {'share': 0.05, 'ask': q - O - 0.05, 'btn': q - O + 0.3}

def MOODS(T):
    c = CUTS(T); D = T['duration']
    return [[0.3, c[1], 'nope'], [c[1], c[2], 'wow'], [c[2], c[4], 'point'], [c[4], c[6], 'wow'], [c[6], c[7], 'think'], [c[7], c[8], 'point'],
            [c[8], c[10], 'wow'], [c[10], c[12], 'think'], [c[12], c[14], 'happy'], [c[14], D, 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(1, 'GRAVEDAD ≈ 90 %', '#ffd23f', '#0a0f1f', 56),
    pill(2, 'TORRE DE 400 KM', '#4fd8ff', '#0a0f1f', 52),
    pill(3, 'CAYENDO TODO EL RATO', '#ff6a3d', '#fff', 48),
    pill(4, '28.000 KM/H', '#ffd23f', '#0a0f1f', 60),
    pill(5, 'SIEMPRE ESQUIVA EL SUELO', '#c06bff', '#fff', 44),
    pill(6, 'CAEN JUNTOS', '#3ddc84', '#0a0f1f', 58)]) + '<div id="guard">🔖 GUÁRDALO</div>'

CSS = r"""
#cj { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 34px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; z-index:5; }
#share { top:640px !important; font-size:44px !important; }
#ask { top:830px !important; }
#yesno { top:1000px !important; }
#yesno div { width:250px !important; font-size:84px !important; padding:10px 0 !important; }
#guard { position:absolute; left:50%; top:1170px; padding:12px 30px; border-radius:20px; background:#fff; color:#0a0f1f; font-family:var(--title); font-size:46px; border:6px solid #3ddc84; box-shadow:0 10px 0 rgba(0,0,0,.4); opacity:0; white-space:nowrap; }
"""

JS = r"""
var C = __CUTS__, END = T.duration, O = C[14];
""" + open('/home/claude/noche/escenas/kit8.js').read() + r"""
pillT(1, C[2] + 0.3, C[4]); pillT(2, C[4] + 0.3, C[6]); pillT(3, C[7] + 0.1, C[8]); pillT(4, C[9] + 0.2, C[10]);
pillT(5, C[11] + 0.2, C[12]); pillT(6, C[12] + 0.6, C[14]);
flashes([2, 7]); guardalo(O + 0.9);
tl.to('#cj', { opacity: 0.32, duration: 0.3, immediateRender: false }, O);
function iss(x, y, s, rot) {
  cx.save(); cx.translate(x, y); cx.rotate(rot || 0); cx.scale(s, s); cx.lineJoin = 'round';
  cx.fillStyle = '#c9d4ea'; cx.fillRect(-420, -10, 840, 20); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.strokeRect(-420, -10, 840, 20);
  [-380, -270, 270, 380].forEach(function (px) { for (var sd = -1; sd <= 1; sd += 2) { var y0 = sd < 0 ? -230 : 20; cx.fillStyle = '#d98a2b'; cx.fillRect(px - 42, y0, 84, 210); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 5; cx.strokeRect(px - 42, y0, 84, 210); cx.strokeStyle = 'rgba(80,40,10,0.6)'; cx.lineWidth = 2; cx.beginPath(); for (var g = 1; g < 6; g++) { cx.moveTo(px - 42, y0 + g * 35); cx.lineTo(px + 42, y0 + g * 35); } cx.moveTo(px, y0); cx.lineTo(px, y0 + 210); cx.stroke(); } });
  cx.fillStyle = '#f2f4f8'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 5;
  [[-150, 30, 300, 56], [-40, -120, 80, 250], [100, 0, 130, 50]].forEach(function (r) { rrect(r[0], r[1] - r[3] / 2 + (r[1] === -120 ? r[3] / 2 : 0), r[2], r[3], 20); cx.fill(); cx.stroke(); });
  cx.fillStyle = '#e6ecf5'; cx.fillRect(-90, 60, 120, 40); cx.strokeRect(-90, 60, 120, 40);
  cx.restore();
}
function module(t, dark) {
  var vx = 540, vy = 1180;
  cx.fillStyle = '#c7ced9'; cx.fillRect(-200, -200, 1480, 2320);
  var L = [[-200, 560], [1280, 560], [1280, 1900], [-200, 1900]], I = [[400, 1060], [680, 1060], [680, 1300], [400, 1300]];
  var cols = ['#dfe4ec', '#b9c1ce', '#aab3c2', '#cfd5df'];
  for (var k = 0; k < 4; k++) { var a = L[k], b = L[(k + 1) % 4], c = I[(k + 1) % 4], d = I[k]; cx.fillStyle = cols[k]; cx.beginPath(); cx.moveTo(a[0], a[1]); cx.lineTo(b[0], b[1]); cx.lineTo(c[0], c[1]); cx.lineTo(d[0], d[1]); cx.closePath(); cx.fill(); }
  cx.fillStyle = '#1a2235'; cx.fillRect(400, 1060, 280, 240);
  cx.strokeStyle = 'rgba(60,70,90,0.45)'; cx.lineWidth = 4; cx.beginPath();
  for (var r = 1; r < 6; r++) { var f = Math.pow(r / 6, 1.6); for (k = 0; k < 4; k++) { var p0 = [lerp(L[k][0], I[k][0], f), lerp(L[k][1], I[k][1], f)], p1 = [lerp(L[(k + 1) % 4][0], I[(k + 1) % 4][0], f), lerp(L[(k + 1) % 4][1], I[(k + 1) % 4][1], f)]; cx.moveTo(p0[0], p0[1]); cx.lineTo(p1[0], p1[1]); } }
  cx.stroke();
  // portátil y asideros
  cx.fillStyle = '#2b2f45'; cx.save(); cx.translate(170, 1350); cx.rotate(-0.4); cx.fillRect(-70, -50, 140, 90); cx.fillStyle = '#4fd8ff'; cx.fillRect(-60, -42, 120, 70); cx.restore();
  cx.strokeStyle = '#ffd23f'; cx.lineWidth = 12; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(840, 760); cx.lineTo(960, 820); cx.moveTo(120, 820); cx.lineTo(230, 760); cx.stroke();
  // ventana con la Tierra
  cx.save(); cx.beginPath(); cx.arc(540, 1180, 95, 0, 6.283); cx.clip(); space(t, 1, 0, 0); earth(540, 1480, 300, t * 0.1, { glow: false, line: false }); cx.restore();
  cx.lineWidth = 12; cx.strokeStyle = '#7a8198'; cx.beginPath(); cx.arc(540, 1180, 95, 0, 6.283); cx.stroke();
  if (dark) { cx.fillStyle = 'rgba(5,8,18,' + dark + ')'; cx.fillRect(-200, -200, 1480, 2320); }
}
function astronaut(x, y, s, rot, t, mouth) { cx.save(); cx.translate(x, y); cx.rotate(rot); fig(0, 95 * s, s, 0.25 + 0.15 * Math.sin(t * 1.7), 0.45 + 0.2 * Math.sin(t * 1.3), 0.3, '#4f6bd8', '#ffd9b3', mouth || 0, t * 0.3); cx.restore(); }
function floaters(t, k) {
  var items = [[230, 900, '#ff6a3d'], [860, 1000, '#3ddc84'], [300, 1500, '#ffd23f'], [800, 1560, '#4fd8ff']];
  items.forEach(function (it, j) { var x = it[0] + 30 * Math.sin(t * 0.9 + j), y = it[1] + 25 * Math.cos(t * 0.7 + j * 2); cx.save(); cx.translate(x, y); cx.rotate(t * (0.5 + j * 0.2)); cx.fillStyle = it[2]; if (j === 1) { cx.beginPath(); cx.ellipse(0, 0, 34 + 4 * Math.sin(t * 4), 28 - 4 * Math.sin(t * 4), 0, 0, 6.283); cx.fillStyle = 'rgba(120,210,255,0.85)'; cx.fill(); } else { cx.fillRect(-40, -9, 80, 18); } cx.lineWidth = 4; cx.strokeStyle = '#0a0f1f'; cx.strokeRect(j === 1 ? 0 : -40, j === 1 ? 0 : -9, j === 1 ? 0 : 80, j === 1 ? 0 : 18); cx.restore(); });
}
function limb(t, y, R, rot) { earth(540, y + R, R, rot, { glow: true }); }
function qmarks(t) { for (var j = 0; j < 3; j++) { var a = (t * 0.8 + j / 3) % 1; bigText('?', 380 + j * 160, 1000 - a * 200, 90, '#ffd23f', 1, Math.sin(a * Math.PI)); } }
function speedLines(t, dirx, diry, a) { cx.strokeStyle = 'rgba(255,255,255,' + (a || 0.5) + ')'; cx.lineWidth = 5; cx.beginPath(); for (var j = 0; j < 40; j++) { var px = hs(j) * 1300 - 100, py = hs(j + 5) * 1500 + 600, off = ((t * 1800 + hs(j + 9) * 2000) % 2000) - 1000; cx.moveTo(px + dirx * off, py + diry * off); cx.lineTo(px + dirx * (off + 140), py + diry * (off + 140)); } cx.stroke(); }
host.update = function (t) {
  camOff(); cx.clearRect(0, 0, 1080, 1920);
  var sh = shot(t), i = sh.i, lt = sh.lt, u = sh.u;
  if (i === 0 || i === 6 || i === 13 || i === 14) {
    camOn(t, sh, 540, 1200); module(t, 0);
    floaters(t);
    astronaut(540 + 40 * Math.sin(t * 0.8), 1150 + 30 * Math.sin(t * 1.1), 1.9, 0.5 * Math.sin(t * 0.6) + (i === 0 ? t * 0.4 : 0), t, i === 6 ? 0.5 : 0);
    if (i === 0) { bigText('0 G?', 820, 1700, 110, '#ff3b4e', 1 + 0.06 * Math.sin(t * 8), ss(0.4, 0.8, t)); }
    if (i === 6) qmarks(t);
    if (i === 13) { var ck = ss(0.2, 0.5, lt); cx.save(); cx.globalAlpha = ck; cx.translate(820, 1650); cx.scale(0.6 + 0.4 * ck, 0.6 + 0.4 * ck); cx.fillStyle = '#3ddc84'; cx.beginPath(); cx.arc(0, 0, 100, 0, 6.283); cx.fill(); cx.lineWidth = 10; cx.strokeStyle = '#fff'; cx.stroke(); cx.lineWidth = 22; cx.lineCap = 'round'; cx.strokeStyle = '#0a0f1f'; cx.beginPath(); cx.moveTo(-44, 4); cx.lineTo(-12, 38); cx.lineTo(48, -34); cx.stroke(); cx.restore(); }
  } else if (i === 1) {
    var z = Math.exp(Math.log(0.35) * ss(0, 1, u)); cx.setTransform(z, 0, 0, z, 540 - 540 * z, 1150 - 1150 * z);
    space(t, 1, 0, 0); limb(t, 1700, 2600, t * 0.05); iss(540, 1150, 1.25, -0.08);
    camOff(); if (u < 0.25) { cx.fillStyle = 'rgba(255,255,255,' + (0.6 * (1 - u / 0.25)).toFixed(2) + ')'; cx.fillRect(0, 0, 1080, 1920); }
  } else if (i === 2) {
    camOn(t, sh, 540, 1300); space(t, 1, lt * 20, 0); limb(t, 1550, 2400, t * 0.05);
    iss(540, 950, 0.45, -0.05);
    for (var a = 0; a < 3; a++) { var ph = (lt * 1.2 + a / 3) % 1; arrow(540 + (a - 1) * 180, 1050 + ph * 160, 540 + (a - 1) * 180, 1170 + ph * 160, 'rgba(255,210,63,' + Math.sin(ph * Math.PI).toFixed(2) + ')', 18); }
    cx.strokeStyle = '#4fd8ff'; cx.lineWidth = 6; cx.setLineDash([14, 10]); cx.beginPath(); cx.moveTo(920, 960); cx.lineTo(920, 1550); cx.stroke(); cx.setLineDash([]);
    smallText('400 KM', 920, 1260, 48, '#4fd8ff', 1);
  } else if (i === 3) {
    camOn(t, sh, 540, 1250);
    var bg = cx.createLinearGradient(0, 650, 0, 1900); bg.addColorStop(0, '#1a2647'); bg.addColorStop(1, '#0a0f1f'); cx.fillStyle = bg; cx.fillRect(-200, -200, 1480, 2320);
    var f = 0.9 * ss(0.05, 0.8, u);
    cx.lineCap = 'butt'; cx.lineWidth = 70; cx.strokeStyle = 'rgba(255,255,255,0.12)'; cx.beginPath(); cx.arc(540, 1350, 330, Math.PI, 2 * Math.PI); cx.stroke();
    cx.strokeStyle = '#ffd23f'; cx.beginPath(); cx.arc(540, 1350, 330, Math.PI, Math.PI + Math.PI * f); cx.stroke();
    var na = Math.PI + Math.PI * f; cx.strokeStyle = '#fff'; cx.lineWidth = 14; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(540, 1350); cx.lineTo(540 + Math.cos(na) * 280, 1350 + Math.sin(na) * 280); cx.stroke();
    bigText(Math.round(f * 100) + ' %', 540, 1250, 150, '#ffd23f', 1 + (u > 0.8 ? 0.15 * Math.max(0, 1 - (u - 0.8) * 8) : 0), 1);
    smallText('EN EL SUELO: 100 %', 540, 1460, 48, '#cfe6ff', 1); smallText('EN LA ESTACIÓN: ≈90 %', 540, 1540, 52, '#ffd23f', ss(0.6, 0.8, u));
  } else if (i === 4) {
    var up = ss(0, 1, u), off = up * 2600;
    camOn(t, sh, 540, 1200);
    var sky = cx.createLinearGradient(0, -2000 + off, 0, 1900 + off); sky.addColorStop(0, '#04060e'); sky.addColorStop(0.45, '#0b1a44'); sky.addColorStop(1, '#8fd0ff');
    cx.fillStyle = sky; cx.fillRect(-200, -200, 1480, 2320); space(t, up, 0, 0);
    cx.save(); cx.translate(0, off);
    cx.fillStyle = '#3fbf6a'; cx.fillRect(-200, 1750, 1480, 400);
    for (var b = 0; b < 9; b++) { var h = 120 + hs(b) * 200; cx.fillStyle = ['#f2d8b0', '#e8b48a', '#cfe3f0'][b % 3]; cx.fillRect(b * 130 - 40, 1750 - h, 100, h); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.strokeRect(b * 130 - 40, 1750 - h, 100, h); }
    cx.strokeStyle = '#c9d4ea'; cx.lineWidth = 10; cx.beginPath(); cx.moveTo(470, 1750); cx.lineTo(470, -1400); cx.moveTo(610, 1750); cx.lineTo(610, -1400);
    for (var y = 1750; y > -1400; y -= 90) { cx.moveTo(470, y); cx.lineTo(610, y - 90); cx.moveTo(610, y); cx.lineTo(470, y - 90); } cx.stroke();
    cx.restore();
    camOff(); bigText(Math.round(400 * up) + ' KM', 820, 1650, 90, '#4fd8ff', 1, 1);
  } else if (i === 5) {
    camOn(t, sh, 540, 1300); space(t, 1, 0, 0); limb(t, 1650, 2600, t * 0.04);
    cx.strokeStyle = '#c9d4ea'; cx.lineWidth = 10; cx.beginPath(); cx.moveTo(440, 1500); cx.lineTo(440, 2000); cx.moveTo(640, 1500); cx.lineTo(640, 2000); cx.stroke(); cx.fillStyle = '#7a8198'; cx.fillRect(400, 1480, 280, 30);
    rrect(470, 1440, 140, 44, 10); cx.fillStyle = '#f2f4f8'; cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
    fig(540, 1442, 1.6, 0, 0, 0, '#4f6bd8', '#ffd9b3', 0, t);
    var kg = Math.round(lerp(70, 62, ss(0.2, 0.9, u)));
    rrect(690, 1180, 300, 150, 24); cx.fillStyle = 'rgba(5,8,18,0.92)'; cx.fill(); cx.lineWidth = 7; cx.strokeStyle = '#3ddc84'; cx.stroke(); bigText(kg + ' KG', 840, 1258, 80, '#3ddc84', 1, 1, 8);
    smallText('EN EL SUELO: 70 KG', 840, 1380, 36, '#cfe6ff', 1);
    arrow(540, 1540, 540, 1720, '#ffd23f', 20);
  } else if (i === 7) {
    camOn(t, sh, 540, 1200); space(t, 1, 0, -lt * 1500); speedLines(t, 0, -1, 0.5);
    cx.save(); cx.translate(0, 40 * Math.sin(t * 3)); cx.beginPath(); rrect(240, 900, 600, 520, 60); cx.fillStyle = 'rgba(230,236,245,0.15)'; cx.fill(); cx.lineWidth = 10; cx.strokeStyle = '#fff'; cx.setLineDash([24, 14]); cx.stroke(); cx.setLineDash([]);
    astronaut(540, 1140, 1.4, 0.3 * Math.sin(t), t, 0); cx.restore();
    arrow(160, 1000, 160, 1350, '#ff6a3d', 22); arrow(920, 1000, 920, 1350, '#ff6a3d', 22);
    bigText('CAEN', 540, 1600, 90, '#ff6a3d', 1, 1);
  } else if (i === 8 || i === 9) {
    camOn(t, sh, 540, 1250); space(t, 1, t * 300, 0); limb(t, 1500, 2600, -t * 0.35);
    speedLines(t, -1, 0, 0.4);
    iss(540, 1100 + 10 * Math.sin(t * 5), i === 8 ? 0.6 : 0.5, -0.06);
    if (i === 9) { camOff(); var v = 28000 * ss(0, 0.6, u); cx.strokeStyle = 'rgba(255,255,255,0.2)'; cx.lineWidth = 26; cx.beginPath(); cx.arc(540, 1690, 130, Math.PI, 2 * Math.PI); cx.stroke(); cx.strokeStyle = '#ffd23f'; cx.beginPath(); cx.arc(540, 1690, 130, Math.PI, Math.PI + Math.PI * ss(0, 0.6, u)); cx.stroke(); bigText(fmt(v), 540, 1650, 84, '#ffd23f', 1, 1); smallText('KM/H', 540, 1740, 48, '#fff', 1); }
  } else if (i === 10 || i === 11) {
    camOn(t, sh, 540, 1250); space(t, 1, 0, 0);
    var E0 = [540, 1270], ER = 280; earth(E0[0], E0[1], ER, t * 0.1);
    cx.fillStyle = '#8a6a4a'; cx.beginPath(); cx.moveTo(470, E0[1] - ER + 10); cx.lineTo(540, E0[1] - ER - 70); cx.lineTo(610, E0[1] - ER + 10); cx.closePath(); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
    var sx = 540, sy = E0[1] - ER - 80;
    function traj(vel, frac, col) { // trayectoria simple: elipse que corta la Tierra o círculo
      cx.strokeStyle = col; cx.lineWidth = 8; cx.beginPath(); var last = null;
      for (var k = 0; k <= 120 * frac; k++) { var th = k / 120 * 2 * Math.PI, rr = (ER + 80) * (vel >= 1 ? 1 : (1 - (1 - vel) * Math.sin(th / 2) * 2.2)); if (rr < ER) { break; } var px = E0[0] + Math.sin(th) * rr, py = E0[1] - Math.cos(th) * rr; if (k) cx.lineTo(px, py); else cx.moveTo(px, py); last = [px, py]; }
      cx.stroke(); return last;
    }
    if (i === 10) {
      var p1 = traj(0.7, ss(0, 0.45, u), '#ff6a3d'); if (p1) { cx.fillStyle = '#ff6a3d'; cx.beginPath(); cx.arc(p1[0], p1[1], 16, 0, 6.283); cx.fill(); }
      var p2 = traj(0.88, ss(0.45, 0.95, u), '#ffd23f'); if (p2 && u > 0.45) { cx.fillStyle = '#ffd23f'; cx.beginPath(); cx.arc(p2[0], p2[1], 16, 0, 6.283); cx.fill(); }
      smallText('MÁS LENTO: CAE', 540, 1720, 50, '#ff6a3d', 1);
    } else {
      traj(0.7, 1, 'rgba(255,106,61,0.4)'); traj(0.88, 1, 'rgba(255,210,63,0.4)');
      var fr = ss(0, 0.9, u), p3 = traj(1, fr, '#3ddc84'); if (p3) iss(p3[0], p3[1], 0.13, fr * 6.283);
      smallText('28.000 KM/H: NUNCA LLEGA', 540, 1720, 48, '#3ddc84', 1);
    }
  } else if (i === 12) {
    camOn(t, sh, 540, 1200); space(t, 1, -lt * 200, -lt * 120);
    var dx = -lt * 40, dy = lt * 25;
    cx.save(); cx.translate(dx, dy); rrect(200, 880, 680, 560, 70); cx.fillStyle = 'rgba(230,236,245,0.18)'; cx.fill(); cx.lineWidth = 10; cx.strokeStyle = '#fff'; cx.stroke();
    astronaut(540, 1130, 1.4, 0.2 * Math.sin(t), t, 0);
    arrow(300, 1500, 300, 1640, '#ff6a3d', 20); arrow(780, 1500, 780, 1640, '#ff6a3d', 20);
    smallText('NAVE', 300, 1700, 44, '#fff', 1); smallText('ASTRONAUTA', 780, 1700, 44, '#fff', 1); cx.restore();
  }
};
"""
MODULE = ''
