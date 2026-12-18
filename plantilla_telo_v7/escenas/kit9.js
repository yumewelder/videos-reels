// kit9.js: capa 2D de las escenas híbridas v9 (se incluye después de kit8.js).
// Tres capas: #cb (fondo 2D) -> #c3d (Three.js) -> #cj (personajes y efectos 2D). Todo se dibuja desde host.draw2d(t, sh, P),
// que llama el módulo 3D después de colocar la cámara, con P = proyecciones a píxeles de los objetos 3D.
var cvb = $('cb'), bxc = cvb.getContext('2d');
function onBack(fn) { var s = cx; cx = bxc; try { fn(); } finally { cx = s; } }
function whipT(sh) { if (sh.i === 0) return 0; var dir = sh.i % 2 ? 1 : -1; return 120 * dir * (1 - ss(0, 0.2, sh.lt)); }
// figura de palitos articulada: origen en los pies; ángulos en grados desde la vertical hacia abajo (+ = hacia delante/derecha)
function stick(x, y, s, o) {
  o = o || {};
  cx.save(); cx.translate(x, y); if (o.rot) cx.rotate(o.rot); cx.scale(s * (o.flip ? -1 : 1), s); cx.lineCap = 'round'; cx.lineJoin = 'round';
  var cr = o.crouch || 0, hip = -80 + cr * 30, neck = hip - 60, head = neck - 32;
  function limb(x0, y0, a, l1, b, l2) { var r = a * 0.01745, x1 = x0 + Math.sin(r) * l1, y1 = y0 + Math.cos(r) * l1, r2 = (a + b) * 0.01745; return [x0, y0, x1, y1, x1 + Math.sin(r2) * l2, y1 + Math.cos(r2) * l2]; }
  var L = [limb(-5, hip, o.legL === undefined ? -8 - cr * 30 : o.legL, 42, o.kneeL === undefined ? cr * 60 : o.kneeL, 42), limb(5, hip, o.legR === undefined ? 8 + cr * 30 : o.legR, 42, o.kneeR === undefined ? -cr * 60 : o.kneeR, 42)];
  var sy = neck + 14, A = [limb(0, sy, o.armL === undefined ? -18 : o.armL, 32, o.elbL || 0, 30), limb(0, sy, o.armR === undefined ? 18 : o.armR, 32, o.elbR || 0, 30)];
  var suit = o.suit, pc = suit ? '#e9edf3' : (o.pants || '#26324f'), sc = suit ? '#f4f6fa' : (o.col || '#ff6a3d');
  function path(P) { cx.moveTo(P[0], P[1]); cx.lineTo(P[2], P[3]); cx.lineTo(P[4], P[5]); }
  cx.beginPath(); L.forEach(path); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = suit ? 34 : 27; cx.stroke(); cx.strokeStyle = pc; cx.lineWidth = suit ? 22 : 15; cx.stroke();
  cx.beginPath(); cx.moveTo(0, hip); cx.lineTo(0, neck + 6); A.forEach(path); cx.strokeStyle = '#0a0f1f'; cx.lineWidth = suit ? 36 : 27; cx.stroke(); cx.strokeStyle = sc; cx.lineWidth = suit ? 24 : 15; cx.stroke();
  if (suit) { cx.fillStyle = '#0a0f1f'; rrect(-22, neck + 4, 44, 52, 10); cx.fill(); cx.fillStyle = '#cfd6e2'; rrect(-17, neck + 9, 34, 42, 8); cx.fill(); cx.fillStyle = '#ff3b4e'; cx.fillRect(-9, neck + 16, 7, 7); cx.fillStyle = '#4fd8ff'; cx.fillRect(3, neck + 16, 7, 7); }
  A.forEach(function (P) { cx.beginPath(); cx.arc(P[4], P[5], suit ? 11 : 8, 0, 6.283); cx.fillStyle = suit ? '#f4f6fa' : (o.skin || '#e8b48a'); cx.fill(); cx.lineWidth = 5; cx.strokeStyle = '#0a0f1f'; cx.stroke(); });
  if (suit) { cx.beginPath(); cx.arc(0, head, 40, 0, 6.283); cx.fillStyle = '#f4f6fa'; cx.fill(); cx.lineWidth = 7; cx.strokeStyle = '#0a0f1f'; cx.stroke(); }
  cx.beginPath(); cx.arc(0, head, 27, 0, 6.283); cx.fillStyle = o.skin || '#e8b48a'; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  var ey = o.eyes || 1; cx.fillStyle = '#0a0f1f';
  if (o.sleep) { cx.lineWidth = 3.5; cx.beginPath(); cx.moveTo(-14, head - 3); cx.lineTo(-4, head - 3); cx.moveTo(4, head - 3); cx.lineTo(14, head - 3); cx.stroke(); }
  else { cx.beginPath(); cx.ellipse(-9, head - 4, 3.8 * ey, 3.8 * ey * 1.15, 0, 0, 6.283); cx.ellipse(9, head - 4, 3.8 * ey, 3.8 * ey * 1.15, 0, 0, 6.283); cx.fill(); }
  cx.beginPath(); cx.lineWidth = 3.5;
  if (o.mouth > 0) { cx.arc(0, head + 11, 5 + 4 * o.mouth, 0, 6.283); cx.fill(); }
  else if (o.mouth < 0) { cx.arc(0, head + 16, 8, 1.15 * Math.PI, 1.85 * Math.PI); cx.stroke(); }
  else { cx.arc(0, head + 6, 9, 0.15 * Math.PI, 0.85 * Math.PI); cx.stroke(); }
  if (suit) { cx.beginPath(); cx.arc(0, head, 40, 0, 6.283); cx.fillStyle = 'rgba(140,220,255,0.18)'; cx.fill(); cx.beginPath(); cx.arc(-14, head - 16, 10, 0, 6.283); cx.fillStyle = 'rgba(255,255,255,0.5)'; cx.fill(); }
  cx.restore();
  var k = s * (o.flip ? -1 : 1), co = Math.cos(o.rot || 0), si = Math.sin(o.rot || 0);
  function W(px, py) { var X = px * k, Y = py * s; return [x + X * co - Y * si, y + X * si + Y * co]; }
  return { hL: W(A[0][4], A[0][5]), hR: W(A[1][4], A[1][5]), head: W(0, head), fR: W(L[1][4], L[1][5]), fL: W(L[0][4], L[0][5]) };
}
function beachBack(t, hy) {
  var g = cx.createLinearGradient(0, 0, 0, hy); g.addColorStop(0, '#2a6fd0'); g.addColorStop(1, '#bfe6ff'); cx.fillStyle = g; cx.fillRect(0, 0, 1080, hy + 2);
  var sg = cx.createRadialGradient(860, hy - 520, 10, 860, hy - 520, 240); sg.addColorStop(0, 'rgba(255,247,190,0.95)'); sg.addColorStop(1, 'rgba(255,247,190,0)'); cx.fillStyle = sg; cx.beginPath(); cx.arc(860, hy - 520, 240, 0, 6.283); cx.fill();
  cx.fillStyle = '#fff6c2'; cx.beginPath(); cx.arc(860, hy - 520, 58, 0, 6.283); cx.fill();
  for (var i = 0; i < 5; i++) { var px = ((hs(i + 20) * 1500 + t * 14) % 1500) - 210, py = hy - 640 + hs(i + 31) * 380, sz = 0.7 + hs(i + 41) * 0.6; cx.fillStyle = 'rgba(255,255,255,0.92)'; cx.beginPath(); cx.ellipse(px, py, 120 * sz, 40 * sz, 0, 0, 6.283); cx.ellipse(px - 80 * sz, py + 12 * sz, 80 * sz, 32 * sz, 0, 0, 6.283); cx.ellipse(px + 80 * sz, py + 8 * sz, 90 * sz, 34 * sz, 0, 0, 6.283); cx.fill(); }
  var sea = cx.createLinearGradient(0, hy, 0, hy + 150); sea.addColorStop(0, '#1c6fb8'); sea.addColorStop(1, '#3fa6d8'); cx.fillStyle = sea; cx.fillRect(0, hy, 1080, 150);
  cx.strokeStyle = 'rgba(255,255,255,0.65)'; cx.lineWidth = 5; cx.beginPath(); for (var x = -60; x < 1140; x += 70) { var y = hy + 40 + 60 * hs(x) + 6 * Math.sin(x * 0.03 + t * 3); cx.moveTo(x, y); cx.lineTo(x + 34, y); } cx.stroke();
  var sa = cx.createLinearGradient(0, hy + 150, 0, 1920); sa.addColorStop(0, '#f2d8a2'); sa.addColorStop(1, '#d6a865'); cx.fillStyle = sa; cx.fillRect(0, hy + 150, 1080, 1920);
  cx.fillStyle = 'rgba(255,255,255,0.8)'; cx.beginPath(); for (var x2 = 0; x2 <= 1080; x2 += 30) cx.lineTo(x2, hy + 150 + 8 * Math.sin(x2 * 0.02 + t * 2)); cx.lineTo(1080, hy + 140); cx.lineTo(0, hy + 140); cx.fill();
  cx.fillStyle = 'rgba(150,105,50,0.3)'; for (var k = 0; k < 70; k++) { var yy = hy + 180 + hs(k + 3) * (1920 - hy); cx.fillRect(hs(k) * 1080, yy, 6 + 6 * (yy - hy) / 900, 4); }
}
function spaceBack(t, px, py, tint) {
  space(t, 1, px, py);
  if (tint) { var g = cx.createRadialGradient(540, 1200, 50, 540, 1200, 1100); g.addColorStop(0, tint); g.addColorStop(1, 'rgba(0,0,0,0)'); cx.fillStyle = g; cx.fillRect(0, 0, 1080, 1920); }
}
function shadowE(x, y, rx, a) { cx.fillStyle = 'rgba(80,50,20,' + (a || 0.35) + ')'; cx.beginPath(); cx.ellipse(x, y, rx, rx * 0.22, 0, 0, 6.283); cx.fill(); }
function popK(t, a) { return t < a ? 0 : 1 + 0.6 * Math.exp(-(t - a) * 9) * Math.cos((t - a) * 20); }
function phone(x, y, w, rot, draw) {
  cx.save(); cx.translate(x, y); cx.rotate(rot || 0); var h = w * 1.9;
  rrect(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20, 46); cx.fillStyle = '#0a0f1f'; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#8a95a8'; cx.stroke();
  rrect(-w / 2, -h / 2, w, h, 36); cx.fillStyle = '#0f1a2e'; cx.fill(); cx.save(); cx.clip(); draw(w, h); cx.restore();
  cx.restore();
}
function ticks(x, y, n, col, sz) { cx.save(); cx.strokeStyle = col; cx.lineWidth = sz * 0.22; cx.lineCap = 'round'; cx.lineJoin = 'round'; for (var i = 0; i < n; i++) { var ox = x + i * sz * 0.45; cx.beginPath(); cx.moveTo(ox, y); cx.lineTo(ox + sz * 0.3, y + sz * 0.3); cx.lineTo(ox + sz * 0.85, y - sz * 0.35); cx.stroke(); } cx.restore(); }
function bubble(x, y, w, h, txt, col, fs, tailR) {
  cx.save(); rrect(x - w / 2, y - h / 2, w, h, 28); cx.fillStyle = col; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke();
  cx.beginPath(); var tx = tailR ? x + w / 2 - 30 : x - w / 2 + 30; cx.moveTo(tx - 16, y + h / 2 - 2); cx.lineTo(tx + (tailR ? 26 : -26), y + h / 2 + 26); cx.lineTo(tx + 16, y + h / 2 - 2); cx.fillStyle = col; cx.fill();
  cx.font = '800 ' + fs + 'px Inter, sans-serif'; cx.fillStyle = '#0a0f1f'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(txt, x, y + 2); cx.restore();
}
function glowDot(x, y, r, col) { var g = cx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.25, col); g.addColorStop(1, 'rgba(0,0,0,0)'); cx.fillStyle = g; cx.beginPath(); cx.arc(x, y, r, 0, 6.283); cx.fill(); }
function lcd(x, y, w, h, txt, col, fs) { cx.save(); rrect(x - w / 2, y - h / 2, w, h, 16); cx.fillStyle = '#071510'; cx.fill(); cx.lineWidth = 6; cx.strokeStyle = '#0a0f1f'; cx.stroke(); cx.font = '900 ' + fs + 'px "Archivo Black", sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillStyle = col; cx.shadowColor = col; cx.shadowBlur = 18; cx.fillText(txt, x, y + 3); cx.restore(); }
function dashed(x1, y1, x2, y2, col, w) { cx.save(); cx.setLineDash([w * 2.4, w * 2]); cx.strokeStyle = col; cx.lineWidth = w; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(x1, y1); cx.lineTo(x2, y2); cx.stroke(); cx.restore(); }
