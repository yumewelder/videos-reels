import re
# Cosa nº 14 (v9, híbrido 2D + 3D): ¿Qué pasaría si escribes a la nave más lejana?
# NASA (nota del 18/11/2026): Voyager 1 llegó a un día luz de la Tierra (≈25.900 millones de km); una señal tarda 24 h en ir
# y 24 h en volver. Luz: Luna ≈1,3 s, Sol ≈8 min (8,3), Neptuno ≈4 h (≈30 UA = 4,2 h).
HOOK_KEYS = ['nave', 'lejana', 'escribes']
ASK = '¿LO SABÍAS?'
BTN = ['🤯', '😎']
NUM = 14
SHARE = 'quien te deja en visto un día entero'
FIX = {'Boyajer': 'Voyager', 'voyager': 'Voyager', 'luna': 'Luna', 'sol.': 'Sol.', 'Andáselo': 'Mándaselo', 'Pándaselo': 'Mándaselo', 'Bándaselo': 'Mándaselo', 'dejan': 'deja en'}
HOOKFIX = {'y': '¿Y', 'Y': '¿Y', 'lejana,': 'lejana?', 'te': 'Te'}
MERGE = [[['Anda', 'celo'], 'Mándaselo'], [['Anda', 'selo'], 'Mándaselo']]

def _w(T, pat, after, fb):
    for w in T['words']:
        if w[1] >= after - 0.05 and re.fullmatch(pat, re.sub(r'[^\wáéíóúñ]', '', w[0].lower())): return w[1]
    return fb

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, _w(T, 'te', 1.5, T['intro'][1] - 1.6), S[0], _w(T, 'pero', S[0], S[0] + 2.1), S[1], _w(T, 'deja', S[1], S[1] + 1.6),
            S[2], S[3], _w(T, 'aún|aun', S[3], S[3] + 2.4), S[4], S[5], O]

def TIMING(T):
    O = T['outro'][0]; q = _w(T, 'lo', O + 0.8, O + 2.2)
    return {'share': 0.05, 'ask': q - O - 0.05, 'btn': q - O + 0.3}

def MOODS(T):
    c = CUTS(T); D = T['duration']
    return [[0.3, c[1], 'wow'], [c[1], c[2], 'point'], [c[2], c[3], 'happy'], [c[3], c[4], 'nope'], [c[4], c[6], 'wow'], [c[6], c[8], 'think'],
            [c[8], c[9], 'nope'], [c[9], c[10], 'wow'], [c[10], c[11], 'point'], [c[11], D, 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<div id="stage"><canvas id="cb" width="1080" height="1920"></canvas><canvas id="c3d" width="1080" height="1920"></canvas><canvas id="cj" width="1080" height="1920"></canvas></div>' + ''.join([
    pill(1, 'COMO LO IMAGINAS', '#ff3b4e', '#fff'),
    pill(2, 'LA REALIDAD', '#3ddc84', '#0a0f1f', 56),
    pill(3, '1 DÍA ENTERO', '#ffd23f', '#0a0f1f', 58),
    pill(4, '300.000 KM/S', '#4fd8ff', '#0a0f1f', 56),
    pill(5, 'LUNA: 1,3 S', '#ffffff', '#0a0f1f', 56),
    pill(6, 'SOL: 8 MINUTOS', '#ffd23f', '#0a0f1f', 54),
    pill(7, 'NEPTUNO: 4 HORAS', '#4f86ff', '#fff', 52),
    pill(8, 'FALTAN ≈ 20 HORAS', '#ff3b4e', '#fff', 52),
    pill(9, '1 DÍA LUZ', '#ffd23f', '#0a0f1f', 60),
    pill(10, '≈ 25.900 MILLONES DE KM', '#4fd8ff', '#0a0f1f', 42),
    pill(11, 'RESPUESTA: OTRO DÍA', '#c06bff', '#fff', 48),
    pill(12, 'PASADO MAÑANA', '#3ddc84', '#0a0f1f', 56)]) + '<div id="guard">🔖 GUÁRDALO</div>'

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
var wDia = wt(/^día$/, C[3]) || C[3] + 1.2, wVel = wt(/^velocidad$/, C[4]) || C[4] + 0.3, wLuna = wt(/^luna$/, C[5]) || C[5] + 0.7;
var wMin = wt(/^minutos$/, C[6]) || C[6] + 0.4, wSol = wt(/^sol$/, C[6]) || C[7] - 0.6, wHoras = wt(/^horas$/, C[7]) || C[7] + 0.3, wNep = wt(/^neptuno$/, C[7]) || C[7] + 1.4;
var w20 = wt(/^(20|veinte)$/, C[8]) || C[9] - 0.8, wVoy = wt(/^voyager$/, C[9]) || C[9] + 0.6, w26 = wt(/^(26|veintiséis)$/, C[9]) || C[9] + 1.9;
var wLees = wt(/^lees$/, C[10]) || C[10] + 1.2, wPas = wt(/^pasado$/, C[10]) || C[10] + 1.5;
var GO = C[4] + 0.1, MOON = wLuna + 0.15;
window.__PT = { GO: GO, MOON: MOON, wSol: wSol, wNep: wNep, wVoy: wVoy, wLees: wLees, wHoras: wHoras, w20: w20, w26: w26 };
pillT(1, C[2] + 0.03, C[3]); pillT(2, C[3] + 0.05, wDia); pillT(3, wDia, C[4]); pillT(4, wVel, C[5]); pillT(5, MOON, C[6]); pillT(6, wMin, C[7]); pillT(7, wHoras, C[8]);
pillT(8, w20, C[9]); pillT(9, C[9] + 0.3, w26); pillT(10, w26, C[10]); pillT(11, C[10] + 0.3, wPas); pillT(12, wPas, C[11]);
flashes([2, 3, 9]); guardalo(O + 0.9);
tl.to('#stage', { opacity: 0.34, duration: 0.3, immediateRender: false }, O);
function pulse(x, y, r, t) { glowDot(x, y, r * 2.4, 'rgba(255,210,63,0.55)'); cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(x, y, r * 0.45, 0, 6.283); cx.fill(); cx.strokeStyle = 'rgba(255,210,63,' + (0.6 + 0.4 * Math.sin(t * 20)).toFixed(2) + ')'; cx.lineWidth = 5; cx.beginPath(); cx.arc(x, y, r * (1 + 0.3 * Math.sin(t * 20)), 0, 6.283); cx.stroke(); }
function trail(x1, y1, x2, y2) { var g = cx.createLinearGradient(x1, y1, x2, y2); g.addColorStop(0, 'rgba(255,210,63,0)'); g.addColorStop(1, 'rgba(255,210,63,0.9)'); cx.strokeStyle = g; cx.lineWidth = 12; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(x1, y1); cx.lineTo(x2, y2); cx.stroke(); }
function chat(w, h, mode, t, k) {
  cx.fillStyle = '#0f1a2e'; cx.fillRect(-w / 2, -h / 2, w, h); cx.fillStyle = '#1b2a48'; cx.fillRect(-w / 2, -h / 2, w, 110);
  cx.fillStyle = '#ffd23f'; cx.beginPath(); cx.arc(-w / 2 + 64, -h / 2 + 58, 30, 0, 6.283); cx.fill(); cx.font = '800 34px Inter, sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.fillStyle = '#fff'; cx.fillText('Voyager 1', -w / 2 + 110, -h / 2 + 46);
  cx.font = '600 24px Inter, sans-serif'; cx.fillStyle = mode === 2 ? '#3ddc84' : '#8a95a8'; cx.fillText(mode === 2 ? 'en línea' : 'a 1 día luz', -w / 2 + 110, -h / 2 + 80);
  var by = -h / 2 + 240; bubble(w / 2 - 190, by, 300, 92, '¡Hola! 👋', '#ffd23f', 42, true);
  if (mode === 2) { ticks(w / 2 - 120, by + 70, 2, '#4fd8ff', 34); if (k > 0) bubble(-w / 2 + 180, by + 190, 290, 92, '¡Hola! 🛰️', '#ffffff', 42, false); }
  else { ticks(w / 2 - 110, by + 70, 1, '#8a95a8', 34); cx.font = '700 30px Inter, sans-serif'; cx.fillStyle = '#8a95a8'; cx.textAlign = 'center'; cx.fillText('enviando' + ['.', '..', '...'][Math.floor(t * 3) % 3], 0, by + 160); }
}
function calendar(x, y, txt, flip) {
  cx.save(); cx.translate(x, y); cx.rotate(-0.04); rrect(-230, -120, 460, 240, 26); cx.fillStyle = '#fff'; cx.fill(); cx.lineWidth = 8; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.fillStyle = '#ff3b4e'; rrect(-230, -120, 460, 70, 26); cx.fill(); cx.fillRect(-230, -80, 460, 30);
  cx.scale(1, 1 - 0.9 * flip); cx.font = '900 ' + (txt.length > 8 ? 46 : 64) + 'px "Archivo Black", sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillStyle = '#0a0f1f'; cx.fillText(txt, 0, 40); cx.restore();
}
function stopw(x, y, txt) { cx.save(); rrect(x - 190, y - 62, 380, 124, 30); cx.fillStyle = 'rgba(5,8,18,0.92)'; cx.fill(); cx.lineWidth = 7; cx.strokeStyle = '#ffd23f'; cx.stroke(); cx.restore(); bigText(txt, x, y + 4, 76, '#ffd23f', 1, 1, 10); }
host.update = function () {};
host.draw2d = function (t, sh, P) {
  var i = sh.i, u = sh.u;
  $('stage').style.transform = 'translateX(' + whipT(sh).toFixed(1) + 'px)';
  cx.clearRect(0, 0, 1080, 1920); bxc.clearRect(0, 0, 1080, 1920);
  onBack(function () { spaceBack(t, P.px || 0, P.py || 0, i === 6 ? 'rgba(255,170,60,0.14)' : 'rgba(60,110,255,0.12)'); });
  if (i === 0) { var k0 = ss(0.2, C[1] + 0.3, t), bx0 = lerp(-120, P.dish.x, k0), by0 = lerp(1500, P.dish.y, k0), z0 = 1 - 0.6 * k0; trail(bx0 - 260, by0 + 160, bx0, by0); cx.save(); cx.globalAlpha = 1 - ss(0.85, 1, k0); bubble(bx0, by0, 300 * z0, 90 * z0, '¡Hola! 👋', '#ffd23f', 42 * z0, true); cx.restore(); }
  if ((i >= 1 && i <= 3) || i === 10) {
    var F = P.top, s = P.manS, sit = i === 3 || (i === 10 && t < wLees), o = { col: '#4fd8ff', armL: 120, elbL: -70, armR: 100, elbR: -50 };
    if (sit) { o.crouch = 0.95; o.legL = -75; o.kneeL = 10; o.legR = 75; o.kneeR = -10; }
    if (i === 3) { o.armL = 60; o.armR = 70; o.mouth = -1; }
    if (i === 10 && t < wLees) { o.sleep = 1; o.armL = 40; o.armR = 40; o.elbL = 0; o.elbR = 0; }
    if (i === 10 && t >= wLees) { o.mouth = 1; o.eyes = 1.5; o.armL = 150; }
    if (i === 2) o.mouth = 0.6;
    var hd = stick(F.x, F.y, s, o);
    if (i !== 10 || t >= wLees) { cx.save(); cx.translate(hd.hR[0], hd.hR[1]); cx.rotate(-0.2); rrect(-13 * s, -23 * s, 26 * s, 46 * s, 8); cx.fillStyle = '#0a0f1f'; cx.fill(); cx.fillStyle = '#4fd8ff'; rrect(-10 * s, -19 * s, 20 * s, 36 * s, 5); cx.fill(); cx.restore(); }
    if (i === 1) { glowDot(860, 820, 40, 'rgba(255,210,63,0.6)'); smallText('VOYAGER 1', 860, 900, 40, '#ffd23f', 1); smallText('(muy, muy lejos)', 860, 950, 30, '#cfe6ff', 1); dashed(hd.hR[0] + 20, hd.hR[1] - 40, 840, 840, 'rgba(255,210,63,0.6)', 5); }
    if (i === 2) { var pk = ss(C[2], C[2] + 0.35, t); cx.save(); cx.globalAlpha = pk; phone(540, 1160, 520 * (0.85 + 0.15 * pk), 0.03, function (w, h) { chat(w, h, 2, t, t > C[2] + 0.9 ? 1 : 0); }); cx.restore();
      cx.save(); cx.strokeStyle = 'rgba(255,59,78,0.85)'; cx.lineWidth = 16; cx.setLineDash([40, 24]); rrect(30, 700, 1020, 1170, 50); cx.stroke(); cx.restore(); if (t > C[2] + 0.5) bigText('¡AL MOMENTO!', 540, 1780, 76, '#ff6a6a', popK(t, C[2] + 0.5), 1); }
    if (i === 3) { phone(250, 1060, 300, -0.06, function (w, h) { cx.scale(300 / 520, 300 / 520); chat(520, 988, 1, t, 0); }); clockFace(790, 960, 150, (t - C[3]) / (C[4] - C[3]), '#ffd23f', t > wDia ? '24 H' : ''); }
    if (i === 10) {
      var cal = t < C[10] + 0.6 ? 'HOY' : (t < wPas - 0.1 ? 'MAÑANA' : 'PASADO MAÑANA');
      var f1 = Math.abs(t - (C[10] + 0.6)) < 0.12 ? 1 - Math.abs(t - (C[10] + 0.6)) / 0.12 : 0, f2 = Math.abs(t - (wPas - 0.1)) < 0.12 ? 1 - Math.abs(t - (wPas - 0.1)) / 0.12 : 0;
      calendar(540, 1680, cal, Math.max(f1, f2));
      if (t < wLees) bigText('z Z z', hd.head[0] + 100, hd.head[1] - 90 - 20 * Math.sin(t * 3), 54, '#cfe6ff', 1, 0.9);
      else { bubble(hd.head[0] + 230, hd.head[1] - 30, 300, 92, '¡Hola! 🛰️', '#ffffff', 42, false); bigText('¡BZZZ!', hd.hR[0] + 120, hd.hR[1] + 40, 50, '#ffd23f', popK(t, wLees), 1); }
    }
  }
  if (i === 4 || i === 5) {
    var Ea = P.earth, Mo = P.moon, pk2 = cl((t - GO) / (MOON - GO), 0, 1.6), px = lerp(Ea.x, Mo.x, pk2), py = lerp(Ea.y, Mo.y, pk2);
    dashed(Ea.x, Ea.y, lerp(Ea.x, Mo.x, 1.6), lerp(Ea.y, Mo.y, 1.6), 'rgba(255,255,255,0.35)', 5);
    if (i === 4) { var tp = P.top; stick(tp.x, tp.y, P.manS, { col: '#4fd8ff', armR: 160, armL: -30, mouth: 0.6 }); }
    if (t > GO) { trail(lerp(Ea.x, Mo.x, Math.max(0, pk2 - 0.35)), lerp(Ea.y, Mo.y, Math.max(0, pk2 - 0.35)), px, py); pulse(px, py, 26, t); }
    var secs = 1.3 * cl((t - GO) / (MOON - GO), 0, 1); stopw(540, 1780, secs.toFixed(1).replace('.', ',') + ' S');
    if (i === 5) smallText('LUNA', Mo.x, Mo.y + Mo.ppu * 0.42 + 60, 50, '#fff', 1);
  }
  if (i === 6) {
    var Su = P.sun, Ea2 = P.earth, k6 = cl((t - C[6]) / (wSol - C[6]), 0, 1), x6 = lerp(Ea2.x, Su.x, k6 * 0.9), y6 = lerp(Ea2.y, Su.y, k6 * 0.9);
    dashed(Ea2.x, Ea2.y, Su.x, Su.y, 'rgba(255,255,255,0.35)', 5); trail(lerp(Ea2.x, Su.x, Math.max(0, k6 * 0.9 - 0.3)), lerp(Ea2.y, Su.y, Math.max(0, k6 * 0.9 - 0.3)), x6, y6); pulse(x6, y6, 24, t);
    var tp6 = P.top; stick(tp6.x, tp6.y, P.manS, { col: '#4fd8ff', armR: 150 + 25 * Math.sin(t * 8), armL: -30 });
    stopw(540, 1780, Math.floor(8.3 * k6) + ' MIN');
  }
  if (i === 7 || i === 8) {
    var Ne = P.nep, k7 = cl((t - C[7]) / (wNep - C[7]), 0, 1), x7 = lerp(-80, Ne.x + 60, k7), y7 = lerp(1500, Ne.y - Ne.ppu * 1.5, k7);
    if (i === 8) { var k8 = (t - C[8]) / (C[9] - C[8]); x7 = lerp(Ne.x + 60, 1100, k8); y7 = lerp(Ne.y - Ne.ppu * 1.5, 760, k8); }
    trail(x7 - 300, y7 + 260, x7, y7); pulse(x7, y7, 24, t);
    if (i === 7) { stopw(540, 1780, t > wHoras ? '4 H' : Math.floor(240 * cl((t - C[7]) / (wHoras - C[7]), 0, 1)) + ' MIN'); smallText('NEPTUNO', Ne.x, Ne.y - Ne.ppu - 50, 50, '#bcd2ff', 1); }
    if (i === 8) { var bw = 860, bx = 110, by8 = 1600; cx.save(); rrect(bx, by8, bw, 70, 35); cx.fillStyle = 'rgba(255,255,255,0.15)'; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#fff'; cx.stroke(); rrect(bx, by8, bw * 4 / 24, 70, 35); cx.fillStyle = '#ffd23f'; cx.fill(); cx.restore();
      for (var hh = 0; hh <= 24; hh += 4) smallText(hh + 'h', bx + bw * hh / 24, by8 + 110, 34, '#cfe6ff', 1);
      if (t > w20) bigText('FALTAN 20 H', bx + bw * 14 / 24, by8 + 36, 46, '#ff6a6a', popK(t, w20), 1); }
  }
  if (i === 9) {
    var Dh = P.dish, ka = cl((t - C[9]) / (wVoy - C[9]), 0, 1), x9 = lerp(-60, Dh.x, ka), y9 = lerp(1550, Dh.y, ka);
    if (ka < 1) { trail(x9 - 280, y9 + 200, x9, y9); pulse(x9, y9, 24, t); }
    else { var rr = (t - wVoy) * 900; if (rr < 700) { cx.strokeStyle = 'rgba(255,210,63,' + (1 - rr / 700).toFixed(2) + ')'; cx.lineWidth = 14; cx.beginPath(); cx.arc(Dh.x, Dh.y, rr, 0, 6.283); cx.stroke(); } }
    smallText('← TIERRA', 190, 1720, 44, '#4fd8ff', 1);
    if (t > w26) { var km = 25.9e9 * ss(w26, w26 + 0.7, t); bigText(fmt(km), 540, 820, 92, '#ffd23f', 1, 1); smallText('KILÓMETROS', 540, 910, 46, '#fff', 1); }
    else if (ka >= 1) bigText('¡LLEGÓ!', 540, 820, 90, '#ffd23f', popK(t, wVoy), 1);
  }
  if (i === 11) { var Dd = P.dish; ticks(Dd.x - 40, Dd.y - 280, 2, '#4fd8ff', 60); }
};
"""

MODULE = r"""
<script type="module">
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.184.0/+esm";
import { RoomEnvironment } from "https://cdn.jsdelivr.net/npm/three@0.184.0/examples/jsm/environments/RoomEnvironment.js/+esm";
""" + open('/home/claude/noche/escenas/kit3d.js').read() + r"""
const PT = window.__PT;
const E = makeEarth(1, false); scene.add(E);
const MO = makeMoon(0.42); scene.add(MO);
const SU = makeSun(1.5); scene.add(SU);
const NE = makeNeptune(1.0); scene.add(NE);
const VG = makeVoyager(); scene.add(VG);
host.render3d = function (t) {
  const sh = shotOf(t), i = sh.i, u = sh.u, P = {};
  E.visible = MO.visible = SU.visible = NE.visible = VG.visible = false;
  E.position.set(0, 0, 0); E.scale.setScalar(1); E.rotation.set(0.4, t * 0.4, 0.1); key.position.set(4, 5, 6);
  if (i === 0 || i === 9 || i === 11) {
    VG.visible = true; VG.position.set(0, 0, 0);
    if (i === 0) { VG.rotation.set(0.25, -0.9 + 0.35 * t, 0.1); const d = lerp3(22, 16, ss(0, C[1], t)); look([1.5, 0.6, d], [0, 1.7, 0]); P.px = t * 40; }
    else if (i === 9) { const k = ss(C[9], PT.wVoy, t); VG.rotation.set(0.2, lerp3(0.2, -0.6, k) + 0.05 * (t - C[9]), 0.05); const a = 0.5 - 0.25 * u; look([16 * Math.sin(a), 0.8, 16 * Math.cos(a)], [0, 1.3, 0]); P.px = a * 800; }
    else { VG.rotation.set(0.25, -0.3 + 0.2 * (t - C[11]), 0.1); const d = lerp3(16, 24, ss(C[11], T.duration, t)); look([1.2, 0.6, d], [0, 1.5, 0]); P.px = t * 20; }
    VG.updateMatrixWorld(true); P.dish = proj(V(0, 0, 0.5).applyMatrix4(VG.matrixWorld));
  } else if ((i >= 1 && i <= 3) || i === 10) {
    E.visible = true; const sp = i === 3 ? 0.4 + 2.2 * (t - C[3]) : (i === 10 ? 0.4 + 6.0 * (t - C[10]) : 0.4 + 0.3 * t); E.rotation.set(0.4, sp, 0.1);
    const z = i === 1 ? 4.6 - 0.4 * u : (i === 2 ? 4.2 : 4.5 - 0.3 * u); look([0.3 * Math.sin(t * 0.5), 0.35, z], [0, 1.55, 0]); key.position.set(i === 10 ? -2 : 4, 5, i === 10 ? -3 : 6);
    P.top = proj(V(0, 1.0, 0)); P.manS = i === 2 ? 1.6 : 2.1; P.px = t * 15;
  } else if (i === 4 || i === 5) {
    E.visible = MO.visible = true; E.position.set(-1.2, -2.1, 0); MO.position.set(1.15, 0.9, -0.5); MO.rotation.y = t * 0.2;
    if (i === 4) look([0.4 - 0.6 * u, 0.2, 12.5 - 0.8 * u], [0, -0.1, 0]); else look([1.4 + 0.4 * u, 1.0, 3.9 - 0.3 * u], [0.95, 0.95, -0.5]);
    P.earth = proj(E); P.moon = proj(MO); P.top = proj(V(-1.2, -1.1, 0)); P.manS = 0.6; P.px = t * 30;
  } else if (i === 6) {
    SU.visible = true; E.visible = true; SU.position.set(0.6, 0.0, -2); SU.rotation.y = t * 0.1; E.scale.setScalar(0.45); E.position.set(-1.3, -2.6, 1.5);
    look([-0.4 + 0.8 * u, 0.0, 14 + 1.5 * u], [0, 0.6, 0]); P.sun = proj(SU); P.earth = proj(E); P.top = proj(V(-1.3, -2.15, 1.5)); P.manS = 0.75; P.px = t * 25;
  } else if (i === 7 || i === 8) {
    NE.visible = true; NE.rotation.set(0.3, t * 0.3, 0.05);
    if (i === 7) look([0.6 - 0.8 * u, 0.2, 7.5], [0, 0.9, 0]); else { const d = lerp3(7.5, 16, ss(C[8], C[9], t)); look([-0.2, 0.2, d], [0, 0.9 + 0.8 * u, 0]); }
    P.nep = proj(NE); P.px = t * 30 + (i === 8 ? u * 500 : 0);
  }
  host.draw2d(t, sh, P);
  R.render(scene, cam);
};
host.ready();
</script>
"""
