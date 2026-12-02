import sys, re, collections
sys.path.insert(0, '/home/claude/chk')
from idx import *
SETK = ('set_variable', 'add_to_variable', 'subtract_from_variable', 'multiply_variable', 'divide_variable', 'set_temp_variable', 'add_to_temp_variable', 'subtract_from_temp_variable', 'multiply_temp_variable', 'divide_temp_variable', 'round_variable', 'round_temp_variable', 'clamp_variable', 'clamp_temp_variable', 'set_variable_to_random', 'set_temp_variable_to_random', 'modulo_variable', 'modulo_temp_variable', 'add_to_array', 'add_to_temp_array', 'resize_array', 'clear_array', 'find_highest_in_array', 'find_lowest_in_array', 'for_loop_effect', 'for_each_loop', 'for_each_scope_loop', 'while_loop_effect', 'random_scope_in_array')
sets = collections.defaultdict(list); reads = collections.defaultdict(list)
def norm(v):
    v = unq(v)
    v = re.sub(r'^(ROOT|FROM|PREV|THIS|[A-Z]{3}|global|var)[.:]', '', v)
    v = v.split('^')[0].split('@')[0].split('?')[0]
    return v
isnum = lambda s: bool(re.fullmatch(r'-?[\d.]+', s))
for f, root in TREES.items():
    fr = rel(f)
    for n in root.walk():
        k = n.key
        if k in SETK and n.is_block():
            v = n.get('var') or n.get('variable') or n.get('array')
            if v and isinstance(v.val, str): sets[norm(v.val)].append((fr, n.line))
            for extra in ('value', 'index', 'element', 'break', 'out', 'min', 'max'):
                x = n.get(extra)
                if x and isinstance(x.val, str):
                    if extra in ('value', 'index', 'element', 'break', 'out') and k.startswith(('for_', 'while', 'find', 'random_scope')): sets[norm(x.val)].append((fr, n.line))
                    elif not isnum(x.val): reads[norm(x.val)].append((fr, n.line))
            for c in n.val:
                if c.key and c.key not in ('var', 'variable', 'value', 'min', 'max', 'tooltip', 'array', 'index', 'element', 'break', 'out', 'integer', 'days', 'start', 'end', 'add', 'compare', 'limit') and not c.is_block():
                    sets[norm(c.key)].append((fr, n.line))
                    if not isnum(c.val) and not c.val.startswith('token:') and c.val not in ('yes', 'no'): reads[norm(c.val)].append((fr, n.line))
        elif k in ('set_variable', 'set_temp_variable') :
            pass
        if k in ('check_variable', 'has_variable') :
            if n.is_block():
                v = n.get('var')
                if v and isinstance(v.val, str):
                    reads[norm(v.val)].append((fr, n.line))
                    x = n.get('value')
                    if x and isinstance(x.val, str) and not isnum(x.val): reads[norm(x.val)].append((fr, n.line))
                for c in n.val:
                    if c.key and c.key not in ('var', 'value', 'compare', 'tooltip') and not c.is_block():
                        reads[norm(c.key)].append((fr, n.line))
                        if not isnum(c.val) and not c.val.startswith('token:'): reads[norm(c.val)].append((fr, n.line))
            elif isinstance(n.val, str): reads[norm(n.val)].append((fr, n.line))
        if k in ('frame', 'value', 'cost', 'days_remove', 'days', 'factor', 'add', 'base', 'amount', 'cost_per_level') and isinstance(n.val, str) and 'TFRKPHN' in n.val and not n.val.startswith('"GFX'):
            reads[norm(n.val)].append((fr, n.line))
for key, ents in LOC.items():
    f, ln, t = ents[-1]
    for m in re.finditer(r'\[\?([^\]|]+)', t):
        reads[norm(m.group(1))].append((f, ln))
ours = lambda s: 'tfrkphn' in s.lower()
miss = {k: v for k, v in reads.items() if ours(k) and k not in sets}
print('vars read never set:', len(miss))
for k, v in sorted(miss.items(), key=lambda x: -len(x[1])): print('  ', k, len(v), v[0])
unused = {k: v for k, v in sets.items() if ours(k) and k not in reads}
print('vars set never read:', len(unused))
