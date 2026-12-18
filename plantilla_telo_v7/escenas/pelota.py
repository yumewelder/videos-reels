import re
# Cosa nº 13: ¿Qué pasaría si la Tierra fuera una pelota de playa? (v8, qué pasaría si, multiplano en canvas)
# Cálculo propio con datos NASA (densidad media 5.513 kg/m³, radio 6.371 km): pelota de 50 cm de diámetro
# -> masa ≈ 361 kg; g ≈ 3,85e-7 m/s² (≈ 25 millones de veces menos); caer 1 cm ≈ 3,8 min; v. escape ≈ 0,44 mm/s;
# Everest 8.849 m -> 0,35 mm.
HOOK_KEYS = ['tierra', 'pelota', 'playa']
ASK = '¿LO SABÍAS?'
BTN = ['🤯', '😎']
NUM = 13
SHARE = 'quien se cree capaz de levantar el mundo'
FIX = {'Tu': 'Su', 'Andáselo': 'Mándaselo', 'Pándaselo': 'Mándaselo', 'Bándaselo': 'Mándaselo'}

def _w(T, pat, after, fb):
    for w in T['words']:
        if w[1] >= after - 0.05 and re.fullmatch(pat, re.sub(r'[^\wáéíóúñ]', '', w[0].lower())): return w[1]
    return fb

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    te = _w(T, 'te', 2.0, T['intro'][1] - 1.5)
    return [0, te, S[0], _w(T, 'pero', S[0], S[0] + 1.3), S[1], _w(T, 'no', S[1] + 1, S[1] + 2.9), S[2], _w(T, 'veces', S[2], S[2] + 2.2),
            S[3], _w(T, 'minutos', S[3], S[3] + 2.0), S[4], _w(T, 'escapa', S[4], S[4] + 1.6), S[5], O]

def TIMING(T):
    O = T['outro'][0]; q = _w(T, 'lo', O + 0.5, O + 2.6)
    return {'share': 0.05, 'ask': q - O - 0.05, 'btn': q - O + 0.3}

def MOODS(T):
    c = CUTS(T); D = T['duration']
    return [[0.3, c[1], 'wow'], [c[1], c[2], 'think'], [c[2], c[3], 'happy'], [c[3], c[4], 'wow'], [c[4], c[5], 'point'], [c[5], c[6], 'nope'],
            [c[6], c[8], 'think'], [c[8], c[10], 'wow'], [c[10], c[12], 'wow'], [c[12], c[13], 'point'], [c[13], D, 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<canvas id="cj" width="1080" height="1920"></canvas>' + ''.join([
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, '= 5 PERSONAS', '#ffd23f', '#0a0f1f', 56),
    pill(4, 'NO SE MUEVE', '#ff3b4e', '#fff', 54),
    pill(5, 'GRAVEDAD ÷ 25 MILLONES', '#4fd8ff', '#0a0f1f', 46),
    pill(6, '1 CM ≈ 4 MINUTOS', '#ffd23f', '#0a0f1f', 52),
    pill(7, 'ADIÓS PARA SIEMPRE', '#c06bff', '#fff', 50),
    pill(8, 'EVEREST ≈ 0,35 MM', '#3ddc84', '#0a0f1f', 52)]) + '<div id="guard">🔖 GUÁRDALO</div>'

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
var C = __CUTS__, END = T.duration, O = C[13];
""" + open('/home/claude/noche/escenas/kit8.js').read() + r"""
pillT(1, C[2] + 0.1, C[3]); pillT(2, C[3] + 0.05, C[4]); pillT(3, C[4] + 1.2, C[5]); pillT(4, C[5] + 0.1, C[6]);
pillT(5, C[6] + 0.3, C[8]); pillT(6, C[8] + 0.4, C[10]); pillT(7, C[11] + 0.1, C[12]); pillT(8, C[12] + 1.0, C[13]);
flashes([3]); guardalo(O + 0.9);
tl.to('#cj', { opacity: 0.32, duration: 0.3, immediateRender: false }, O);
var SKIN = '#e8b48a';
function beach(t, horizon) {
  var g = cx.createLinearGradient(0, 500, 0, horizon); g.addColorStop(0, '#2f7fd8'); g.addColorStop(1, '#c4eaff'); cx.fillStyle = g; cx.fillRect(-200, -200, 1480, horizon + 200);
  var sg = cx.createRadialGradient(880, 820, 10, 880, 820, 220); sg.addColorStop(0, 'rgba(255,247,190,0.95)'); sg.addColorStop(1, 'rgba(255,247,190,0)'); cx.fillStyle = sg; cx.beginPath(); cx.arc(880, 820, 220, 0, 6.283); cx.fill();
  cx.fillStyle = '#fff6c2'; cx.beginPath(); cx.arc(880, 820, 56, 0, 6.283); cx.fill();
  cx.fillStyle = '#1e7fc0'; cx.fillRect(-200, horizon, 1480, 120);
  cx.strokeStyle = 'rgba(255,255,255,0.6)'; cx.lineWidth = 5; cx.beginPath(); for (var x = -200; x < 1300; x += 60) { var y = horizon + 70 + 8 * Math.sin(x * 0.03 + t * 3); cx.moveTo(x, y); cx.lineTo(x + 30, y); } cx.stroke();
  var sa = cx.createLinearGradient(0, horizon + 120, 0, 2000); sa.addColorStop(0, '#f2d49b'); sa.addColorStop(1, '#d9ae6c'); cx.fillStyle = sa; cx.fillRect(-200, horizon + 120, 1480, 1000);
  cx.fillStyle = 'rgba(160,120,60,0.35)'; for (var i = 0; i < 60; i++) cx.fillRect(hs(i) * 1300 - 100, horizon + 140 + hs(i + 3) * 500, 8, 4);
}
function puff(x, y, age, n, col) {
  if (age < 0 || age > 1.2) return;
  for (var i = 0; i < n; i++) { var an = Math.PI + hs(i + 40) * Math.PI, d = 40 + 260 * easeOut(age) * (0.5 + hs(i)); cx.fillStyle = (col || 'rgba(230,200,140,') + (0.85 * (1 - age / 1.2)).toFixed(2) + ')'; cx.beginPath(); cx.arc(x + Math.cos(an) * d, y + Math.sin(an) * d * 0.45 - 60 * age, 20 + 30 * hs(i + 9), 0, 6.283); cx.fill(); }
}
function grain(x, y, r) { cx.fillStyle = '#b07a3c'; cx.beginPath(); cx.moveTo(x - r, y); cx.lineTo(x - r * 0.5, y - r * 0.9); cx.lineTo(x + r * 0.7, y - r * 0.8); cx.lineTo(x + r, y + r * 0.2); cx.lineTo(x + r * 0.2, y + r * 0.9); cx.lineTo(x - r * 0.7, y + r * 0.7); cx.closePath(); cx.fill(); cx.lineWidth = 4; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.fillStyle = 'rgba(255,240,200,0.8)'; cx.beginPath(); cx.arc(x - r * 0.3, y - r * 0.4, r * 0.22, 0, 6.283); cx.fill(); }
function stopwatch(x, y, secs) {
  cx.save(); rrect(x - 190, y - 70, 380, 140, 30); cx.fillStyle = 'rgba(5,8,18,0.92)'; cx.fill(); cx.lineWidth = 8; cx.strokeStyle = '#ffd23f'; cx.stroke(); cx.restore();
  var m = Math.floor(secs / 60), s = Math.floor(secs % 60); bigText(m + ':' + (s < 10 ? '0' : '') + s, x, y + 4, 92, '#ffd23f', 1, 1, 10);
}
function surfaceArc(rot) { // trozo de pelota visto de cerca (franjas de playa)
  cx.save(); cx.beginPath(); cx.arc(540, 3050, 1700, 0, 6.283); cx.clip();
  var cols = ['#ff3b4e', '#ffd23f', '#ffffff', '#3fbf6a', '#4fd8ff', '#ff6a3d'];
  for (var i = -8; i < 8; i++) { cx.fillStyle = cols[(i + 16) % 6]; cx.beginPath(); cx.moveTo(540, 3050); var a0 = -Math.PI / 2 + i * 0.07 + rot, a1 = a0 + 0.07; cx.arc(540, 3050, 1700, a0, a1); cx.closePath(); cx.fill(); }
  cx.restore(); cx.lineWidth = 10; cx.strokeStyle = '#0a0f1f'; cx.beginPath(); cx.arc(540, 3050, 1700, -Math.PI * 0.75, -Math.PI * 0.25); cx.stroke();
}
host.update = function (t) {
  camOff(); cx.clearRect(0, 0, 1080, 1920);
  var sh = shot(t), i = sh.i, lt = sh.lt, u = sh.u;
  if (i <= 1 || i === 13) {
    // espacio: la Tierra se encoge hasta pelota de playa
    camOn(t, sh); space(t, 1, t * 40, 0);
    var R = i === 0 ? 330 + 2000 * Math.pow(1 - ss(0, C[1], t), 2.2) : 330, bk = i === 1 ? ss(C[1] + 0.2, C[1] + 1.2, t) : (i === 13 ? 1 : 0);
    cx.save(); if (i === 0) shakeT(10 * (1 - t / C[1]), t);
    earth(540, 1180 + (i === 13 ? 12 * Math.sin(t * 2) : 0), R, t * 0.6, { ball: bk }); cx.restore();
    if (i === 0) { cx.strokeStyle = 'rgba(255,255,255,0.35)'; cx.lineWidth = 4; cx.beginPath(); for (var k = 0; k < 24; k++) { var an = k * 0.262, r1 = R * 1.08 + 30, r2 = r1 + 140 * (1 - ss(0, C[1], t)) + 20; cx.moveTo(540 + Math.cos(an) * r1, 1180 + Math.sin(an) * r1); cx.lineTo(540 + Math.cos(an) * r2, 1180 + Math.sin(an) * r2); } cx.stroke(); }
    if (i === 1) { var rk = ss(C[1] + 0.3, C[1] + 0.9, t); cx.strokeStyle = '#ffd23f'; cx.lineWidth = 8; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(210, 1580); cx.lineTo(210 + 660 * rk, 1580); cx.moveTo(210, 1555); cx.lineTo(210, 1605); if (rk > 0.98) { cx.moveTo(870, 1555); cx.lineTo(870, 1605); } cx.stroke(); bigText('50 CM', 540, 1650, 64, '#ffd23f', 1, rk); }
  } else if (i === 2 || i === 3) {
    var hz = 1330; camOn(t, sh, 540, 1300);
    if (i === 3) shakeT(34 * Math.exp(-Math.max(0, lt - 0.35) * 3) * (lt > 0.35 ? 1 : 0), t);
    beach(t, hz);
    if (i === 2) {
      var p = ss(0, 1, u * 1.15); var bx = lerp(400, 700, p), by = 1360 - 560 * Math.sin(Math.PI * 0.5 * p) - 40 * p;
      fig(320, 1700, 1.7, 0.1, p < 0.25 ? 0.9 : 0.6, 0, '#ff6a3d', SKIN, 0, t);
      earth(bx, by, 105, t * 3, { ball: 1, glow: false });
      cx.strokeStyle = 'rgba(255,255,255,0.7)'; cx.lineWidth = 5; cx.setLineDash([16, 14]); cx.beginPath(); cx.moveTo(400, 1360); cx.quadraticCurveTo(520, 760, bx, by + 110); cx.stroke(); cx.setLineDash([]);
      bigText('¡BOING!', 760, 1520, 70, '#fff', 1 + 0.08 * Math.sin(t * 9), ss(0.3, 0.5, u));
    } else {
      var fy = lt < 0.35 ? lerp(760, 1560, Math.pow(lt / 0.35, 2)) : 1560 + 30 * ss(0.35, 0.9, lt);
      fig(300, 1700, 1.7, lt > 0.4 ? 0.3 : 0.1, lt > 0.4 ? 0.95 : 0.6, 0, '#ff6a3d', SKIN, lt > 0.4 ? 1 : 0, t);
      if (lt > 0.35) { cx.fillStyle = 'rgba(150,110,55,0.55)'; cx.beginPath(); cx.ellipse(700, 1690, 190, 40, 0, 0, 6.283); cx.fill(); }
      earth(700, fy, 140, 0.4, { ball: 1, glow: false });
      if (lt > 0.35) { cx.fillStyle = '#e3bf80'; cx.beginPath(); cx.ellipse(700, 1712, 220, 46, 0, 0, Math.PI); cx.fill(); }
      puff(700, 1690, lt - 0.35, 14);
      var kg = 360 * ss(0.35, 1.3, lt); bigText(Math.round(kg) + ' KG', 560, 1000, 170, '#ffd23f', 1 + 0.4 * Math.max(0, 1 - (lt - 0.35) * 3) * (lt > 0.35 ? 1 : 0), ss(0.3, 0.45, lt));
      if (lt > 0.35 && lt < 0.6) { camOff(); cx.fillStyle = 'rgba(255,255,255,' + (0.5 * (1 - (lt - 0.35) / 0.25)).toFixed(2) + ')'; cx.fillRect(0, 0, 1080, 1920); }
    }
  } else if (i === 4) {
    camOn(t, sh, 540, 1350);
    var bg = cx.createLinearGradient(0, 650, 0, 1900); bg.addColorStop(0, '#1a2647'); bg.addColorStop(1, '#0a0f1f'); cx.fillStyle = bg; cx.fillRect(-200, -200, 1480, 2320);
    var on = 0; for (var k = 0; k < 5; k++) if (lt > 0.15 + 0.22 * k) on++;
    var ang = (1 - on / 5) * -0.32 + (on === 5 ? 0.03 * Math.sin((lt - 1.25) * 9) * Math.exp(-(lt - 1.25) * 2) : 0);
    cx.fillStyle = '#c9d4ea'; cx.beginPath(); cx.moveTo(540, 1420); cx.lineTo(460, 1620); cx.lineTo(620, 1620); cx.closePath(); cx.fill(); cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.stroke();
    cx.fillStyle = '#3a4566'; cx.fillRect(-200, 1620, 1480, 400);
    cx.save(); cx.translate(540, 1420); cx.rotate(-ang);
    cx.fillStyle = '#ffd23f'; rrect(-470, -22, 940, 34, 12); cx.fill(); cx.lineWidth = 7; cx.strokeStyle = '#0a0f1f'; cx.stroke();
    earth(-330, -140, 120, t, { ball: 1, glow: false });
    var SH = ['#ff6a3d', '#4fd8ff', '#3ddc84', '#c06bff', '#ff5c8a'];
    for (k = 0; k < on; k++) { var dk = lt - (0.15 + 0.22 * k), dy = dk < 0.25 ? -200 * (1 - dk / 0.25) : 0; fig(150 + k * 72, -22 + dy, 0.9, 0.05, 0, 0, SH[k], ['#ffd9b3', '#c98f63', '#8a5a3a', '#f5c9a0', '#e8b48a'][k], 0, t + k); }
    cx.restore();
    bigText('360 KG', 210, 1760, 58, '#ffd23f', 1, 1); bigText('5 × 72 KG', 790, 1760, 58, '#fff', 1, ss(1.0, 1.3, lt));
  } else if (i === 5) {
    camOn(t, sh, 540, 1450); shakeT(3, t);
    beach(t, 1180);
    var tr = Math.sin(t * 40) * 4;
    earth(620 + tr * 0.2, 1560, 170, 0.6, { ball: 1, glow: false });
    fig(380 + tr, 1740, 1.9, 0.85, 0, 0, '#ff6a3d', SKIN, 0.8, 0, 160, 120);
    for (var d = 0; d < 3; d++) { var dl = (lt * 1.4 + d * 0.33) % 1; cx.fillStyle = 'rgba(120,200,255,' + (1 - dl).toFixed(2) + ')'; cx.beginPath(); cx.ellipse(340 + d * 40, 1390 + dl * 160, 9, 14, 0, 0, 6.283); cx.fill(); }
    bigText('¡NGHH!', 330, 1200, 84, '#ff6a3d', 1 + 0.05 * Math.sin(t * 20), 1);
  } else if (i === 6 || i === 7) {
    var zz = i === 7 ? Math.exp(Math.log(5.5) * ss(0, 0.8, u)) : 1;
    cx.setTransform(zz, 0, 0, zz, 800 - 800 * zz + (i === 6 ? 18 * (u - 0.5) : 0), 1150 - 1150 * zz);
    space(t, 1, t * 25, 0);
    earth(300, 1150, 230, t * 0.4);
    var ap = (lt * 1.25) % 1, ay = lerp(760, 905, ap * ap); cx.fillStyle = '#ff3b4e'; cx.beginPath(); cx.arc(300, ay, 22, 0, 6.283); cx.fill(); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 5; cx.stroke(); cx.fillStyle = '#3ddc84'; cx.fillRect(298, ay - 36, 6, 16);
    arrow(470, 820, 470, 1080, '#ffd23f', 26);
    earth(800, 1150, 70, t * 0.4, { ball: 1 });
    var ay2 = 1010 - 2 * lt; cx.fillStyle = '#ff3b4e'; cx.beginPath(); cx.arc(800, ay2, 14, 0, 6.283); cx.fill(); cx.fillStyle = '#3ddc84'; cx.fillRect(799, ay2 - 24, 4, 10);
    arrow(706, 1150, 722, 1150, '#ffd23f', 3);
    if (i === 6) { smallText('TIERRA', 300, 1440, 52, '#fff', 1); smallText('PELOTA', 800, 1300, 52, '#fff', 1); }
    camOff();
    if (i === 7) { bigText('25.000.000', 540, 1560, 120, '#ffd23f', 1, ss(0.5, 0.75, u)); smallText('VECES MÁS DÉBIL', 540, 1680, 60, '#fff', ss(0.55, 0.8, u)); }
  } else if (i === 8 || i === 9) {
    var secs = i === 8 ? lt * 1.0 : 2 + 228 * ss(0, 0.85, u);
    camOn(t, sh, 540, 1300);
    space(t, 0.8, 0, 0);
    surfaceArc(0.02 * Math.sin(t * 0.5));
    var surf = 1350, gy = i === 8 ? surf - 300 + lt * 1.3 : lerp(surf - 297, surf - 16, ss(0, 0.85, u));
    cx.strokeStyle = '#4fd8ff'; cx.lineWidth = 7; cx.setLineDash([12, 10]); cx.beginPath(); cx.moveTo(690, surf - 316); cx.lineTo(690, surf); cx.stroke(); cx.setLineDash([]);
    cx.beginPath(); cx.moveTo(670, surf - 316); cx.lineTo(710, surf - 316); cx.moveTo(670, surf); cx.lineTo(710, surf); cx.stroke();
    smallText('1 CM', 800, surf - 160, 56, '#4fd8ff', 1);
    grain(540, gy, 34);
    if (i === 9 && u > 0.85) { bigText('¡PLOF!', 540, surf - 120, 70, '#fff', 1 + 0.3 * (1 - ss(0.85, 0.95, u)), 1); puff(540, surf - 10, (u - 0.85) * 3, 8, 'rgba(255,255,255,'); }
    camOff(); stopwatch(540, 900, secs);
    if (i === 9) { cx.save(); cx.globalAlpha = 0.85; for (var q = 0; q < 6; q++) { cx.strokeStyle = 'rgba(255,210,63,' + (0.35 - q * 0.05).toFixed(2) + ')'; cx.lineWidth = 6; cx.beginPath(); cx.arc(540, 900, 110 + q * 10, t * 9 - q * 0.3, t * 9 - q * 0.3 + 1.2); cx.stroke(); } cx.restore(); }
  } else if (i === 10 || i === 11) {
    if (i === 10) {
      camOn(t, sh, 540, 1250); space(t, 1, 0, 0);
      earth(760, 1250, 230, t * 0.5, { ball: 1 });
      // cara grande soplando
      cx.save(); cx.translate(170, 1180); cx.fillStyle = SKIN; cx.beginPath(); cx.arc(0, 0, 140, 0, 6.283); cx.fill(); cx.lineWidth = 9; cx.strokeStyle = '#0a0f1f'; cx.stroke();
      cx.fillStyle = '#0a0f1f'; cx.beginPath(); cx.arc(40, -40, 12, 0, 6.283); cx.fill(); cx.beginPath(); cx.ellipse(110, 30, 18 + 4 * Math.sin(t * 20), 14, 0, 0, 6.283); cx.fill(); cx.restore();
      cx.strokeStyle = 'rgba(200,235,255,0.8)'; cx.lineWidth = 7; cx.lineCap = 'round';
      for (var w = 0; w < 5; w++) { var ph = (lt * 1.8 + w * 0.2) % 1; cx.beginPath(); cx.moveTo(310 + ph * 220, 1180 + (w - 2) * 40 + Math.sin(ph * 9) * 10); cx.lineTo(370 + ph * 220, 1180 + (w - 2) * 44 + Math.sin(ph * 9 + 1) * 10); cx.stroke(); }
      for (var m = 0; m < 26; m++) { var dl = Math.max(0, lt - 0.5 - hs(m) * 0.4), an = Math.PI * (0.55 + hs(m + 3) * 0.9), r0 = 236 + dl * (220 + 200 * hs(m + 8)); cx.fillStyle = '#e8d6b0'; cx.beginPath(); cx.arc(760 + Math.cos(an) * r0, 1250 + Math.sin(an) * r0 * 1.0, 6, 0, 6.283); cx.fill(); }
    } else {
      var zo = 1 - 0.65 * ss(0, 1, u); cx.setTransform(zo, 0, 0, zo, 540 - 540 * zo, 1200 - 1200 * zo); space(t, 1, -lt * 60, lt * 30);
      earth(760, 1250, 230, t * 0.5, { ball: 1 });
      for (m = 0; m < 26; m++) { var dl2 = lt + 0.8 + (C[11] - C[10]) * 0.3, an2 = Math.PI * (0.55 + hs(m + 3) * 0.9), r2 = 236 + dl2 * (170 + 150 * hs(m + 8)), px2 = 760 + Math.cos(an2) * r2, py2 = 1250 + Math.sin(an2) * r2; cx.strokeStyle = 'rgba(232,214,176,0.45)'; cx.lineWidth = 4 / zo; cx.beginPath(); cx.moveTo(760 + Math.cos(an2) * (r2 - 90), 1250 + Math.sin(an2) * (r2 - 90)); cx.lineTo(px2, py2); cx.stroke(); cx.fillStyle = '#f3e3c0'; cx.beginPath(); cx.arc(px2, py2, 9 / zo, 0, 6.283); cx.fill(); }
      camOff(); smallText('BASTA CON 0,4 MM/S', 540, 1660, 58, '#fff', ss(0.2, 0.4, u));
    }
  } else if (i === 12) {
    camOn(t, sh, 540, 1250); space(t, 1, 0, 0);
    earth(540, 1300, 360, 0.9 + t * 0.05, { ball: 0.35 });
    var lx = lerp(430, 600, ss(0, 0.5, u)), ly = lerp(1180, 1080, ss(0, 0.5, u)), lr = 175;
    cx.save(); cx.beginPath(); cx.arc(lx, ly, lr, 0, 6.283); cx.clip();
    cx.fillStyle = '#1d5fc0'; cx.fillRect(lx - lr, ly - lr, lr * 2, lr * 2);
    cx.fillStyle = '#3fbf6a'; cx.fillRect(lx - lr, ly + 40, lr * 2, lr);
    var mh = 26 * ss(0.3, 0.6, u) + 2; cx.fillStyle = '#9aa3b5'; cx.beginPath(); cx.moveTo(lx - 30, ly + 41); cx.lineTo(lx - 4, ly + 41 - mh); cx.lineTo(lx + 3, ly + 41 - mh * 0.85); cx.lineTo(lx + 30, ly + 41); cx.closePath(); cx.fill();
    cx.fillStyle = '#fff'; cx.beginPath(); cx.moveTo(lx - 9, ly + 41 - mh * 0.65); cx.lineTo(lx - 4, ly + 41 - mh); cx.lineTo(lx + 3, ly + 41 - mh * 0.85); cx.lineTo(lx + 6, ly + 41 - mh * 0.62); cx.closePath(); cx.fill();
    cx.restore();
    cx.lineWidth = 18; cx.strokeStyle = '#222b44'; cx.beginPath(); cx.arc(lx, ly, lr, 0, 6.283); cx.stroke(); cx.lineWidth = 8; cx.strokeStyle = '#c9d4ea'; cx.stroke();
    cx.lineCap = 'round'; cx.lineWidth = 36; cx.strokeStyle = '#5b3a29'; cx.beginPath(); cx.moveTo(lx + lr * 0.72, ly + lr * 0.72); cx.lineTo(lx + lr * 1.5, ly + lr * 1.5); cx.stroke();
    cx.strokeStyle = '#ff3b4e'; cx.lineWidth = 6; cx.beginPath(); cx.arc(lx - 4, ly + 41 - mh * 0.5, 40, 0, 6.283); cx.stroke();
    smallText('EVEREST', lx - 4, ly - 80, 50, '#fff', ss(0.45, 0.6, u));
  }
};
"""
MODULE = ''
