import sys, re, collections
sys.path.insert(0, '/home/claude/chk')
from idx import *
def eff(k):
    ents = LOC.get(k)
    if not ents: return None
    rep = sorted([e for e in ents if '/replace/' in e[0]], key=lambda e: e[0])
    return (rep[-1] if rep else ents[-1])
def txt(k, depth=0):
    e = eff(k)
    if not e: return ''
    t = e[2]
    if depth < 4:
        t = re.sub(r'\$([^$\s]+)\$', lambda m: txt(m.group(1), depth + 1), t)
    return t
def src(k):
    e = eff(k); return e[0].split('/')[-1] if e else '?'
EVN = {}
for f in files('events'):
    for n in TREES[f].val:
        if n.key in ('country_event', 'news_event') and n.is_block() and n.get('id'): EVN[unq(n.get('id').val)] = (n, rel(f))
def evrefs(node):
    out = []
    for n in node.walk():
        if n.key in ('country_event', 'news_event'):
            if n.is_block():
                i = n.get('id')
                if i: out.append(unq(i.val))
            elif isinstance(n.val, str): out.append(unq(n.val))
    return out
def evinfo(i):
    n, f = EVN[i]
    t = n.get('title'); tk = unq(t.val) if t and isinstance(t.val, str) else ''
    ds = n.all('desc'); dk = ''
    if ds:
        d = ds[0]; dk = unq(d.val) if isinstance(d.val, str) else (unq(d.get('text').val) if d.get('text') else '')
    body = txt(dk).replace('\\n', ' ').strip()
    opts = [txt(unq(o.get('name').val)) for o in n.all('option') if o.get('name')]
    return txt(tk), body, opts, src(dk), f.split('/')[-1]
rows = []
def tree(fn, pref):
    f = R + '/common/national_focus/' + fn
    for top in TREES[f].val:
        if top.key != 'focus_tree': continue
        for fo in top.all('focus'):
            i = unq(fo.get('id').val)
            if not any(i.startswith(p) for p in pref): continue
            cr = fo.get('completion_reward')
            if not cr: continue
            for e in evrefs(cr):
                if e in EVN and e.startswith('tfrkphn.'):
                    rows.append((txt(i), i, e) + evinfo(e))
tree('TFRKPHN_hong_focus.txt', ['TFRKPHN_hong_b03'])
tree('TFRKPHN_lee_in_je_focus.txt', ['TFRKPHN_lee_in_je_g', 'TFRKPHN_lee_in_je_fin', 'TFRKPHN_lee_in_je_c'])
tree('TFRKPHN_oh_se_hoon_focus.txt', ['TFRKPHN_oh_se_hoon_w', 'TFRKPHN_oh_se_hoon_g', 'TFRKPHN_oh_se_hoon_fin'])
import pickle; pickle.dump(rows, open('vrows.pkl', 'wb'))
for r in rows:
    print(r[0], '|', r[2], '|', r[3], '|', len(r[4]), '|', r[6], '|', r[4][:70])
