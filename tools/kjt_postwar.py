# 김진태 엔딩은 대아대전 승리 뒤에만 열린다 (gaw_gate.py). 그래서 엔딩 글에 전쟁이 끝났다는 것을 넣는다
# (2026-12-04 사용자 "김진태 엔딩 대아대전 끝난뒤니 내용도"). 지금 게임에 나오는 글(가장 위 층)을 읽어 고친 뒤
# z 열한 개 파일로 덮는다. 원래 글은 그대로 두고 앞에 한 문단을 얹거나 문장 몇 개만 바꾼다.
# 글을 고쳐 다른 층에 다시 쓰면 이것도 다시 돌린다.
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
OUT = 'localisation/korean/replace/zzzzzzzzzzz_TFRKPHN_kjt_postwar_l_korean.yml'
def zkey(f):
    b = os.path.basename(f); return (b.count('z') if '/replace/' in f else -1, b)
def current(key):
    best = None
    for f in glob.glob(R + 'localisation/korean/**/*.yml', recursive=True):
        if 'TFRKP_HN_l_korean' in f or f.endswith(os.path.basename(OUT)): continue
        m = re.search(r'^ ' + re.escape(key) + r':\d* "(.*)"', open(f, encoding='utf-8-sig').read(), re.M)
        if m and (best is None or zkey(f) > zkey(best[0])): best = (f, m.group(1))
    return best[1]
N = '\\n\\n'
# (키, 앞에 얹을 문단, [(바꿀 문장, 새 문장)])
EDIT = [
    ('tfrkphn.7255.d', '대아대전이 끝나고 맞는 첫 겨울이었습니다. 승전 행진은 가을에 끝났고, 전선에서 돌아온 병사들은 저마다 일터로 흩어졌습니다.', []),
    ('tfrkphn.7258.d', '', [('그해 가을, 도쿄에서', '종전 이듬해 가을, 도쿄에서'),
                          ('조약기구에서 탈퇴한다고 발표했고', '함께 싸워 이긴 조약기구에서 탈퇴한다고 발표했고')]),
    ('tfrkphn.7276.d', '', [('그 시절에 나라는 지는 나라였고, 지금은 다시 이기는 나라처럼 보였기 때문에', '그 시절에 나라는 지는 나라였고, 지금은 대아대전을 이긴 나라였기 때문에')]),
    ('tfrkphn.7277.d', '대아대전의 승전 행진이 광화문을 지난 지 넉 달 만이었습니다. 이긴 전쟁은 정권에 시간을 벌어 주었지만, 전장에서 돌아온 젊은이들은 개표 화면의 140이라는 숫자를 잊지 않았습니다.', []),
    ('tfrkphn.7280.d', '', [('해군 군복 상의를 입은 청년 하나가', '대아대전에서 돌아온 지 반년 된, 해군 군복 상의를 입은 청년 하나가')]),
    ('tfrkphn.7281.d', '', [('패전 때 아들을 잃은 그는 그 전쟁을 끝까지 했어야 했다고 지금도 믿는다고 했습니다.', '양안전쟁 패전 때 아들을 잃은 그는 이번 전쟁을 이겨 낸 대통령을 버릴 수 없다고 했습니다.')]),
    ('tfrkphn.7182.d', '', [('사십 분을 걸어 사저로 향했습니다.', '사십 분을 걸어 사저로 향했습니다. 전쟁을 이기고 물러나는 대통령은 그가 처음이었습니다.')]),
    # 김문수 엔딩도 같이 (2026-12-04 사용자 "그렇게해")
    ('tfrkphn.7292.d', '대아대전이 끝나고 여섯 해가 지났다. 승전 기념일마다 공단 도시의 거리에서는 돌아온 장병들의 행진이 열렸고, 여당은 선거 포스터에 참전 훈장을 단 노동자 출신 후보들을 앞세웠다.', []),
    ('tfrkphn.7293.d', '', [('한국에 보낼 공동 개발 기금의 절반을', '대아대전 승전국에 나눠 주기로 한 전후 복구 기금 가운데 한국 몫의 절반을')]),
    ('tfrkphn.7298.d', '', [('김문수 정부는 네 번의 총선과', '대아대전을 이긴 뒤 김문수 정부는 네 번의 총선과')]),
    ('tfrkphn.7299.d', '대아대전 때 찍은 전시 국채의 만기가 몰려오자 정부는 돈을 더 찍어 갚았다. 승전의 청구서는 몇 해 늦게, 장바구니로 날아왔다.', []),
    ('tfrkphn.7302.d', '', [('쿠데타의 밤에 다리로 달려갔던 전역병 단체 하나가', '쿠데타의 밤에 다리로 달려갔던, 대아대전 참전 전역병들의 단체 하나가')]),
    ('tfrkphn.7305.d', '', [('김문수 대통령이 오늘 청와대를 나와', '대아대전을 이긴 나라의 대통령 김문수가 오늘 청와대를 나와')]),
]
L = ['l_korean:', ' # [안내] 김진태, 김문수 엔딩: 대아대전이 끝난 뒤의 이야기로 (2026-12-04). tools/kjt_postwar.py 가 만든다.']
for key, head, subs in EDIT:
    v = current(key)
    for a, b in subs:
        assert v.count(a) == 1, (key, a); v = v.replace(a, b)
    if head: v = head + N + v
    L.append(f' {key}:0 "{v}"')
open(R + OUT, 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print('ok', len(EDIT))
