import sys, re, pickle, collections
sys.path.insert(0, '/home/claude/chk')
from idx import *
ev_refs, flag_set, flag_chk = pickle.load(open('/home/claude/chk/refs.pkl', 'rb'))
ours_ev = {}
for f in files('events'):
    for n in TREES[f].val:
        if n.key in ('country_event', 'news_event', 'state_event') and n.is_block():
            i = n.get('id')
            if i and unq(i.val).startswith('tfrkphn.'): ours_ev[unq(i.val)] = (n, rel(f))
print('our events', len(ours_ev))
P = collections.defaultdict(list)
for i, (n, f) in ours_ev.items():
    hidden = n.get('hidden') and n.get('hidden').val == 'yes'
    opts = n.all('option')
    trig_only = n.get('is_triggered_only') and n.get('is_triggered_only').val == 'yes'
    if not opts and not hidden: P['no_option'].append((i, f, n.line))
    if not hidden:
        if not n.get('title'): P['no_title'].append((i, f, n.line))
        if not n.get('desc'): P['no_desc'].append((i, f, n.line))
        if not n.get('picture') and n.key == 'country_event': P['no_picture'].append((i, f, n.line))
        for o in opts:
            if not o.get('name'): P['option_no_name'].append((i, f, o.line))
    if not trig_only:
        if not n.get('trigger') and not n.get('mean_time_to_happen'): P['not_triggered_only_no_trigger'].append((i, f, n.line))
        else: P['mtth_event'].append((i, f, n.line))
    if trig_only and i not in ev_refs: P['orphan'].append((i, f, n.line))
    if hidden and not n.get('immediate') and not opts: P['hidden_no_effect'].append((i, f, n.line))
for k in P:
    print('==', k, len(P[k]))
    if k in ('no_picture',): 
        print('   ', ' '.join(x[0].split('.')[1] for x in P[k][:80])); continue
    for x in P[k][:(2000 if k == "orphan" else 25)]: print('   ', *x)
