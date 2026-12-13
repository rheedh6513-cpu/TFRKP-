# 조원진은 대선까지 대통령 (2026-12-03 21시 51분, 사용자: "1년 남기고 물러난다보다 셋이서 같이 떡국 먹으며 국무총리 선택하는 내용으로,
# 이후 대통령 선거 전까지 본편 군사 중점 찍음". 고른 것: 조원진이 대선까지 대통령, 군사 중점은 그 사이 열어 두기만).
# - 7172 「새해 첫 떡국」: 조원진, 김진태, 김문수가 관저에서 떡국을 먹으며 총리(다음 여당 후보)를 고른다.
# - 국방개혁 가지(본편 군사 중점)는 19번(총리를 바꾼다) 뒤에 열린다. 원래는 20번 뒤.
# - 20번 「마지막 해」: 조원진은 다시 나서지 않는다고 밝힌다 (7173 김진태 / 7284 김문수). 지도자는 바뀌지 않는다.
# - 지도자는 대통령 선거에서 바뀐다: 김진태 21번 「대통령 선거」 -> 7174, 김문수 k21 「압승」 -> 7285.
# 한 번만 고친다 (# cho_succ 표시). 글 덮어쓰기는 replace/zzzzzzzzzz_TFRKPHN_succ_l_korean.yml.
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# cho_succ'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def block(s, eid):
    i = s.index(f'id = tfrkphn.{eid}\n'); i = s.rindex('country_event', 0, i); j = s.index('\n}\n', i) + 2
    return i, j

KJT_LEAD = '''			set_country_flag = TFRKPHN_kjt_pres
			if = { limit = { NOT = { has_character = KOR_TFRKPHN_kim_jin_tae_char } } recruit_character = KOR_TFRKPHN_kim_jin_tae_char }
			KOR_TFRKPHN_kim_jin_tae_char = { promote_character = korean_ilminism }
			country_event = { id = tfrkphn.7169 days = 45 }
'''
KMU_LEAD = '''			set_country_flag = TFRKPHN_kmu_pres
			if = { limit = { NOT = { has_character = KOR_kim_moon_soo_char } } recruit_character = KOR_kim_moon_soo_char }
			KOR_kim_moon_soo_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_kmu_desc ideology = korean_conservative_democracy traits = { TFRKPHN_trait_leader_kmu } } promote_leader = yes } }
'''

def patch_events():
    # 7173 / 7284: 지도자를 바꾸지 않는다. 물려받은 것(7398)과 김진태 사건(7272, 7169)은 선거 사건으로 옮긴다
    for p, eid, lead, tt in (('events/TFRKPHN_cho2_events.txt', '7173', KJT_LEAD, 'TFRKPHN_kjt_acting_tt'), ('events/TFRKPHN_kmu_events.txt', '7284', KMU_LEAD, 'TFRKPHN_kmu_acting_tt')):
        s = rd(p); i, j = block(s, eid); b = s[i:j]
        if MARK in b: continue
        b = re.sub(r'\t\thidden_effect = \{ country_event = \{ id = tfrkphn\.7398 days = 15 \} \}.*\n', '', b)
        b = re.sub(r'\t\thidden_effect = \{ country_event = \{ id = tfrkphn\.7272 days = 10 \} \}.*\n', '', b)
        assert lead in b, eid
        b = b.replace(lead, f'\t\t\tset_country_flag = TFRKPHN_cho_heir_named\t{MARK} 조원진은 대선까지 대통령. 지도자는 선거 사건에서 바뀐다\n')
        s = s[:i] + b + s[j:]; wr(p, s)
    # 7174 / 7285: 선거에서 이기면 지도자가 된다
    for p, eid, lead, tt, extra in (('events/TFRKPHN_cho3_events.txt', '7174', KJT_LEAD, 'TFRKPHN_kjt_elected_tt', '\t\thidden_effect = { country_event = { id = tfrkphn.7272 days = 10 } }\t# 포격 뒤 (motive_build.py, 7173에서 옮김)\n'),
                                    ('events/TFRKPHN_kmu_events.txt', '7285', KMU_LEAD, 'TFRKPHN_kmu_elected_tt', '')):
        s = rd(p); i, j = block(s, eid); b = s[i:j]
        if MARK in b: continue
        a = f'\t\tname = tfrkphn.{eid}.a\n'
        assert b.count(a) == 1
        b = b.replace(a, a + f'\t\tcustom_effect_tooltip = {tt}\t{MARK} 대통령 선거에서 이겨 지도자가 된다\n'
                      + extra
                      + '\t\thidden_effect = {\n' + lead + '\t\t}\n')
        s = s[:i] + b + s[j:]; wr(p, s)

def patch_focus():
    p = 'common/national_focus/TFR_national_focus_KOR.txt'; s = rd(p)
    a = 'AND = { has_focus_tree = TFRKPHN_cho_tree has_completed_focus = TFRKPHN_cho_20 }	# [홍낙] 우리공화당 트리: 조원진의 마지막 중점(20번)을 끝낸 뒤 (cho_army.py)'
    if a in s:
        s = s.replace(a, 'AND = { has_focus_tree = TFRKPHN_cho_tree has_completed_focus = TFRKPHN_cho_19 }	# [홍낙] 우리공화당 트리: 총리를 고른(19번) 뒤, 대선까지 조원진이 찍는다 (cho_succ.py)')
        wr(p, s)
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    if MARK not in s:
        a = '''			add_political_power = 40
			hidden_effect = { country_event = { id = tfrkphn.7172 days = 1 } }
'''
        assert s.count(a) == 1
        s = s.replace(a, a + f'\t\t\tmark_focus_tree_layout_dirty = yes\t{MARK} 국방개혁 가지를 연다\n')
        n = s.count('available = { NOT = { has_completed_focus = TFRKPHN_cho_20 } }')
        s = s.replace('available = { NOT = { has_completed_focus = TFRKPHN_cho_20 } }', 'available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }')
        print('cho_s available', n)
        wr(p, s)
    # 성적표 빌더(cho_legit.py)도 같은 조건과 같은 사건(7174, 7285)을 쓰게
    p = 'tools/cho_legit.py'; s = rd(p)
    s = s.replace('available = { NOT = { has_completed_focus = TFRKPHN_cho_20 } }', 'available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }')
    s = s.replace("(('events/TFRKPHN_cho2_events.txt', '7173'), ('events/TFRKPHN_kmu_events.txt', '7284'))", "(('events/TFRKPHN_cho3_events.txt', '7174'), ('events/TFRKPHN_kmu_events.txt', '7285'))")
    s = s.replace('권한대행이 들어선 지 보름째였다.', '새 대통령이 취임한 지 보름째였다.').replace('보고서는 다음 날 아침 권한대행에게 올라갔다.', '보고서는 다음 날 아침 대통령에게 올라갔다.').replace('권한대행은 첫 장을 오래 읽었고', '대통령은 첫 장을 오래 읽었고')
    wr(p, s)

T = {}
T['tfrkphn.7172.t'] = '새해 첫 떡국'
T['tfrkphn.7172.d'] = """새해 첫날 아침, 청와대 관저 식당에 떡국 세 그릇이 놓였다. 대통령 맞은편에는 김진태 내무부 장관과 김문수 전 경기도지사가 앉았다. 창밖 북악산에는 밤사이 내린 눈이 얇게 덮여 있었다. 비서실은 신년 덕담 자리라고만 적어 두었지만 세 사람 모두 왜 불려 왔는지 알고 있었다.

지난 일 년 반 사이 총리가 세 번 바뀌었다. 홍문종 총리는 폭력 사태의 책임을 지고 물러났고, 오경훈 총리는 지지율이 대통령보다 높아지자 해임됐으며, 윤상현 총리는 탄핵안이 열일곱 표 차로 부결된 다음 날 자리를 잃었다. 네 번째 총리는 대통령의 남은 임기를 함께 지키고, 다음 선거에서 여당의 후보가 될 사람이었다.

김진태는 떡국을 반쯤 먹다가 수저를 내려놓고 내년 예산에서 치안과 검찰 몫을 어떻게 늘릴지 이야기했다. 김문수는 그릇을 다 비운 뒤 구로와 창원의 공장 식당에서도 오늘 같은 떡국이 나왔을 거라며 노동절 점심 이야기를 꺼냈다. 한 사람은 법을 말했고, 한 사람은 표를 말했다.

대통령은 두 사람의 말을 끝까지 듣는 동안 수저로 그릇 속 떡을 천천히 저었다. 그는 다시 출마하지 않기로 마음을 굳힌 뒤였다. 남은 임기 동안에는 군을 다지는 일에 매달릴 생각이었고, 그 뒤의 나라는 이 식탁의 두 사람 가운데 하나에게 넘어갈 것이었다.

식사가 끝나 갈 무렵 비서실장이 들어와 총리 지명 발표문 두 장을 탁자 위에 내려놓았다. 이름 칸만 다른 두 장이었다. 대통령은 식은 떡국 그릇을 옆으로 밀고 펜을 들었다."""
T['TFRKPHN_kjt_route_tt'] = '§Y김진태§!가 총리가 되고, 다음 대통령 선거에서 여당 후보로 나섭니다.'
T['TFRKPHN_kmu_route_tt'] = '§Y김문수§!가 총리가 되고, 다음 대통령 선거에서 여당 후보로 나섭니다. 김진태 대신 §Y김문수 줄기§!가 열립니다.'
T['TFRKPHN_cho_20'] = '마지막 해'
T['TFRKPHN_cho_20_desc'] = '대통령은 다시 나서지 않습니다. 남은 임기 동안 군을 다지고, 총리가 여당 후보로 다음 대통령 선거에 나섭니다.'
T['TFRKPHN_cho_21'] = '대통령 선거'
T['TFRKPHN_cho_21_desc'] = '조원진의 임기가 끝나고 대통령 선거를 치릅니다. 김진태는 밀린 월급과 수당을 모두 갚겠다고 약속합니다.'
T['TFRKPHN_cho_k21_desc'] = '대통령 선거와 총선을 같은 날 치릅니다. 투표함 안에서 혁명을 일으킵니다.'
T['TFRKPHN_kjt_acting_tt'] = '§Y김진태§! 총리가 여당의 대선 후보가 됩니다. 조원진은 대통령 선거까지 대통령으로 남습니다.'
T['TFRKPHN_kmu_acting_tt'] = '§Y김문수§! 총리가 여당의 대선 후보가 됩니다. 조원진은 대통령 선거까지 대통령으로 남습니다.'
T['TFRKPHN_kjt_elected_tt'] = '§Y김진태§!가 대통령이 됩니다.'
T['TFRKPHN_kmu_elected_tt'] = '§Y김문수§!가 대통령이 됩니다.'
T['tfrkphn.7173.d'] = """한 해의 마지막 날 정오, 방송사들이 대통령 담화를 내보냈다. 그날 아침 청와대 접견실에서 장식을 떼지 않은 성탄 나무 옆에 서서 녹화한 영상이었다.

조원진은 다음 대통령 선거에 나서지 않겠다고 밝혔다. 새 헌법이 단임 제한을 풀어 그에게는 다시 나설 길이 열려 있었지만, 그는 그 길을 스스로 거부했다. 대통령이 자리를 놓지 않는 나라는 자신이 지키려던 나라가 아니라고 했다. 단번에 건너갈 수 있다고 믿었던 길이 생각보다 길었고, 믿어 준 이들의 기대를 다 채우지 못했다는 말도 덧붙였다. 남은 임기 동안에는 군을 다지는 일에 힘을 쏟겠다고 했다.

담화가 끝나자 여당은 김진태 총리를 다음 대선 후보로 추대하는 절차에 들어갔다. 김진태는 그날 오후 총리실에서 짧은 회견을 열고 대통령의 뜻을 이어 법이 바로 선 나라를 만들겠다고 말했다. 회견은 칠 분 만에 끝났다.

대통령은 그날 저녁 계룡대로 내려가 국방부 장관과 합참의장을 만났다. 남은 임기에 끝낼 국방 개혁 과제 목록이 탁자에 놓였고, 대통령은 그 목록 맨 위에 서명했다.

야당은 담화를 믿지 않았다. 불출마는 후계자를 세우기 위한 순서일 뿐이라는 논평이 나왔고, 한 야당 의원은 사람만 바뀌고 체제는 그대로라고 말했다. 그 주 토요일 광화문 집회의 연단에서는 대통령의 이름 대신 총리의 이름이 처음으로 불렸다.

자정 무렵 김진태는 전방 부대 식당에서 병사들과 떡국을 먹었다. 새해 첫 뉴스로 그 장면이 나가는 동안 국민 대부분은 다음 대통령이 될지도 모르는 사람의 목소리를 그제야 처음 들었다."""
T['tfrkphn.7173.a'] = '다음은 선거가 정한다.'
T['tfrkphn.7284.t'] = '구로의 자정'
T['tfrkphn.7284.d'] = """한 해의 마지막 날 정오, 방송사들이 대통령 담화를 내보냈다. 조원진은 다음 대통령 선거에 나서지 않겠다고 밝혔다. 새 헌법이 단임 제한을 풀어 다시 나설 길이 열려 있었지만 그는 그 길을 스스로 거부했다. 남은 임기 동안에는 군을 다지는 일에 매달리겠다고 했다. 담화는 십 분 만에 끝났다.

여당은 그날 오후 김문수 총리를 다음 대선 후보로 추대했다. 젊은 날 노동 운동을 하다 감옥에 갔고, 보수 정당으로 옮겨 경기도지사를 두 번 지낸 사람이었다. 운동권 시절 동료들이 배신자라고 불러도 그는 한 번도 대꾸한 적이 없었다.

후보로 추대된 뒤 그가 자정에 찾아간 곳은 구로의 한 공장이었다. 스무 살 무렵 이런 공장에서 학력을 숨기고 일하다 노조를 만들어 해고된 적이 있었다. 그는 낡은 점퍼 차림이었고 수행원은 둘뿐이었다. 야간조 노동자들은 처음에 그를 알아보지 못했다.

공장 식당에서 노동자들과 떡국을 함께 먹은 장면은 새해 첫 뉴스로 나갔다. 한 노동자가 옛날 공장의 임금이 얼마였는지 묻자 그는 그 숫자를 정확히 기억해 답했고, 식당에는 웃음이 터졌다.

야당은 사람만 바뀌는 승계라고 깎아내렸다. 그러나 금속 노조의 한 지부장은 기자에게 저 사람이 공장 밥을 먹어 본 것은 사실이라고 말했다. 공단 앞 포장마차에서는 그날 밤 그가 정말 노조를 만들었느냐를 두고 술값 내기가 벌어졌다.

같은 시각 대통령은 계룡대에서 국방부 장관과 새해를 맞았다. 두 사람 앞에는 남은 임기에 끝낼 국방 개혁 과제 목록이 놓여 있었다."""
# 있는 글에서 낱말만 바꾼다 (지금 게임에 나오는 판을 읽어 고친다)
SWAP = {
    'tfrkphn.7169.d': [('새 권한대행이 연 첫 재계 만찬', '새 대통령이 연 첫 재계 만찬')],
    'tfrkphn.7272.d': [('권한대행이 된 첫 주 김진태는 총리실 서랍을 정리하다', '취임 첫 주 김진태는 총리 시절 쓰던 서랍을 정리하다')],
    'tfrkphn.7174.d': [('조기 대선에서 53퍼센트를', '대통령 선거에서 53퍼센트를')],
    'tfrkphn.7204.d': [('조기 대선에서 패한', '대통령 선거에서 패한')],
    'tfrkphn.7285.d': [('조기 대선과 총선을', '대통령 선거와 총선을')],
    'TFRKPHN_kjt_desc': [('대통령이 임기를 남기고 물러나자 권한대행 자리까지 넘겨받았습니다.', '대통령이 다시 나서지 않기로 하자 여당 후보가 되어 대통령 선거에서 이겼습니다.')],
    'TFRKPHN_kmu_desc': [('조원진이 물러나자 권한대행을 거쳐 조기 선거에서 압승을 거뒀습니다.', '조원진이 다시 나서지 않기로 하자 여당 후보가 되어 대통령 선거에서 압승을 거뒀습니다.')],
}
OUT = 'localisation/korean/replace/zzzzzzzzzz_TFRKPHN_succ_l_korean.yml'

def effective():
    L = {}
    for f in sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml')):
        if f.endswith(OUT.split('/')[-1]): continue
        for m in re.finditer(r'^ ([\w.]+):\d* "(.*)"\s*$', open(f, encoding='utf-8-sig', errors='ignore').read(), re.M): L[m.group(1)] = m.group(2)
    return L

def y(s): return '\\n\\n'.join(p.strip().replace('\n', ' ') for p in s.strip().split('\n\n')).replace('"', '\\"')

if __name__ == '__main__':
    patch_events(); patch_focus()
    L = effective(); out = dict((k, y(v) if k.endswith('.d') else v) for k, v in T.items())
    for k, pairs in SWAP.items():
        v = L[k]
        for a, b in pairs:
            assert a in v, (k, a); v = v.replace(a, b)
        out[k] = v
    lines = ['l_korean:', ' # [안내] 조원진은 대선까지 대통령, 떡국 자리에서 총리를 고른다 (2026-12-03). tools/cho_succ.py 가 만든다. Claude 가 쓴 글.']
    lines += [f' {k}:0 "{v}"' for k, v in out.items()]
    wr(OUT, '\n'.join(lines) + '\n', bom=True)
    print('ok')
