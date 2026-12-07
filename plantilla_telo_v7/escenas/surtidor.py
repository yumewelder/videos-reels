import math
HOOK_KEYS = ['salpicadero', 'lado', 'tapa']
ASK = '¿DÓNDE ESTÁ LA TUYA?'
BTN = ['IZQUIERDA', 'DERECHA']
NUM = 2
SHARE = 'quien siempre se equivoca de lado'
FIX = {'Se': 'Ese', 'que': 'qué', 'qué.': 'qué'}

def CUTS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [0, S[0], S[0] + 2.0, S[1], S[2], S[2] + 2.5, S[3], S[4], S[4] + 1.9, O]

def MOODS(T):
    S = [b[0] for b in T['body']]; O = T['outro'][0]
    return [[0.4, 1.6, 'wow'], [3.2, S[0], 'think'], [S[0] + 0.3, S[0] + 2.0, 'point'], [S[0] + 2.1, S[1], 'wow'], [S[1], S[2], 'point'],
            [S[2], S[3], 'think'], [S[3], S[4], 'happy'], [S[4], S[4] + 1.9, 'nope'], [S[4] + 2.0, O, 'happy'], [O, T['duration'], 'happy']]

F = 'font-family="Archivo Black"'
def SH(i, inner): return f'<g id="s{i}" opacity="0"><g id="c{i}">{inner}</g></g>'
def pill(i, txt, bg='#ffd23f', fg='#0a0f1f', fs=48):
    return f'<div id="pl{i}" class="lab" style="left:50%;top:640px;background:{bg};color:{fg};font-size:{fs}px">{txt}</div>'
def car(cx, cy, cap, col='#4fa3ff', sc=1.0, idc=''):
    """coche visto desde arriba, morro hacia arriba; cap: -1 izquierda, 1 derecha, 0 ninguna"""
    w, h = 300 * sc, 560 * sc
    x0, y0 = cx - w / 2, cy - h / 2
    s = (f'<g {"id=%s" % chr(34)+idc+chr(34) if idc else ""}>'
         f'<rect x="{x0-14*sc:.0f}" y="{y0+90*sc:.0f}" width="{28*sc:.0f}" height="{110*sc:.0f}" rx="8" fill="#0a0f1f"/><rect x="{x0+w-14*sc:.0f}" y="{y0+90*sc:.0f}" width="{28*sc:.0f}" height="{110*sc:.0f}" rx="8" fill="#0a0f1f"/>'
         f'<rect x="{x0-14*sc:.0f}" y="{y0+h-200*sc:.0f}" width="{28*sc:.0f}" height="{110*sc:.0f}" rx="8" fill="#0a0f1f"/><rect x="{x0+w-14*sc:.0f}" y="{y0+h-200*sc:.0f}" width="{28*sc:.0f}" height="{110*sc:.0f}" rx="8" fill="#0a0f1f"/>'
         f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{90*sc:.0f}" fill="{col}"/>'
         f'<rect x="{x0+30*sc:.0f}" y="{y0+120*sc:.0f}" width="{w-60*sc:.0f}" height="{100*sc:.0f}" rx="22" fill="#cfe9ff" opacity=".85"/>'
         f'<rect x="{x0+30*sc:.0f}" y="{y0+h-190*sc:.0f}" width="{w-60*sc:.0f}" height="{80*sc:.0f}" rx="22" fill="#cfe9ff" opacity=".85"/>'
         f'<rect x="{x0+30*sc:.0f}" y="{y0+240*sc:.0f}" width="{w-60*sc:.0f}" height="{h-460*sc:.0f}" rx="18" fill="#2a74d6"/>')
    if cap:
        capx = x0 + (6 * sc if cap < 0 else w - 6 * sc)
        s += f'<g class="cap"><circle cx="{capx:.0f}" cy="{y0+h-150*sc:.0f}" r="{26*sc:.0f}" fill="#ffd23f" stroke="#0a0f1f" stroke-width="6"/><circle cx="{capx:.0f}" cy="{y0+h-150*sc:.0f}" r="{10*sc:.0f}" fill="#0a0f1f"/></g>'
    return s + '</g>'
def pump(cx, cy, sc=1.0, col='#ff3b4e'):
    return (f'<rect x="{cx-70*sc:.0f}" y="{cy-130*sc:.0f}" width="{140*sc:.0f}" height="{260*sc:.0f}" rx="20" fill="{col}"/><rect x="{cx-48*sc:.0f}" y="{cy-100*sc:.0f}" width="{96*sc:.0f}" height="{70*sc:.0f}" rx="10" fill="#0d1220"/>'
            f'<rect x="{cx-90*sc:.0f}" y="{cy+110*sc:.0f}" width="{180*sc:.0f}" height="{30*sc:.0f}" rx="8" fill="#2e3a55"/>')
def icon(cx, cy, sc=1.0, col='#fff'):  # icono de surtidor del cuadro
    return (f'<g id="ic{int(cx)}">' f'<rect x="{cx-45*sc:.0f}" y="{cy-60*sc:.0f}" width="{90*sc:.0f}" height="{130*sc:.0f}" rx="12" fill="{col}"/><rect x="{cx-30*sc:.0f}" y="{cy-44*sc:.0f}" width="{60*sc:.0f}" height="{40*sc:.0f}" rx="6" fill="#0d1220"/>'
            f'<rect x="{cx-60*sc:.0f}" y="{cy+62*sc:.0f}" width="{120*sc:.0f}" height="{18*sc:.0f}" rx="6" fill="{col}"/>'
            f'<path id="hose{int(cx)}" d="M{cx+45*sc:.0f} {cy-30*sc:.0f} q{50*sc:.0f} {-10*sc:.0f} {55*sc:.0f} {40*sc:.0f} v{50*sc:.0f}" stroke="{col}" stroke-width="{12*sc:.0f}" fill="none" stroke-linecap="round"/></g>')
def tri(cx, cy, sc=1.0, d=-1, col='#ffd23f', tid=''):  # triángulo que apunta a izquierda (d=-1) o derecha (d=1)
    return f'<polygon {"id=%s" % chr(34)+tid+chr(34) if tid else ""} points="{cx+d*40*sc:.0f},{cy:.0f} {cx-d*30*sc:.0f},{cy-45*sc:.0f} {cx-d*30*sc:.0f},{cy+45*sc:.0f}" fill="{col}"/>'
def gauge(cx, cy, r):
    return (f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy}" stroke="#2e3a55" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r*.45:.0f} {cy-r*.9:.0f}" stroke="#3ddc84" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<text x="{cx-r}" y="{cy+75}" text-anchor="middle" {F} font-size="52" fill="#ff3b4e">E</text><text x="{cx+r}" y="{cy+75}" text-anchor="middle" {F} font-size="52" fill="#3ddc84">F</text>')

shots = []
# 0 gancho: coche entre dos surtidores
shots.append(SH(0, f'<rect x="0" y="600" width="1080" height="1320" fill="#161e33"/><rect x="0" y="1600" width="1080" height="10" fill="#ffd23f" opacity=".3"/>'
   f'{pump(130,1180,1.1)}{pump(950,1180,1.1)}<g id="car0">{car(540,1330,0)}</g>'
   f'<text id="qL" x="280" y="1120" text-anchor="middle" {F} font-size="200" fill="#ffd23f" opacity="0">?</text><text id="qR" x="800" y="1120" text-anchor="middle" {F} font-size="200" fill="#ffd23f" opacity="0">?</text>'))
# 1 cuadro de instrumentos
shots.append(SH(1, f'<rect x="70" y="800" width="940" height="760" rx="70" fill="#0d1220" stroke="#2e3a55" stroke-width="12"/>{gauge(540,1230,260)}'
   f'<g id="needle"><line x1="540" y1="1230" x2="540" y2="1030" stroke="#fff" stroke-width="14" stroke-linecap="round"/><circle cx="540" cy="1230" r="26" fill="#fff"/></g>'
   f'<g id="dash">{icon(540,1380,0.9)}{tri(400,1390,0.9,-1,"#ffd23f","tri1")}</g>'))
# 2 zoom triángulo
shots.append(SH(2, f'<circle id="r2a" cx="540" cy="1160" r="120" fill="none" stroke="#ffd23f" stroke-width="10" opacity=".6"/><circle id="r2b" cx="540" cy="1160" r="120" fill="none" stroke="#ffd23f" stroke-width="10" opacity=".6"/>'
   f'<g id="tri2">{tri(540,1160,4.2,-1)}</g><g opacity=".35">{icon(860,1420,1.0)}</g>'))
# 3 flecha -> tapa
shots.append(SH(3, f'<g id="car3">{car(540,1330,-1)}</g><g id="arr3">{tri(540,900,2.6,-1)}<rect x="560" y="873" width="180" height="54" rx="12" fill="#ffd23f"/></g>'
   f'<text id="tapaT" x="250" y="1700" text-anchor="middle" {F} font-size="64" fill="#ffd23f">TAPA</text>'))
# 4 izquierda
shots.append(SH(4, f'<g>{car(700,1330,-1)}</g>{tri(220,1330,3.0,-1)}<text x="270" y="1560" text-anchor="middle" {F} font-size="68" fill="#ffd23f">IZQUIERDA</text>'))
# 5 derecha
shots.append(SH(5, f'<g>{car(380,1330,1)}</g>{tri(860,1330,3.0,1)}<text x="810" y="1560" text-anchor="middle" {F} font-size="68" fill="#ffd23f">DERECHA</text>'))
# 6 gasolinera
shots.append(SH(6, f'<rect x="0" y="600" width="1080" height="1320" fill="#161e33"/>{pump(900,1230,1.3)}<path id="hose6" d="M830 1130 C760 1120 720 1160 700 1230" stroke="#2e3a55" stroke-width="18" fill="none" stroke-linecap="round" opacity="0"/>'
   f'<g id="car6">{car(560,1330,1)}</g><g id="ok6"><circle cx="300" cy="900" r="90" fill="#3ddc84" stroke="#fff" stroke-width="10"/><path d="M262 900 l28 30 l54 -64" stroke="#0a0f1f" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'))
# 7 manguera no cuenta
shots.append(SH(7, f'<rect x="70" y="860" width="940" height="640" rx="70" fill="#0d1220" stroke="#2e3a55" stroke-width="12"/>{icon(520,1220,1.9)}{tri(300,1220,1.9,-1,"#ffd23f","tri7")}'
   '<circle id="rx" cx="725" cy="1280" r="150" fill="none" stroke="#ff3b4e" stroke-width="18"/><g id="xm"><line x1="660" y1="1215" x2="790" y2="1345" stroke="#ff3b4e" stroke-width="26" stroke-linecap="round"/><line x1="790" y1="1215" x2="660" y2="1345" stroke="#ff3b4e" stroke-width="26" stroke-linecap="round"/></g>'
   '<circle id="rv" cx="300" cy="1220" r="120" fill="none" stroke="#3ddc84" stroke-width="18"/>'))
# 8 solo el triángulo
shots.append(SH(8, f'<g id="tri8">{tri(540,1180,4.2,-1)}</g><g id="ok8"><circle cx="860" cy="900" r="90" fill="#3ddc84" stroke="#fff" stroke-width="10"/><path d="M822 900 l28 30 l54 -64" stroke="#0a0f1f" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'))
# 9 despedida
shots.append(SH(9, f'<g id="car9">{car(540,1000,-1,sc=.7)}</g>'))

HTML = '<svg id="sv" viewBox="0 0 1080 1920">' + ''.join(shots) + '</svg>' + ''.join([
    pill(1, 'EL ICONO DEL SURTIDOR'), pill(2, 'EL TRIÁNGULO', '#ffd23f'), pill(3, 'APUNTA A LA TAPA', '#4fd8ff'), pill(4, 'TAPA A LA IZQUIERDA', '#3ddc84', '#0a0f1f', 44),
    pill(5, 'TAPA A LA DERECHA', '#3ddc84', '#0a0f1f', 44), pill(6, 'YA SABES EL LADO', '#4fd8ff'), pill(7, 'LA MANGUERA NO CUENTA', '#ff3b4e', '#fff', 44), pill(8, 'SOLO EL TRIÁNGULO', '#ffd23f')])
CSS = r"""
#sv { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.lab { position:absolute; padding:14px 30px; border-radius:999px; font-family:var(--title); white-space:nowrap; opacity:0; border:6px solid #fff; }
#share { font-size:44px !important; }
#yesno div { width:330px !important; font-size:40px !important; }
"""
JS = r"""
var $ = function (id) { return document.getElementById(id); };
var C = __CUTS__, END = T.duration, NSH = C.length;
function sEnd(i) { return i + 1 < NSH ? C[i + 1] : END; }
for (var i = 0; i < NSH; i++) {
  tl.set('#s' + i, { opacity: 0 }, 0); tl.set('#s' + i, { opacity: 1 }, C[i]);
  if (i > 0) { tl.fromTo('#s' + i, { x: 120 }, { x: 0, duration: 0.2, ease: 'power3.out', immediateRender: false }, C[i]); tl.fromTo('#flash', { opacity: 0.45 }, { opacity: 0, duration: 0.18, immediateRender: false }, C[i]); }
  tl.set('#s' + i, { opacity: 0 }, sEnd(i));
}
function pp(id, t, ox, oy, d) { tl.fromTo('#' + id, { scale: 0.3, opacity: 0, svgOrigin: ox + ' ' + oy }, { scale: 1, opacity: 1, svgOrigin: ox + ' ' + oy, duration: d || 0.3, ease: 'back.out(2.4)', immediateRender: false }, t); }
function pill(i) { tl.set('#pl' + i, { xPercent: -50 }, 0); tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, C[i] + 0.15); tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, sEnd(i) - 0.15); }
for (var q = 1; q <= 8; q++) pill(q);
tl.fromTo('#car0', { y: 500 }, { y: 0, duration: 0.8, ease: 'power3.out', immediateRender: false }, 0.1);
pp('ok6', C[6] + 2.2, 300, 900, 0.3); pp('ok8', C[8] + 0.5, 860, 900, 0.3);
tl.fromTo('#car6', { y: 700 }, { y: 0, duration: 1.4, ease: 'power2.out', immediateRender: false }, C[6] + 0.1);
tl.fromTo('#hose6', { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C[6] + 1.7);
pp('rx', C[7] + 0.4, 725, 1280, 0.3); pp('xm', C[7] + 0.7, 725, 1280, 0.25); pp('rv', C[7] + 1.2, 300, 1220, 0.3);
tl.fromTo('#car9', { y: 0 }, { y: -40, duration: 0.5, yoyo: true, repeat: 4, ease: 'sine.inOut', immediateRender: false }, C[9]);
tl.to('#sv', { opacity: 0.35, duration: 0.3, immediateRender: false }, C[9]);
host.update = function (t) {
  for (var i = 0; i < NSH; i++) {
    if (t >= C[i] && t < sEnd(i)) {
      var u = (t - C[i]) / (sEnd(i) - C[i]), z = i % 2 ? 1.07 - 0.07 * u : 1 + 0.07 * u, dx = (i % 2 ? 1 : -1) * 18 * (u - 0.5);
      if (i === 1) z = 1 + 0.35 * u;
      $('c' + i).setAttribute('transform', 'translate(' + (540 + dx) + ' 1150) scale(' + z.toFixed(4) + ') translate(-540 -1150)');
    }
  }
  var h = Math.floor((t * 2.2)) % 2;
  $('qL').setAttribute('opacity', t > 1.0 && t < C[1] ? (h ? 1 : 0.25) : 0); $('qR').setAttribute('opacity', t > 1.0 && t < C[1] ? (h ? 0.25 : 1) : 0);
  $('needle').setAttribute('transform', 'rotate(' + (-62 + 20 * Math.sin(t * 2)).toFixed(1) + ' 540 1230)');
  var pu = 1 + 0.08 * Math.sin(t * 8);
  $('tri1').setAttribute('transform', 'translate(' + (-6 * Math.abs(Math.sin(t * 5))).toFixed(1) + ' 0)');
  var k2 = ((t - C[2]) * 1.2) % 1; $('r2a').setAttribute('r', (120 + k2 * 260).toFixed(1)); $('r2a').setAttribute('opacity', (0.6 * (1 - k2)).toFixed(2));
  var k3 = ((t - C[2]) * 1.2 + 0.5) % 1; $('r2b').setAttribute('r', (120 + k3 * 260).toFixed(1)); $('r2b').setAttribute('opacity', (0.6 * (1 - k3)).toFixed(2));
  $('arr3').setAttribute('transform', 'translate(' + (-Math.min(1, Math.max(0, (t - C[3]) / 1.5)) * 260 + 0).toFixed(1) + ' ' + (Math.min(1, Math.max(0, (t - C[3]) / 1.5)) * 430).toFixed(1) + ')');
  $('tri8').setAttribute('transform', 'translate(0 ' + (-12 * Math.sin(t * 6)).toFixed(1) + ')');
};
"""
MODULE = ""
