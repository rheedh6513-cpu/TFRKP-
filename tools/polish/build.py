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

# 2. 해라체 바꾸기는 하지 않는다 (2026-12-10 20시 44분 사용자 "원본 비교해서 합니다인건 합니다로해").
#    원래 합니다체인 본문(conv_keys)은 그대로 두고, 거기에 덧붙이는 글과 끝 고치기를 합니다체로 바꿔 넣는다.
conv_keys = set(select(D, SRC, FIRST, HF))
_QP = re.compile(r'(\\"(?:[^\\]|\\(?!"))*?\\")')
def ham(t):
    parts = _QP.split(t)
    for i in range(0, len(parts), 2):
        def f(m):
            c = m.group(1)
            if 0xAC00 <= ord(c) <= 0xD7A3 and (ord(c) - 0xAC00) % 28 == 20:
                return c + '습니다' + m.group(2)
            return m.group(0)
        parts[i] = re.sub(r'(.)다([.?!])', f, parts[i])
    return ''.join(parts)
# 3. 덧붙이기
for n, a in ADD.items():
    k = 'tfrkphn.%s.d' % n
    if k not in D: print('없는 키', k); continue
    if protected(k, D, SRC, HF): print('사람이 쓴 글이라 건너뜀', k); continue
    v = NEW.get(k, D[k])
    H = ham if k in conv_keys else (lambda t: t)
    if isinstance(a, tuple):
        if a[0] not in v: print('자리 못 찾음', k); continue
        v = v.replace(a[0], H(a[1]), 1)
    else:
        v = v.rstrip() + '\\n\\n' + H(a)
    if n in ADD2: v = v.rstrip() + ' ' + H(ADD2[n])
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

# 4. 대통령을 이름으로 (사용자 2026-12-10 19시 1분 "전부 고쳐", 본편 분석: 이 모드는 "대통령은"이 본편의 다섯 배)
#  - 사건 안에 지금 대통령의 이름(X 대통령, 앞에 '전' 없음)이 하나뿐이면 문장 첫머리 '대통령은/이/의/도/에게'를
#    두 번에 한 번 이름으로 바꾼다.
#  - 이름이 없으면 첫 번째 '대통령은' 앞에 [KOR.GetLeader] 를 붙여 게임 속 지도자 이름이 나오게 한다.
PRES = '홍준표 이인제 오세훈 조원진 우원식 김부겸 김동연 김무성 임종석 홍남기 권영세 심상정 안철수 이낙연 김진태 김문수 이정현 이재명 황교안 정진석'.split()
def has_batchim(w):
    c = ord(w[-1]) - 0xAC00
    return 0 <= c < 11172 and c % 28 != 0
def josa(name, p):
    b = has_batchim(name)
    return name + {'은': '은' if b else '는', '이': '이' if b else '가', '의': '의', '도': '도', '에게': '에게'}[p]
SPAT = re.compile(r'(^|(?<=[.!?] )|(?<=\\n))대통령(은|이|의|도|에게) ')
pres_log = collections.Counter()
for k in list(D):
    if not re.match(r'^tfrkphn\.\d+\.d$', k) or protected(k, D, SRC, HF): continue
    v = NEW.get(k, D[k])
    if 'GetLeader]' in v: continue
    nar = re.sub(r'\\"(.*?)\\"', '', v)
    names = set()
    for m in re.finditer(r'(' + '|'.join(PRES) + r') 대통령', nar):
        pre = nar[max(0, m.start() - 3):m.start()]
        if not pre.endswith(('전 ', '직 ')): names.add(m.group(1))
    parts = re.split(r'(\\"(?:[^\\]|\\(?!"))*?\\")', v)
    cnt = [0]
    if len(names) == 1:
        nm = names.pop()
        def f(m):
            cnt[0] += 1
            if cnt[0] % 2 == 0:
                pres_log['이름'] += 1
                return m.group(1) + josa(nm, m.group(2)) + ' '
            return m.group(0)
    elif not names:
        n_ = int(k.split('.')[1])
        # 내각제와 총리 순번 시기(지도자가 총리로 바뀜), 탄핵, 사망, 권한대행 사건은 이름을 넣지 않는다
        if 7040 <= n_ <= 7165 or 7190 <= n_ <= 7191 or any(w in nar for w in ('권한대행', '파면', '서거', '국가장', '사망', '탄핵', '총리 순번', '공관 열쇠')):
            continue
        def f(m):
            cnt[0] += 1
            if cnt[0] == 1:
                pres_log['GetLeader'] += 1
                return m.group(1) + '[KOR.GetLeader] 대통령' + m.group(2) + ' '
            return m.group(0)
    else:
        continue
    for i in range(0, len(parts), 2):
        parts[i] = SPAT.sub(f, parts[i])
    nv = ''.join(parts)
    if nv != v: NEW[k] = nv

# 5. 물건, 이름 없는 사람으로 닫던 끝 고치기
from fix_tail import FIX
for n, (old, new) in FIX.items():
    k = 'tfrkphn.%s.d' % n
    if protected(k, D, SRC, HF): print('사람이 쓴 글이라 건너뜀', k); continue
    v = NEW.get(k, D[k])
    if k in conv_keys: old, new = ham(old), ham(new)
    if old not in v: print('끝 고치기: 자리 못 찾음', k); continue
    NEW[k] = v.replace(old, new, 1)

# 6. 합니다체가 어울리는 글 (2026-12-10 20시 48분 사용자 "합니다 가 어울리는건 바꿔")
#  가: 처음 쓸 때 합니다체였다가 나중에 해라체로 바뀐 글 (git 기록 비교): 473 475 7548 7551
#  나: 같은 묶음의 다른 편이 합니다체인 글: 521 523 (522), 6746 (6741~6745 지사 사퇴 뉴스), 6886 (6887 6888)
#  다: 사용자가 합니다체로 준 채무 제로 글을 바탕으로 한 것: 533 534
#  라: 엔딩은 합니다체 규칙 (2026-12-01): 김진태, 김문수 엔딩 7678~7693, 모래시계 마무리 528
#  마: 실제 사실을 설명하는 해설, 뉴스형 보고 (7334 7335 정조대왕급, 충남급과 같은 결): 6718 6738 6890 6900 6929 6728 6729 6730 6790 6791 6792 6889 6891 6892
from hamnida import conv as to_ham
HAM_N = [473, 475, 7548, 7551, 521, 523, 6746, 6886, 533, 534,
         7678, 7679, 7680, 7681, 7685, 7690, 7691, 7692, 7693, 528,
         6718, 6738, 6890, 6900, 6929, 6728, 6729, 6730, 6790, 6791, 6792, 6889, 6891, 6892]
_E = dict(D); _E.update(NEW)
ham_keys = []
for n in HAM_N:
    for base in ('tfrkphn.%d.d' % n, 'tfrkphn.%d.merged' % n):
        if base not in _E: continue
        cand = [base] + [r for r in re.findall(r'\$([^$\s]+)\$', _E[base]) if r in _E]
        for k in cand:
            if k not in ham_keys: ham_keys.append(k)
ham_done = 0
for k in ham_keys:
    if protected(k, D, SRC, HF): print('사람이 쓴 글이라 합니다체로 바꾸지 않음', k); continue
    v = NEW.get(k, D[k]); nv = to_ham(v)
    if nv != v: NEW[k] = nv; ham_done += 1
print('합니다체로 바꾼 키', ham_done)

# 쓰기
NEW = {k: v for k, v in NEW.items() if v != D.get(k)}
with open(OUT, 'w', encoding='utf-8-sig') as f:
    f.write('l_korean:\n # [안내] tools/polish/build.py 가 만든다. 버릇 표현 줄이기, 짧은 중점 사건에 문단 더하기 (2026-12-10). 지우면 원래 글로 돌아간다.\n')
    for k in sorted(NEW, key=lambda k: (evnum(k), k)):
        f.write(' %s:0 "%s"\n' % (k, NEW[k]))
print('합니다체 그대로 둔 본문', len(conv_keys), '덧붙임', len(ADD), '바뀐 키', len(NEW))
print('버릇 표현 바꾼 수', dict(ticlog))
print('대통령 이름', dict(pres_log))
