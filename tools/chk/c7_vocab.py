import sys, re, collections
sys.path.insert(0, '/home/claude/chk')
from idx import *
base = collections.Counter(); mine = collections.defaultdict(list)
defined = set()
for k in D: defined |= set(D[k])
for f, root in TREES.items():
    fr = rel(f); b = os.path.basename(fr)
    if fr.startswith('interface'): continue
    isbase = not b.startswith('TFRKPHN')
    for n in root.walk():
        if n.key is None: continue
        if isbase: base[n.key] += 1
        else: mine[n.key].append((fr, n.line))
unk = {k: v for k, v in mine.items() if k not in base and k not in defined}
def skip(k):
    return bool(re.fullmatch(r'-?[\d.]+', k)) or 'TFRKP' in k or k.startswith(('KOR_', 'var:', 'tfrkphn.', 'PRC', 'USA', 'JAP', 'PRK')) or re.fullmatch(r'[A-Z]{3}', k) or '@' in k or '^' in k or k.startswith('token:')
out = sorted(((k, v) for k, v in unk.items() if not skip(k)), key=lambda x: len(x[1]))
print(len(out))
for k, v in out: print(len(v), k, v[0][0].replace('common/', ''), v[0][1])
