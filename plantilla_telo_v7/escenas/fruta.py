import math
HOOK_KEYS = ['pegatina', 'químicos', 'no']
ASK = '¿QUÉ MIRAS TÚ?'
BTN = ['PRECIO', 'SELLO']
NUM = 1
SHARE = 'quien compra fruta sin mirar la pegatina'

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[0] + 1.9, S[1], S[1] + 1.8, S[2], S[2] + 2.3, S[3], S[3] + 2.4, S[4], S[4] + 2.2, O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.4, 1.6, 'wow'], [3.0, S[0], 'nope'], [S[0] + 0.2, S[0] + 1.7, 'point'], [S[0] + 2.0, S[1], 'think'],
            [S[1] + 1.0, S[1] + 1.8, 'wow'], [S[1] + 1.9, S[2], 'point'], [S[2] + 0.2, S[2] + 2.2, 'wow'], [S[2] + 2.4, S[3], 'nope'],
            [S[3], S[3] + 2.3, 'think'], [S[3] + 2.5, S[4], 'happy'], [S[4] + 0.2, S[4] + 2.1, 'think'], [S[4] + 2.3, O, 'point'], [O, T['duration'], 'happy']]

F = 'font-family="Archivo Black"'
def apple(cx, cy, r, col='#e63946', hi='#ff7b86', stem='#5a3a22'):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.97:.0f}" fill="{col}"/>'
            f'<ellipse cx="{cx-r*.3:.0f}" cy="{cy-r*.25:.0f}" rx="{r*.27:.0f}" ry="{r*.42:.0f}" fill="{hi}" opacity=".45" transform="rotate(20 {cx-r*.3:.0f} {cy-r*.25:.0f})"/>'
            f'<path d="M{cx} {cy-r*.9:.0f} q-{r*.02:.0f} -{r*.3:.0f} {r*.14:.0f} -{r*.46:.0f}" stroke="{stem}" stroke-width="{max(6,r*.07):.0f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{cx+r*.16:.0f} {cy-r*1.2:.0f} q{r*.3:.0f} -{r*.2:.0f} {r*.5:.0f} {r*.03:.0f} q-{r*.23:.0f} {r*.23:.0f} -{r*.5:.0f} -{r*.03:.0f} Z" fill="#3ddc84"/>')
def sticker(cx, cy, w, h, txt, fs, tid='', rot=-12):
    return (f'<g transform="rotate({rot} {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="{w/2:.0f}" ry="{h/2:.0f}" fill="#fff6d6" stroke="#ffd23f" stroke-width="{max(5,w/40):.0f}"/>'
            f'<text {"id=%s" % chr(34)+tid+chr(34) if tid else ""} x="{cx}" y="{cy+fs*.35:.0f}" text-anchor="middle" {F} font-size="{fs}" fill="#0a0f1f">{txt}</text></g>')
def star(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .42
        pts.append(f'{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="#fff"/>'
def SH(i, inner): return f'<g id="s{i}" opacity="0"><g id="c{i}">{inner}</g></g>'
def pill(i, txt, bg='#ffd23f', fg='#0a0f1f', fs=48):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:640px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'

shots = []
# 0 gancho
mist = ''.join(f'<circle id="m{m}" cx="1200" cy="900" r="40" fill="#8bff5a" opacity="0"/>' for m in range(14))
shots.append(SH(0, f'<g id="ap0">{apple(540,1190,310)}{sticker(700,1120,390,236,"4133",116)}</g><ellipse id="tint" cx="540" cy="1190" rx="310" ry="300" fill="#7CFC00" opacity="0"/>{mist}'))
# 1 zoom pegatina
shots.append(SH(1, '<rect x="0" y="560" width="1080" height="1360" fill="#b82a37"/><ellipse cx="300" cy="900" rx="260" ry="330" fill="#ff7b86" opacity=".18"/>' + sticker(540, 1160, 860, 520, '4133', 270, '', -8) + f'<text x="540" y="900" text-anchor="middle" {F} font-size="90" fill="#fff" opacity=".9">PLU</text><rect id="scan1" x="130" y="1000" width="820" height="10" rx="5" fill="#ff3b4e" opacity=".8"/>'))
# 2 cajas de cifras
boxes = ''
for j, d in enumerate('4133'):
    boxes += f'<g id="ba{j}"><rect x="{190+j*180}" y="900" width="150" height="190" rx="22" fill="#fff"/><text x="{265+j*180}" y="1035" text-anchor="middle" {F} font-size="130" fill="#0a0f1f">{d}</text></g>'
for j, d in enumerate('94133'):
    boxes += f'<g id="bb{j}"><rect x="{100+j*180}" y="1260" width="150" height="190" rx="22" fill="{"#3ddc84" if j==0 else "#fff"}"/><text x="{175+j*180}" y="1395" text-anchor="middle" {F} font-size="130" fill="#0a0f1f">{d}</text></g>'
shots.append(SH(2, f'{boxes}<text id="ta" x="540" y="850" text-anchor="middle" {F} font-size="64" fill="#ffd23f">4 CIFRAS</text><text id="tb" x="540" y="1215" text-anchor="middle" {F} font-size="64" fill="#3ddc84">5 CIFRAS</text>'))
# 3 escáner
stripes = ''.join(f'<rect x="{k*80-80}" y="1500" width="40" height="80" fill="#2e3a55"/>' for k in range(16))
shots.append(SH(3, f'<rect x="0" y="1490" width="1080" height="100" fill="#1a2238"/><g id="stripes">{stripes}</g>'
  f'<g id="scA">{apple(0,1385,95)}</g><g id="scB">{apple(0,1385,95,"#ffd23f","#fff0a0")}</g>'
  '<rect x="540" y="1060" width="340" height="190" rx="24" fill="#3a4663" stroke="#9aa6b8" stroke-width="6"/><rect x="580" y="1230" width="260" height="40" rx="10" fill="#0d1220"/>'
  '<rect id="laser" x="590" y="1246" width="240" height="8" rx="4" fill="#ff3b4e"/><polygon id="beam" points="590,1250 830,1250 880,1470 540,1470" fill="#ff3b4e" opacity=".15"/>'
  f'<g id="till"><rect x="110" y="760" width="860" height="250" rx="26" fill="#0d1b12" stroke="#3ddc84" stroke-width="7"/><text x="160" y="860" {F} font-size="64" fill="#3ddc84">MANZANA GALA</text><text x="160" y="960" {F} font-size="76" fill="#fff">1,89 €/kg</text></g>'))
# 4 variedades
vs = ''
for j, (nm, code, col, hi) in enumerate([('GOLDEN', '4020', '#ffd23f', '#fff0a0'), ('GALA', '4133', '#e63946', '#ff7b86'), ('GRANNY', '4017', '#5cd65c', '#b6ffb6')]):
    cx = 200 + j * 340
    vs += f'<g id="va{j}">{apple(cx,1180,140,col,hi)}{sticker(cx+50,1210,150,92,code,44,"",-10)}<text x="{cx}" y="1420" text-anchor="middle" {F} font-size="48" fill="#fff">{nm}</text></g>'
shots.append(SH(4, vs))
# 5 dados
fl = ''.join(f'<g id="fl{i}">{sticker(0,0,200,120,"4000",50,"flt%d"%i,0)}</g>' for i in range(6))
shots.append(SH(5, f'{sticker(540,1160,720,430,"4000",210,"dice",-6)}{fl}'))
# 6 pesticidas y cera
xmark = lambda cx, cy, i: f'<g id="x{i}"><circle cx="{cx}" cy="{cy}" r="120" fill="none" stroke="#ff3b4e" stroke-width="26"/><line x1="{cx-80}" y1="{cy-80}" x2="{cx+80}" y2="{cy+80}" stroke="#ff3b4e" stroke-width="26" stroke-linecap="round"/><line x1="{cx+80}" y1="{cy-80}" x2="{cx-80}" y2="{cy+80}" stroke="#ff3b4e" stroke-width="26" stroke-linecap="round"/></g>'
spr = ('<g id="sprayer"><rect x="150" y="1060" width="150" height="270" rx="30" fill="#4fd8ff"/><rect x="190" y="1010" width="70" height="60" rx="12" fill="#9aa6b8"/><rect x="190" y="990" width="140" height="34" rx="14" fill="#9aa6b8"/>'
       '<circle cx="360" cy="1000" r="30" fill="#8bff5a" opacity=".7"/><circle cx="420" cy="970" r="40" fill="#8bff5a" opacity=".55"/><circle cx="395" cy="1040" r="26" fill="#8bff5a" opacity=".6"/></g>')
wax = (f'<g id="wax">{apple(790,1190,150,"#e63946","#ffffff")}<path d="M690 1090 l30 30 M740 1060 l20 40 M850 1080 l-25 35" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".9"/></g>')
shots.append(SH(6, f'{spr}{wax}<text x="225" y="1420" text-anchor="middle" {F} font-size="48" fill="#fff">PESTICIDAS</text><text x="790" y="1420" text-anchor="middle" {F} font-size="48" fill="#fff">CERA</text>{xmark(225,1190,0)}{xmark(790,1190,1)}'))
# 7 lupa
shots.append(SH(7, f'<ellipse id="nglow" cx="304" cy="1150" rx="110" ry="140" fill="#ffd23f" opacity=".4"/>{sticker(540,1150,880,500,"",10,"",-4)}'
  f'<text x="245" y="1235" {F} font-size="190" fill="#ffd23f" stroke="#0a0f1f" stroke-width="3">9</text><text x="363" y="1235" {F} font-size="190" fill="#0a0f1f" opacity=".45">4133</text>'
  '<g id="lupa"><circle cx="0" cy="0" r="150" fill="rgba(79,216,255,.15)" stroke="#fff" stroke-width="22"/><line x1="106" y1="106" x2="260" y2="260" stroke="#fff" stroke-width="34" stroke-linecap="round"/></g>'))
# 8 ecológica
shots.append(SH(8, f'{sticker(430,1000,620,370,"94133",150,"",-6)}<g id="eco"><circle cx="880" cy="900" r="110" fill="#3ddc84" stroke="#fff" stroke-width="12"/><text x="880" y="932" text-anchor="middle" {F} font-size="80" fill="#0a0f1f">ECO</text></g>'
  '<path id="stem" d="M540 1700 C540 1560 520 1480 540 1380" stroke="#3ddc84" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="360" stroke-dashoffset="360"/>'
  '<path id="lf1" d="M540 1480 q-120 -20 -150 -110 q110 -10 150 110 Z" fill="#3ddc84"/><path id="lf2" d="M545 1420 q120 -30 160 -120 q-120 0 -160 120 Z" fill="#5cf59a"/>'))
# 9 voluntario
shots.append(SH(9, f'<g id="ya">{apple(240,1180,130)}{sticker(285,1205,140,84,"4133",40,"",-10)}</g><g id="yb">{apple(540,1180,130,"#ffd23f","#fff0a0")}</g><g id="peel">{sticker(585,1205,140,84,"4020",40,"",-10)}</g><g id="yc">{apple(840,1180,130,"#5cd65c","#b6ffb6")}</g>'
  f'<text id="qq" x="540" y="1470" text-anchor="middle" {F} font-size="120" fill="#ffd23f">¿?</text>'))
# 10 sello europeo
leaf = ''
for sgn in (1, -1):
    for k in range(1, 8):
        u = k / 8; L = 380; w = math.sin(math.pi * u) ** .8 * 150 * sgn; x = L * (u - .5); y = w
        a = math.radians(-35); X = 540 + x * math.cos(a) - y * math.sin(a); Y = 1140 + x * math.sin(a) + y * math.cos(a)
        leaf += star(X, Y, 20)
leaf += star(540 + 190 * math.cos(math.radians(145)) , 1140 + 190 * math.sin(math.radians(145)), 20)
shots.append(SH(10, f'<g id="eu"><rect x="150" y="860" width="780" height="560" rx="40" fill="#1e8e3e" stroke="#fff" stroke-width="12"/>{leaf}</g><g id="ok10"><circle cx="880" cy="900" r="70" fill="#3ddc84" stroke="#fff" stroke-width="10"/><path d="M850 900 l22 24 l44 -52" stroke="#0a0f1f" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'))
# 11 despedida
shots.append(SH(11, f'<g id="ap11">{apple(540,1000,260)}{sticker(660,950,320,192,"4133",96)}</g>'))

HTML = '<svg id="sv" viewBox="0 0 1080 1920">' + ''.join(shots) + '</svg><div id="qm">?</div>' + ''.join([
    pill(1, 'CÓDIGO PLU'), pill(2, '4 O 5 CIFRAS'), pill(3, 'SOLO PARA LA CAJA', '#4fd8ff'), pill(4, 'FRUTA + VARIEDAD'), pill(5, 'SE REPARTEN AL AZAR', '#ffd23f', '#0a0f1f', 44),
    pill(6, 'NO DICE NADA', '#ff3b4e', '#fff'), pill(7, 'LA ÚNICA PISTA'), pill(8, '9 + 5 CIFRAS = ECO', '#3ddc84'), pill(9, 'ES VOLUNTARIO', '#ffd23f'), pill(10, 'EL SELLO EUROPEO', '#fff', '#0a0f1f')])
CSS = r"""
#sv { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 30px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; }
#share { font-size:44px !important; }
#yesno div { width:320px !important; font-size:50px !important; }
#qm { position:absolute; left:70px; top:830px; font-family:var(--title); font-size:330px; color:#ff3b4e; opacity:0; -webkit-text-stroke:14px rgba(5,8,18,.9); paint-order:stroke fill; }
"""
JS = r"""
var $ = function (id) { return document.getElementById(id); };
var C = __CUTS__, END = T.duration, NSH = C.length;
function sEnd(i) { return i + 1 < NSH ? C[i + 1] : END; }
var hs = function (i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
for (var i = 0; i < NSH; i++) {
  tl.set('#s' + i, { opacity: 0 }, 0); tl.set('#s' + i, { opacity: 1 }, C[i]);
  if (i > 0) { tl.fromTo('#s' + i, { x: 120 }, { x: 0, duration: 0.2, ease: 'power3.out', immediateRender: false }, C[i]); tl.fromTo('#flash', { opacity: 0.45 }, { opacity: 0, duration: 0.18, immediateRender: false }, C[i]); }
  tl.set('#s' + i, { opacity: 0 }, sEnd(i));
}
function pp(id, t, ox, oy, d) { tl.fromTo('#' + id, { scale: 0.3, opacity: 0, svgOrigin: ox + ' ' + oy }, { scale: 1, opacity: 1, svgOrigin: ox + ' ' + oy, duration: d || 0.3, ease: 'back.out(2.4)', immediateRender: false }, t); }
function pill(i) { tl.set('#pl' + i, { xPercent: -50 }, 0); tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, C[i] + 0.15); tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, sEnd(i) - 0.15); }
for (var q = 1; q <= 10; q++) pill(q);
// gancho
var tq = 3.3; (T.words || []).forEach(function (w) { if (/qu[ií]micos/i.test(w[0])) tq = w[1]; });
tl.fromTo('#ap0', { x: -800 }, { x: 0, duration: 0.7, ease: 'back.out(1.3)', immediateRender: false }, 0.05);
tl.fromTo('#qm', { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(2.5)', immediateRender: false }, tq + 0.5); tl.to('#qm', { opacity: 0, duration: 0.15, immediateRender: false }, C[1] - 0.15);
// 1 pegatina grande
pp('s1', C[1] + 0.05, 540, 1160, 0.35);
// 2 cifras
for (var j = 0; j < 4; j++) pp('ba' + j, C[2] + 0.25 + j * 0.2, 265 + j * 180, 995);
for (var j = 0; j < 5; j++) pp('bb' + j, C[2] + 1.0 + j * 0.15, 175 + j * 180, 1355);
// 4 variedades
for (var j = 0; j < 3; j++) pp('va' + j, C[4] + 0.2 + j * 0.3, 200 + j * 340, 1180);
// 6 cruces
pp('x0', C[6] + 0.9, 225, 1190, 0.25); pp('x1', C[6] + 1.5, 790, 1190, 0.25);
tl.fromTo('#sprayer', { x: -30 }, { x: 0, duration: 0.3, immediateRender: false }, C[6] + 0.1);
// 8 ecológica
pp('eco', C[8] + 0.9, 880, 900, 0.3);
tl.fromTo('#stem', { strokeDashoffset: 360 }, { strokeDashoffset: 0, duration: 0.9, ease: 'power2.out', immediateRender: false }, C[8] + 0.5);
pp('lf1', C[8] + 1.2, 540, 1480, 0.3); pp('lf2', C[8] + 1.4, 545, 1420, 0.3);
// 9 voluntario: la pegatina se despega
tl.fromTo('#peel', { x: 0, y: 0, rotation: 0, opacity: 1 }, { x: 260, y: -420, rotation: 40, opacity: 0, duration: 0.9, ease: 'power2.in', immediateRender: false }, C[9] + 0.5);
tl.fromTo('#qq', { opacity: 0, scale: 0.3, svgOrigin: '540 1440' }, { opacity: 1, scale: 1, svgOrigin: '540 1440', duration: 0.3, ease: 'back.out(2.5)', immediateRender: false }, C[9] + 1.2);
// 10 sello
pp('eu', C[10] + 0.15, 540, 1140, 0.4); pp('ok10', C[10] + 0.8, 880, 900, 0.3);
// despedida
tl.fromTo('#ap11', { y: 0 }, { y: -40, duration: 0.5, yoyo: true, repeat: 4, ease: 'sine.inOut', immediateRender: false }, C[11]);
tl.to('#sv', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[11]);
var codes = function (n) { return '4' + Math.floor(hs(n) * 10) + Math.floor(hs(n + 7) * 10) + Math.floor(hs(n + 13) * 10); };
var last = {};
function settext(id, s) { if (last[id] !== s) { last[id] = s; $(id).textContent = s; } }
host.update = function (t) {
  for (var i = 0; i < NSH; i++) {
    if (t >= C[i] && t < sEnd(i)) {
      var u = (t - C[i]) / (sEnd(i) - C[i]), z = i % 2 ? 1.07 - 0.07 * u : 1 + 0.07 * u, dx = (i % 2 ? 1 : -1) * 18 * (u - 0.5);
      $('c' + i).setAttribute('transform', 'translate(' + (540 + dx) + ' 1150) scale(' + z.toFixed(4) + ') translate(-540 -1150)');
    }
  }
  // 0: niebla verde
  var k = (t - tq) / 1.4;
  for (var m = 0; m < 14; m++) {
    var on = k > 0 && k < 1.2, x = 1150 - Math.min(1, k) * 440 + (hs(m) - 0.5) * 70, y = 900 + m * 26 + Math.sin(t * 6 + m) * 16;
    var e = $('m' + m); e.setAttribute('cx', x.toFixed(1)); e.setAttribute('cy', y.toFixed(1)); e.setAttribute('r', (26 + hs(m + 9) * 36).toFixed(1));
    e.setAttribute('opacity', on ? (0.6 * Math.min(1, k * 3) * (1 - Math.max(0, k - 0.9) * 3)).toFixed(2) : 0);
  }
  $('tint').setAttribute('opacity', (ss(tq + 0.5, tq + 1.3, t) * 0.22 * (t < C[1] ? 1 : 0)).toFixed(2));
  // 1: haz de lectura
  $('scan1').setAttribute('y', (860 + 300 * (0.5 + 0.5 * Math.sin((t - C[1]) * 5))).toFixed(1));
  // 3: escáner
  var a3 = C[3], uu = Math.max(0, Math.min(1, (t - a3) / 1.0)), eo = 1 - Math.pow(1 - uu, 3), xA = t < a3 + 1.0 ? -150 + 850 * eo : 700 + (t - a3 - 1.0) * 700;
  $('scA').setAttribute('transform', 'translate(' + xA.toFixed(1) + ' 0)'); $('scB').setAttribute('transform', 'translate(' + (xA - 470).toFixed(1) + ' 0)');
  $('stripes').setAttribute('transform', 'translate(' + (((t * 240) % 80)).toFixed(1) + ' 0)');
  $('laser').setAttribute('opacity', (0.65 + 0.35 * Math.sin(t * 40)).toFixed(2));
  $('beam').setAttribute('opacity', t > a3 + 0.9 && t < a3 + 1.4 ? 0.35 : 0.1);
  $('till').setAttribute('opacity', t > a3 + 1.0 ? 1 : 0);
  // 5: dados
  var a5 = C[5], fr = Math.floor(t * 12);
  settext('dice', codes(fr));
  for (var f = 0; f < 6; f++) {
    var ang = (t - a5) * 1.8 + f * 1.047, fx = 540 + 400 * Math.cos(ang), fy = 1160 + 300 * Math.sin(ang) * 0.9;
    $('fl' + f).setAttribute('transform', 'translate(' + fx.toFixed(1) + ' ' + fy.toFixed(1) + ') rotate(' + (Math.sin(ang * 2) * 25).toFixed(1) + ')');
    settext('flt' + f, codes(Math.floor(t * 8) + f * 17));
  }
  // 7: lupa
  var a7 = C[7], lu = ss(a7, a7 + 1.0, t), lx = 950 - lu * 620 + Math.sin(t * 4) * 6 * lu, ly = 1250 - lu * 60;
  $('lupa').setAttribute('transform', 'translate(' + lx.toFixed(1) + ' ' + ly.toFixed(1) + ')');
  $('nglow').setAttribute('opacity', (lu * (0.35 + 0.25 * Math.sin(t * 8))).toFixed(2));
};
"""
MODULE = ""
