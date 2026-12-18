import re
# Cosa nº 13 (v9, híbrido 2D + 3D): ¿Qué pasaría si la Tierra fuera una pelota de playa?
# Cálculo propio con datos NASA (densidad media 5.513 kg/m³, radio 6.371 km): pelota de 50 cm de diámetro
# -> masa ≈ 361 kg; g ≈ 3,85e-7 m/s² (≈ 25 millones de veces menos); caer 1 cm ≈ 3,8 min; v. escape ≈ 0,44 mm/s;
# Everest 8.849 m -> 0,35 mm.
HOOK_KEYS = ['tierra', 'pelota', 'playa']
ASK = '¿LO SABÍAS?'
BTN = ['🤯', '😎']
NUM = 13
SHARE = 'quien pierde la pelota en la playa'
FIX = {'Tu': 'Su', 'tu': 'su', 'tierra': 'Tierra', 'Andáselo': 'Mándaselo', 'Pándaselo': 'Mándaselo', 'Bándaselo': 'Mándaselo', 'Everest,': 'Everest?'}
HOOKFIX = {'Y': '¿Y', 'y': '¿Y', 'playa,': 'playa?', 'tierra': 'Tierra', 'te': 'Te'}
MERGE = [[['Anda', 'celo'], 'Mándaselo'], [['Anda', 'selo'], 'Mándaselo']]

def _w(T, pat, after, fb):
    for w in T['words']:
        if w[1] >= after - 0.05 and re.fullmatch(pat, re.sub(r'[^\wáéíóúñ]', '', w[0].lower())): return w[1]
    return fb

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, _w(T, 'te', 1.5, T['intro'][1] - 1.6), S[0], _w(T, 'no', S[0], S[0] + 0.6) + 0.2, S[1], _w(T, 'apretados', S[1], S[1] + 1.9),
            S[2], S[3], _w(T, 'tarda', S[3], S[3] + 2.4), S[4], S[5], O]

def TIMING(T):
    O = T['outro'][0]; q = _w(T, 'lo', O + 0.8, O + 2.2)
    return {'share': 0.05, 'ask': q - O - 0.05, 'btn': q - O + 0.3}

def MOODS(T):
    c = CUTS(T); D = T['duration']
    return [[0.3, c[1], 'wow'], [c[1], c[2], 'point'], [c[2], c[3], 'happy'], [c[3], c[4], 'nope'], [c[4], c[6], 'think'], [c[6], c[7], 'wow'],
            [c[7], c[9], 'think'], [c[9], c[10], 'wow'], [c[10], c[11], 'point'], [c[11], D, 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<div id="stage"><canvas id="cb" width="1080" height="1920"></canvas><canvas id="c3d" width="1080" height="1920"></canvas><canvas id="cj" width="1080" height="1920"></canvas></div>' + ''.join([
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, '≈ 360 KG', '#ffd23f', '#0a0f1f', 60),
    pill(4, 'ROCA + HIERRO', '#ff6a3d', '#fff', 54),
    pill(5, 'MEDIO METRO', '#ffd23f', '#0a0f1f', 56),
    pill(6, 'GRAVEDAD ÷ 25 MILLONES', '#4fd8ff', '#0a0f1f', 46),
    pill(7, 'A 1 CM DEL SUELO', '#ffffff', '#0a0f1f', 50),
    pill(8, '1 CM ≈ 4 MINUTOS', '#ffd23f', '#0a0f1f', 52),
    pill(9, 'ESCAPE ≈ 0,44 MM/S', '#c06bff', '#fff', 50),
    pill(10, 'ADIÓS PARA SIEMPRE', '#ff3b4e', '#fff', 50),
    pill(11, 'EVEREST ≈ 0,35 MM', '#3ddc84', '#0a0f1f', 52)]) + '<div id="guard">🔖 GUÁRDALO</div>'

CSS = r"""
#stage { position:absolute; inset:0; }
#cb, #c3d, #cj { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 34px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; z-index:5; }
#share { top:640px !important; font-size:44px !important; }
#ask { top:830px !important; }
#yesno { top:1000px !important; }
#yesno div { width:250px !important; font-size:84px !important; padding:10px 0 !important; }
#guard { position:absolute; left:50%; top:1170px; padding:12px 30px; border-radius:20px; background:#fff; color:#0a0f1f; font-family:var(--title); font-size:46px; border:6px solid #3ddc84; box-shadow:0 10px 0 rgba(0,0,0,.4); opacity:0; white-space:nowrap; }
"""

JS = r"""
var C = __CUTS__, END = T.duration, O = C[11]; window.__C = C;
""" + open('/home/claude/noche/escenas/kit8.js').read() + open('/home/claude/noche/escenas/kit9.js').read() + r"""
var w360 = wt(/^(360|trescientos)$/, C[2]) || C[3] + 1.2, wMedio = wt(/^medio$/, C[5]) || C[5] + 0.7, w25 = wt(/^(25|veinticinco)$/, C[6]) || C[6] + 1.2;
var wGrano = wt(/^grano$/, C[7]) || C[7] + 0.5, wCuatro = wt(/^(cuatro|4)$/, C[8]) || C[8] + 0.6, wCaer = wt(/^caer$/, C[8]) || C[9] - 0.6;
var wMedio2 = wt(/^medio$/, C[9]) || C[9] + 0.6, wPierde = wt(/^pierde$/, C[9]) || C[9] + 2.5, wTercio = wt(/^tercio$/, C[10]) || C[10] + 2.0;
var KICK2 = C[2] + 0.22, KICK3 = C[3] + 0.2, DROP = wGrano + 0.25, TOUCH = wCaer + 0.3, FLICK = C[9] + 0.35;
window.__PT = { KICK2: KICK2, KICK3: KICK3, DROP: DROP, TOUCH: TOUCH, FLICK: FLICK, w360: w360 };
pillT(1, C[2] + 0.03, C[3]); pillT(2, C[3] + 0.05, w360); pillT(3, w360, C[4]); pillT(4, C[4] + 0.35, C[5]); pillT(5, wMedio, C[6]);
pillT(6, w25, C[7]); pillT(7, C[7] + 0.35, C[8]); pillT(8, wCuatro, C[9]); pillT(9, wMedio2, wPierde); pillT(10, wPierde, C[10]); pillT(11, wTercio, C[11]);
flashes([2, 3, 4]); guardalo(O + 0.9);
tl.to('#stage', { opacity: 0.34, duration: 0.3, immediateRender: false }, O);
function grain(x, y, r) { cx.fillStyle = '#b07a3c'; cx.beginPath(); cx.moveTo(x - r, y); cx.lineTo(x - r * 0.5, y - r * 0.9); cx.lineTo(x + r * 0.7, y - r * 0.8); cx.lineTo(x + r, y + r * 0.2); cx.lineTo(x + r * 0.2, y + r * 0.9); cx.lineTo(x - r * 0.7, y + r * 0.7); cx.closePath(); cx.fill(); cx.lineWidth = 4; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.fillStyle = 'rgba(255,240,200,0.8)'; cx.beginPath(); cx.arc(x - r * 0.3, y - r * 0.4, r * 0.22, 0, 6.283); cx.fill(); }
function apple(x, y, r) { cx.fillStyle = '#e8344a'; cx.beginPath(); cx.arc(x - r * 0.35, y, r * 0.75, 0, 6.283); cx.arc(x + r * 0.35, y, r * 0.75, 0, 6.283); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.strokeStyle = '#5a3a1a'; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(x, y - r * 0.6); cx.lineTo(x + 6, y - r * 1.1); cx.stroke(); cx.fillStyle = '#3ddc84'; cx.beginPath(); cx.ellipse(x + 18, y - r * 1.0, 16, 8, -0.5, 0, 6.283); cx.fill(); cx.fillStyle = 'rgba(255,255,255,0.6)'; cx.beginPath(); cx.arc(x - r * 0.5, y - r * 0.3, r * 0.18, 0, 6.283); cx.fill(); }
function finger(x, y, s, open) { cx.save(); cx.translate(x, y); cx.scale(s, s); cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f';
  for (var sd = -1; sd <= 1; sd += 2) { cx.save(); cx.rotate(sd * (0.12 + 0.35 * open)); cx.fillStyle = '#e8b48a'; rrect(-36 + sd * 38, -440, 72, 450, 36); cx.fill(); cx.stroke(); cx.fillStyle = '#f6d2b8'; cx.beginPath(); cx.ellipse(sd * 38, -30, 22, 28, 0, 0, 6.283); cx.fill(); cx.restore(); }
  cx.restore(); }
function stopwatch(x, y, secs) {
  cx.save(); rrect(x - 200, y - 74, 400, 148, 34); cx.fillStyle = 'rgba(5,8,18,0.92)'; cx.fill(); cx.lineWidth = 8; cx.strokeStyle = '#ffd23f'; cx.stroke();
  cx.fillStyle = '#ffd23f'; cx.fillRect(x - 24, y - 100, 48, 26); cx.restore();
  var m = Math.floor(secs / 60), s = Math.floor(secs % 60); bigText(m + ':' + (s < 10 ? '0' : '') + s, x, y + 4, 96, '#ffd23f', 1, 1, 12);
}
function streaks(x, y, R, k) { if (k <= 0.01) return; cx.strokeStyle = 'rgba(255,255,255,' + (0.45 * k).toFixed(2) + ')'; cx.lineWidth = 5; cx.beginPath(); for (var j = 0; j < 26; j++) { var an = hs(j + 3) * 6.283, r1 = R * 1.15 + 20 + 120 * hs(j), r2 = r1 + 120 + 200 * hs(j + 5) * k; cx.moveTo(x + Math.cos(an) * r1, y + Math.sin(an) * r1); cx.lineTo(x + Math.cos(an) * r2, y + Math.sin(an) * r2); } cx.stroke(); }
host.update = function () {};
host.draw2d = function (t, sh, P) {
  var i = sh.i, u = sh.u, lt = sh.lt;
  $('stage').style.transform = 'translateX(' + whipT(sh).toFixed(1) + 'px)';
  cx.clearRect(0, 0, 1080, 1920); bxc.clearRect(0, 0, 1080, 1920);
  var B = P.ball, R = B.ppu;
  if (P.beach) onBack(function () { beachBack(t, P.hz); shadowE(P.sh.x, P.sh.y, P.sh.r, 0.38 * P.shA); });
  else onBack(function () { spaceBack(t, P.px || 0, P.py || 0, i === 4 ? 'rgba(255,110,40,0.12)' : 'rgba(60,110,255,0.12)'); });
  if (i === 0) {
    streaks(B.x, B.y, R, 1 - ss(0.2, C[1] - 0.2, t));
    var rk = ss(1.2, 1.9, t); if (rk > 0) { var y0 = B.y + R + 45; cx.strokeStyle = '#ffd23f'; cx.lineWidth = 9; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(B.x - R, y0); cx.lineTo(B.x - R + 2 * R * rk, y0); cx.moveTo(B.x - R, y0 - 24); cx.lineTo(B.x - R, y0 + 24); if (rk > 0.97) { cx.moveTo(B.x + R, y0 - 24); cx.lineTo(B.x + R, y0 + 24); } cx.stroke(); bigText('50 CM', B.x, y0 + 62, 62, '#ffd23f', 1, rk); }
  }
  if ((i >= 1 && i <= 3) || i === 5) {
    var G = P.man, s = P.manS, o = { col: '#ff6a3d', armL: -25, armR: 25 }, gx = G.x, gy = G.y;
    if (i === 1) { var w = ss(C[1], C[1] + 1.0, t); gx = lerp(G.x - 160, G.x, w); o.armR = 150 + 20 * Math.sin(t * 9); o.legL = -10 + 22 * Math.sin(t * 9) * (1 - w); o.legR = 10 - 22 * Math.sin(t * 9) * (1 - w);
      if (t > C[2] - 0.55) { var wu = ss(C[2] - 0.55, C[2] - 0.05, t); o.legR = -35 * wu; o.kneeR = 70 * wu; o.armL = 40 * wu; o.armR = lerp(o.armR, -40, wu); } }
    if (i === 2) { var kk = ss(KICK2 - 0.12, KICK2, t); o.legR = lerp(-35, 85, kk); o.kneeR = lerp(70, 0, kk); o.armL = 60; o.armR = -50; o.mouth = t > KICK2 ? 0.8 : 0; }
    if (i === 3) { var k3 = ss(KICK3 - 0.12, KICK3, t), hop = t > KICK3 + 0.05 && t < KICK3 + 1.3; o.legR = hop ? 60 : lerp(-35, 85, k3); o.kneeR = hop ? 70 : lerp(70, 0, k3); o.armL = hop ? 140 : 40; o.armR = hop ? 40 : -40; o.elbR = hop ? 60 : 0; o.mouth = t > KICK3 ? 1 : 0; o.eyes = t > KICK3 ? 1.5 : 1;
      if (hop) gy -= Math.abs(Math.sin((t - KICK3) * 9)) * 60; if (t > KICK3 + 1.3) { o.legR = 8; o.kneeR = 0; o.armL = -20; o.armR = 20; o.eyes = 1.6; o.mouth = 0.7; } }
    if (i === 5) { o.armR = 80; o.armL = 70; o.elbL = 20; }
    var hd = stick(gx, gy, s, o);
    if (i === 2 && t > KICK2) bigText('¡BOING!', 760, 1000, 92, '#fff', popK(t, KICK2), 1);
    if (i === 3 && t > KICK3 && t < KICK3 + 1.4) { bigText('¡AY!', hd.head[0] + 40, hd.head[1] - 150, 110, '#ff3b4e', popK(t, KICK3), 1); var ka = 1 - (t - KICK3) / 0.4; if (ka > 0) { cx.strokeStyle = 'rgba(255,255,255,' + ka.toFixed(2) + ')'; cx.lineWidth = 8; cx.beginPath(); for (var q = 0; q < 8; q++) { var an = q * 0.785; cx.moveTo(P.kick.x + Math.cos(an) * 40, P.kick.y + Math.sin(an) * 40); cx.lineTo(P.kick.x + Math.cos(an) * 110, P.kick.y + Math.sin(an) * 110); } cx.stroke(); } }
    if (i <= 3) { var D = P.disp, on = i === 3 && t > w360 - 0.45; lcd(D.x, D.y, D.ppu * 1.1, D.ppu * 0.42, on ? Math.round(360 * ss(w360 - 0.45, w360 + 0.02, t)) + ' KG' : '0 KG', '#7dffb0', D.ppu * 0.27);
    }
    if (i === 2) { cx.save(); cx.strokeStyle = 'rgba(255,59,78,0.85)'; cx.lineWidth = 16; cx.setLineDash([40, 24]); rrect(30, 700, 1020, 1170, 50); cx.stroke(); cx.restore(); }
    if (i === 5) { var tk = ss(C[5] + 0.1, wMedio, t), yT = B.y + R * 0.05, xa = B.x - R, xb = B.x - R + 2 * R * tk;
      cx.lineCap = 'butt'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 34; cx.beginPath(); cx.moveTo(hd.hR[0], hd.hR[1]); cx.lineTo(xa, yT); cx.lineTo(xb, yT); cx.stroke(); cx.strokeStyle = '#ffd23f'; cx.lineWidth = 24; cx.stroke();
      cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 3; cx.beginPath(); for (var m = 0; m < 2 * R * tk; m += R / 10) { cx.moveTo(xa + m, yT - 12); cx.lineTo(xa + m, yT + 4); } cx.stroke();
      cx.fillStyle = '#ff3b4e'; rrect(hd.hR[0] - 34, hd.hR[1] - 30, 68, 60, 14); cx.fill(); cx.lineWidth = 5; cx.stroke();
      if (t > wMedio) bigText('50 CM', B.x, B.y - R - 90, 110, '#ffd23f', popK(t, wMedio), 1); }
  }
  if (i === 4) {
    var c0 = P.core;
    arrow(c0.x + 300, c0.y - 500, c0.x + 40, c0.y - 50, '#ffd23f', 12); bigText('HIERRO', c0.x + 300, c0.y - 560, 70, '#ffd23f', popK(t, C[4] + 0.6), ss(C[4] + 0.5, C[4] + 0.7, t));
    if (t > C[4] + 0.9) { arrow(c0.x - 300, c0.y - 470, c0.x - 0.45 * c0.ppu, c0.y - 0.35 * c0.ppu, '#ff9a5a', 12); bigText('ROCA', c0.x - 300, c0.y - 530, 70, '#ff9a5a', popK(t, C[4] + 0.9), 1); }
    var gs = 7.5, hx = 930, hy = 1730 + 18 * Math.sin(t * 2); stick(hx, hy + 172 * gs, gs, { col: '#ff6a3d', armL: 215, elbL: 10, armR: 20, mouth: 1, eyes: 1.6 });
  }
  if (i === 6) {
    var ap = P.apple;
    stick(P.man.x, P.man.y, P.manS, { col: '#ff6a3d', rot: -0.35, armL: 120, armR: t > C[6] + 0.7 ? 150 : 128, elbR: -20, legL: -25, legR: 30, kneeR: 30, mouth: t > w25 ? 1 : 0, eyes: t > w25 ? 1.5 : 1 });
    if (t > C[6] + 0.7) { dashed(ap.x, ap.y, B.x, B.y, 'rgba(79,216,255,0.6)', 5); smallText('casi no se mueve', (ap.x + B.x) / 2 + 60, (ap.y + B.y) / 2 - 40, 40, '#bff2ff', ss(C[6] + 1.0, C[6] + 1.3, t)); }
    apple(ap.x, ap.y, 44);
    if (t > w25) { var n = Math.round(25e6 * ss(w25, w25 + 0.5, t)); bigText('÷ ' + fmt(Math.max(1, n)), 540, 800, 104, '#4fd8ff', t < w25 + 0.5 ? 1 : popK(t, w25 + 0.5), 1); }
  }
  if (i === 7 || i === 8) {
    var sy = P.surf.y, g1 = P.g1.y, fall = cl((t - DROP) / (TOUCH - DROP), 0, 1), gy2 = lerp(g1, sy - 22, fall * fall);
    if (i === 7) { var op = ss(wGrano - 0.05, wGrano + 0.25, t); finger(540, g1 - 30 - 60 * op, 0.9, op); }
    dashed(820, g1, 820, sy, 'rgba(255,255,255,0.85)', 7); cx.strokeStyle = '#fff'; cx.lineWidth = 7; cx.beginPath(); cx.moveTo(790, g1); cx.lineTo(850, g1); cx.moveTo(790, sy); cx.lineTo(850, sy); cx.stroke();
    smallText('1 CM', 940, (g1 + sy) / 2, 56, '#fff', 1);
    grain(540, gy2, 22);
    if (i === 8) { stopwatch(540, 830, 228 * fall); smallText('tiempo real', 540, 940, 36, '#cfe6ff', 1);
      if (t > TOUCH) { var pa = (t - TOUCH) / 0.6; if (pa < 1) { cx.fillStyle = 'rgba(230,200,140,' + (0.8 * (1 - pa)).toFixed(2) + ')'; for (var q2 = 0; q2 < 8; q2++) { var an2 = Math.PI + hs(q2) * Math.PI; cx.beginPath(); cx.arc(540 + Math.cos(an2) * 70 * pa * (1 + hs(q2 + 3)), sy - 10 + Math.sin(an2) * 30 * pa, 8, 0, 6.283); cx.fill(); } } bigText('¡PLOF!', 540, sy - 200, 80, '#fff', popK(t, TOUCH), 1); } }
  }
  if (i === 9) {
    var gp = P.gr, st = P.gr0;
    if (t < FLICK + 0.3) finger(st.x + 230 - 170 * ss(FLICK - 0.25, FLICK, t), st.y + 60, 0.7, 0);
    if (t > FLICK) dashed(st.x, st.y, gp.x, gp.y, 'rgba(255,210,63,0.75)', 6);
    glowDot(gp.x, gp.y, 46, 'rgba(255,200,120,0.8)'); grain(gp.x, gp.y, 14);
    if (t > FLICK) { cx.save(); rrect(70, 1650, 390, 90, 26); cx.fillStyle = 'rgba(5,8,18,0.85)'; cx.fill(); cx.restore(); smallText('⏩ ACELERADO', 265, 1696, 40, '#ffd23f', 1); }
  }
  if (i === 10) {
    var sp = P.surf, Lx = 540, Ly = sp.y - 320, LR = 230, zk = ss(C[10] + 0.2, C[10] + 0.8, t);
    cx.save(); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 40; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(Lx + LR * 0.7 * zk, Ly + LR * 0.7 * zk); cx.lineTo(Lx + LR * 1.35 * zk, Ly + LR * 1.35 * zk); cx.stroke(); cx.strokeStyle = '#8a5a2a'; cx.lineWidth = 26; cx.stroke(); cx.restore();
    cx.save(); cx.beginPath(); cx.arc(Lx, Ly, LR * zk, 0, 6.283); cx.clip();
    var sk = cx.createLinearGradient(0, Ly - LR, 0, Ly + LR); sk.addColorStop(0, '#7fc8ff'); sk.addColorStop(1, '#d9f0ff'); cx.fillStyle = sk; cx.fillRect(Lx - LR, Ly - LR, 2 * LR, 2 * LR);
    var by = Ly + 120; cx.fillStyle = '#3aa75c'; cx.fillRect(Lx - LR, by, 2 * LR, LR);
    cx.fillStyle = '#7d6a58'; cx.beginPath(); cx.moveTo(Lx - 150, by + 2); cx.lineTo(Lx - 40, by - 140); cx.lineTo(Lx, by - 190); cx.lineTo(Lx + 50, by - 130); cx.lineTo(Lx + 170, by + 2); cx.closePath(); cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
    cx.fillStyle = '#fff'; cx.beginPath(); cx.moveTo(Lx - 40, by - 140); cx.lineTo(Lx, by - 190); cx.lineTo(Lx + 50, by - 130); cx.lineTo(Lx + 20, by - 120); cx.lineTo(Lx - 5, by - 140); cx.lineTo(Lx - 25, by - 122); cx.closePath(); cx.fill();
    stick(Lx + 6, by - 186, 0.32, { col: '#ff6a3d', armR: 170, armL: -40 }); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 4; cx.beginPath(); cx.moveTo(Lx + 22, by - 250); cx.lineTo(Lx + 22, by - 300); cx.stroke(); cx.fillStyle = '#ffd23f'; cx.fillRect(Lx + 22, by - 300, 34, 20);
    cx.restore();
    cx.beginPath(); cx.arc(Lx, Ly, LR * zk, 0, 6.283); cx.lineWidth = 18; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.lineWidth = 10; cx.strokeStyle = '#cfd6e2'; cx.stroke();
    if (zk > 0.9) { dashed(Lx, Ly + LR, sp.x, sp.y - 6, 'rgba(255,255,255,0.8)', 5); var rx = 860, ra = by - 190, rb = by; cx.strokeStyle = '#ffd23f'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(rx, ra); cx.lineTo(rx, rb); cx.moveTo(rx - 22, ra); cx.lineTo(rx + 22, ra); cx.moveTo(rx - 22, rb); cx.lineTo(rx + 22, rb); cx.stroke(); }
    if (t > wTercio) bigText('0,35 MM', 540, Ly + LR + 95, 100, '#ffd23f', popK(t, wTercio), 1);
    bigText('EVEREST', Lx, Ly - LR * zk - 50, 58, '#fff', 1, zk);
  }
  if (i === 11) { var tp = P.top; stick(tp.x, tp.y + 6, 0.9, { col: '#ff6a3d', crouch: 0.9, legL: -70, kneeL: -20, legR: 70, kneeR: 20, armR: 150 + 25 * Math.sin(t * 7), armL: -40 }); }
};
"""

MODULE = r"""
<script type="module">
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.184.0/+esm";
import { RoomEnvironment } from "https://cdn.jsdelivr.net/npm/three@0.184.0/examples/jsm/environments/RoomEnvironment.js/+esm";
""" + open('/home/claude/noche/escenas/kit3d.js').read() + r"""
const PT = window.__PT;
const E = makeEarth(1, true); scene.add(E);
const SC = makeScale(); SC.scale.setScalar(0.62); scene.add(SC);
function ringTex() { return ctex(512, 512, (g) => { const L = [[1, '#3a8a4c'], [0.97, '#ff5a1f'], [0.55, '#ffa020'], [0.2, '#fff0a0']]; L.forEach((l, k) => { const rg = g.createRadialGradient(256, 256, 0, 256, 256, 256 * l[0]); rg.addColorStop(0, l[1]); rg.addColorStop(1, k === 1 ? '#c8401a' : l[1]); g.fillStyle = rg; g.beginPath(); g.arc(256, 256, 256 * l[0], 0, 6.283); g.fill(); }); }); }
const CORE = new THREE.Group(); scene.add(CORE);
{
  const crustM = E.userData.mat.clone(); crustM.side = THREE.DoubleSide;
  CORE.add(new THREE.Mesh(new THREE.SphereGeometry(1, 96, 64, 0, Math.PI * 1.5), crustM));
  CORE.add(new THREE.Mesh(new THREE.SphereGeometry(0.97, 64, 48, 0, Math.PI * 1.5), new THREE.MeshStandardMaterial({ color: 0xff5a1f, emissive: 0xc8401a, emissiveIntensity: 0.6, side: THREE.DoubleSide, roughness: 0.8 })));
  CORE.add(new THREE.Mesh(new THREE.SphereGeometry(0.55, 64, 48, 0, Math.PI * 1.5), new THREE.MeshStandardMaterial({ color: 0xffa020, emissive: 0xff8a10, emissiveIntensity: 0.8, side: THREE.DoubleSide })));
  CORE.add(new THREE.Mesh(new THREE.SphereGeometry(0.2, 48, 32), new THREE.MeshBasicMaterial({ color: 0xfff0a0 })));
  const rt = ringTex(); for (const a of [Math.PI, Math.PI / 2]) { const f = new THREE.Mesh(new THREE.CircleGeometry(1, 96, -Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ map: rt, emissive: 0xffffff, emissiveMap: rt, emissiveIntensity: 0.55, side: THREE.DoubleSide, roughness: 0.7 })); f.rotation.y = a; CORE.add(f); }
  CORE.add(sprite(glowTex('rgba(255,230,150,0.9)', 'rgba(255,140,30,0.3)'), 0.9));
}
const ballY = 1.13;
host.render3d = function (t) {
  const sh = shotOf(t), i = sh.i, u = sh.u, P = {};
  E.visible = true; SC.visible = false; CORE.visible = false; E.position.set(0, 0, 0); E.rotation.set(0.35, t * 0.5, 0.12);
  let bk = 0.55;
  if (i === 0) {
    bk = 0.6 * ss(0.6, C[1] - 0.2, t); const d = lerp3(2.4, 7.6, ss(0, C[1] - 0.1, t));
    E.rotation.y = t * 1.6; look([0.25 * Math.sin(t * 0.8), 0, d], [0, lerp3(0.9, 0.62, ss(0.5, C[1], t)), 0]);
  } else if (i <= 3 || i === 5) {
    P.beach = true; SC.visible = true; const bx = i === 5 ? 0.9 : 1.0; SC.position.set(bx, 0, 0); E.position.set(bx, ballY, 0); E.rotation.set(0.3, 0.6 + t * 0.25, 0.15);
    let cp = [0.2, 2.3, 16.5 - 1.2 * u], lk = [0.1, 3.1, 0], manX = -1.9;
    if (i === 2) { const k = Math.max(0, t - PT.KICK2); E.position.set(bx + 3.2 * k, ballY + 7.5 * k - 2 * k * k, 2.5 * k); E.rotation.set(0.3 + k * 9, k * 14, 0.2); lk = [0.1 + 1.2 * k, 3.1 + 2.8 * k, 0]; cp = [0.2, 2.3, 15.5]; }
    if (i === 3) { const sk = t > PT.KICK3 ? 0.08 * Math.exp(-(t - PT.KICK3) * 6) * Math.sin((t - PT.KICK3) * 60) : 0; E.rotation.z = 0.15 + sk; const z = ss(PT.w360 - 0.9, PT.w360 + 0.2, t); cp = [lerp3(0.2, 1.0, z) + sk * 2, lerp3(2.3, 2.4, z), lerp3(15.5, 10.5, z)]; lk = [lerp3(0.1, 0.6, z), lerp3(3.1, 1.9, z), 0]; }
    if (i === 5) { cp = [-0.6 + 0.6 * u, 1.8, 11.5]; lk = [-0.3, 2.6, 0]; manX = -1.8; }
    look(cp, lk);
    const g = proj(V(manX, -0.1, 0.4)), top = proj(V(manX, 3.7, 0.4)); P.man = g; P.manS = (g.y - top.y) / 195;
    P.hz = proj(V(0, cp[1], -3000)).y; const s0 = proj(V(E.position.x, -0.1, 0)); P.sh = { x: s0.x, y: s0.y, r: s0.ppu * 1.25 }; P.shA = i === 2 ? Math.max(0, 1 - (t - PT.KICK2) * 2) : 1;
    P.disp = proj(SC.userData.disp); P.kick = proj(V(bx - 0.95, 0.6, 0.3));
  } else if (i === 4) {
    E.visible = false; CORE.visible = true; CORE.rotation.set(0.32, 2.5 + 0.35 * u, 0.1); look([0.4 - 0.5 * u, 0.5, 6.6 - 0.6 * u], [0, 0.75, 0]); P.core = proj(CORE); P.px = t * 30;
  } else if (i === 6) {
    const a = -0.35 + 0.45 * u, rgt = V(Math.cos(a), 0, -Math.sin(a)), lk = rgt.clone().multiplyScalar(1.0).add(V(0, 1.3, 0)); look([lk.x + 13 * Math.sin(a), 1.2, lk.z + 13 * Math.cos(a)], [lk.x, lk.y, lk.z]); E.rotation.y = t * 0.6; P.px = a * 900;
    P.man = proj(rgt.clone().multiplyScalar(2.05).add(V(0, -1.5, 0.3))); P.manS = 2.6 * proj(V(0, 0, 0)).ppu / 195;
    const ap = rgt.clone().multiplyScalar(1.5).add(V(0, 1.2, 0)); const dt = Math.max(0, t - C[6] - 0.7); ap.multiplyScalar(1 - 0.0015 * dt * dt); P.apple = proj(ap);
  } else if (i === 7 || i === 8) {
    E.rotation.set(0.35, 0.9 + 0.02 * t, 0.12); const z = i === 8 ? 0.05 * u : -0.03 * u; look([0.02, 1.12, 0.62 - z], [0, 1.07, 0]);
    P.surf = proj(V(0, 1.0, 0)); P.g1 = proj(V(0, 1.04, 0));
  } else if (i === 9) {
    E.rotation.set(0.35, 0.9 + 0.02 * t, 0.12); const d = lerp3(2.6, 20, Math.pow(ss(C[9], C[10], t), 1.6)); look([0.5 * u, 1.0 + 0.3 * u, d], [0, 1.0 + 0.6 * u, 0]);
    const k = Math.max(0, t - PT.FLICK); P.gr0 = proj(V(0, 1.02, 0)); P.gr = proj(V(0.45 * k, 1.02 + 0.55 * k, 0.1 * k)); P.px = u * 400;
  } else if (i === 10) {
    E.rotation.set(0.35, 1.3 + 0.03 * t, 0.12); look([0.05, 1.3 - 0.04 * u, 1.0 - 0.15 * u], [0, 1.12, 0]); P.surf = proj(V(0, 1.0, 0)); P.py = u * 200;
  } else {
    bk = 0.45 * (1 - ss(T.duration - 2.5, T.duration - 0.6, t)); const d = lerp3(7.6, 3.2, ss(C[11], T.duration, t)); E.rotation.y = t * 1.0; look([0.25 * Math.sin(t * 0.8), 0, d], [0, 0.6, 0]);
    P.top = proj(V(0, 1.0, 0)); P.px = t * 20;
  }
  E.userData.setBall(bk);
  P.ball = proj(E);
  host.draw2d(t, sh, P);
  R.render(scene, cam);
};
host.ready();
</script>
"""
