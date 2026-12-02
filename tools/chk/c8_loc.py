import sys, re, collections
sys.path.insert(0, '/home/claude/chk')
from idx import *
dup = 0; D2 = collections.defaultdict(list)
for k, ents in LOC.items():
    non = [e for e in ents if '/replace/' not in e[0]]
    if len(non) > 1:
        texts = {e[2] for e in non}
        D2['dup_same' if len(texts) == 1 else 'DUP_DIFF'].append((k, [(e[0].split('/')[-1], e[1]) for e in non]))
    rep = [e for e in ents if '/replace/' in e[0]]
    if len(rep) > 1 and len({e[2] for e in rep}) > 1:
        D2['replace_multi'].append((k, [(e[0].split('/')[-1], e[1]) for e in rep]))
for kind in D2:
    print('==', kind, len(D2[kind]))
    for x in D2[kind][:12]: print('   ', x)
# font / color checks on the effective text
def eff(k):
    ents = LOC[k]; rep = [e for e in ents if '/replace/' in e[0]]
    if rep: return sorted(rep, key=lambda e: e[0])[-1]
    return ents[-1]
badch = collections.Counter(); badk = collections.defaultdict(list); col = []
for k in LOC:
    if not ('tfrkp' in k.lower()): continue
    f, ln, t = eff(k)
    for c in t:
        o = ord(c)
        if not (o < 128 or 0xAC00 <= o <= 0xD7A3 or c in '§£'):
            badch[c] += 1; badk[c].append((k, f.split('/')[-1], ln))
    # color balance: every §X needs §!
    opens = len(re.findall(r'§[^!]', t)); closes = t.count('§!')
    if opens != closes: col.append((k, f.split('/')[-1], ln, opens, closes))
    if re.search(r'§[^A-Za-z0-9!]', t): col.append((k, f.split('/')[-1], ln, 'badcode', ''))
print('== chars outside font', sum(badch.values()))
for c, n in badch.most_common(40): print('   ', repr(c), hex(ord(c)), n, badk[c][:2])
print('== color unbalanced', len(col))
for x in col[:30]: print('   ', x)
