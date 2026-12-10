# 글 다듬기 (사용자 2026-12-10 "1,2,3 다 하고 알려줘")
#  1. 버릇 표현: 같은 갈래(처음 만든 글 파일) 안에서 한 번만 남기고 나머지를 바꾸거나 뺀다.
#  2. 합니다체로 쓴 일반 사건 본문을 해라체로 (결말, 뉴스, 공지, 사람이 쓴 글은 그대로).
#  3. 450자에 못 미치던 중점 사건에 문단을 더한다 (add.py).
# 결과: localisation/korean/replace/zzzzzzzzzzzzzzzzzzzz_TFRKPHN_polish_l_korean.yml (20 z, 맨 마지막에 읽힘)
# 다른 빌더로 글을 다시 만들었으면 이 파일도 다시 돌린다: python3 tools/polish/build.py
import re, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from conv_set import select
from haera import conv
from add import ADD, ADD2

D, SRC, FIRST, HF = load()
NEW = {}

# 2. 해라체
conv_keys = select(D, SRC, FIRST, HF)
conv_parts = set()
for k in conv_keys:
    conv_parts.add(k)
    for r in re.findall(r'\$([^$\s]+)\$', D[k]):
        if r in D and not protected(r, D, SRC, HF): conv_parts.add(r)
for k in conv_parts:
    v = conv(D[k])
    v = v.replace('기도 한다', '기도 하다')
    if v != D[k]: NEW[k] = v

# 3. 덧붙이기
for n, a in ADD.items():
    k = 'tfrkphn.%s.d' % n
    if k not in D: print('없는 키', k); continue
    if protected(k, D, SRC, HF): print('사람이 쓴 글이라 건너뜀', k); continue
    v = NEW.get(k, D[k])
    if isinstance(a, tuple):
        if a[0] not in v: print('자리 못 찾음', k); continue
        v = v.replace(a[0], a[1], 1)
    else:
        v = v.rstrip() + '\\n\\n' + a
    if n in ADD2: v = v.rstrip() + ' ' + ADD2[n]
    NEW[k] = v

# 1. 버릇 표현
PROT = re.compile(r'(\\"(?:[^\\]|\\(?!"))*?\\"|§.|\[[^\]]*\]|\$[^$]*\$)')
NUMT = r'(?:한|두|세|네|다섯|여섯|일곱|여덟|아홉|열|열한|열두)\s?시'
def night(m, i, word, alt):
    nxt = m.group(1)
    if nxt.startswith(('에', '에는')):
        return alt[0] + nxt[1:] if nxt.startswith('에') else None
    return None
ROT_NIGHT = ['밤늦게 ', '밤이 깊어서 ', '해가 진 뒤 ']
ROT_EVE = ['저녁에 ', '해 질 무렵 ', '퇴근 시간 무렵 ']
def rule_time(text, base, rot, cnt, first):
    # 그날 밤 -> 그 밤 (같은 갈래의 첫 번째는 그대로). 뜻이 바뀌지 않게 특정한 그 밤을 가리키는 말만 남긴다.
    def f(m):
        cnt[0] += 1
        if cnt[0] == 1 and first: return m.group(0)
        if text[max(0, m.start() - 4):m.start()].endswith('해마다 '): return m.group(0)
        return '그 ' + base
    return re.sub(r'그날 ' + base + r'(?=에|의|은|이|도|부터|까지|만|,| )', f, text)
def rule_sub(text, pat, repl, cnt, first=True):
    def f(m):
        cnt[0] += 1
        if cnt[0] == 1 and first: return m.group(0)
        return repl(m) if callable(repl) else m.expand(repl)
    return re.sub(pat, f, text)
NOD = {'였': '주억거렸', '이': '주억거리', '일': '주억거릴', '인': '주억거린'}
SIMPLE = [
    ('조용히', r'조용히 (?=[가-힣])', ''),
    ('천천히', r'천천히 (?=[가-힣])', ''),
    ('한동안', r'한동안 (?=[가-힣])', ''),
    ('나란히', r'나란히 (?=[가-힣])', ''),
    ('끝내', r'(?<![가-힣])끝내 (?=[가-힣])(?!버|두|놓|주)', ''),
    ('고개끄덕', r'고개를 끄덕(였|이|일|인)', lambda m: '고개를 ' + NOD[m.group(1)]),
    ('아무말1', r'아무 말도 하지 않고', '입을 다문 채'),
    ('아무말2', r'아무 말도 하지 않았', '입을 열지 않았'),
    ('아무말3', r'아무 말도 (?:하지 )?못(?: 했| 하|했|하)', lambda m: '입을 떼지 못' + ('했' if '했' in m.group(0) else '하')),
    ('아무말4', r'아무 말 없이', '말없이'),
    ('아무말5', r'아무 말이 없었', '말이 없었'),
    ('받아적', r'받아 적(었|고)', lambda m: '적어 두' + ('었' if m.group(1) == '었' else '고')),
    ('새벽두시', r'새벽 두 시', None),
]
def evnum(k):
    m = re.match(r'tfrkphn\.(\d+)', k); return int(m.group(1)) if m else 10**9
def apply_tics(text, C):
    parts = PROT.split(text)
    for i in range(0, len(parts), 2):
        p = parts[i]
        p = rule_time(p, '밤', ROT_NIGHT, C['밤'], True)
        for name, pat, rep in SIMPLE:
            if name == '새벽두시':
                alt = ['새벽 한 시', '새벽 세 시']
                p = rule_sub(p, pat, lambda m, c=C[name]: alt[c[0] % 2], C[name])
            else:
                p = rule_sub(p, pat, rep, C[name])
        parts[i] = p
    return ''.join(parts)
# 갈래별로 모은다 (처음 만든 파일 = 그 갈래의 빌더)
route = collections.defaultdict(list)
for k in D:
    if not re.match(r'^tfrkphn\.\d+\.d$', k): continue
    if protected(k, D, SRC, HF): continue
    keys = [k] + [r for r in re.findall(r'\$([^$\s]+)\$', D[k]) if r in D and not protected(r, D, SRC, HF)]
    route[os.path.basename(FIRST[k])].append((evnum(k), keys))
done = set(); ticlog = collections.Counter()
for r, items in route.items():
    C = collections.defaultdict(lambda: [0])
    for _, keys in sorted(items):
        for k in keys:
            if k in done: continue
            done.add(k)
            v0 = NEW.get(k, D[k])
            v = apply_tics(v0, C)
            if v != v0:
                NEW[k] = v
    for n, c in C.items(): ticlog[n] += max(0, c[0] - 1)

# 쓰기
NEW = {k: v for k, v in NEW.items() if v != D.get(k)}
with open(OUT, 'w', encoding='utf-8-sig') as f:
    f.write('l_korean:\n # [안내] tools/polish/build.py 가 만든다. 버릇 표현 줄이기, 합니다체 사건 본문을 해라체로, 짧은 중점 사건에 문단 더하기 (2026-12-10). 지우면 원래 글로 돌아간다.\n')
    for k in sorted(NEW, key=lambda k: (evnum(k), k)):
        f.write(' %s:0 "%s"\n' % (k, NEW[k]))
print('해라체로 바꾼 본문', len(conv_keys), '덧붙임', len(ADD), '바뀐 키', len(NEW))
print('버릇 표현 바꾼 수', dict(ticlog))
