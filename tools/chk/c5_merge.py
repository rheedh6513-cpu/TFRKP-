import sys, re
sys.path.insert(0, '/home/claude/chk')
from idx import *
def ser(n):
    if n.is_block(): return (n.key or '') + (n.op or '') + '{' + ' '.join(ser(c) for c in n.val) + '}'
    return (n.key + n.op if n.key else '') + n.val
EV = {}
for f in files('events'):
    t, _ = load(f); lines = t.split('\n')
    for n in TREES[f].val:
        if n.key in ('country_event', 'news_event') and n.is_block() and n.get('id'):
            EV[unq(n.get('id').val)] = (n, rel(f), lines)
pairs = []
for i, (n, f, lines) in EV.items():
    d = n.get('desc')
    cands = []
    if d is not None:
        if isinstance(d.val, str) and '.merged' in d.val: cands.append(d)
        for dd in n.all('desc'):
            if dd.is_block() and dd.get('text') and '.merged' in dd.get('text').val: cands.append(dd)
    if not cands: continue
    m = None
    for dd in cands:
        m = re.search(r'뒷 장 (tfrkphn\.\d+)', lines[dd.line - 1]) or m
    pairs.append((i, m.group(1) if m else None, n, f))
print('merged fronts', len(pairs))
bad = 0
for i, b, n, f in pairs:
    if not b or b not in EV: print('NO BACK', i, b, f); bad += 1; continue
    bn = EV[b][0]
    fo = [ser(o) for o in n.all('option')]; bo = [ser(o) for o in bn.all('option')]
    if fo != bo:
        bad += 1; print('OPT DIFF', i, '<-', b, f, len(fo), len(bo))
    fi = n.get('immediate'); bi = bn.get('immediate')
    if bi is not None:
        fs = ser(fi) if fi else ''
        missing = [ser(c) for c in bi.val if ser(c) not in fs]
        if missing: bad += 1; print('IMM MISSING', i, '<-', b, f, missing[:2])
    for k in ('fire_only_once', 'major', 'hidden'):
        if bn.get(k) and not n.get(k): print('ATTR', k, i, '<-', b)
    # does anything still fire back id?
print('bad', bad)
backs = {b for i, b, n, f in pairs if b}
import pickle
pickle.dump(backs, open('/home/claude/chk/backs.pkl', 'wb'))
