import os, sys, re, collections
sys.path.insert(0, '/home/claude/chk')
from pdx import *
R = '/home/claude/work'
def files(sub, exts=('.txt',)):
    out = []
    base = os.path.join(R, sub)
    for d, ds, fs in os.walk(base):
        for f in sorted(fs):
            if f.lower().endswith(exts): out.append(os.path.join(d, f))
    return sorted(out)
def P(path):
    t, _ = load(path); root, _ = parse(t); return root
rel = lambda p: os.path.relpath(p, R)
D = collections.defaultdict(dict)   # kind -> name -> [(file,line)]
def define(kind, name, f, ln):
    D[kind].setdefault(name, []).append((rel(f), ln))
TREES = {}
for f in files('events'):
    TREES[f] = P(f)
    for n in TREES[f].val:
        if n.key in ('country_event', 'news_event', 'state_event', 'unit_leader_event', 'operative_leader_event') and n.is_block():
            i = n.get('id')
            if i: define('event', unq(i.val), f, n.line)
        if n.key == 'add_namespace': define('namespace', n.val, f, n.line)
for sub, kind in (('common/scripted_effects', 'effect'), ('common/scripted_triggers', 'trigger')):
    for f in files(sub):
        TREES[f] = P(f)
        for n in TREES[f].val:
            if n.key and n.is_block(): define(kind, n.key, f, n.line)
for f in files('common/ideas'):
    TREES[f] = P(f)
    for top in TREES[f].val:
        if top.key == 'ideas' and top.is_block():
            for cat in top.val:
                if cat.is_block():
                    for idea in cat.val:
                        if idea.key and idea.is_block() and idea.key not in ('law', 'use_list_view', 'designer'):
                            define('idea', idea.key, f, idea.line)
for f in files('common/national_focus'):
    TREES[f] = P(f)
    for top in TREES[f].val:
        if top.key in ('focus_tree',) and top.is_block():
            i = top.get('id')
            if i: define('tree', unq(i.val), f, top.line)
            for fo in top.all('focus'):
                i = fo.get('id')
                if i: define('focus', unq(i.val), f, fo.line)
        if top.key in ('shared_focus', 'joint_focus') and top.is_block():
            i = top.get('id')
            if i: define('focus', unq(i.val), f, top.line)
for f in files('common/decisions'):
    TREES[f] = P(f)
    iscat = '/categories/' in f.replace(os.sep, '/')
    for top in TREES[f].val:
        if not (top.key and top.is_block()): continue
        if iscat: define('deccat', top.key, f, top.line)
        else:
            define('deccat_used', top.key, f, top.line)
            for dn in top.val:
                if dn.key and dn.is_block(): define('decision', dn.key, f, dn.line)
for f in files('interface', ('.gfx',)):
    TREES[f] = P(f)
    for n in TREES[f].walk():
        if n.key and n.key.lower().endswith('spritetype') and n.is_block() or (n.key in ('corneredTileSpriteType','progressbartype','maskedShieldType','textSpriteType') and n.is_block()):
            nm = n.get('name')
            if nm:
                define('sprite', unq(nm.val), f, n.line)
                for tk in ('texturefile', 'textureFile', 'textureFile1', 'effectFile'):
                    tf = n.get(tk)
                    if tf and tk != 'effectFile': define('texref', unq(tf.val), f, n.line)
for f in files('interface', ('.gui',)):
    TREES[f] = P(f)
for sub in ('common/on_actions', 'common/scripted_localisation', 'common/dynamic_modifiers', 'common/characters', 'common/country_leader', 'common/scripted_guis', 'common/buildings', 'common/opinion_modifiers', 'common/focus_inlay_windows', 'history/countries', 'history/states', 'common/ideologies', 'common/units'):
    for f in files(sub):
        TREES[f] = P(f)
for f in files('common/scripted_localisation'):
    for top in TREES[f].val:
        if top.key == 'defined_text' and top.is_block():
            nm = top.get('name')
            if nm: define('sloc', unq(nm.val), f, top.line)
for f in files('common/dynamic_modifiers'):
    for top in TREES[f].val:
        if top.key and top.is_block(): define('dynmod', top.key, f, top.line)
for f in files('common/characters'):
    for top in TREES[f].val:
        if top.key == 'characters' and top.is_block():
            for c in top.val:
                if c.key and c.is_block():
                    define('character', c.key, f, c.line)
                    for adv in c.all('advisor'):
                        tk = adv.get('idea_token')
                        if tk: define('idea', unq(tk.val), f, adv.line)
for f in files('common/country_leader'):
    for top in TREES[f].val:
        if top.key == 'leader_traits' and top.is_block():
            for c in top.val:
                if c.key and c.is_block(): define('trait', c.key, f, c.line)
for f in files('common/opinion_modifiers'):
    for top in TREES[f].val:
        if top.is_block():
            for c in top.val:
                if c.key and c.is_block(): define('opinion', c.key, f, c.line)
for f in files('common/scripted_guis'):
    for top in TREES[f].val:
        if top.key == 'scripted_gui' and top.is_block():
            for c in top.val:
                if c.key and c.is_block(): define('sgui', c.key, f, c.line)
# localisation
LOC = {}      # key -> [(file, line, text)]
LOCERR = []
kre = re.compile(r'^\s*([^\s:#]+):(\d*)\s*"(.*)"\s*(#.*)?$')
for f in files('localisation', ('.yml',)):
    t, bom = load(f)
    for ln, line in enumerate(t.split('\n'), 1):
        s = line.rstrip('\r')
        if not s.strip() or s.strip().startswith('#') or re.match(r'^\s*l_\w+:\s*$', s): continue
        m = kre.match(s)
        if not m:
            LOCERR.append((rel(f), ln, s[:80])); continue
        LOC.setdefault(m.group(1), []).append((rel(f), ln, m.group(3)))
if __name__ == '__main__':
    for k in sorted(D): print(k, len(D[k]))
    print('loc', len(LOC), 'locerr', len(LOCERR))
    for e in LOCERR[:20]: print(' ', e)
    for kind in ('event', 'effect', 'trigger', 'idea', 'focus', 'tree', 'decision', 'deccat', 'sloc', 'dynmod', 'character', 'trait', 'sgui'):
        for name, locs in D[kind].items():
            if len(locs) > 1: print('DUP', kind, name, locs[:3])
    sp = collections.defaultdict(set)
