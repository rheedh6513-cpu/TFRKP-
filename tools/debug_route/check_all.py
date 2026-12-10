# -*- coding: utf-8 -*-
# [안내] 홍 개입 전체(홍준표 퇴임, 조원진, 김진태, 김문수, 우원식, 삼김) 정적 점검.
#  1) 보이는 사건이 어디선가 불리는가  2) 선택지가 모두 조건부라 막힐 수 있는가
#  3) 조건에 쓰인 깃발이 어디선가 세워지는가  4) 중점의 선행 중점이 있는가
import os, re, sys, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rd(p):
    return open(p, encoding='utf-8-sig', errors='replace').read()
def block(t, i):
    i = t.index('{', i); d = 0
    for j in range(i, len(t)):
        c = t[j]; d += (c == '{') - (c == '}')
        if d == 0: return t[i + 1:j], j
    return t[i + 1:], len(t)
def strip_comments(t):
    return re.sub(r'#[^\n]*', '', t)
ALL = {}
for p in glob.glob(R + 'events/*.txt') + glob.glob(R + 'common/**/*.txt', recursive=True) + glob.glob(R + 'interface/*.gui'):
    ALL[p] = strip_comments(rd(p))
BIG = '\n'.join(ALL.values())
RANGES = [(7160, 7310), (7200, 7260), (7340, 7360), (7660, 7740)]
TREES = ['TFRKPHN_cho_focus.txt', 'TFRKPHN_woo_focus.txt', 'TFRKPHN_woo_init_focus.txt', 'TFRKPHN_hong_focus.txt', 'TFRKPHN_kbg_focus.txt', 'TFRKPHN_kdy_focus.txt', 'TFRKPHN_kms_focus.txt']
def inr(n): return any(a <= n <= b for a, b in RANGES)
evs = {}
for p, t in ALL.items():
    if '/events/' not in p: continue
    for m in re.finditer(r'\n(country_event|news_event)\s*=\s*\{', t):
        body, _ = block(t, m.start() + 1)
        mi = re.search(r'\bid\s*=\s*tfrkphn\.(\d+)\b', body)
        if not mi: continue
        n = int(mi.group(1))
        if inr(n) and 'title' in body: evs[n] = (p, body)
probs = []
fired = set(int(x) for x in re.findall(r'(?:country_event|news_event)\s*=\s*\{[^{}]*?\bid\s*=\s*tfrkphn\.(\d+)', BIG))
fired |= set(int(x) for x in re.findall(r'(?:country_event|news_event)\s*=\s*tfrkphn\.(\d+)', BIG))
for n, (p, b) in sorted(evs.items()):
    top = re.sub(r'option\s*=\s*\{.*', '', b, flags=re.S)
    trig = ('is_triggered_only = yes' not in top) and ('trigger =' in top or 'mean_time_to_happen' in top)
    if n not in fired and not trig and not re.search(r'\bhidden\s*=\s*yes', top):
        probs.append(f'안 불림 tfrkphn.{n} ({os.path.basename(p)})')
    if re.search(r'\bhidden\s*=\s*yes', top): continue
    opts = []
    k = 0
    while True:
        m = re.search(r'\boption\s*=\s*\{', b[k:])
        if not m: break
        ob, e = block(b, k + m.start()); opts.append(ob); k = e + 1
    if not opts: probs.append(f'선택지 없음 tfrkphn.{n}'); continue
    tr = [re.sub(r'\s+', ' ', (re.search(r'trigger\s*=\s*\{(.*?)\}\s*\n', o, re.S) or [None, ''])[1]).strip() for o in opts]
    cover = any(('NOT = { ' + x) in y or ('NOT = { ' + x + ' }') == y for x in tr for y in tr if x) or any(x.startswith('NOT = {') and x.count('NOT') >= 2 for x in tr)
    if all(re.search(r'^\s*trigger\s*=\s*\{', o, re.M) for o in opts) and not cover:
        probs.append(f'선택지가 모두 조건부 tfrkphn.{n} ({len(opts)}개, 다 막히면 멈춤)')
# 깃발
setf = set(re.findall(r'set_country_flag\s*=\s*\{?\s*(?:flag\s*=\s*)?([A-Za-z0-9_@\[\]\.]+)', BIG))
setg = set(re.findall(r'set_global_flag\s*=\s*\{?\s*(?:flag\s*=\s*)?([A-Za-z0-9_]+)', BIG))
used = set()
scan = [ALL[R + 'common/national_focus/' + t] for t in TREES if R + 'common/national_focus/' + t in ALL] + [b for _, b in evs.values()]
for t in scan:
    used |= set(re.findall(r'has_country_flag\s*=\s*\{?\s*(?:flag\s*=\s*)?([A-Za-z0-9_]+)', t))
for f in sorted(used):
    if f not in setf and not f.startswith('TFRKPHN_dbg'):
        probs.append(f'세운 곳 없는 깃발 {f}')
# 중점
fids = set()
for t in TREES:
    p = R + 'common/national_focus/' + t
    if p not in ALL: continue
    T = ALL[p]; ids = re.findall(r'\n\s*id\s*=\s*(TFRKPHN_\w+)', T); fids |= set(ids)
    for m in re.finditer(r'prerequisite\s*=\s*\{([^}]*)\}', T):
        for q in re.findall(r'focus\s*=\s*(\w+)', m.group(1)):
            if q not in ids and q not in fids:
                probs.append(f'없는 선행 중점 {q} ({t})')
print(len(evs), '사건 점검')
for x in probs: print(' -', x)
print('문제', len(probs))
