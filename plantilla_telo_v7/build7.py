# build.py <id>: genera <id>/index.html desde base.html + escenas/<id>.py (dict con CSS, HTML, JS, MODULE, HOOK, ASK, SHARE)
import sys, json, html, re, importlib.util, shutil, os
vid = sys.argv[1]; D = f'/home/claude/noche/{vid}'
T = json.load(open(f'{D}/timeline.json'))
spec = importlib.util.spec_from_file_location('esc', f'/home/claude/noche/escenas/{vid}.py'); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W0 = T['words']; W = []
for w in W0:
    if W and w[0].startswith('.') and W[-1][0].strip(',.').isdigit(): W[-1] = [W[-1][0] + w[0], W[-1][1], w[2]]
    else: W.append(list(w))
for _seq, _rep in getattr(E, 'MERGE', []):
    _i = 0
    while _i + len(_seq) <= len(W):
        if [x[0] for x in W[_i:_i + len(_seq)]] == _seq: W[_i:_i + len(_seq)] = [[_rep, W[_i][1], W[_i + len(_seq) - 1][2]]]
        _i += 1
iend = T['intro'][1] + 0.2
intro_w = [w for w in W if w[1] < iend]
rest = [w for w in W if w[1] >= iend]
FIX = {'quienes': 'quien', 'tornudas': 'estornuda'}
FIX.update(getattr(E, 'FIX', {}))
def norm(s):
    if s.strip() in FIX: return FIX[s.strip()]
    return s.replace('mandaselo', 'mándaselo').replace('Mandaselo', 'Mándaselo').replace('nylon', 'nailon').replace('crack', 'crac').replace('Choke', 'Choque').replace('bombein', 'bombín').replace('encefalo', 'encéfalo').replace('mandáselo', 'mándaselo')
# gancho: palabras clave en amarillo
KEY = set(E.HOOK_KEYS)
HF = getattr(E, 'HOOKFIX', {})
_used = set(); _iw = []
for w in intro_w:
    if w[0] in HF and w[0] not in _used: _used.add(w[0]); _iw.append([HF[w[0]]] + list(w[1:]))
    else: _iw.append(list(w))
intro_w = _iw
hook_html = ''.join(f'<span class="hw{" k" if re.sub(r"[^\\wáéíóúñ]", "", w[0].lower()) in KEY else ""}" id="hw{i}">{html.escape(norm(w[0]))}</span>' for i, w in enumerate(intro_w))
# bloques de subtítulos: corta en puntuación o a 3-4 palabras / 20 caracteres
chunks, cur = [], []
for w in rest:
    cur.append(w); txt = ' '.join(x[0] for x in cur)
    if re.search(r'[.,:;?!…]$', w[0]) or len(cur) >= 4 or len(txt) > 20:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
CAPS = []
for i, c in enumerate(chunks):
    s = c[0][1]; nxt = chunks[i + 1][0][1] if i + 1 < len(chunks) else c[-1][2] + 1.2
    CAPS.append({'s': round(s, 2), 'e': round(min(nxt, c[-1][2] + 0.6), 2), 'w': [[norm(x[0]), x[1]] for x in c]})
caps_html = '\n'.join(f'<div class="cap" id="cap{i}">' + ''.join(f'<span class="w" id="cap{i}w{j}">{html.escape(w[0])}</span>' for j, w in enumerate(c['w'])) + '</div>' for i, c in enumerate(CAPS))
s = open('/home/claude/noche/base7.html').read()
rep = {'{{DUR}}': str(T['duration']), '{{SCENE_CSS}}': E.CSS, '{{SCENE_HTML}}': E.HTML, '{{SCENE_JS}}': E.JS.replace('__CUTS__', json.dumps(E.CUTS(T))),'{{MOODS}}': json.dumps(E.MOODS(T)), '{{SCENE_MODULE}}': E.MODULE,
       '{{HOOK}}': hook_html, '{{CAPS}}': caps_html, '{{ASK}}': E.ASK, '{{BTN1}}': E.BTN[0], '{{BTN2}}': E.BTN[1], '{{NUM}}': str(E.NUM), '{{SHARE}}': E.SHARE, '{{TJSON}}': json.dumps(T, ensure_ascii=False),
       '{{CAPSJSON}}': json.dumps(CAPS, ensure_ascii=False), '{{HOOKJSON}}': json.dumps(intro_w, ensure_ascii=False), '{{HAS3D}}': 'true' if E.MODULE.strip() else 'false'}
TM = {'ask': 0.05, 'btn': 0.5, 'share': 1.3}
if hasattr(E, 'TIMING'): TM.update(E.TIMING(T))
rep.update({'{{T_ASK}}': str(round(TM['ask'], 2)), '{{T_BTN}}': str(round(TM['btn'], 2)), '{{T_SHARE}}': str(round(TM['share'], 2))})
for k, v in rep.items(): s = s.replace(k, v)
open(f'{D}/index.html', 'w').write(s)
for f in ('package.json', 'hyperframes.json', 'meta.json'):
    if not os.path.exists(f'{D}/{f}'): shutil.copy(f'/home/claude/hf_test/{f}', f'{D}/{f}')
print('built', vid, len(CAPS), 'bloques')
