import sys, re, collections, pickle
sys.path.insert(0, '/home/claude/chk')
from idx import *
backs = pickle.load(open('/home/claude/chk/backs.pkl', 'rb'))
EVK = ('country_event', 'news_event', 'state_event', 'unit_leader_event')
def evrefs(node):
    out = set()
    for n in node.walk():
        if n.key in EVK:
            if n.is_block():
                i = n.get('id')
                if i and isinstance(i.val, str): out.add(unq(i.val))
            elif isinstance(n.val, str): out.add(unq(n.val))
        elif n.key and re.fullmatch(r'\d+', n.key) and isinstance(n.val, str) and n.val.startswith('tfrkphn.'): out.add(n.val)
    return out
def effrefs(node):
    return {n.key for n in node.walk() if n.key in D['effect'] and isinstance(n.val, str)}
EVN = {}; EFN = {}
for f in files('events'):
    for n in TREES[f].val:
        if n.key in ('country_event', 'news_event') and n.is_block() and n.get('id'): EVN[unq(n.get('id').val)] = n
for f in files('common/scripted_effects'):
    for n in TREES[f].val:
        if n.key and n.is_block(): EFN[n.key] = n
reach_ev = set(); reach_ef = set()
for i, n in EVN.items():
    if not (n.get('is_triggered_only') and n.get('is_triggered_only').val == 'yes') or not i.startswith('tfrkphn.'): reach_ev.add(i)
for f, root in TREES.items():
    fr = rel(f)
    if fr.startswith('events') or fr.startswith('common/scripted_effects'): continue
    reach_ev |= evrefs(root); reach_ef |= effrefs(root)
# console/test events as roots? no
changed = True
while changed:
    changed = False
    for i in list(reach_ev):
        n = EVN.get(i)
        if n is None: continue
        a = evrefs(n) - {i}; b = effrefs(n)
        if not a <= reach_ev: reach_ev |= a; changed = True
        if not b <= reach_ef: reach_ef |= b; changed = True
    for e in list(reach_ef):
        n = EFN.get(e)
        if n is None: continue
        a = evrefs(n); b = effrefs(n)
        if not a <= reach_ev: reach_ev |= a; changed = True
        if not b <= reach_ef: reach_ef |= b; changed = True
dead = sorted((i for i in EVN if i.startswith('tfrkphn.') and i not in reach_ev and i not in backs), key=lambda s: int(s.split('.')[1]))
print('dead events (not merged backs):', len(dead))
print(' '.join(x.split('.')[1] for x in dead))
deadef = sorted(e for e in EFN if e not in reach_ef and 'TFRKPHN' in e)
print('uncalled scripted effects:', len(deadef))
print(' '.join(deadef))
