import re
# Cosa nº 15 (v9, híbrido 2D + 3D, rompemitos): Los astronautas no flotan por falta de gravedad.
# NASA (What Is Microgravity? grados 5-8): a la altura de la Estación la gravedad es ~90 % de la de la superficie; los astronautas
# flotan porque están en caída libre junto con la estación; la estación va a ~28.000 km/h (17.500 mph). Altura ≈ 400 km.
HOOK_KEYS = ['astronautas', 'misma', 'gravedad']
ASK = '¿LO SABÍAS?'
BTN = ['🤯', '😎']
NUM = 15
SHARE = 'quien cree que en el espacio no pesas'
FIX = {'Tu': 'Su', 'Andáselo': 'Mándaselo', 'Pándaselo': 'Mándaselo', 'Bándaselo': 'Mándaselo', '28000': '28.000', 'km': 'km'}
HOOKFIX = {'tu': 'tu', 'te': 'Te', 'gravedad,': 'gravedad.'}
MERGE = [[['Anda', 'celo'], 'Mándaselo'], [['Anda', 'selo'], 'Mándaselo']]

def _w(T, pat, after, fb):
    for w in T['words']:
        if w[1] >= after - 0.05 and re.fullmatch(pat, re.sub(r'[^\wáéíóúñ]', '', w[0].lower())): return w[1]
    return fb

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    s1 = min(S[1], _w(T, 'si', S[0] + 2.5, S[1]))
    return [0, _w(T, 'te', 1.8, T['intro'][1] - 1.6), S[0], _w(T, 'tirando', S[0], S[0] + 1.7), s1, _w(T, 'desplomaría', s1, s1 + 1.6),
            S[2], S[3], _w(T, 'curva', S[3], S[3] + 1.6), S[4], _w(T, 'como', S[4] + 1.0, S[4] + 1.9), S[5], O]

def TIMING(T):
    O = T['outro'][0]; q = _w(T, 'lo', O + 0.8, O + 2.4)
    return {'share': 0.05, 'ask': q - O - 0.05, 'btn': q - O + 0.3}

def MOODS(T):
    c = CUTS(T); D = T['duration']
    return [[0.3, c[1], 'nope'], [c[1], c[2], 'think'], [c[2], c[3], 'point'], [c[3], c[4], 'wow'], [c[4], c[6], 'nope'], [c[6], c[7], 'wow'],
            [c[7], c[9], 'think'], [c[9], c[11], 'happy'], [c[11], c[12], 'point'], [c[12], D, 'happy']]

def pill(i, txt, bg, fg='#0a0f1f', fs=50):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:600px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

HTML = '<div id="stage"><canvas id="cb" width="1080" height="1920"></canvas><canvas id="c3d" width="1080" height="1920"></canvas><canvas id="cj" width="1080" height="1920"></canvas></div>' + ''.join([
    pill(1, 'MITO: «NO HAY GRAVEDAD»', '#ff3b4e', '#fff', 46).replace('top:600px', 'top:1700px'),
    pill(2, 'A 400 KM', '#4fd8ff', '#0a0f1f', 56),
    pill(3, '≈ 90 % DE GRAVEDAD', '#ffd23f', '#0a0f1f', 52),
    pill(4, 'SI FRENARA…', '#ff3b4e', '#fff', 56),
    pill(5, 'CAERÍA COMO UNA PIEDRA', '#ff3b4e', '#fff', 46),
    pill(6, '≈ 28.000 KM/H DE LADO', '#4fd8ff', '#0a0f1f', 48),
    pill(7, 'CAE SIN PARAR…', '#c06bff', '#fff', 52),
    pill(8, '…Y NUNCA LLEGA', '#3ddc84', '#0a0f1f', 54),
    pill(9, 'CAEN JUNTOS', '#ffd23f', '#0a0f1f', 58),
    pill(10, 'ASCENSOR SIN CABLE', '#ff6a3d', '#fff', 52),
    pill(11, 'GRAVEDAD ≈ 90 %', '#ffd23f', '#0a0f1f', 54),
    pill(12, 'CAÍDA LIBRE', '#3ddc84', '#0a0f1f', 60)]) + '<div id="guard">🔖 GUÁRDALO</div>'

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
var C = __CUTS__, END = T.duration, O = C[12]; window.__C = C;
""" + open('/home/claude/noche/escenas/kit8.js').read() + open('/home/claude/noche/escenas/kit9.js').read() + r"""
var wTierra = wt(/^tierra$/, C[2]) || C[2] + 1.1, w90 = wt(/^(90|noventa)$/, C[3]) || C[4] - 1.2, wDesp = C[5], w28 = wt(/^(28000|28|veintiocho)$/, C[6]) || C[6] + 1.6;
var wCurva = C[8], wCaida = wt(/^caída$/, C[11]) || C[11] + 2.2, wGrav = wt(/^gravedad$/, C[11]) || C[11] + 0.6, wCable = wt(/^cable$/, C[10]) || C[10] + 1.1;
var STOP = C[4] + 0.75;
window.__PT = { STOP: STOP, w28: w28 };
pillT(1, 0.4, C[1]); pillT(2, C[2] + 0.2, C[3]); pillT(3, w90, C[4]); pillT(4, C[4] + 0.1, C[5]); pillT(5, C[5] + 0.05, C[6]); pillT(6, w28, C[7]);
pillT(7, C[7] + 0.1, C[8]); pillT(8, C[8] + 0.05, C[9]); pillT(9, C[9] + 0.5, C[10]); pillT(10, C[10] + 0.1, C[11]); pillT(11, wGrav, wCaida); pillT(12, wCaida, C[12]);
flashes([2, 4, 9]); guardalo(O + 0.9);
tl.to('#stage', { opacity: 0.34, duration: 0.3, immediateRender: false }, O);
function astro(x, y, s, o) { o = o || {}; o.suit = true; o.col = '#f4f6fa'; o.skin = o.skin || '#e8b48a'; return stick(x, y, s, o); }
function floaty(x, y, s, t, ph, extra) { var r = 0.35 * Math.sin(t * 0.9 + ph) + (extra || 0); return astro(x, y + 20 * Math.sin(t * 1.6 + ph), s, { rot: r, armL: 120 + 20 * Math.sin(t * 2 + ph), armR: 140 + 20 * Math.cos(t * 2 + ph), legL: -30, kneeL: 30, legR: 25, kneeR: -20, mouth: 0 }); }
function bigArrow(x, y, len, col, lab, a) { if (a <= 0.01) return; cx.save(); cx.globalAlpha = a; arrow(x, y, x, y + len, col, 22); if (lab) smallText(lab, x, y - 40, 44, col, 1); cx.restore(); }
function speedo(x, y, v) {
  cx.save(); cx.translate(x, y); cx.beginPath(); cx.arc(0, 0, 200, Math.PI * 0.8, Math.PI * 2.2); cx.lineWidth = 34; cx.strokeStyle = 'rgba(255,255,255,0.18)'; cx.stroke();
  var k = v / 30000; cx.beginPath(); cx.arc(0, 0, 200, Math.PI * 0.8, Math.PI * (0.8 + 1.4 * k)); cx.strokeStyle = '#4fd8ff'; cx.stroke();
  var an = Math.PI * (0.8 + 1.4 * k); cx.strokeStyle = '#ffd23f'; cx.lineWidth = 12; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(0, 0); cx.lineTo(Math.cos(an) * 170, Math.sin(an) * 170); cx.stroke(); cx.fillStyle = '#ffd23f'; cx.beginPath(); cx.arc(0, 0, 20, 0, 6.283); cx.fill(); cx.restore();
  bigText(fmt(v), x, y + 110, 86, '#fff', 1, 1); smallText('KM/H', x, y + 185, 42, '#4fd8ff', 1);
}
// cañón de Newton: integración determinista desde el disparo hasta t (gravedad 1/r² hacia el centro de la Tierra en pantalla)
function cannonBall(Ec, Rp, r0, f, t0, t, Torb) {
  var vc = 2 * Math.PI * r0 / Torb, GM = vc * vc * r0, x = 0, y = -r0, vx = f * vc, vy = 0, dt = 1 / 120, pts = [[x, y]], hit = false;
  for (var tt = t0; tt < t; tt += dt) { var r = Math.sqrt(x * x + y * y); if (r < Rp) { hit = true; break; } var a = -GM / (r * r * r); vx += a * x * dt; vy += a * y * dt; x += vx * dt; y += vy * dt; pts.push([x, y]); }
  return { pts: pts, hit: hit, x: Ec.x + x, y: Ec.y + y };
}
function drawCannon(t, P, T7) {
  var Ec = P.earth, Rp = Ec.ppu * 3, r0 = Rp * 1.13, mx = Ec.x, my = Ec.y - Rp;
  cx.fillStyle = '#7d6a58'; cx.beginPath(); cx.moveTo(mx - 90, my + 30); cx.lineTo(mx, my - Rp * 0.13 + 4); cx.lineTo(mx + 90, my + 30); cx.closePath(); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  var ty = Ec.y - r0; cx.save(); cx.translate(mx, ty); cx.fillStyle = '#2a2e36'; rrect(-10, -18, 74, 32, 12); cx.fill(); cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.restore();
  stick(mx - 34, ty + 6, 0.32, { col: '#ff6a3d', armR: 80, armL: -30, mouth: 0.5 });
  var shots = [[0.5, T7 + 0.1, '#ff6a3d'], [0.78, T7 + 0.55, '#ffd23f'], [1.0, T7 + 1.0, '#3ddc84']];
  shots.forEach(function (sd) { if (t < sd[1]) return; var b = cannonBall(Ec, Rp, r0, sd[0], sd[1], t, 2.6); cx.strokeStyle = sd[2]; cx.lineWidth = 6; cx.setLineDash([14, 10]); cx.beginPath(); b.pts.forEach(function (p, j) { var X = Ec.x + p[0], Y = Ec.y + p[1]; if (j) cx.lineTo(X, Y); else cx.moveTo(X, Y); }); cx.stroke(); cx.setLineDash([]);
    cx.fillStyle = '#0a0f1f'; cx.beginPath(); cx.arc(b.x, b.y, 13, 0, 6.283); cx.fill(); cx.fillStyle = sd[2]; cx.beginPath(); cx.arc(b.x, b.y, 9, 0, 6.283); cx.fill();
    if (b.hit) bigText('¡PUM!', b.x, b.y - 40, 40, '#fff', 1, 1); });
}
function shaft(t, cxp, w) {
  cx.fillStyle = '#20242c'; cx.fillRect(0, 0, 1080, 1920); cx.fillStyle = '#2c313b'; cx.fillRect(cxp - w / 2, 0, w, 1920);
  var off = ((t * 1400) % 480); for (var k = -1; k < 6; k++) { var y = k * 480 - off + 480; cx.fillStyle = '#3a404c'; cx.fillRect(0, y, 1080, 26); smallText('PISO ' + (40 - Math.floor(t * 1400 / 480) - k), 150, y + 70, 36, '#8a95a8', 1); }
  cx.strokeStyle = 'rgba(255,255,255,0.12)'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(cxp - w / 2 - 20, 0); cx.lineTo(cxp - w / 2 - 20, 1920); cx.moveTo(cxp + w / 2 + 20, 0); cx.lineTo(cxp + w / 2 + 20, 1920); cx.stroke();
}
host.update = function () {};
host.draw2d = function (t, sh, P) {
  var i = sh.i, u = sh.u;
  $('stage').style.transform = 'translateX(' + whipT(sh).toFixed(1) + 'px)';
  cx.clearRect(0, 0, 1080, 1920); bxc.clearRect(0, 0, 1080, 1920);
  if (i === 10) onBack(function () { shaft(t - C[10] + 0.2, P.cab.x, P.cab.ppu * 3.6); });
  else if (i !== 1 && i !== 9) onBack(function () { spaceBack(t, P.px || 0, P.py || 0, 'rgba(60,110,255,0.12)'); });
  if (i === 0 || i === 12) { if (i === 0) { floaty(790, 1560, 1.5, t, 0, t * 0.4); bigText('¿0 G?', 300, 1480, 110, '#ff3b4e', popK(t, 0.5), ss(0.4, 0.6, t)); } var tr = P.truss; astro(tr.x, tr.y, 0.22, { armR: 150, armL: -20 }); }
  if (i === 1) { var hb = floaty(540, 1500, 2.1, t, 1.2, 0.4 * (t - C[1])); cx.save(); cx.translate(820, 1050 + 30 * Math.sin(t * 1.3)); cx.rotate(t * 0.8); cx.fillStyle = '#ffd23f'; rrect(-90, -14, 180, 28, 12); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.restore();
    var wr = 46 + 6 * Math.sin(t * 5); cx.fillStyle = 'rgba(120,200,255,0.75)'; cx.beginPath(); cx.ellipse(260, 1180 + 25 * Math.sin(t * 1.1), wr, wr * 0.86, 0, 0, 6.283); cx.fill(); cx.fillStyle = 'rgba(255,255,255,0.8)'; cx.beginPath(); cx.arc(245, 1165 + 25 * Math.sin(t * 1.1), 12, 0, 6.283); cx.fill();
    bigText('FLOTA…', 540, 1800, 70, '#fff', 1, ss(C[1] + 0.3, C[1] + 0.5, t)); }
  if (i === 2) { var Is = P.iss, Ep = P.ground; cx.strokeStyle = '#ffd23f'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(Is.x + 190, Is.y); cx.lineTo(Is.x + 190, Ep.y); cx.moveTo(Is.x + 165, Is.y); cx.lineTo(Is.x + 215, Is.y); cx.moveTo(Is.x + 165, Ep.y); cx.lineTo(Is.x + 215, Ep.y); cx.stroke(); smallText('400 KM', Is.x + 330, (Is.y + Ep.y) / 2, 52, '#ffd23f', 1);
    var ga = ss(wTierra - 0.1, wTierra + 0.25, t); for (var q = -1; q <= 1; q++) bigArrow(Is.x + q * 110, Is.y + 70, 140 + 40 * Math.sin(t * 6 + q), '#ff6a3d', q === 0 ? '' : '', ga);
    if (ga > 0) smallText('LA TIERRA TIRA', Is.x - 40, Is.y + 300, 46, '#ff9a5a', ga); astro(Is.x - 60, Is.y - 30, 0.25, { armR: 150, armL: -20 }); }
  if (i === 3) { var D = P.disp, top = P.top; cx.strokeStyle = 'rgba(255,255,255,0.25)'; cx.lineWidth = 14; cx.beginPath(); for (var q3 = -1; q3 <= 1; q3 += 2) { cx.moveTo(top.x + q3 * 300, top.y + 150); cx.lineTo(top.x + q3 * 120, 1920); } cx.stroke(); smallText('torre imaginaria de 400 km', 540, 1840, 36, '#cfe6ff', 1);
    var pct = t < w90 - 0.55 ? 100 : Math.round(lerp(100, 90, ss(w90 - 0.55, w90, t))); lcd(D.x, D.y, D.ppu * 1.5, D.ppu * 0.55, pct + ' %', '#7dffb0', D.ppu * 0.36);
    astro(top.x, top.y, 2.0, { armL: -40, armR: t > w90 ? 150 : 40, mouth: t > w90 ? 1 : 0, eyes: t > w90 ? 1.5 : 1 }); smallText('tu peso', D.x, D.y + D.ppu * 0.55, 38, '#cfe6ff', 1);
    if (t > w90) bigText('90 %', 540, 880, 150, '#ffd23f', popK(t, w90), 1); }
  if (i === 4 || i === 5 || i === 6) { var tr2 = P.truss, scared = i === 5;
    astro(tr2.x, tr2.y, 0.34, { armR: scared ? 160 : 150, armL: scared ? -160 : -20, mouth: scared ? 1 : 0, eyes: scared ? 1.5 : 1 });
    if (i === 4) { var sk = P.iss; if (t < STOP) { cx.strokeStyle = 'rgba(255,255,255,0.5)'; cx.lineWidth = 6; cx.beginPath(); for (var q4 = 0; q4 < 10; q4++) { var yy = sk.y - 250 + q4 * 55; cx.moveTo(sk.x + 520, yy); cx.lineTo(sk.x + 520 + 200 + 120 * hs(q4), yy); } cx.stroke(); } else bigText('¡FRENA!', 540, 820, 120, '#ff3b4e', popK(t, STOP), 1); }
    if (i === 5) { var ia = P.iss, rk = 1500 - 900 * Math.pow(0.0, 1); var ry = lerp(ia.y - 200, ia.y + 60, 0) ; cx.save(); cx.translate(220, ia.y - 40 + 160 * Math.sin(t * 0.001)); cx.fillStyle = '#7d6a58'; cx.beginPath(); cx.moveTo(-40, -20); cx.lineTo(10, -45); cx.lineTo(45, -10); cx.lineTo(30, 35); cx.lineTo(-30, 40); cx.closePath(); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.restore(); smallText('PIEDRA', 220, ia.y + 60, 36, '#cfe6ff', 1);
      bigArrow(220, ia.y + 110, 200, '#ff3b4e', '', 1); bigArrow(860, ia.y + 200, 200, '#ff3b4e', '', 1); }
    if (i === 6) { var I6 = P.iss; cx.strokeStyle = 'rgba(255,255,255,0.55)'; cx.lineWidth = 6; cx.beginPath(); for (var q6 = 0; q6 < 16; q6++) { var y6 = 760 + hs(q6) * 1000, x6 = ((hs(q6 + 9) * 1600 + t * 2600) % 1600) - 300; cx.moveTo(x6, y6); cx.lineTo(x6 + 220, y6); } cx.stroke();
      var v = 28000 * ss(C[6] + 0.1, w28, t); speedo(540, 1600, v); arrow(I6.x - 200, I6.y + 240, I6.x + 200, I6.y + 240, '#4fd8ff', 18); smallText('DE LADO', I6.x, I6.y + 300, 44, '#4fd8ff', 1); } }
  if (i === 7 || i === 8) { drawCannon(t, P, C[7]); if (i === 8) { var Ec = P.earth; cx.save(); cx.setLineDash([6, 12]); cx.strokeStyle = 'rgba(79,216,255,0.6)'; cx.lineWidth = 4; cx.beginPath(); cx.arc(Ec.x, Ec.y, Ec.ppu * 3 * 1.13, 0, 6.283); cx.stroke(); cx.restore();
      var Is8 = P.iss; arrow(Is8.x, Is8.y, Is8.x + (Ec.x - Is8.x) * 0.25, Is8.y + (Ec.y - Is8.y) * 0.25, '#ff6a3d', 12); smallText('cae', Is8.x + (Ec.x - Is8.x) * 0.3 + 40, Is8.y + (Ec.y - Is8.y) * 0.3, 40, '#ff9a5a', 1); } }
  if (i === 9) { var jg = 6 * Math.sin(t * 9); var hb9 = floaty(540, 1500 + jg, 2.0, t, 2.0, 0.2); bigArrow(260, 1000 + jg, 260, '#ffd23f', 'CAE', ss(C[9] + 0.3, C[9] + 0.5, t)); bigArrow(820, 1000 + jg, 260, '#ffd23f', 'CAE', ss(C[9] + 0.3, C[9] + 0.5, t)); smallText('astronauta', 540, 1790, 40, '#fff', 1); smallText('estación', 260, 1330, 36, '#cfe6ff', 1); smallText('estación', 820, 1330, 36, '#cfe6ff', 1); }
  if (i === 10) { var cb = P.cab, ctop = P.ctop; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 14; cx.beginPath(); cx.moveTo(ctop.x, ctop.y); cx.lineTo(ctop.x, ctop.y - 140); cx.stroke(); cx.strokeStyle = '#8a95a8'; cx.lineWidth = 8; cx.stroke();
    for (var f = -2; f <= 2; f++) { cx.beginPath(); cx.moveTo(ctop.x, ctop.y - 140); cx.lineTo(ctop.x + f * 12, ctop.y - 175 - 8 * Math.abs(f)); cx.stroke(); }
    if (t > wCable) bigText('✂', ctop.x + 120, ctop.y - 150, 70, '#ff3b4e', popK(t, wCable), 1);
    var pp = stick(cb.x, cb.y + 0.8 * cb.ppu - 60 - 30 * Math.sin(t * 2), 1.5, { rot: 0.2 * Math.sin(t * 1.3), col: '#ff6a3d', armL: 150, armR: 160, legL: -30, kneeL: 40, legR: 30, kneeR: -40, mouth: 1, eyes: 1.4 });
    bigArrow(130, 1000, 300, '#ff3b4e', 'CAE', 1); bigText('¡FLOTO!', 540, 1820, 70, '#ffd23f', 1, 1); }
  if (i === 11) { var hb11 = astro(330, 1700 + 15 * Math.sin(t * 1.5), 2.4, { rot: -0.15, armR: 175, elbR: -20, armL: -30, legL: -20, legR: 25, kneeR: -20, mouth: 0 }); cx.font = '900 70px sans-serif'; cx.textAlign = 'center'; cx.fillText('👍', hb11.hR[0], hb11.hR[1] - 30);
    if (t > wCaida) bigText('NO ES 0 G', 700, 1250, 66, '#ff6a6a', popK(t, wCaida), 1); }
};
"""

MODULE = r"""
<script type="module">
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.184.0/+esm";
import { RoomEnvironment } from "https://cdn.jsdelivr.net/npm/three@0.184.0/examples/jsm/environments/RoomEnvironment.js/+esm";
""" + open('/home/claude/noche/escenas/kit3d.js').read() + r"""
const PT = window.__PT;
const E = makeEarth(1, false); scene.add(E);
const ISS = makeISS(); scene.add(ISS);
const MOD = makeModule(); scene.add(MOD);
const SC = makeScale(); scene.add(SC);
const CAB = new THREE.Group(); scene.add(CAB);
{
  const wm = new THREE.MeshPhysicalMaterial({ color: 0xc9ced8, roughness: 0.35, metalness: 0.6, emissive: 0x30343c, emissiveIntensity: 0.5, side: THREE.DoubleSide });
  const fl = new THREE.MeshStandardMaterial({ color: 0x6a5a4a, roughness: 0.8, emissive: 0x201810, emissiveIntensity: 0.5 });
  const W = 3.4, H = 4.4, Dp = 3.0;
  const back = new THREE.Mesh(new THREE.PlaneGeometry(W, H), wm); back.position.z = -Dp / 2; CAB.add(back);
  for (const sx of [-1, 1]) { const sd = new THREE.Mesh(new THREE.PlaneGeometry(Dp, H), wm); sd.rotation.y = Math.PI / 2; sd.position.x = sx * W / 2; CAB.add(sd); }
  const flo = new THREE.Mesh(new THREE.BoxGeometry(W, 0.12, Dp), fl); flo.position.y = -H / 2; CAB.add(flo);
  const cei = new THREE.Mesh(new THREE.BoxGeometry(W, 0.12, Dp), wm); cei.position.y = H / 2; CAB.add(cei);
  const lamp = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.05, 0.4), new THREE.MeshBasicMaterial({ color: 0xfff6d0 })); lamp.position.y = H / 2 - 0.08; CAB.add(lamp);
  const pl = new THREE.PointLight(0xfff6d0, 8, 12, 1.4); pl.position.set(0, 1.5, 0.5); CAB.add(pl);
  for (const sx of [-1, 1]) { const fr = new THREE.Mesh(new THREE.BoxGeometry(0.16, H + 0.2, 0.2), new THREE.MeshPhysicalMaterial({ color: 0xffd23f, roughness: 0.3, metalness: 0.4, emissive: 0x3a2a00, emissiveIntensity: 0.5 })); fr.position.set(sx * (W / 2 + 0.05), 0, Dp / 2); CAB.add(fr); }
}
const S = (x, y, z) => V(x, y, z);
host.render3d = function (t) {
  const sh = shotOf(t), i = sh.i, u = sh.u, P = {};
  E.visible = ISS.visible = MOD.visible = SC.visible = CAB.visible = false;
  E.scale.setScalar(1); E.position.set(0, 0, 0); E.rotation.set(0.3, t * 0.05, 0); ISS.scale.setScalar(1); ISS.position.set(0, 0, 0); ISS.rotation.set(0.12, -0.35, 0.03);
  if (i === 0 || i === 4 || i === 5 || i === 6 || i === 12) {
    E.visible = ISS.visible = true; E.scale.setScalar(60); E.position.set(0, -67, 0);
    let cp = [6, 3, 34], lk = [0, -1.5, 0];
    if (i === 0) { cp = [lerp3(14, 5, ss(0, C[1], t)), 3.5, lerp3(30, 36, ss(0, C[1], t))]; lk = [0, 1.0, 0]; ISS.rotation.y = -0.5 + 0.12 * t; }
    if (i === 4) { const k = Math.min(t, PT.STOP); ISS.position.x = 0; E.rotation.z = 0.4 * k; cp = [-3 + 1.2 * u, 2.5, 40]; lk = [0, 1.15, 0]; }
    if (i === 5) { const k = t - C[5]; ISS.position.y = -1.3 * k * k; ISS.rotation.z = 0.05 * k; cp = [-3 + 1.2 * u, 2.5 - 0.4 * k * k, 40]; lk = [0, 1.15 - 0.9 * k * k, 0]; }
    if (i === 6) { E.rotation.z = 0.6 * (t - C[6]); ISS.rotation.set(0.15, -0.2, 0.02); cp = [-2 + 4 * u, 1.5, 40]; lk = [0, 1.15, 0]; }
    if (i === 12) { ISS.rotation.y = -0.5 + 0.12 * t; const k = ss(C[12], T.duration, t); cp = [lerp3(10, 14, k), 3.5, lerp3(38, 30, k)]; lk = [0, 1.0, 0]; }
    look(cp, lk); ISS.updateMatrixWorld(true);
    P.iss = proj(ISS); P.truss = proj(S(3.1, 0.17, 0.1).applyMatrix4(ISS.matrixWorld)); P.px = cp[0] * 30 + t * 10;
  } else if (i === 1 || i === 9) {
    MOD.visible = true; MOD.rotation.set(0, 0, 0.25 * Math.sin(t * 0.3) + (i === 9 ? 0.4 : 0));
    look([0.2 * Math.sin(t * 0.5), 0.1, 6 - 0.6 * u], [0, -0.15, -8]);
  } else if (i === 2) {
    E.visible = ISS.visible = true; E.scale.setScalar(3); E.rotation.set(0.3, 1.5 + 0.05 * t, 0); ISS.scale.setScalar(0.05); ISS.position.set(0, 3.25, 0); ISS.rotation.set(0.1, -0.3, 0);
    look([0.6 - 0.8 * u, 3.6, 8.5 - 0.8 * u], [0, 3.35, 0]); P.iss = proj(ISS); P.ground = proj(S(0, 3.0, 0)); P.px = t * 20;
  } else if (i === 3) {
    SC.visible = true; SC.position.set(0, 0, 0); SC.rotation.set(0, 0.25 * Math.sin(t * 0.6), 0);
    look([0.8 * Math.sin(t * 0.4), 2.6, 11 - 0.8 * u], [0, 1.8, 0]); P.disp = proj(SC.userData.disp); P.top = proj(S(0, 0.2, -0.2)); P.py = -t * 40;
  } else if (i === 7 || i === 8 || i === 11) {
    E.visible = true; E.scale.setScalar(3); E.rotation.set(0.3, 0.6 * t, 0);
    const a = i === 11 ? 0.3 - 0.2 * u : 0.15 * Math.sin(t * 0.3); look([21 * Math.sin(a), 0.8, 21 * Math.cos(a)], [0, 2.6, 0]);
    if (i !== 7) { ISS.visible = true; ISS.scale.setScalar(0.06); const th = 1.6 - 1.2 * (t - C[8]); const rr = 3.39; const right = S(Math.cos(a), 0, -Math.sin(a)); ISS.position.copy(right.multiplyScalar(Math.cos(th) * rr)).add(S(0, Math.sin(th) * rr, 0)); ISS.rotation.set(0, a, th - Math.PI / 2); P.iss = proj(ISS); }
    P.earth = proj(E); P.px = a * 900;
  } else if (i === 10) {
    CAB.visible = true; CAB.rotation.set(0.05, -0.35 + 0.1 * u, 0); look([0.5, 0.6, 10.5 - 0.8 * u], [0, 1.3, 0]);
    P.cab = proj(CAB); P.ctop = proj(S(0, 2.25, 0).applyEuler(CAB.rotation));
  }
  host.draw2d(t, sh, P);
  R.render(scene, cam);
};
host.ready();
</script>
"""
