# -*- coding: utf-8 -*-
# [안내] 김진태, 김문수 엔딩을 각각 4개로 (사용자 2026-12-09 19시 38분).
#  김진태: 버팀 x 실제 민심
#    버팀 & 실제 민심 40 이상 -> 7181 「겨울」 (기존)
#    버팀 & 실제 민심 40 미만 -> 7678 「식물 대통령」 (여당 지도부가 실권, 김진태는 서명만)
#      -> 7685 「장막 뒤」 숨은 배후는 본편의 조국. 플레이어에게 제4의 벽을 넘어 말한다 (사용자 2026-12-09 19시 48분)
#    몰락 & 광장 열기 60 미만 -> 7182 (기존)
#    몰락 & 광장 열기 60 이상 -> 7679 「남은 광장」 (태극기 천막이 하야를 막아서고 뒷문으로 떠남)
#  김문수: 국민투표 x 광장 열기(강경파)
#    버팀 & 광장 열기 60 미만 -> 7292 「네 번째 압승」 (기존)
#    버팀 & 광장 열기 60 이상 -> 7680 「야인」 (강경파가 공천과 총리를 쥐고, 김문수는 구로 공장 식당으로)
#    몰락 & 광장 열기 60 미만 -> 7305 「인정」 (기존)
#    몰락 & 광장 열기 60 이상 -> 7681 「승복」 (결과에 승복하고 당에서 제명)
#  글은 Claude가 쓴 해라체. 사용자가 쓴 7181 글은 건드리지 않는다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rd(p): return open(R + p, encoding='utf-8').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 김진태, 김문수 엔딩 넷씩. tools/end4/build.py 가 만든다.\n'

FALL = '''hidden_effect = {
			set_country_flag = TFRKPHN_cho2_end
			set_country_flag = TFRKPHN_kjt_fallen
			set_country_flag = FLAGX
			clr_country_flag = TFRKPHN_kmu_pres
			if = { limit = { NOT = { has_character = KOR_TFRKPHN_woo_won_shik_char } } recruit_character = KOR_TFRKPHN_woo_won_shik_char }
			set_politics = { ruling_party = social_liberal elections_allowed = yes }
			KOR_TFRKPHN_woo_won_shik_char = { promote_character = cooperative_democracy_liberal }
			clr_country_flag = TFRKPHN_kjt_pres
			TFRKPHN_hjr_coalition_set = yes
			TFRKPHN_hjr_coalition_partners = yes
		}'''

EV = {
 7678: ('식물 대통령', 'GFX_TFRKPHN_chop_7181', '서명란에 이름을 적는다.',
  'add_stability = 0.02 add_war_support = 0.05 add_political_power = -50',
  ['TFRKPHN_e4_puppet_tt'],
  'hidden_effect = { set_country_flag = TFRKPHN_cho2_end set_country_flag = TFRKPHN_kjt_hold_end set_country_flag = TFRKPHN_kjt_puppet_end country_event = { id = tfrkphn.7685 days = 7 } }',
  '인터넷이 다시 열린 것은 열흘 뒤였다. 광장은 비었고 김진태는 대통령 자리에 남았다. 그 열흘 동안 청와대에 전화를 가장 많이 건 곳은 국방부도 경찰청도 아닌 여당 당사였다. 당 대표와 원내대표, 사무총장은 흔들리는 의원들을 하나씩 붙잡아 두었고, 그 값을 잊지 않았다.\n\n'
  '다음 달부터 국무회의 자리가 바뀌었다. 대통령 맞은편에 여당 대표가 앉았다. 당정 협의는 매주 월요일 당사에서 열렸고, 장관 인사안과 법안 순서는 그 자리에서 정해져 청와대로 올라왔다. 대통령실 비서관 절반이 당에서 내려온 사람들로 바뀌었다.\n\n'
  '김진태는 여전히 아침 일곱 시에 국무회의를 열었다. 장관들도 여전히 한 장짜리 보고서를 올렸다. 다만 그 한 장에는 당이 정한 결론이 이미 적혀 있었고, 대통령은 날짜와 담당자를 묻는 대신 서명란에 이름을 적었다. 그해 그가 바꾼 차관은 한 명도 없었다.\n\n'
  '정부가 발표하는 지지율은 여전히 높았고, 사람들은 그를 식물 대통령이라고 불렀다. 그런데 당정 협의 회의록을 끝까지 읽은 기자 몇은 이상한 점을 하나 찾아냈다. 여당 대표가 결론을 말하기 전에는 늘 회의가 십오 분씩 멈췄다. 그 십오 분 동안 대표가 누구와 통화했는지는 회의록 어디에도 적혀 있지 않았다.'),
 7685: ('장막 뒤', 'GFX_TFRKPHN_chop_7180', '장막이 내려온다.',
  'add_political_power = 25',
  ['TFRKPHN_e4_deep_tt'],
  'hidden_effect = { set_country_flag = TFRKPHN_kjt_deep_end }',
  '그 십오 분의 상대를 두고 여의도에는 소문이 여럿 돌았다. 재벌 회장이라는 말도, 어느 대사관이라는 말도, 군 정보기관이라는 말도 있었다. 어느 소문도 증거를 남기지 않았고, 소문을 쫓던 기자들은 하나둘 다른 부서로 옮겨 갔다.\n\n'
  '같은 시각 서울 근교의 한 서재에서 전화가 끊겼다. 조국은 수화기를 내려놓고 책상 위의 회의 일정표에 작은 동그라미를 하나 그렸다. 그의 이름은 어느 당의 명부에도, 어느 정부의 직제표에도 없었다. 그는 오래전부터 그 편이 낫다고 생각해 왔다. 이름이 적힌 사람은 책임을 지고, 이름이 없는 사람은 다음 일을 한다. 책장에는 오래된 형법 교과서들이 꽂혀 있었는데, 한 권이 빠진 자리만 비어 있었다.\n\n'
  '그는 안경을 벗어 닦다가 문득 고개를 들었다. 서재에는 아무도 없었지만, 그는 누군가를 똑바로 바라보았다. 화면 이쪽을.\n\n'
  '「화면 앞에 계신 분, 당신도 이 나라를 꽤 오래 움직여 오셨지요. 중점을 고르고, 선택지를 누르고, 숫자를 맞추면서요. 그런데 이 나라 사람들 가운데 당신 이름을 아는 사람이 있던가요. 그러니 잘 아실 겁니다. 때로는 직접 장막 앞에 나서지 않는 것도 좋은 방법입니다.」\n\n'
  '그는 다시 안경을 쓰고 다음 통화를 걸었다.'),
 7679: ('남은 광장', 'GFX_TFRKPHN_chop_7182', '뒷문이 열린다.',
  'add_stability = 0.03',
  ['TFRKPHN_kjt_fallen_tt', 'TFRKPHN_kjt_fallen_hjr_tt', 'TFRKPHN_e4_square_tt'],
  FALL.replace('FLAGX', 'TFRKPHN_kjt_square_end'),
  '시국특별선언이 방송된 그날 저녁, 청와대 앞 차도는 비지 않았다. 하야를 요구하던 사람들이 아니었다. 태극기를 든 사람들이 먼저 와 있었다. 대통령이 물러나면 지난 몇 해 동안 자신들이 외친 것이 모두 틀린 것이 된다고 그들은 믿었다. 확성기에서는 하야 철회를 요구하는 구호가 밤새 흘러나왔다.\n\n'
  '광화문에서는 다른 광장이 기다리고 있었다. 백사십이라고 적힌 종이를 든 사람들이었다. 두 광장 사이에 기동대 버스 스무 대가 늘어섰다. 경찰청장은 양쪽 모두에 해산을 권했고, 양쪽 모두 그 말을 듣지 않았다.\n\n'
  '김진태는 걸어서 사저로 가겠다고 했다. 경호실장은 이번에는 고개를 저었다. 그는 자정이 넘어 뒷문으로 나가 검은 승합차에 올랐다. 차가 떠난 것을 아는 사람은 천막 안에 없었다. 이튿날 아침 국회는 우원식을 과도 총리로 뽑았다.\n\n'
  '태극기 천막은 그 뒤로도 한 달을 버텼다. 과도 정부는 천막을 강제로 걷지 않았다. 우원식은 첫 담화에서 두 광장의 시민을 모두 국민이라고 불렀다. 그 말을 끝까지 들은 사람은 어느 광장에서도 많지 않았다.'),
 7680: ('야인', 'GFX_TFRKPHN_ph_7284', '공장 식당으로 간다.',
  'add_stability = -0.03 add_war_support = 0.05 add_political_power = -50',
  ['TFRKPHN_e4_yain_tt'],
  'hidden_effect = { set_country_flag = TFRKPHN_cho2_end set_country_flag = TFRKPHN_kmu_yain_end }',
  '기본법 아래에서 치른 네 번째 총선에서 여당은 다시 3분의 2를 얻었다. 그러나 이번 공천은 김문수가 하지 않았다. 광장 단체 출신의 강경파들은 지난 몇 해 동안 대통령이 너무 무르다고 말해 왔다. 노조와 마주 앉고, 야당 대표를 청와대로 부르고, 해임 명단을 한 번 줄여서 돌려보낸 일을 두고 하는 말이었다.\n\n'
  '강경파는 당 지도부를 차지한 뒤 공천 심사위원회를 꾸렸다. 김문수가 추천한 노동 운동가 출신 후보들은 거의 다 떨어졌고, 그 자리에는 광장에서 연설하던 사람들이 들어갔다. 새 국회 첫날, 여당 의원 절반이 넘게 조원진 전 대통령의 이름을 먼저 불렀다.\n\n'
  '총리도 바뀌었다. 새 총리는 국무회의를 대통령 없이 열었고, 결정은 저녁 뉴스로 대통령에게 전해졌다. 김문수는 이를 막지 않았다. 국회에 그를 따를 표가 남아 있지 않았다.\n\n'
  '그 겨울 그는 청와대보다 구로에 더 자주 갔다. 후보로 추대되던 날 밤 떡국을 먹었던 그 공장 식당이었다. 낡은 점퍼를 입고 야간조 노동자들과 밥을 먹으며 옛날 임금 이야기를 했다. 기자들은 더 이상 따라오지 않았다. 대통령 임기는 아직 남아 있었지만, 공단 사람들은 그를 대통령이라기보다 오래전 공장에서 노조를 만들던 사람으로 대했다.'),
 7681: ('승복', 'GFX_TFRKPHN_ph_7305', '옛집으로 내려간다.',
  'add_stability = 0.03',
  ['TFRKPHN_kjt_fallen_tt', 'TFRKPHN_kjt_fallen_hjr_tt', 'TFRKPHN_e4_concede_tt'],
  FALL.replace('FLAGX', 'TFRKPHN_kmu_concede_end'),
  '개헌 국민투표의 찬성표가 칠십 퍼센트를 넘자 여당 강경파는 그날 밤 당사에서 긴급 회의를 열었다. 투표가 외국과 연결된 단체들의 선동으로 오염됐다는 성명이 나왔고, 광장 단체들은 결과 무효를 외치며 선거관리위원회 앞으로 모였다. 성명 끝에는 대통령에게 결과를 인정하지 말라는 요구가 붙어 있었다.\n\n'
  '김문수는 자정에 짧은 담화를 냈다. 국민이 투표로 정한 것을 대통령이 뒤집을 수는 없다고 했다. 자신이 투표함 안의 혁명이라고 불렀던 바로 그 투표함이라고 덧붙였다. 담화는 오 분이 걸리지 않았다.\n\n'
  '이튿날 아침 여당 윤리위원회는 그를 제명했다. 사유는 당의 결정에 따르지 않았다는 한 줄이었다. 노동 운동 시절 동료들에게서 배신자라는 말을 들었던 그는 이번에는 반대편 사람들에게서 같은 말을 들었다. 그는 이번에도 대꾸하지 않았다.\n\n'
  '국회는 우원식을 과도 총리로 뽑았다. 김문수는 청와대를 나와 경기도의 옛집으로 내려갔다. 선관위 앞의 천막은 열흘을 더 버티다 걷혔다. 그 열흘 동안 과도 정부는 천막을 건드리지 않았다.'),
}
TT = {
 'TFRKPHN_e4_puppet_tt': '정권은 버팁니다. 그러나 실권은 §Y여당 지도부§!에 있고, 김진태는 서명만 합니다. 그 지도부 뒤에도 누군가 있습니다.',
 'TFRKPHN_e4_deep_tt': '§g이름이 적히지 않은 사람이 다음 일을 합니다.§!',
 'TFRKPHN_e4_square_tt': '김진태는 물러나지만 §Y태극기 광장§!은 걷히지 않습니다.',
 'TFRKPHN_e4_yain_tt': '김문수는 대통령 자리에 남지만 당과 정부는 §Y강경파§!가 쥡니다.',
 'TFRKPHN_e4_concede_tt': '김문수는 결과에 승복하고, 강경파는 그를 당에서 제명합니다.',
 'TFRKPHN_e4_kjt_tt': '실제 민심이 §Y40§! 아래면 정권이 버텨도 대통령은 §R식물 대통령§!이 됩니다. 광장 열기가 §Y60§! 이상이면 물러날 때 §R광장이 남습니다§!.',
 'TFRKPHN_e4_kmu_tt': '광장 열기가 §Y60§! 이상이면 국민투표를 이겨도 §R강경파§!가 당을 쥐고, 져도 §R제명§!됩니다.',
}
SE = HDR + '''TFRKPHN_e4_kjt_hold = {	# 식물 대통령은 「백사십 퍼센트」에서 미리 길이 갈린다 (chains.py)
	country_event = { id = tfrkphn.7181 hours = 6 }
}
TFRKPHN_e4_kjt_fall = {
	if = { limit = { has_variable = TFRKPHN_cr check_variable = { TFRKPHN_cr > 59.5 } } country_event = { id = tfrkphn.7679 hours = 6 } }
	else = { country_event = { id = tfrkphn.7182 hours = 6 } }
}
TFRKPHN_e4_kmu_hold = {	# 야인은 국민투표에서 미리 길이 갈린다 (chains.py)
	country_event = { id = tfrkphn.7292 hours = 6 }
}
TFRKPHN_e4_kmu_fall = {
	if = { limit = { has_variable = TFRKPHN_cr check_variable = { TFRKPHN_cr > 59.5 } } country_event = { id = tfrkphn.7681 hours = 6 } }
	else = { country_event = { id = tfrkphn.7305 hours = 6 } }
}
'''

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chains
EV.update(chains.EV2)
for _k, _t in chains.NEW_TXT.items():
    _v = list(EV[_k]); _v[6] = _t; EV[_k] = tuple(_v)

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/end4/build.py 가 만든다. Claude가 쓴 글.']
    for eid, (t, pic, opt, eff, tts, hid, d) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        assert '·' not in d and '×' not in d
        ev += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n'
               f'\toption = {{\n\t\tname = tfrkphn.{eid}.a\n\t\t{eff}\n' + ''.join(f'\t\tcustom_effect_tooltip = {x}\n' for x in tts) + f'\t\t{hid}\n\t}}\n}}\n')
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"', f' tfrkphn.{eid}.a:0 "{esc(opt)}"']
    L += [f' {k}:0 "{v}"' for k, v in TT.items()]
    for _f in chains.FOC2: L += [f' TFRKPHN_cho_{_f[0]}:0 "{esc(_f[1])}"', f' TFRKPHN_cho_{_f[0]}_desc:0 "{esc(_f[2])}"']
    wr('events/TFRKPHN_end4_events.txt', ev)
    wr('common/scripted_effects/TFRKPHN_end4_scripted_effects.txt', SE)
    wr('localisation/korean/TFRKPHN_end4_l_korean.yml', '\n'.join(L) + '\n', bom=True)

def patch():
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    for eid, se in [(7181, 'kjt_hold'), (7292, 'kmu_hold'), (7305, 'kmu_fall')]:
        a = f'hidden_effect = {{ country_event = {{ id = tfrkphn.{eid} hours = 6 }} }}'
        b = f'hidden_effect = {{ TFRKPHN_e4_{se} = yes }}\t# end4'
        if b in s: continue
        assert s.count(a) == 1, eid
        s = s.replace(a, b)
    wr(p, s)
    p = 'events/TFRKPHN_kjt_decl_events.txt'; s = rd(p)
    a = 'hidden_effect = { country_event = { id = tfrkphn.7182 hours = 6 } }'
    if a in s: s = s.replace(a, 'hidden_effect = { TFRKPHN_e4_kjt_fall = yes }'); wr(p, s)
    p = 'tools/kjt_decl/build.py'; s = rd(p)
    a = 'hidden_effect = {{ country_event = {{ id = tfrkphn.7182 hours = 6 }} }}'
    if a in s: s = s.replace(a, 'hidden_effect = {{ TFRKPHN_e4_kjt_fall = yes }}'); wr(p, s)
    # 갈림길 사건에 안내 한 줄
    p = 'events/TFRKPHN_cho3_events.txt'; s = rd(p)
    if 'TFRKPHN_e4_kjt_tt' not in s:
        i = s.index('id = tfrkphn.7180'); a = '\t\tcustom_effect_tooltip = TFRKPHN_kjt_hold_tt\n'; j = s.index(a, i)
        s = s[:j + len(a)] + '\t\tcustom_effect_tooltip = TFRKPHN_e4_kjt_tt\t# end4\n' + s[j + len(a):]
        a = '\t\tcustom_effect_tooltip = TFRKPHN_kjt_fall_tt\n'; j = s.index(a, i)
        s = s[:j + len(a)] + '\t\tcustom_effect_tooltip = TFRKPHN_e4_kjt_tt\t# end4\n' + s[j + len(a):]
        wr(p, s)
    p = 'events/TFRKPHN_kmu_events.txt'; s = rd(p)
    if 'TFRKPHN_e4_kmu_tt' not in s:
        a = '\t\tcustom_effect_tooltip = TFRKPHN_kv_stake_tt\n'; assert s.count(a) == 1
        s = s.replace(a, a + '\t\tcustom_effect_tooltip = TFRKPHN_e4_kmu_tt\t# end4\n'); wr(p, s)

if __name__ == '__main__':
    build(); patch(); chains.patch(rd, wr); print('ok')
