import sys, re, collections, pickle
sys.path.insert(0, '/home/claude/chk')
from idx import *
exec(open('/home/claude/chk/c9_vars.py').read().split("for key, ents in LOC.items():")[0].split("from idx import *")[1])
ev_refs, flag_set, flag_chk = pickle.load(open('/home/claude/chk/refs.pkl', 'rb'))
tokre = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')
base = set(); mine = collections.defaultdict(list)
defined = set()
for k in D: 
    for nm in D[k]: defined |= set(tokre.findall(nm))
for f, root in TREES.items():
    fr = rel(f); b = os.path.basename(fr)
    t, _ = load(f)
    t = re.sub(r'#[^\n]*', '', t)
    isbase = not b.startswith('TFRKPHN')
    if isbase: base |= set(tokre.findall(t))
    else:
        for ln, line in enumerate(t.split('\n'), 1):
            line = re.sub(r'"[^"]*"', lambda m: m.group(0) if re.fullmatch(r'"[A-Za-z_][\w./]*"', m.group(0)) else '""', line)
            for w in tokre.findall(line): mine[w].append((fr, ln))
known = base | defined | set(sets) | set(flag_set) | set(LOC)
for k in list(LOC): known |= set(tokre.findall(k))
for v in list(sets) + list(flag_set): known |= set(tokre.findall(v))
unk = {w: v for w, v in mine.items() if w not in known and 'TFRKPHN' not in w and 'TFRKP_HN' not in w and len(w) > 2 and not re.fullmatch(r'[a-z]{1,3}\d*', w)}
# drop tokens that are file path parts or gfx file names
print(len(unk))
pickle.dump(unk, open('/home/claude/chk/unk.pkl', 'wb'))
c = collections.Counter({w: len(v) for w, v in unk.items()})
for w, n in c.most_common(400): print(n, w, unk[w][0][0].split('/')[-1], unk[w][0][1])
