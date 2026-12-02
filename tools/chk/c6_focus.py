import sys, re, collections
sys.path.insert(0, '/home/claude/chk')
from idx import *
for f in files('common/national_focus'):
    shared = {}
    for top in TREES[f].val:
        if top.key in ('shared_focus',) and top.get('id'): shared[unq(top.get('id').val)] = top
for f in files('common/national_focus'):
    for top in TREES[f].val:
        if top.key != 'focus_tree': continue
        tid = unq(top.get('id').val)
        fos = {unq(x.get('id').val): x for x in top.all('focus')}
        pos = {}
        def absxy(i, seen=()):
            if i in pos: return pos[i]
            n = fos.get(i)
            if n is None: return None
            x = float(n.get('x').val) if n.get('x') and isinstance(n.get('x').val, str) else 0
            y = float(n.get('y').val) if n.get('y') and isinstance(n.get('y').val, str) else 0
            r = n.get('relative_position_id')
            if r and unq(r.val) not in seen:
                b = absxy(unq(r.val), seen + (i,))
                if b: x += b[0]; y += b[1]
                elif unq(r.val) not in fos: print('REL OUTSIDE TREE', tid, i, unq(r.val))
            pos[i] = (x, y); return pos[i]
        byp = collections.defaultdict(list)
        for i in fos:
            p = absxy(i)
            # offsets make conditional positions; ignore
            byp[p].append(i)
        for p, ids in byp.items():
            if len(ids) > 1:
                # allow if they have allow_branch (alternative) both
                ab = [i for i in ids if fos[i].get('allow_branch') or fos[i].get('offset')]
                tag = 'OVERLAP' if len(ab) < len(ids) - 0 and len(ids) - len(ab) > 1 else 'overlap(branch)'
                print(tag, rel(f).split('/')[-1], tid, p, ids)
        for i, n in fos.items():
            for pr in n.all('prerequisite'):
                for x in pr.all('focus'):
                    if unq(x.val) not in fos and unq(x.val) not in D['focus']: print('PREREQ MISSING', tid, i, x.val)
                    elif unq(x.val) not in fos: 
                        if 'tfrkp' in unq(x.val).lower(): print('prereq other tree', tid, i, x.val)
            for me in n.all('mutually_exclusive'):
                for x in me.all('focus'):
                    o = fos.get(unq(x.val))
                    if o is None: print('MUTEX MISSING', tid, i, x.val); continue
                    back = [unq(y.val) for m2 in o.all('mutually_exclusive') for y in m2.all('focus')]
                    if i not in back: print('MUTEX one-way', tid, i, '->', x.val)
            if not n.get('completion_reward'): print('NO REWARD', tid, i)
            if not n.get('cost'): print('NO COST', tid, i)
            if not n.get('icon'): print('NO ICON', tid, i)
            # prerequisite below itself?
            for pr in n.all('prerequisite'):
                for x in pr.all('focus'):
                    if unq(x.val) in fos and absxy(unq(x.val))[1] >= absxy(i)[1]: print('prereq not above', tid, i, x.val, absxy(unq(x.val)), absxy(i))
