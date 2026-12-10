# -*- coding: utf-8 -*-
# [안내] 중점 통합 (2026-12-11 사용자 "같은 방식으로"). 사건 없는 칸을 같은 줄의 사건 있는 칸에 흡수하고,
# 같은 부모와 같은 자식을 가진 사건 없는 나란한 칸을 하나로 합친다. 보상과 기간은 더한다.
# 쓰는 법: python3 tools/focus_merge/merge.py TFRKPHN_woo_focus.txt [--dry] [--noshift]
import re, sys, glob, collections
R = '/home/claude/work/'
fn = sys.argv[1]; DRY = '--dry' in sys.argv; NOSHIFT = '--noshift' in sys.argv
PROTECT = re.compile(r'_(g0|g9|e[1-9])$')
p = R + 'common/national_focus/' + fn
s = open(p, encoding='utf-8').read()
def blocks(s):
    out = []
    for m in re.finditer(r'\n\t(focus|shared_focus)\s*=\s*\{', s):
        i = m.end(); d = 1
        while d: d += (s[i] == '{') - (s[i] == '}'); i += 1
        out.append((m.group(1), m.start() + 1, i, s[m.end():i]))
    return out
def parse(s):
    F = {}
    for kind, a, b, raw in blocks(s):
        t = re.sub(r'#[^\n]*', '', raw)
        fid = re.search(r'\bid\s*=\s*(\S+)', t).group(1)
        def sub(key):
            m = re.search(r'\n\t\t' + key + r'\s*=\s*\{', t)
            if not m: return ''
            i = m.end(); d = 1
            while d: d += (t[i] == '{') - (t[i] == '}'); i += 1
            return re.sub(r'\s+', ' ', t[m.end():i - 1]).strip()
        rw = sub('completion_reward')
        F[fid] = dict(kind=kind, pre=[re.findall(r'focus\s*=\s*(\S+)', x) for x in re.findall(r'prerequisite\s*=\s*\{([^}]*)\}', t)],
                      mx=re.findall(r'focus\s*=\s*(\S+)', ' '.join(re.findall(r'mutually_exclusive\s*=\s*\{([^}]*)\}', t))),
                      ev=bool(re.search(r'tfrkphn\.\d+', rw)), icon='GFX_focus' in t, ab=sub('allow_branch'), av=sub('available'),
                      by=sub('bypass'), rel=re.search(r'relative_position_id\s*=\s*(\S+)', t), sel='select_effect' in t)
    return F
F = parse(s)
ch = collections.defaultdict(list)
for k, v in F.items():
    for g in v['pre']:
        for x in g: ch[x].append(k)
relkids = collections.defaultdict(list)
for k, v in F.items():
    if v['rel']: relkids[v['rel'].group(1)].append(k)
def ok(r, k):
    a, b = F[r], F[k]
    if a['kind'] != 'focus' or b['kind'] != 'focus': return False
    if PROTECT.search(r) or PROTECT.search(k): return False
    if a['icon']: return False
    if a['ab'] != b['ab'] or a['by'] or a['sel'] or b['sel']: return False
    if a['av'] and a['av'] != b['av']: return False
    if a['mx'] or relkids.get(r): return False
    return True
def single(k): v = F[k]; return len(v['pre']) == 1 and len(v['pre'][0]) == 1 and not v['mx']
cont = lambda k: single(k) and F[k]['pre'][0][0] in F and len(ch[F[k]['pre'][0][0]]) == 1 and not F[F[k]['pre'][0][0]]['mx']
chains = []
for k in F:
    if cont(k): continue
    c = [k]
    while len(ch[c[-1]]) == 1 and cont(ch[c[-1]][0]): c.append(ch[c[-1]][0])
    if len(c) > 1: chains.append(c)
M = {}
for c in chains:
    if not any(F[x]['ev'] for x in c):
        for x in c[1:]:
            if ok(x, c[0]): M[x] = c[0]
        continue
    for i, x in enumerate(c):
        if F[x]['ev']: continue
        cand = [c[i - 1]] if i > 0 and F[c[i - 1]]['ev'] else []
        cand += [y for y in c if F[y]['ev'] and y not in cand]
        for k in cand:
            if ok(x, k): M[x] = k; break
# 나란한 칸: 같은 부모 하나, 같은 자식 집합, 사건 없음
grp = collections.defaultdict(list)
for k, v in F.items():
    if k in M or v['ev'] or not single(k): continue
    grp[(v['pre'][0][0], tuple(sorted(ch[k])), v['ab'])].append(k)
for key, ks in grp.items():
    if len(ks) < 2: continue
    keep = next((x for x in ks if F[x]['icon']), ks[0])
    for x in ks:
        if x != keep and not ch[x] == [] or (x != keep and True):
            if x != keep and ok(x, keep) and not any(M.get(y) == x for y in M): M[x] = keep
print(fn, len(F), '흡수', len(M), '→', len(F) - len(M))
for r, k in M.items(): print('  ', r, '->', k)
if DRY: sys.exit()
def span(s, fid):
    i = s.find('\n\t\tid = %s\n' % fid)
    if i < 0: i = re.search(r'\n\t\tid\s*=\s*' + re.escape(fid) + r'\s*(#[^\n]*)?\n', s).start()
    st = s.rfind('\n\tfocus = {', 0, i) + 1; j = s.index('{', st) + 1; d = 1
    while d: d += (s[j] == '{') - (s[j] == '}'); j += 1
    if s[j:j + 1] == '\n': j += 1
    return st, j
def inner(b, key):
    m = re.search(r'\n(\t\t' + key + r'\s*=\s*\{)', b)
    if not m: return None
    i = m.end(); d = 1
    while d: d += (b[i] == '{') - (b[i] == '}'); i += 1
    return m.start() + 1, m.end(), i - 1
chain_of = {x: c for c in chains for x in c}
for r, k in M.items():
    a, b = span(s, r); rb = s[a:b]
    rr = inner(rb, 'completion_reward'); rew = rb[rr[1]:rr[2]].strip() if rr else ''
    rcost = float(re.search(r'\n\t\tcost\s*=\s*([\d.]+)', rb).group(1))
    rpre = re.findall(r'\n\t\t(prerequisite\s*=\s*\{[^}]*\})', rb)
    rx = int(re.search(r'\n\t\tx\s*=\s*(-?\d+)', rb).group(1)); ry = int(re.search(r'\n\t\ty\s*=\s*(-?\d+)', rb).group(1))
    s = s[:a] + s[b:]
    a, b = span(s, k); kb = s[a:b]
    kr = inner(kb, 'completion_reward')
    if kr: kb = kb[:kr[2]].rstrip() + '\n\t\t\t# 통합: %s\n\t\t\t' % r + rew + '\n\t\t' + kb[kr[2]:]
    else:
        mm = re.search(r'\n\t\}\s*$', kb); kb = kb[:mm.start()] + '\n\t\tcompletion_reward = {\n\t\t\t# 통합: %s\n\t\t\t%s\n\t\t}' % (r, rew) + kb[mm.start():]
    m = re.search(r'(\n\t\tcost\s*=\s*)([\d.]+)', kb); kb = kb[:m.start()] + m.group(1) + ('%g' % (float(m.group(2)) + rcost)) + kb[m.end():]
    c = chain_of.get(r)
    below = c and k in c and c.index(k) > c.index(r)
    if below:
        kb = re.sub(r'\n\t\tprerequisite\s*=\s*\{[^}]*\bfocus\s*=\s*' + re.escape(r) + r'\b[^}]*\}', lambda _: '\n\t\t' + '\n\t\t'.join(rpre), kb)
    s = s[:a] + kb + s[b:]
    if below:
        # R 바로 아래 자식들도 R의 부모를 보게
        for x in ch[r]:
            if x == k: continue
        s = re.sub(r'(prerequisite\s*=\s*\{[^}]*\bfocus\s*=\s*)' + re.escape(r) + r'\b(?!_)', lambda mm: mm.group(1) + re.findall(r'focus\s*=\s*(\S+)', rpre[0])[0], s)
    else:
        s = re.sub(r'\bfocus\s*=\s*' + re.escape(r) + r'\b(?!_)', 'focus = ' + k, s)
    if c and not NOSHIFT:
        for x in c[c.index(r) + 1:]:
            if x in M and x != k: continue
            try: xa, xb = span(s, x)
            except Exception: continue
            xbk = re.sub(r'(\n\t\ty\s*=\s*)(-?\d+)', lambda mm: mm.group(1) + str(int(mm.group(2)) - 1), s[xa:xb], count=1)
            s = s[:xa] + xbk + s[xb:]
# 중복 선행 정리
def dd(m):
    seen = []
    for x in re.findall(r'focus\s*=\s*(\S+)', m.group(2)):
        if x not in seen: seen.append(x)
    return m.group(1) + ' '.join('focus = ' + x for x in seen) + ' }'
s = re.sub(r'(prerequisite\s*=\s*\{\s*)((?:focus\s*=\s*\S+\s*)+)\}', dd, s)
if not NOSHIFT:
    ys = sorted(set(int(y) for y in re.findall(r'\n\t\ty\s*=\s*(-?\d+)', s)))
    empty = [y for y in range(min(ys), max(ys) + 1) if y not in ys]
    s = re.sub(r'(\n\t\ty\s*=\s*)(-?\d+)', lambda m: m.group(1) + str(int(m.group(2)) - sum(1 for e in empty if e < int(m.group(2)))), s)
open(p, 'w', encoding='utf-8').write(s)
n = 0
for f in glob.glob(R + 'common/**/*.txt', recursive=True) + glob.glob(R + 'events/*.txt') + glob.glob(R + 'interface/*.gui'):
    if f == p: continue
    t = open(f, encoding='utf-8', errors='replace').read(); t2 = t
    for r, k in M.items(): t2 = re.sub(re.escape(r) + r'\b(?!_)', k, t2)
    if t2 != t:
        bom = open(f, 'rb').read().startswith(b'\xef\xbb\xbf')
        open(f, 'w', encoding='utf-8-sig' if bom else 'utf-8').write(t2.lstrip('﻿')); n += 1
print('바깥 파일', n)
