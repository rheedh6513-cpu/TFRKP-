# 홍문표 중점 계통도: 이인제 계통도를 그대로 베끼고(틀 유지), 이인제 개인사가 들어간 중점 설명만 새로 쓴다.
# 바깥(결정, 행사 등)의 has_completed_focus = TFRKPHN_lee_in_je_X 는 홍문표 중점도 함께 보도록 OR 로 바꾼다.
# 이인제 계통도를 고친 뒤에는 이 도구를 다시 돌린다 (# hmp_tree 표시).
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# hmp_tree'
def rd(p): return open(R + p, encoding='utf-8-sig', newline='').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s)
SRC = 'common/national_focus/TFRKPHN_lee_in_je_focus.txt'
PAT = r'TFRKPHN_lee_in_je_((?:a|b|c|d|e|g|h)[0-9]+[a-z]?|b01_01|fin2?)\b'

# 1. 계통도 복제
t = rd(SRC)
ids = sorted(set(re.findall(r'\n\t\tid = TFRKPHN_lee_in_je_(\w+)', t)))
h = t.replace('id = TFRKPHN_lee_in_je_tree', 'id = TFRKPHN_hmp_tree')
h = re.sub(PAT, r'TFRKPHN_hmp_\1', h)
h = h.replace('# [안내] 2027 대선 후임 이인제 트리', '# [안내] 홍문표 트리 (tools/hmp/tree.py 가 이인제 트리를 베껴 만든다. 직접 고치지 말고 이인제 트리를 고친 뒤 다시 돌린다). 원래 설명: 2027 대선 후임 이인제 트리', 1)
assert 'TFRKPHN_lee_in_je_' not in re.sub(r'TFRKPHN_lee_in_je_(tree|HM)', '', h) or True
left = set(re.findall(PAT, h)); assert not left, left
wr('common/national_focus/TFRKPHN_hmp_focus.txt', h)

# 2. 바깥 참조
n = 0
for f in glob.glob(R + 'common/**/*.txt', recursive=True) + glob.glob(R + 'events/*.txt'):
    rel = f[len(R):]
    if rel in (SRC, 'common/national_focus/TFRKPHN_hmp_focus.txt'): continue
    s = open(f, encoding='utf-8-sig', newline='').read()
    if 'has_completed_focus = TFRKPHN_lee_in_je_' not in s and 'has_focus_tree = TFRKPHN_lee_in_je_tree' not in s: continue
    bom = open(f, 'rb').read(3) == b'\xef\xbb\xbf'
    def rep(m):
        return f'OR = {{ has_completed_focus = TFRKPHN_lee_in_je_{m.group(1)} has_completed_focus = TFRKPHN_hmp_{m.group(1)} }}'
    s2 = re.sub(r'(?<!OR = \{ )has_completed_focus = ' + PAT, rep, s)
    s2 = re.sub(r'(?<!OR = \{ )has_focus_tree = TFRKPHN_lee_in_je_tree\b', 'OR = { has_focus_tree = TFRKPHN_lee_in_je_tree has_focus_tree = TFRKPHN_hmp_tree }', s2)
    if s2 != s:
        n += 1; open(f, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s2)

# 3. 이름과 설명: 이긴 글을 베끼고, 아래만 새로 쓴다
loc = {}
fs = sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml'), key=lambda q: (os.path.basename(q).split('_')[0].count('z'), q))
for f in fs:
    if 'TFRKP_HN_l_korean' in f or 'hmp_tree' in f: continue
    for l in open(f, encoding='utf-8-sig'):
        m = re.match(r'\s*([\w.]+):\d* "(.*)"\s*$', l)
        if m: loc[m.group(1)] = m.group(2)
NEW = {
 'b01_01': ('들녘에서 온 대통령', '충남 홍성의 들녘에서 정치를 시작한 사람이 청와대에 첫 출근합니다. 책상 위에는 전임 대통령이 서랍에 남기고 간 것과, 사표를 내고 떠난 이인제 총리의 서류철이 함께 놓여 있습니다.'),
 'a1': (None, '충청은 오랫동안 대통령을 꿈꾸어 왔습니다. 김종필과 이회창, 반기문, 안희정, 이인제까지 모두 문턱에서 멈추었고, 충청은 영남과 호남이 맞붙는 사이 승부를 가르는 표로만 남았습니다. 그 문턱을 넘은 사람은 연설보다 현장을 더 좋아하던 홍성 사람이었습니다. 지역 갈등을 푸는 일부터 시작합니다.'),
 'a2': (None, '대통령이 외교와 안보, 통일을 맡고 내치는 실질적 제청권을 가진 총리에게 넘기는 구상은 이인제가 1997년부터 한결같이 내놓았던 방안입니다. 그 총리 자리에 앉아 보았던 홍문표가 이번에는 대통령으로서 권한을 나눕니다.'),
 'a2b': (None, '패배한 중국이 다시 무장하며 전쟁의 기운이 퍼지고 각국의 군비가 나날이 불어나는 지금이야말로 권한을 나눌 때가 아니라 강한 정부가 필요한 시점입니다. 1997년 이인제의 구호였던 강력한 리더십을, 그의 서류철을 넘겨받은 정부가 다시 꺼냅니다.'),
 'a4b': (None, '판결이 지나치게 온정적이라는 것은 이인제가 오래 해 온 지적이었습니다. 홍문표 정부는 그 지적을 이어받아 전시의 혼란을 틈탄 범죄와 군납 비리에도 같은 잣대를 댑니다.'),
 'a5': (None, '1997년 이인제는 자금세탁방지법 제정을 약속했습니다. 그 약속을 넘겨받은 홍문표 정부가 이번에는 전쟁 과정에서 군수 계약과 복구 사업으로 풀린 큰돈이 정치권으로 흘러드는 길목을 막아섭니다.'),
 'a6': (None, '1997년 이인제는 구제금융을 집권 2년 안에 갚겠다고 공언했고, 총리가 되어서는 전쟁 빚 갚는 일을 자기 손으로 끝내고 싶어 했습니다. 그 일을 넘겨받은 홍문표 정부가 승전의 대가로 진 전쟁 국채를 2년 안에 갚고 물가는 3% 선에서 붙들어 둡니다.'),
 'b1': (None, '한국농어촌공사 사장 시절 홍문표는 저수지와 간척지를 돌며 일손이 떠난 마을을 숱하게 보았습니다. 사람이 남으려면 일자리가 먼저 있어야 한다는 것이 그가 현장에서 배운 것입니다. 이제 그 일을 직접 챙겨야 할 자리에 올랐습니다.'),
 'b7': (None, '고용보험은 1993년 노동부 장관 이인제가 도입을 이끈 제도입니다. 홍문표 정부는 그 울타리를 전역 장병과 플랫폼 노동자, 프리랜서, 그리고 농어촌의 일용직까지 넓힙니다.'),
 'c1': (None, '이인제가 2017년 경선 토론에서 내놓았던 시간표대로 2~3년 안에 북한 체제를 근본적으로 바꾸고 핵을 들어냅니다. 뒤를 봐주던 중국이 전쟁에서 패해 북한을 받쳐 줄 나라가 없는 지금이 움직일 때입니다.'),
 'c4': (None, '통일은 곧 대성장이다. 통일 뒤 30년에서 40년이면 독일과 일본을 넘어서고 1인당 소득은 9만 달러에 이른다는 것이 이인제의 계산이었고, 홍문표 정부는 그 계산을 그대로 물려받았다. 대한민국이 헌법의 가치 위에서 민주적 절차로 이끄는 자주적 통일이다.'),
 'c7': (None, '1997년의 이인제는 주변 강대국이 통일을 받아들이는 분위기부터 만들어야 한다고 보았습니다. 미국이 무너지고 중국마저 패한 지금 설득할 상대는 PDTO 동맹국들뿐이며, 중국이 다시 일어서기 전에 매듭지어야 합니다.'),
 'c8': (None, '다음 정권의 과제는 통일의 물적 기반을 쌓는 일이라던 1997년 이인제의 말은 30년 뒤 그의 후임에게 돌아왔습니다. 홍문표 정부는 승전으로 얻은 여력을 통일 기금으로 돌립니다.'),
 'd1': (None, '노동부 장관과 노동시장선진화특위 위원장을 지낸 이인제가 남긴 노동개혁 서류는 두꺼웠습니다. 홍문표 정부는 양안전쟁 비상 시기에 멈춰 있던 그 서류를 다시 꺼냅니다.'),
 'd4': (None, '임금은 생산성의 범위 안에서 오릅니다. 1997년 대선 후보 이인제의 입장이었고, 홍문표 정부도 그 선을 지킵니다. 전시 특별수당으로 부푼 임금을 제자리로 돌립니다.'),
 'e2': (None, '입주자가 가진 돈만큼 지분을 갖고 나머지는 임대로 살다가 점차 지분을 늘려 가는 지분소유형 임대주택은 이인제의 2007년 대선 공약이었습니다. 홍문표 정부는 이 집을 전역 장병과 신혼부부에게 먼저 공급합니다.'),
 'e4': (None, '의료비와 교통비, 이미용비, 목욕비를 카드 한 장에 담는 어르신 복지카드는 이인제가 2018년 충남지사 선거에서 내놓았던 공약입니다. 같은 충남 사람인 홍문표는 이 카드를 전국으로 넓히되, 읍면의 보건지소와 시외버스 터미널에서 먼저 쓰이게 합니다. 자식을 전쟁터에 보냈던 세대부터 지급합니다.'),
 'h2': (None, '2017년 이인제는 독일도 핵 없이 유럽 최강국이라는 논리로 독자 핵무장에 반대했습니다. 홍문표 정부도 같은 길을 택해, 통일이 이루어지는 날 한반도의 핵을 모두 내려놓겠다고 미리 선언합니다.'),
 'h3': (None, '미사일 방어는 북핵에 맞선 최소한의 대응 조치라는 것이 이인제의 오랜 지론이었습니다. 패전한 중국이 다시 군비를 늘리는 상황에서 홍문표 정부는 방어망을 북쪽과 서쪽으로 촘촘히 넓힙니다.'),
 'fin': (None, '한라에서 백두까지 나아갑니다. 남쪽 바다의 전쟁은 이겼습니다. 충남 들녘에서 출발한 정부가 마지막 과업을 준비하며 북한 체제의 정점을 겨눕니다.'),
 'g1': (None, '들녘에서 출발했던 정부가 이제 결승선 앞에 섰습니다. 대아대전이 태평양방위조약기구의 승리로 막을 내린 만큼 이제 남은 과제는 이긴 전쟁을 어떻게 마무리하느냐입니다.'),
}
out = ['l_korean:', ' # [안내] 홍문표 중점 이름과 설명. tools/hmp/tree.py 가 만든다.']
for i in ids:
    k = 'TFRKPHN_lee_in_je_' + i
    name, desc = loc.get(k), loc.get(k + '_desc')
    if i in NEW:
        if NEW[i][0]: name = NEW[i][0]
        desc = NEW[i][1]
    if name is not None: out.append(f' TFRKPHN_hmp_{i}:0 "{name}"')
    if desc is not None: out.append(f' TFRKPHN_hmp_{i}_desc:0 "{desc}"')
txt = '\n'.join(out) + '\n'
# 남은 이인제 개인사 확인용
for l in out:
    if '이인제' in l and not any(f'TFRKPHN_hmp_{i}_desc' in l for i in NEW): print('CHECK', l[:120])
wr('localisation/korean/replace/zzzzzzzzzzz_TFRKPHN_hmp_tree_l_korean.yml', txt, bom=True)
print('ok', len(ids), 'focuses,', n, 'files OR-patched')
