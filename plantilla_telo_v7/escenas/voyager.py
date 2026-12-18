import re
# Cosa nº 14: ¿Qué pasaría si escribes a la nave más lejana? (v8, qué pasaría si, multiplano en canvas)
# NASA (18/11/2026): Voyager 1 llegó a un día luz (≈25.900 millones de km); señales 24 h de ida y 24 h de vuelta;
# lanzada en 1977; ~61.155 km/h. Luz: Luna 1,3 s, Sol 8 min, Neptuno ~4 h (30 UA).
HOOK_KEYS = ['nave', 'lejana', 'escribes']
ASK = '¿LO SABÍAS?'
BTN = ['🤯', '😎']
NUM = 14
SHARE = 'quien tarda un día en contestarte'
FIX = {'¿Crees': 'Crees', 'entero?': 'entero.', 'Boyajer': 'Voyager', 'Andáselo': 'Mándaselo', 'Pándaselo': 'Mándaselo', 'Bándaselo': 'Mándaselo'}

def _w(T, pat, after, fb):
    for w in T['words']:
        if w[1] >= after - 0.05 and re.fullmatch(pat, re.sub(r'[^\wáéíóúñ]', '', w[0].lower())): return w[1]
    return fb

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, _w(T, 'te', 2.0, T['intro'][1] - 1.5), S[0], _w(T, 'pero', S[0], S[0] + 1.6), S[1], _w(T, 'velocidad', S[1], S[1] + 1.8),
            S[2], _w(T, '25|veinticinco', S[2], S[2] + 1.4), S[3], _w(T, 'doble', S[3], S[3] + 2.0), S[4], _w(T, 'nave', S[4] + 0.8, S[4] + 2.0),
            S[5], _w(T, '61|sesenta', S[5], S[5] + 1.4), O]

def TIMING(T):
    O = T['outro'][0]; q = _w(T, 'lo', O + 0.5, O + 2.4)
    return {'share': 0.05, 'ask': q - O - 0.05, 'btn': q - O + 0.3}

def MOODS(T):
    c = CUTS(T); D = T['duration']
    return [[0.3, c[1], 'wow'], [c[1], c[2], 'point'], [c[2], c[3], 'happy'], [c[3], c[4], 'nope'], [c[4], c[6], 'wow'], [c[6], c[8], 'point'],
            [c[8], c[10], 'think'], [c[10], c[12], 'wow'], [c[12], c[14], 'point'], [c[14], D, 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, '300.000 KM/S', '#4fd8ff', '#0a0f1f', 56),
    pill(4, '1 DÍA LUZ', '#ffd23f', '#0a0f1f', 58),
    pill(5, 'IDA + VUELTA = 48 H', '#c06bff', '#fff', 50),
    pill(6, 'LUZ: 1 DÍA · NAVE: 49 AÑOS', '#ffd23f', '#0a0f1f', 42),
    pill(7, 'Y SIGUE ALEJÁNDOSE', '#3ddc84', '#0a0f1f', 50)]) + '<div id="guard">🔖 GUÁRDALO</div>'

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
pillT(1, C[2] + 0.1, C[3]); pillT(2, C[3] + 0.05, C[4]); pillT(3, C[4] + 0.6, C[6]); pillT(4, C[7] + 0.6, C[8]);
pillT(5, C[9] + 0.3, C[10]); pillT(6, C[11] + 0.6, C[12]); pillT(7, C[12] + 0.3, C[14]);
flashes([3]); guardalo(O + 0.9);
tl.to('#cj', { opacity: 0.32, duration: 0.3, immediateRender: false }, O);
function voyager(x, y, s, rot) {
  cx.save(); cx.translate(x, y); cx.rotate(rot || 0); cx.scale(s, s); cx.lineCap = 'round';
  cx.strokeStyle = '#c9d4ea'; cx.lineWidth = 7; cx.beginPath(); cx.moveTo(0, 20); cx.lineTo(-330, 150); cx.moveTo(0, 20); cx.lineTo(210, 110); cx.moveTo(30, 0); cx.lineTo(120, -120); cx.stroke();
  cx.fillStyle = '#7a8198'; cx.fillRect(-345, 140, 30, 22);
  for (var k = 0; k < 3; k++) { cx.save(); cx.translate(150 + k * 26, 80 + k * 12); cx.rotate(0.45); cx.fillStyle = '#5b6074'; cx.fillRect(-14, -24, 28, 48); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 4; cx.strokeRect(-14, -24, 28, 48); cx.restore(); }
  cx.fillStyle = '#d4a83a'; cx.beginPath(); for (var j = 0; j < 10; j++) { var a = j * 0.628; cx.lineTo(Math.cos(a) * 60, 40 + Math.sin(a) * 26); } cx.closePath(); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.fillStyle = '#ffd23f'; cx.beginPath(); cx.arc(-10, 44, 13, 0, 6.283); cx.fill();
  var g = cx.createRadialGradient(-20, -60, 10, 0, -40, 150); g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#b9c3d6');
  cx.fillStyle = g; cx.beginPath(); cx.ellipse(0, -30, 150, 62, 0, 0, 6.283); cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.strokeStyle = '#8f99b0'; cx.lineWidth = 4; cx.beginPath(); cx.moveTo(-60, -10); cx.lineTo(0, -95); cx.lineTo(60, -10); cx.stroke(); cx.fillStyle = '#8f99b0'; cx.beginPath(); cx.arc(0, -95, 8, 0, 6.283); cx.fill();
  cx.restore();
}
function checks(x, y, s, col) { cx.save(); cx.translate(x, y); cx.scale(s, s); cx.strokeStyle = col; cx.lineWidth = 7; cx.lineCap = 'round'; cx.lineJoin = 'round'; cx.beginPath(); cx.moveTo(-26, 0); cx.lineTo(-14, 12); cx.lineTo(6, -12); cx.moveTo(-4, 6); cx.lineTo(2, 12); cx.lineTo(22, -12); cx.stroke(); cx.restore(); }
function phone(x, y, s, st) { // st: {sent:0..1, ticks:0|1|2, typing:0/1, clock:0..1, reply:0/1}
  cx.save(); cx.translate(x, y); cx.scale(s, s);
  rrect(-230, -440, 460, 880, 60); cx.fillStyle = '#10141f'; cx.fill(); cx.lineWidth = 10; cx.strokeStyle = '#c9d4ea'; cx.stroke();
  rrect(-205, -400, 410, 800, 34); cx.fillStyle = '#0f2a2a'; cx.fill();
  cx.fillStyle = '#1b3b3b'; cx.fillRect(-205, -400, 410, 90); smallText('VOYAGER 1', 0, -352, 38, '#fff', 1);
  cx.fillStyle = '#3ddc84'; cx.beginPath(); cx.arc(-160, -355, 26, 0, 6.283); cx.fill();
  if (st.sent > 0) { var by = lerp(330, 120, easeOut(st.sent)); rrect(-120, by - 60, 300, 110, 26); cx.fillStyle = '#1f7a5c'; cx.fill(); smallText('¡Hola! ¿Me oyes?', 25, by - 18, 34, '#fff', 1);
    if (st.ticks) checks(130, by + 28, 1, st.ticks === 2 ? '#4fd8ff' : '#9aa3b5');
    if (st.clock > 0) { cx.strokeStyle = '#ffd23f'; cx.lineWidth = 5; cx.beginPath(); cx.arc(130, by + 28, 14, 0, 6.283); cx.moveTo(130, by + 28); cx.lineTo(130 + 10 * Math.sin(st.clock * 40), by + 28 - 10 * Math.cos(st.clock * 40)); cx.stroke(); } }
  if (st.reply) { rrect(-180, -270, 300, 110, 26); cx.fillStyle = '#2a3348'; cx.fill(); smallText('¡Te oigo! 👋', -30, -228, 34, '#fff', 1); }
  if (st.typing) { rrect(-180, -270, 160, 70, 26); cx.fillStyle = '#2a3348'; cx.fill(); for (var d = 0; d < 3; d++) { cx.fillStyle = 'rgba(255,255,255,' + (0.4 + 0.6 * Math.max(0, Math.sin(st.typing * 8 - d))).toFixed(2) + ')'; cx.beginPath(); cx.arc(-130 + d * 30, -235, 10, 0, 6.283); cx.fill(); } }
  cx.restore();
}
function pulse(x, y, r) { var g = cx.createRadialGradient(x, y, 2, x, y, r); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.3, 'rgba(120,230,255,0.9)'); g.addColorStop(1, 'rgba(79,216,255,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(x, y, r, 0, 6.283); cx.fill(); }
function streaks(t, k, cxp, cyp) { cx.strokeStyle = 'rgba(200,235,255,0.5)'; cx.lineWidth = 3; cx.beginPath(); for (var i = 0; i < 60; i++) { var an = hs(i) * 6.283, d = ((hs(i + 3) * 900 + t * 900 * k) % 900) + 80; cx.moveTo(cxp + Math.cos(an) * d, cyp + Math.sin(an) * d); cx.lineTo(cxp + Math.cos(an) * (d + 60 * k), cyp + Math.sin(an) * (d + 60 * k)); } cx.stroke(); }
function calendar(x, y, n, flip) { cx.save(); cx.translate(x, y); rrect(-110, -110, 220, 230, 24); cx.fillStyle = '#fff'; cx.fill(); cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.fillStyle = '#ff3b4e'; cx.fillRect(-106, -106, 212, 60); smallText('DÍA', 0, -76, 40, '#fff', 1); cx.scale(1, 1 - 0.8 * flip); bigText(String(n), 0, 40, 120, '#0a0f1f', 1, 1, 2); cx.restore(); }
host.update = function (t) {
  camOff(); cx.clearRect(0, 0, 1080, 1920);
  var sh = shot(t), i = sh.i, lt = sh.lt, u = sh.u;
  if (i === 0 || i === 14) {
    var k = i === 0 ? ss(0.2, C[1], t) : 0.15;
    camOn(t, sh); space(t, 1, 0, t * 80); if (i === 0) streaks(t, 1 - k * 0.5, 540, 1000);
    voyager(540, 1000, 0.25 + 0.9 * k, -0.15 + 0.05 * Math.sin(t));
    phone(540, 1650 + 500 * k, 0.9 - 0.3 * k, { sent: 1, ticks: i === 14 ? 2 : 1 });
  } else if (i === 1) {
    camOn(t, sh, 540, 1100); space(t, 1, lt * 30, 0);
    voyager(540, 1120, 1.45 + 0.08 * u, -0.12 + 0.05 * u);
    earth(170, 1640, 22, t, { glow: true }); bigText('VOYAGER 1 · 1977', 600, 1420, 60, '#ffd23f', 1, ss(0.3, 0.6, lt)); smallText('TIERRA', 170, 1700, 34, '#cfe6ff', 1);
    cx.setLineDash([10, 14]); cx.strokeStyle = 'rgba(255,255,255,0.35)'; cx.lineWidth = 4; cx.beginPath(); cx.moveTo(190, 1620); cx.lineTo(500, 1170); cx.stroke(); cx.setLineDash([]);
  } else if (i === 2) {
    camOn(t, sh, 540, 1300); space(t, 0.7, 0, 0);
    voyager(820, 830, 0.42, -0.2);
    var sent = ss(0.1, 0.4, lt), tk = lt > 0.55 ? 2 : (lt > 0.45 ? 1 : 0);
    if (lt > 0.4 && lt < 0.65) { cx.strokeStyle = 'rgba(120,230,255,' + (1 - (lt - 0.4) / 0.25).toFixed(2) + ')'; cx.lineWidth = 16; cx.beginPath(); cx.moveTo(540, 1250); cx.lineTo(820, 830); cx.stroke(); }
    phone(480, 1380, 0.95, { sent: sent, ticks: tk });
    bigText('¡AL INSTANTE!', 540, 1840, 70, '#ff3b4e', 1, ss(0.55, 0.7, lt));
  } else if (i === 3) {
    camOn(t, sh, 540, 1300); space(t, 0.7, 0, 0);
    phone(330, 1420, 0.72, { sent: 1, ticks: 0, clock: lt });
    var fr = ss(0.1, 1.0, u); clockFace(780, 1160, 170, fr, '#ffd23f', null);
    bigText(Math.round(24 * fr) + ' H', 780, 1420, 110, '#ffd23f', 1, 1);
  } else if (i === 4 || i === 5) {
    var span = C[6] - C[4], q = (t - C[4]) / span; // 0..1 sobre los dos planos
    if (i === 4) {
      var px = lerp(160, 1000, ss(0, 1, u)); camOn(t, sh, 540, 1200); space(t, 1, lt * 200, 0);
      earth(170 - lt * 60, 1200, 120, t * 0.5); var mx = 860 - lt * 60; cx.fillStyle = '#d7dbe5'; cx.beginPath(); cx.arc(mx, 1200, 40, 0, 6.283); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
      cx.strokeStyle = 'rgba(120,230,255,0.7)'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(290, 1200); cx.lineTo(px, 1200); cx.stroke(); pulse(px, 1200, 70);
      smallText('LUNA', mx, 1290, 44, '#fff', 1); bigText('1,3 s', mx, 1080, 80, '#4fd8ff', 1, ss(0.45, 0.6, u));
    } else {
      camOn(t, sh, 540, 1200); space(t, 1, lt * 260, 0);
      var M = [['LUNA', '1,3 s'], ['SOL', '8 MIN'], ['NEPTUNO', '4 H'], ['VOYAGER 1', '24 H']], pp = ss(0, 0.92, u) * 3;
      cx.strokeStyle = 'rgba(255,255,255,0.3)'; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(150, 1260); cx.lineTo(930, 1260); cx.stroke();
      cx.strokeStyle = '#4fd8ff'; cx.lineWidth = 10; cx.beginPath(); cx.moveTo(150, 1260); cx.lineTo(150 + 260 * pp, 1260); cx.stroke(); pulse(150 + 260 * pp, 1260, 60);
      for (var m = 0; m < 4; m++) { var mxp = 150 + 260 * m, on = pp >= m - 0.02; cx.fillStyle = on ? '#ffd23f' : '#3a4566'; cx.beginPath(); cx.arc(mxp, 1260, 22, 0, 6.283); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
        smallText(M[m][0], mxp, m % 2 ? 1360 : 1160, 38, '#fff', 1); bigText(M[m][1], mxp, m % 2 ? 1440 : 1080, 56, on ? '#ffd23f' : '#56607a', 1 + (on && pp - m < 0.3 ? 0.3 * (1 - (pp - m) / 0.3) : 0), 1); }
    }
  } else if (i === 6 || i === 7) {
    var zo = i === 6 ? 1 - 0.75 * ss(0, 1, u) : 0.25 - 0.05 * u;
    camOn(t, sh, 540, 1250); space(t, 1, 0, 0);
    var sx = 300, sy = 1250, vx = 300 + 650 * (i === 6 ? lerp(0.25, 1, ss(0, 1, u)) : 1);
    var R = ['#9aa3b5', '#ffd23f', '#4fd8ff', '#ff6a3d', '#d4a83a', '#ffd9b3', '#6c8cff', '#4fd8ff'];
    for (var p = 0; p < 8; p++) { var rr = (40 + p * 70) * zo * (p > 3 ? 1.4 : 1); cx.strokeStyle = 'rgba(255,255,255,0.25)'; cx.lineWidth = 3; cx.beginPath(); cx.arc(sx, sy, rr, 0, 6.283); cx.stroke(); var an = t * (0.8 - p * 0.08) + p; cx.fillStyle = R[p]; cx.beginPath(); cx.arc(sx + Math.cos(an) * rr, sy + Math.sin(an) * rr, Math.max(3, 9 * zo), 0, 6.283); cx.fill(); }
    var sg = cx.createRadialGradient(sx, sy, 2, sx, sy, 50); sg.addColorStop(0, '#fff6c2'); sg.addColorStop(1, 'rgba(255,210,63,0)'); cx.fillStyle = sg; cx.beginPath(); cx.arc(sx, sy, 50, 0, 6.283); cx.fill();
    cx.setLineDash([12, 12]); cx.strokeStyle = '#4fd8ff'; cx.lineWidth = 5; cx.beginPath(); cx.moveTo(sx, sy); cx.lineTo(vx, sy - 120); cx.stroke(); cx.setLineDash([]);
    voyager(vx, sy - 120, 0.22, -0.3);
    camOff(); var km = 25900000000 * (i === 6 ? 0.3 * ss(0, 1, u) : lerp(0.3, 1, ss(0, 0.6, u)));
    bigText(fmt(km), 540, 1600, 100, '#ffd23f', 1, 1); smallText('KILÓMETROS', 540, 1700, 54, '#fff', 1);
  } else if (i === 8 || i === 9) {
    camOn(t, sh, 540, 1300); space(t, 0.8, 0, 0);
    if (i === 8) {
      voyager(860, 820, 0.35, -0.2); var rp = ss(0, 1, u); cx.strokeStyle = 'rgba(255,210,63,0.6)'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(860, 840); cx.lineTo(lerp(860, 420, rp), lerp(840, 1150, rp)); cx.stroke(); pulse(lerp(860, 420, rp), lerp(840, 1150, rp), 55);
      phone(380, 1450, 0.7, { sent: 1, ticks: 1, typing: lt });
      calendar(820, 1470, lt > (C[9] - C[8]) * 0.45 ? 2 : 1, Math.max(0, 1 - Math.abs(lt - (C[9] - C[8]) * 0.45) / 0.12) * 0.9);
    } else {
      phone(540, 1300, 1.0 + 0.05 * u, { sent: 1, ticks: lt > 0.25 ? 2 : 1, reply: lt > 0.9 ? 1 : 0 });
      if (lt > 0.25) { var pk = 1 + 0.8 * Math.max(0, 1 - (lt - 0.25) * 4); checks(700, 1420, 3.2 * pk, '#4fd8ff'); }
      calendar(840, 1760, 3, 0);
      bigText('+2 DÍAS', 300, 1780, 70, '#ffd23f', 1, ss(0.3, 0.5, lt));
    }
  } else if (i === 10 || i === 11) {
    camOn(t, sh, 540, 1250); space(t, 0.8, 0, 0);
    cx.fillStyle = 'rgba(255,255,255,0.08)'; cx.fillRect(80, 960, 920, 150); cx.fillRect(80, 1300, 920, 150);
    cx.strokeStyle = '#fff'; cx.lineWidth = 8; cx.setLineDash([20, 14]); cx.beginPath(); cx.moveTo(960, 930); cx.lineTo(960, 1480); cx.stroke(); cx.setLineDash([]);
    var lp = i === 10 ? ss(0.1, 0.7, u) : 1; cx.strokeStyle = '#4fd8ff'; cx.lineWidth = 22; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(110, 1035); cx.lineTo(lerp(110, 960, lp), 1035); cx.stroke(); pulse(lerp(110, 960, lp), 1035, 60);
    smallText('LUZ', 160, 930, 44, '#4fd8ff', 1); if (lp > 0.99) bigText('1 DÍA', 760, 935, 64, '#4fd8ff', 1, 1);
    var vp = i === 10 ? 0.02 * u : lerp(0.02, 1, ss(0, 0.9, u)); voyager(lerp(150, 900, vp), 1375, 0.22, 0);
    smallText('VOYAGER 1', 200, 1500, 44, '#ffd23f', 1);
    if (i === 11) { var yr = Math.round(lerp(1977, 2026, ss(0, 0.9, u))); bigText(String(yr), 540, 1680, 150, '#ffd23f', 1, 1); if (u > 0.9) bigText('49 AÑOS', 540, 1810, 64, '#fff', 1, 1); }
  } else if (i === 12 || i === 13) {
    var span2 = END - C[12], q2 = (t - C[12]);
    camOn(t, sh, 540, 1150); space(t, 1, q2 * 500, -q2 * 120); streaks(t, 0.8, 540, 1150);
    var vs = i === 12 ? 1.1 - 0.2 * u : 0.9 - 0.65 * ss(0, 1, u);
    voyager(540 + 30 * Math.sin(t * 1.3), 1150, vs, -0.1 + 0.05 * Math.sin(t));
    if (i === 13) { camOff(); var kmh = 61000 * ss(0, 0.5, u); cx.strokeStyle = 'rgba(255,255,255,0.2)'; cx.lineWidth = 26; cx.beginPath(); cx.arc(540, 1680, 130, Math.PI, 2 * Math.PI); cx.stroke(); cx.strokeStyle = '#3ddc84'; cx.beginPath(); cx.arc(540, 1680, 130, Math.PI, Math.PI + Math.PI * ss(0, 0.5, u)); cx.stroke();
      bigText(fmt(kmh), 540, 1640, 84, '#3ddc84', 1, 1); smallText('KM/H', 540, 1730, 48, '#fff', 1); }
  }
};
"""
MODULE = ''
