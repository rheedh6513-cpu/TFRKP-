import sys, re, os, collections
sys.path.insert(0, '/home/claude/chk')
from idx import *
ours = lambda s: isinstance(s, str) and ('tfrkphn' in s.lower() or 'tfrkp_hn' in s.lower())
NS = {'tfrkphn'}
issues = collections.defaultdict(list)
def add(kind, msg, f, ln): issues[kind].append((msg, rel(f), ln))
ev_refs = collections.Counter(); flag_set = collections.defaultdict(list); flag_chk = collections.defaultdict(list)
var_set = collections.defaultdict(list); var_chk = collections.defaultdict(list)
EVKEYS = ('country_event', 'news_event', 'state_event', 'unit_leader_event', 'operative_leader_event')
IDEAK = ('add_ideas', 'remove_ideas', 'has_idea', 'add_idea', 'remove_idea', 'idea', 'show_ideas_tooltip', 'has_available_idea_with_traits')
FOCK = ('focus', 'has_completed_focus', 'complete_national_focus', 'unlock_national_focus', 'uncomplete_national_focus', 'relative_position_id', 'focus_progress')
TREEK = ('tree', 'load_focus_tree', 'has_focus_tree')
DECK = ('activate_decision', 'remove_decision', 'has_decision', 'unlock_decision_tooltip', 'activate_targeted_decision', 'decision')
LOCK = ('custom_effect_tooltip', 'tooltip', 'title', 'desc', 'name', 'text', 'custom_tooltip', 'localization_key', 'custom_trigger_tooltip', 'custom_override_tooltip', 'hidden_trigger_tt')
def evid_ok(i, f, ln):
    i = unq(i)
    if '.' not in i: return
    ns = i.rsplit('.', 1)[0]
    if ns in NS:
        ev_refs[i] += 1
        if i not in D['event']: add('missing_event', i, f, ln)
def names(n):
    if n.is_block(): return [unq(c.val) for c in n.val if c.key is None and isinstance(c.val, str)]
    return [unq(n.val)]
for f, root in TREES.items():
    fr = rel(f)
    isgfx = fr.startswith('interface')
    for n in root.walk():
        k = n.key
        if k is None: continue
        v = n.val
        if k in EVKEYS and not (fr.startswith('events') and n in root.val):
            if n.is_block():
                i = n.get('id')
                if i and isinstance(i.val, str): evid_ok(i.val, f, n.line)
            else: evid_ok(v, f, n.line)
        elif re.fullmatch(r'\d+', k) and isinstance(v, str) and '.' in v and not re.fullmatch(r'[\d.\-]+', v):
            evid_ok(v, f, n.line)
        if isinstance(v, str) and v in ('yes', 'no') and ours(k) and not isgfx:
            if k not in D['effect'] and k not in D['trigger'] and k not in D['idea'] and k not in D['dynmod']:
                add('undefined_effect_or_trigger', k, f, n.line)
        if k in IDEAK and not isgfx:
            for nm in names(n):
                if ours(nm) and nm not in D['idea'] and k != 'idea' : add('missing_idea', f'{k} {nm}', f, n.line)
                elif ours(nm) and k == 'idea' and nm not in D['idea'] and nm not in D['focus']: add('missing_idea', f'{k} {nm}', f, n.line)
        if k in FOCK and isinstance(v, str) and ours(v) and unq(v) not in D['focus'] and not isgfx:
            add('missing_focus', f'{k} {v}', f, n.line)
        if k in TREEK and isinstance(v, str) and ours(v) and unq(v) not in D['tree'] and not isgfx:
            if k != 'tree' or True: add('missing_tree', f'{k} {v}', f, n.line)
        if k in DECK and isinstance(v, str) and ours(v) and unq(v) not in D['decision'] and not isgfx:
            add('missing_decision', f'{k} {v}', f, n.line)
        if isinstance(v, str) and unq(v).startswith('GFX_') and ours(v) and unq(v) not in D['sprite']:
            add('missing_sprite', f'{k} {unq(v)}', f, n.line)
        if k in LOCK and isinstance(v, str) and not isgfx:
            u = unq(v)
            if (ours(u) or (u.split('.')[0] in NS and re.fullmatch(r'[\w.]+', u))) and re.fullmatch(r'[\w.\-]+', u) and u not in LOC and not u.startswith('GFX_'):
                # name= inside non-loc contexts (sprite names etc.) filtered by isgfx; scripted loc name= are definitions
                if not (k == 'name' and (fr.startswith(('common/scripted_localisation', 'common/scripted_guis', 'common/characters')))):
                    add('missing_loc', f'{k} {u}', f, n.line)
        if k in ('set_country_flag', 'set_global_flag', 'set_state_flag', 'modify_country_flag', 'modify_global_flag'):
            nm = unq(v) if isinstance(v, str) else (unq(n.get('flag').val) if n.get('flag') else None)
            if nm: flag_set[nm].append((fr, n.line))
        if k in ('has_country_flag', 'has_global_flag', 'has_state_flag', 'clr_country_flag', 'clr_global_flag'):
            nm = unq(v) if isinstance(v, str) else (unq(n.get('flag').val) if n.get('flag') else None)
            if nm and k.startswith('has'): flag_chk[nm].append((fr, n.line))
        if k == 'modifier' and isinstance(v, str) and ours(v) and v not in D['dynmod'] and not isgfx and v not in D['opinion'] and v not in D['idea']:
            add('missing_dynmod', v, f, n.line)
        if k == 'traits' and n.is_block():
            for nm in names(n):
                if ours(nm) and nm not in D['trait']: add('missing_trait', nm, f, n.line)
        if k == 'scripted_gui' and isinstance(v, str) and ours(v) and v not in D['sgui']: add('missing_sgui', v, f, n.line)
# decisions: category defined?
for c, locs in D['deccat_used'].items():
    if ours(c) and c not in D['deccat']: add('missing_deccat', c, R + '/' + locs[0][0], locs[0][1])
# ideas picture -> GFX_idea_x
for f in files('common/ideas'):
    for n in TREES[f].walk():
        if n.key == 'picture' and isinstance(n.val, str) and ours(n.val):
            if 'GFX_idea_' + unq(n.val) not in D['sprite']: add('missing_sprite', 'idea picture ' + n.val, f, n.line)
# focus loc + icon
for f in files('common/national_focus'):
    for top in TREES[f].val:
        fos = top.all('focus') if top.key == 'focus_tree' else ([top] if top.key in ('shared_focus', 'joint_focus') else [])
        for fo in fos:
            i = unq(fo.get('id').val)
            if not ours(i): continue
            t = fo.get('text'); key = unq(t.val) if t and isinstance(t.val, str) else i
            if key not in LOC: add('missing_loc', 'focus name ' + key, f, fo.line)
            if key + '_desc' not in LOC and i + '_desc' not in LOC: add('missing_loc_desc', 'focus desc ' + key, f, fo.line)
# ideas loc
for nm, locs in D['idea'].items():
    if ours(nm) and nm not in LOC: add('missing_loc', 'idea name ' + nm, R + '/' + locs[0][0], locs[0][1])
for nm, locs in D['decision'].items():
    if ours(nm) and nm not in LOC: add('missing_loc', 'decision name ' + nm, R + '/' + locs[0][0], locs[0][1])
for nm, locs in D['deccat'].items():
    if ours(nm) and nm not in LOC: add('missing_loc', 'category name ' + nm, R + '/' + locs[0][0], locs[0][1])
for nm, locs in D['trait'].items():
    if ours(nm) and nm not in LOC: add('missing_loc', 'trait name ' + nm, R + '/' + locs[0][0], locs[0][1])
# textures
for t, locs in D['texref'].items():
    if ours(t) and not os.path.exists(os.path.join(R, t)):
        # case-insensitive check
        cur = R; ci = True
        for part in t.split('/'):
            m = [x for x in os.listdir(cur) if x.lower() == part.lower()] if os.path.isdir(cur) else []
            if not m: ci = False; break
            cur = os.path.join(cur, m[0])
        add('missing_texture' + ('_CASE' if ci else ''), t, R + '/' + locs[0][0], locs[0][1])
# loc internal refs
for key, ents in LOC.items():
    f, ln, text = ents[-1]
    for m in re.finditer(r'\$([^$\s]+)\$', text):
        r = m.group(1)
        if (ours(r) or r.split('.')[0] in NS) and r not in LOC: add('missing_loc_nested', f'{key} -> ${r}$', R + '/' + f, ln)
    for m in re.finditer(r'\[([^\]\[]+)\]', text):
        r = m.group(1)
        if r.startswith('?') or '.' in r: 
            mm = re.match(r'(?:Root|ROOT|This|THIS|From|FROM|Prev|PREV)\.(TFRKP\w+)$', r)
            if mm and mm.group(1) not in D['sloc']: add('missing_sloc', f'{key} -> [{r}]', R + '/' + f, ln)
            continue
        if ours(r) and r not in D['sloc']: add('missing_sloc', f'{key} -> [{r}]', R + '/' + f, ln)
# flags checked never set
for nm, locs in flag_chk.items():
    if ours(nm) and nm not in flag_set: add('flag_never_set', nm + f' (x{len(locs)})', R + '/' + locs[0][0], locs[0][1])
import pickle
pickle.dump((dict(ev_refs), dict(flag_set), dict(flag_chk)), open('/home/claude/chk/refs.pkl', 'wb'))
if __name__ == '__main__':
    for kind in sorted(issues):
        L = issues[kind]
        print(f'== {kind}: {len(L)}')
        seen = set()
        for msg, f, ln in L:
            if msg in seen: continue
            seen.add(msg)
            if len(seen) <= int(sys.argv[1]) if len(sys.argv) > 1 else 15: print('   ', msg, '|', f, ln)
