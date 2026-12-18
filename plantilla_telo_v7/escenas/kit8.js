// kit8.js: utilidades comunes para escenas v8 multiplano en un canvas #cj (pelota, voyager, estacion)
// Requiere: T, tl, ss, cl (de base7) y C = __CUTS__ definido antes.
var $ = function (id) { return document.getElementById(id); };
var cv = $('cj'), cx = cv.getContext('2d');
function hs(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
function lerp(a, b, k) { return a + (b - a) * k; }
function easeOut(u) { u = cl(u, 0, 1); return 1 - Math.pow(1 - u, 3); }
function wt(re, after) {
  for (var i = 0; i < T.words.length; i++) { var w = T.words[i]; if (w[1] >= after - 0.05 && re.test(w[0].toLowerCase().replace(/[^a-z0-9áéíóúñü]/g, ''))) return w[1]; }
  return null;
}
function fmt(v) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }
// ---- planos: índice, progreso y cámara (zoom ±7 % y deriva lateral alterna) con whip de entrada
function shot(t) { var i = 0; for (var k = 0; k < C.length; k++) if (t >= C[k]) i = k; var a = C[i], b = i + 1 < C.length ? C[i + 1] : T.duration; return { i: i, a: a, b: b, u: cl((t - a) / (b - a), 0, 1), lt: t - a }; }
function camOn(t, sh, fx, fy) {
  var dir = sh.i % 2 ? 1 : -1, z = sh.i % 2 ? 1 + 0.07 * sh.u : 1.07 - 0.07 * sh.u;
  var whip = sh.i > 0 ? 120 * dir * (1 - ss(0, 0.2, sh.lt)) : 0;
  var dx = dir * 36 * (sh.u - 0.5) + whip;
  fx = fx || 540; fy = fy || 1200;
  cx.setTransform(z, 0, 0, z, fx - fx * z + dx, fy - fy * z);
}
function camOff() { cx.setTransform(1, 0, 0, 1, 0, 0); }
function shakeT(a, t) { if (a <= 0) return; cx.translate(a * (Math.sin(t * 83) + 0.5 * Math.sin(t * 47 + 1)), a * 0.8 * Math.sin(t * 71 + 2)); }
// ---- pastillas y destellos
function pillT(i, a, b) {
  tl.set('#pl' + i, { xPercent: -50 }, 0);
  tl.fromTo('#pl' + i, { scale: 0.3, opacity: 0, xPercent: -50, rotation: -6 }, { scale: 1, opacity: 1, xPercent: -50, rotation: -2, duration: 0.28, ease: 'back.out(2.5)', immediateRender: false }, a);
  tl.to('#pl' + i, { opacity: 0, duration: 0.15, immediateRender: false }, b - 0.15);
}
function flashes(strong) {
  for (var i = 1; i < C.length; i++) { var s = strong && strong.indexOf(i) >= 0; tl.fromTo('#flash', { opacity: s ? 0.75 : 0.35 }, { opacity: 0, duration: s ? 0.32 : 0.16, immediateRender: false }, C[i]); }
}
function guardalo(at) {
  tl.set('#guard', { xPercent: -50 }, 0);
  tl.fromTo('#guard', { opacity: 0, scale: 2.2, xPercent: -50, rotation: 8 }, { opacity: 1, scale: 1, xPercent: -50, rotation: 3, duration: 0.3, ease: 'back.out(2)', immediateRender: false }, at);
}
// ---- texto grande en canvas
function bigText(txt, x, y, size, col, sc, a, stroke) {
  if (a !== undefined && a <= 0.01) return;
  cx.save(); cx.translate(x, y); cx.scale(sc || 1, sc || 1); cx.globalAlpha = a === undefined ? 1 : a; cx.font = '900 ' + size + 'px "Archivo Black", Impact, sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  cx.lineJoin = 'round'; cx.lineWidth = stroke || size * 0.16; cx.strokeStyle = 'rgba(5,8,18,0.92)'; cx.strokeText(txt, 0, 0); cx.fillStyle = col; cx.fillText(txt, 0, 0); cx.restore();
}
function smallText(txt, x, y, size, col, a) { bigText(txt, x, y, size, col, 1, a, size * 0.22); }
// ---- figura de palitos (de saltar.py): y = pies, ~190 de alto a escala 1
function fig(x, y, s, crouch, up, tuck, col, skin, mouth, ph, armsL, armsR) {
  cx.save(); cx.translate(x, y); cx.scale(s, s); cx.lineCap = 'round'; cx.lineJoin = 'round';
  var hip = -(72 - 30 * crouch), neck = hip - 58 + 6 * crouch, head = neck - 30, foot = -36 * tuck, sp = 16 + 10 * crouch + 6 * tuck;
  var a = up > 0 ? 18 + 150 * up : 14 + 10 * Math.sin(ph * 6.283);
  var aL = armsL === undefined ? a : armsL, aR = armsR === undefined ? a : armsR;
  var sy = neck + 16;
  cx.beginPath();
  for (var sd = -1; sd <= 1; sd += 2) { cx.moveTo(sd * 6, hip); cx.lineTo(sd * (sp + 14 * crouch + 10 * tuck), (hip + foot) / 2 - 6 * crouch); cx.lineTo(sd * sp, foot); }
  cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 27; cx.stroke(); cx.strokeStyle = '#26324f'; cx.lineWidth = 15; cx.stroke();
  cx.beginPath(); cx.moveTo(0, hip); cx.lineTo(0, neck + 8);
  cx.moveTo(0, sy); cx.lineTo(-Math.sin(aL * 0.01745) * 50, sy + Math.cos(aL * 0.01745) * 50);
  cx.moveTo(0, sy); cx.lineTo(Math.sin(aR * 0.01745) * 50, sy + Math.cos(aR * 0.01745) * 50);
  cx.strokeStyle = '#0a0f1f'; cx.lineWidth = 27; cx.stroke(); cx.strokeStyle = col; cx.lineWidth = 15; cx.stroke();
  cx.beginPath(); cx.arc(0, head, 27, 0, 6.283); cx.fillStyle = skin; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.fillStyle = '#0a0f1f'; cx.beginPath(); cx.arc(-9, head - 3, 3.6, 0, 6.283); cx.arc(9, head - 3, 3.6, 0, 6.283); cx.fill();
  cx.beginPath();
  if (mouth) cx.arc(0, head + 10, 6 + 3 * mouth, 0, 6.283); else cx.arc(0, head + 6, 9, 0.15 * Math.PI, 0.85 * Math.PI);
  cx.lineWidth = 3.5; if (mouth) { cx.fillStyle = '#0a0f1f'; cx.fill(); } else cx.stroke();
  cx.restore();
}
// ---- fondo espacial con estrellas (parallax opcional)
function space(t, a, px, py) {
  cx.fillStyle = '#04060e'; cx.fillRect(-200, -200, 1480, 2320);
  for (var i = 0; i < 150; i++) {
    var d = 0.3 + hs(i + 7) * 0.7, x = ((hs(i) * 1480 - (px || 0) * d) % 1480 + 1480) % 1480 - 200, y = ((hs(i + 99) * 2320 - (py || 0) * d) % 2320 + 2320) % 2320 - 200;
    var tw = 0.5 + 0.5 * Math.sin(t * 2 + i); cx.fillStyle = 'rgba(255,255,255,' + ((a === undefined ? 1 : a) * (0.3 + 0.55 * tw) * d).toFixed(2) + ')'; var s = 2 + 2.5 * d; cx.fillRect(x, y, s, s);
  }
}
// ---- Tierra en proyección ortográfica con continentes que giran
var CONTS = [
  [[70, -160], [65, -110], [72, -80], [60, -62], [47, -53], [30, -80], [25, -97], [18, -95], [10, -83], [20, -105], [32, -117], [48, -125], [60, -145]], // N. América
  [[12, -72], [5, -52], [-8, -35], [-23, -42], [-38, -57], [-55, -68], [-40, -73], [-18, -71], [-5, -81]], // S. América
  [[36, -6], [37, 10], [31, 32], [12, 44], [10, 51], [-12, 40], [-34, 25], [-34, 18], [-17, 12], [5, 9], [5, -8], [15, -17], [28, -13]], // África
  [[71, 25], [72, 70], [77, 105], [70, 160], [62, 178], [52, 142], [40, 130], [30, 122], [22, 108], [8, 105], [15, 80], [24, 68], [26, 56], [13, 45], [30, 33], [37, 27], [44, 8], [36, -9], [43, -9], [48, -4], [58, 5], [70, 18]], // Eurasia
  [[-12, 131], [-11, 142], [-25, 153], [-38, 146], [-35, 117], [-21, 114]], // Australia
  [[78, -70], [82, -35], [76, -18], [66, -38], [60, -45], [70, -55]], // Groenlandia
  [[-68, -180], [-66, -60], [-74, 0], [-68, 90], [-67, 180], [-90, 180], [-90, -180]] // Antártida
];
function earth(x, y, R, rot, opt) {
  opt = opt || {};
  var tilt = 0.35;
  cx.save();
  if (opt.glow !== false && R > 6) { var g0 = cx.createRadialGradient(x, y, R * 0.9, x, y, R * 1.25); g0.addColorStop(0, 'rgba(110,190,255,0.45)'); g0.addColorStop(1, 'rgba(110,190,255,0)'); cx.fillStyle = g0; cx.beginPath(); cx.arc(x, y, R * 1.25, 0, 6.283); cx.fill(); }
  var g = cx.createRadialGradient(x - R * 0.35, y - R * 0.4, R * 0.05, x, y, R); g.addColorStop(0, '#4fa8ff'); g.addColorStop(0.7, '#1d5fc0'); g.addColorStop(1, '#0c2f73');
  cx.beginPath(); cx.arc(x, y, R, 0, 6.283); cx.fillStyle = g; cx.fill();
  cx.save(); cx.clip();
  CONTS.forEach(function (P, ci) {
    cx.beginPath(); var any = false;
    P.forEach(function (q, j) {
      var la = q[0] * 0.01745, lo = q[1] * 0.01745 + rot;
      var X = Math.cos(la) * Math.sin(lo), Y0 = Math.sin(la), Z0 = Math.cos(la) * Math.cos(lo);
      var Y = Y0 * Math.cos(tilt) - Z0 * Math.sin(tilt), Z = Y0 * Math.sin(tilt) + Z0 * Math.cos(tilt);
      if (Z > 0) any = true; if (Z < 0) { var n = Math.sqrt(X * X + Y * Y) || 1; X /= n; Y /= n; }
      var px = x + X * R, py = y - Y * R; if (j) cx.lineTo(px, py); else cx.moveTo(px, py);
    });
    if (!any || (R > 1000 && ci >= 5)) return; cx.closePath(); cx.fillStyle = ci === 6 || ci === 5 ? '#eef6ff' : '#3fbf6a'; cx.fill();
    if (ci === 2 || ci === 4) { cx.fillStyle = 'rgba(214,180,110,0.55)'; cx.fill(); }
  });
  // nubes
  for (var k = 0; k < 9; k++) { var lo = hs(k) * 6.283 + rot * 1.15, la = (hs(k + 5) - 0.5) * 2.2; var Z = Math.cos(la) * Math.cos(lo); if (Z < 0.1) continue; cx.fillStyle = 'rgba(255,255,255,' + (0.55 * Z).toFixed(2) + ')'; cx.beginPath(); cx.ellipse(x + Math.cos(la) * Math.sin(lo) * R, y - Math.sin(la) * R * 0.95, R * 0.16 * Z + 1, R * 0.05 + 1, 0, 0, 6.283); cx.fill(); }
  var sh = cx.createRadialGradient(x - R * 0.4, y - R * 0.45, R * 0.2, x, y, R * 1.05); sh.addColorStop(0, 'rgba(0,0,0,0)'); sh.addColorStop(0.75, 'rgba(0,0,0,0.1)'); sh.addColorStop(1, 'rgba(0,0,20,0.55)'); cx.fillStyle = sh; cx.fillRect(x - R, y - R, 2 * R, 2 * R);
  if (opt.ball) { // franjas de pelota de playa superpuestas
    var cols = ['rgba(255,59,78,', 'rgba(255,210,63,', 'rgba(255,255,255,'];
    for (var s = 0; s < 6; s++) { var a0 = s * Math.PI / 3 + rot * 0.6; cx.fillStyle = cols[s % 3] + (opt.ball * 0.55).toFixed(2) + ')'; cx.beginPath(); cx.moveTo(x, y - R); cx.bezierCurveTo(x + R * 1.3 * Math.sin(a0), y - R * 0.5, x + R * 1.3 * Math.sin(a0), y + R * 0.5, x, y + R); cx.bezierCurveTo(x + R * 1.3 * Math.sin(a0 + 0.5), y + R * 0.5, x + R * 1.3 * Math.sin(a0 + 0.5), y - R * 0.5, x, y - R); cx.fill(); }
    cx.fillStyle = 'rgba(255,255,255,' + (opt.ball * 0.9).toFixed(2) + ')'; cx.beginPath(); cx.arc(x, y - R * 0.97, R * 0.08, 0, 6.283); cx.fill();
  }
  cx.restore();
  if (opt.line !== false && R > 20) { cx.lineWidth = Math.min(8, 2 + R * 0.01); cx.strokeStyle = 'rgba(160,230,255,0.7)'; cx.beginPath(); cx.arc(x, y, R, 0, 6.283); cx.stroke(); }
  cx.restore();
}
function arrow(x1, y1, x2, y2, col, w) {
  var an = Math.atan2(y2 - y1, x2 - x1), h = w * 2.6;
  cx.save(); cx.lineCap = 'round'; cx.strokeStyle = '#0a0f1f'; cx.lineWidth = w + 10; cx.beginPath(); cx.moveTo(x1, y1); cx.lineTo(x2 - Math.cos(an) * h * 0.6, y2 - Math.sin(an) * h * 0.6); cx.stroke();
  cx.strokeStyle = col; cx.lineWidth = w; cx.stroke();
  cx.fillStyle = col; cx.beginPath(); cx.moveTo(x2, y2); cx.lineTo(x2 - Math.cos(an - 0.5) * h, y2 - Math.sin(an - 0.5) * h); cx.lineTo(x2 - Math.cos(an + 0.5) * h, y2 - Math.sin(an + 0.5) * h); cx.closePath(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.fill(); cx.restore();
}
function rrect(x, y, w, h, r) { cx.beginPath(); cx.moveTo(x + r, y); cx.arcTo(x + w, y, x + w, y + h, r); cx.arcTo(x + w, y + h, x, y + h, r); cx.arcTo(x, y + h, x, y, r); cx.arcTo(x, y, x + w, y, r); cx.closePath(); }
function clockFace(x, y, r, frac, col, label) {
  cx.save(); cx.fillStyle = 'rgba(5,8,18,0.9)'; cx.beginPath(); cx.arc(x, y, r, 0, 6.283); cx.fill(); cx.lineWidth = 10; cx.strokeStyle = '#fff'; cx.stroke();
  cx.strokeStyle = col; cx.lineWidth = r * 0.18; cx.beginPath(); cx.arc(x, y, r * 0.82, -Math.PI / 2, -Math.PI / 2 + 6.283 * cl(frac, 0, 1)); cx.stroke();
  cx.strokeStyle = '#fff'; cx.lineWidth = 8; cx.lineCap = 'round'; var an = -Math.PI / 2 + 6.283 * frac * 12; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + Math.cos(an) * r * 0.62, y + Math.sin(an) * r * 0.62); cx.stroke();
  cx.lineWidth = 11; an = -Math.PI / 2 + 6.283 * frac; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + Math.cos(an) * r * 0.42, y + Math.sin(an) * r * 0.42); cx.stroke();
  cx.fillStyle = col; cx.beginPath(); cx.arc(x, y, 12, 0, 6.283); cx.fill(); cx.restore();
  if (label) bigText(label, x, y + r + 60, 64, col, 1, 1);
}
