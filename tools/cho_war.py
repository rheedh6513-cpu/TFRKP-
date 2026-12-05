# 우공(조원진, 김진태, 김문수) 루트만의 전쟁 중점 (2026-12-06 사용자 "보강좀하자" -> "우공만의 전쟁 중점").
# 본편 대아대전 가지(공유 중점, 우리공화당 트리에서는 x 29~41) 오른쪽 x 44~52, y 11~15 에 아홉 칸. 대아대전이 터지면 열린다.
# 광장(토요일 광장 값 TFRKPHN_cr), 유튜브 생중계, 청년 전역병, 유족, 김진태와 김문수가 다르게 치르는 후방.
# 정권이 무너지면(TFRKPHN_kjt_fallen, TFRKPHN_hjr_formed) 닫힌다. 사건 7517~7519. 글은 Claude가 씀. 실존 인물에게 지어낸 죄 없음.
# 다시 돌려도 된다 (# cho_war 표시). 중점은 35일(cost 5), 우리공화당 트리와 같다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
CR = lambda n: f'custom_effect_tooltip = TFRKPHN_cw_cr{n}_tt hidden_effect = {{ set_temp_variable = {{ cr_add = {n} }} TFRKPHN_cr_add = yes }}'
KP = lambda n: f'hidden_effect = {{ if = {{ limit = {{ has_country_flag = TFRKPHN_kp_init NOT = {{ has_country_flag = TFRKPHN_kp_closed }} }} add_to_variable = {{ TFRKPHN_kp_real = {n} }} TFRKPHN_kp_refresh = yes }} }}'
CB = lambda k, v: f'hidden_effect = {{ if = {{ limit = {{ has_country_flag = TFRKPHN_cb_on }} add_to_variable = {{ TFRKPHN_cb_{k} = {v} }} force_update_dynamic_modifier = yes }} }}'
OPEN = 'has_country_flag = KOR_great_asia_war NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed }'
F = [
 ('w0', 48, 11, [], '', '광장에서 전선으로',
  '전쟁이 터진 첫 토요일, 광화문의 연단 아래에 입대 신청 탁자가 놓였습니다. 태극기를 들고 광장에 나오던 사람들이 이제 그 깃대를 내려놓고 줄을 섭니다. 이 정부는 광장에서 태어났고, 광장은 이제 전선으로 갑니다.',
  'add_war_support = 0.10 ' + CR(10) + ' country_event = { id = tfrkphn.7517 days = 1 }'),
 ('w1', 44, 12, [['w0']], '', '태극기 의용대',
  '광장의 질서 유지대와 청년 당원들을 묶어 의용대를 꾸립니다. 훈련은 짧고 장비는 낡았지만, 그들은 누구보다 먼저 가겠다고 했습니다.',
  'division_template = { name = "Taegeukgi Uiyongdae" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { engineer = { x = 0 y = 0 } } } '
  '1041 = { create_unit = { division = "division_template = \\"Taegeukgi Uiyongdae\\" start_experience_factor = 0.2 start_equipment_factor = 0.8" owner = KOR count = 3 } } ' + CR(-5)),
 ('w2', 48, 12, [['w0']], '', '전시 생중계',
  '대통령이 매일 밤 유튜브로 전황을 직접 전합니다. 방송국의 아홉 시 뉴스보다 먼저, 더 길게. 조회수는 전선의 소식만큼 빠르게 오릅니다.',
  'add_war_support = 0.05 ' + CR(10) + ' ' + KP(3) + ' country_event = { id = tfrkphn.7518 days = 1 }'),
 ('w3', 52, 12, [['w0']], '', '천막에서 벙커로',
  '토요일 국무회의가 광장의 천막에서 지하 벙커로 내려갑니다. 연단의 구호는 줄고 지도와 숫자가 늘어납니다. 광장의 정부가 처음으로 전쟁의 정부가 됩니다.',
  'add_political_power = 100 add_stability = 0.03'),
 ('w4', 46, 13, [['w1']], '', '전역병의 귀환',
  '해협에서 돌아온 청년 전역병들이 다시 군복을 입습니다. 정착금과 공공 주택을 받았던 그들은 이번에는 하사관과 소대장이 되어 신병을 이끕니다.',
  'add_manpower = 30000 army_experience = 25 ' + CB('atk', 0.03)),
 ('w5', 50, 13, [['w2', 'w3']], '', '해협의 유족',
  '해협에서 아들과 딸을 잃은 가족들이 광장 맨 앞줄에 섭니다. 그들에게 이 전쟁은 지난 전쟁을 헛되지 않게 만드는 일입니다. 유족 단체가 전쟁 지지 성명을 냅니다.',
  'add_war_support = 0.05 add_stability = 0.02 ' + CB('def', 0.03)),
 ('w6', 46, 14, [['w4', 'w5']], 'NOT = { has_country_flag = TFRKPHN_kmu_pres }', '간첩 없는 후방',
  '외국 대리인 명단이 전시 방첩 명단이 됩니다. 검사들이 야전 상의를 입고 항만과 발전소를 돕니다. 후방은 조용해지고, 사람들의 말수는 더 줄어듭니다.\n\n§Y김진태 정부(또는 조원진 정부)의 길입니다.§!',
  'add_ideas = TFRKPHN_cw_ci ' + KP(-3)),
 ('w7', 50, 14, [['w4', 'w5']], 'has_country_flag = TFRKPHN_kmu_pres', '공단의 전시 협약',
  '대통령이 금속 노조 위원장과 공장 식당에 마주 앉습니다. 파업을 멈추는 대신 야근 수당과 전쟁 뒤의 일자리를 약속합니다. 공단의 불은 밤새 꺼지지 않습니다.\n\n§Y김문수 정부의 길입니다.§!',
  'add_ideas = TFRKPHN_cw_ind random_owned_controlled_state = { limit = { free_building_slots = { building = arms_factory size > 1 include_locked = yes } } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }'),
 ('w8', 48, 15, [['w6', 'w7']], '', '이기는 나라',
  '광장의 정부는 늘 이기는 나라를 약속했습니다. 이제 그 약속이 전선에서 시험받습니다. 광장의 열기가 사단의 사기가 되고, 사기가 전선을 밀어 올립니다.',
  'add_ideas = TFRKPHN_cw_win ' + CR(10) + ' country_event = { id = tfrkphn.7519 days = 1 }'),
]
MX = {'w6': 'w7', 'w7': 'w6'}
blk = ['\t# cho_war: 우공만의 전쟁 중점 (tools/cho_war.py)']
for i, x, y, pre, av, nm, ds, eff in F:
    b = ['\tfocus = {', f'\t\tid = TFRKPHN_cho_{i}', '\t\ticon = GFX_goal_generic_political_pressure', f'\t\tx = {x}', f'\t\ty = {y}', '\t\tcost = 5']
    for g in pre: b.append('\t\tprerequisite = { ' + ' '.join(f'focus = TFRKPHN_cho_{p}' for p in g) + ' }')
    if i in MX: b.append(f'\t\tmutually_exclusive = {{ focus = TFRKPHN_cho_{MX[i]} }}')
    if i == 'w0': b.append(f'\t\tallow_branch = {{ {OPEN} }}')
    b += [f'\t\tavailable = {{ {OPEN} {av} }}', '\t\tai_will_do = { factor = 3 }', f'\t\tcompletion_reward = {{ {eff} }}', '\t}']
    blk += b
blk.append('\t# /cho_war')
p = R + 'common/national_focus/TFRKPHN_cho_focus.txt'; s = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
s = re.sub(r'\t# cho_war:.*?\t# /cho_war' + re.escape(nl), '', s, flags=re.S)
a = '\t# Korea Plus 원본의 국방개혁 가지와 대아대전 가지'
assert a in s
s = s.replace(a, nl.join(blk) + nl + a, 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
def W(p, t, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='').write(t.replace('\n', nl))
W('common/ideas/TFRKPHN_cho_war_ideas.txt', '''# [안내] tools/cho_war.py 가 만든다.
ideas = {
	country = {
		TFRKPHN_cw_ci = {
			picture = generic_pp_unity_bonus
			allowed = { always = no }
			allowed_civil_war = { always = yes }
			modifier = { stability_factor = 0.05 political_power_factor = 0.10 }
		}
		TFRKPHN_cw_ind = {
			picture = generic_production_bonus
			allowed = { always = no }
			allowed_civil_war = { always = yes }
			modifier = { production_factory_efficiency_gain_factor = 0.10 industrial_capacity_factory = 0.05 }
		}
		TFRKPHN_cw_win = {
			picture = generic_pp_unity_bonus
			allowed = { always = no }
			allowed_civil_war = { always = yes }
			modifier = { war_support_factor = 0.10 army_core_attack_factor = 0.10 army_core_defence_factor = 0.10 }
		}
	}
}
''')
EV = {
 7517: ('토요일의 입대', '전쟁이 터지고 처음 맞는 토요일이었다. 광화문의 연단 아래에 접이식 탁자 열두 개가 놓였고, 탁자마다 병무청 직원이 앉았다. 연단에서 구호를 외치던 사회자는 그날 한 번도 마이크를 잡지 않았다.\n\n'
  '줄은 세종대로를 따라 시청 앞까지 이어졌다. 태극기를 접어 배낭에 꽂은 청년, 전역증을 들고 온 스물여섯 살, 아들의 사진을 든 채 신청서를 내미는 쉰 살 남자도 있었다. 직원은 나이 제한을 말했고, 남자는 탁자 옆에 오래 서 있다가 신청서 대신 물병을 나눠 주는 일을 맡았다.\n\n'
  '오후 다섯 시에 탁자를 접을 때까지 신청서는 만 이천 장이었다. 대통령은 그 숫자를 저녁 방송에서 두 번 읽었다. 광장은 그날 처음으로 조용했다.',
  '광장이 전선이 된다.'),
 7518: ('전시 생중계', '밤 열 시, 대통령의 채널에 빨간 생방송 표시가 떴다. 배경은 벙커의 상황판이었고, 대통령은 넥타이를 풀고 있었다. 그는 오늘 어느 고지를 지켰는지, 어느 항구에 배가 들어왔는지를 지도 위에 손가락으로 짚어 가며 말했다.\n\n'
  '방송국의 아홉 시 뉴스가 한 시간 전에 전한 내용이었지만, 사람들은 이 방송을 더 오래 봤다. 대통령이 직접 말한다는 것, 그리고 댓글을 소리 내어 읽어 준다는 것 때문이었다. 동시 접속자는 첫날 사십만, 셋째 날 백만을 넘었다.\n\n'
  '같은 시각, 외국 서버에 있는 다른 채널도 생방송을 켰다. 그 채널은 대통령의 방송이 말하지 않은 숫자를 읽었다. 두 채널의 접속자 수는 한동안 나란히 올랐다.',
  '오늘 밤에도 방송은 켜진다.'),
 7519: ('이기는 나라', '전선이 처음으로 북쪽을 향해 움직인 날, 광장의 대형 화면에 지도가 걸렸다. 붉은 선이 한 칸 물러날 때마다 광장에서 함성이 났다. 노인들은 지도 앞에서 사진을 찍었고, 청년들은 휴대전화로 다음 지명을 검색했다.\n\n'
  '대통령은 그날 연단에 오르지 않았다. 벙커에서 짧은 성명만 보냈다. 이 정부는 처음부터 이기는 나라를 약속했고, 이제 그 약속을 지키겠다는 내용이었다. 성명은 세 문장이었고, 광장의 사회자가 그것을 다섯 번 읽었다.\n\n'
  '그날 밤 광장의 천막 몇 개가 걷혔다. 사람들은 집으로 돌아가면서도 화면을 자꾸 돌아봤다. 전쟁은 아직 끝나지 않았다.',
  '다음 칸으로.'),
}
ev = ['# [안내] tools/cho_war.py 가 만든다. 우공 루트 전쟁 중점 사건.', 'add_namespace = tfrkphn']
for n, (t, d, a) in EV.items():
    ev.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = GFX_report_event_kor_party1\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{n}.a }}\n}}')
W('events/TFRKPHN_cho_war_events.txt', '\n'.join(ev) + '\n')
L = ['l_korean:', ' # [안내] tools/cho_war.py 가 만든다. 글은 Claude가 쓴 것.']
for i, x, y, pre, av, nm, ds, eff in F:
    L += [f' TFRKPHN_cho_{i}:0 "{nm}"', f' TFRKPHN_cho_{i}_desc:0 "{esc(ds)}"']
for n, (t, d, a) in EV.items():
    L += [f' tfrkphn.{n}.t:0 "{t}"', f' tfrkphn.{n}.d:0 "{esc(d)}"', f' tfrkphn.{n}.a:0 "{a}"']
for k, v in [('TFRKPHN_cw_ci', '간첩 없는 후방'), ('TFRKPHN_cw_ind', '공단의 전시 협약'), ('TFRKPHN_cw_win', '이기는 나라')]:
    L.append(f' {k}:0 "{v}"')
for n in (10, -5):
    L.append(f' TFRKPHN_cw_cr{n}_tt:0 "토요일 광장 {"§G+" if n > 0 else "§R"}{n}§!"')
for s_ in L:
    assert all(('가' <= c <= '힣') or ord(c) < 128 or c in '§' for c in s_), s_
W('localisation/korean/TFRKPHN_cho_war_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
print('ok', len(F))

# 사건 7520 「탱크 없는 아침」 (사용자 02시 47분 "보수혁명은 좌익이 집권해 군이 움직인거라면 우공은 국민이 스스로 선택한거라는걸 넣어줘").
# 중점 1 「광화문의 대통령」 나흘 뒤. 본편 보수혁명과 견주는 장면을 이름 없이 넣는다.
EV2 = ('탱크 없는 아침',
 '취임 나흘째 아침, 외신 기자 한 사람이 광화문 사거리에 서서 한참 동안 무언가를 찾았다. 장갑차도, 방송국 앞의 군인도, 전차 위에 올라선 장군도 없었다. 신호등은 제때 바뀌었고 출근길 버스는 만원이었다.\n\n'
 '그가 알던 이야기에서 이런 정권은 늘 같은 방식으로 왔다. 좌익이 정권을 잡으면 군이 움직였고, 새벽에 방송이 끊겼고, 장군이 혁명 공약을 읽었다. 이 나라에서는 아무도 움직이지 않았다. 사람들이 투표소 앞에 줄을 섰고, 기표소에 들어가 도장을 찍었고, 개표 방송을 보다 잠들었다.\n\n'
 '그는 그날 기사의 첫 문장을 여러 번 고쳐 썼다. 마지막에 남은 문장은 짧았다. 이번에는 아무도 그들을 끌어내리지 않았다. 사람들이 스스로 그들을 골랐다.\n\n'
 '그 문장이 칭찬인지 경고인지는 기사 어디에도 적혀 있지 않았다.',
 '국민이 고른 정부다.')
open(R + 'events/TFRKPHN_cho_choice_events.txt', 'w', encoding='utf-8', newline='').write(
 ('# [안내] tools/cho_war.py 가 만든다. 우공 루트는 군이 아니라 국민이 고른 정부라는 장면.\nadd_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7520\n\ttitle = tfrkphn.7520.t\n\tdesc = tfrkphn.7520.d\n\tpicture = GFX_report_event_kor_party1\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = { name = tfrkphn.7520.a add_stability = 0.02 }\n}\n').replace('\n', nl))
_lp = R + 'localisation/korean/TFRKPHN_cho_war_l_korean.yml'
_t = open(_lp, encoding='utf-8-sig').read().rstrip('\r\n')
_t += f'{nl} tfrkphn.7520.t:0 "{EV2[0]}"{nl} tfrkphn.7520.d:0 "{esc(EV2[1])}"{nl} tfrkphn.7520.a:0 "{EV2[2]}"{nl}'
for c in _t: assert ('가' <= c <= '힣') or ord(c) < 128 or c in '§﻿', c
open(_lp, 'w', encoding='utf-8-sig', newline='').write(_t)
s = open(p, encoding='utf-8', newline='').read()
a = '\t\t\thidden_effect = { country_event = { id = tfrkphn.7069 days = 1 } }' + nl
if 'tfrkphn.7520' not in s:
    assert a in s; s = s.replace(a, a + '\t\t\thidden_effect = { country_event = { id = tfrkphn.7520 days = 4 } }\t# 탱크 없는 아침 (cho_war.py)' + nl, 1)
    open(p, 'w', encoding='utf-8', newline='').write(s)
print('ev ok')

# 본편과 겹치는 대목 정리 (사용자 02시 43분 "본편과 겹치는 대목 정리"):
# 김진태 중점 22 「방송과 신문」과 사건 7175 「아홉 시 뉴스」의 언론 통폐합과 보도 지침은 본편 보수혁명의 「언론 다루기」와 겹친다.
# 통폐합 대신 주인만 바꾸는 방식으로 고친다 (방송은 그대로, 주인과 순서만 바뀜). 앞 두 문단은 그대로 둔다.
FIX = {
 'TFRKPHN_cho_22': '주인이 바뀐 방송',
 'TFRKPHN_cho_22_desc': '방송과 신문을 쥔 재벌이 대통령을 비판합니다. 국세청과 검찰이 움직입니다. 방송국은 문을 닫지 않습니다. 주인만 바뀝니다.',
 'tfrkphn.7175.d': '방송사를 가진 재벌 두 곳은 약속을 지키지 않았다. 한 곳은 잠수함 사고 때 휴가지에 있던 대통령의 사진을 저녁 뉴스 첫머리에 내보냈고, 다른 한 곳은 인형극으로 대통령을 놀렸다. 대통령은 두 방송을 직접 챙겨 봤다.\n\n'
  '국세청과 검찰이 같은 주에 두 그룹의 본사에 들어갔다. 한 회장은 사흘 동안 구치소에 있다가 방송사 지분을 가스 공사에 넘긴다는 서류에 서명하고 풀려났다. 다른 회장은 출장을 떠나 돌아오지 않았다. 인형극은 그 주에 편성표에서 빠졌다.\n\n'
  '정부는 방송과 신문을 없애지 않았다. 문을 닫은 신문사도, 지하실에 불려 간 사주도 없었다. 가스 공사가 산 방송사는 같은 이름과 같은 앵커로 저녁 뉴스를 이어 갔고, 신문사 몇 곳은 대통령과 연수원 동기인 사람이 이사장인 재단에 팔렸다. 비판하던 기자들은 계약이 끝날 때마다 하나둘 떠났고, 그들은 외국 서버에 채널을 열었다.\n\n'
  '그 뒤로 아홉 시 뉴스는 시보가 울리면 날씨와 물가부터 전했다. 대통령은 첫머리에 나오지 않았다. 나쁜 소식은 언제나 셋째 꼭지 뒤에 있었고, 화면 아래 자막은 늘 차분했다. 시청자들은 무엇이 빠졌는지 알아채지 못했다.',
}
LF = ['l_korean:', ' # [안내] tools/cho_war.py 가 만든다. 본편 보수혁명과 겹치는 대목을 덮는다 (앞선 다듬기 파일보다 뒤에 읽힌다).']
for k, v in FIX.items(): LF.append(f' {k}:0 "{esc(v)}"')
for s_ in LF:
    assert all(('가' <= c <= '힣') or ord(c) < 128 or c in '§' for c in s_), s_
open(R + 'localisation/korean/replace/zzzzzzzzzzzzzz_TFRKPHN_ugong_fix_l_korean.yml', 'w', encoding='utf-8-sig', newline='').write(nl.join(LF) + nl)
print('fix ok')
