# 우공(조원진, 김진태, 김문수) 루트만의 전쟁 대비 중점 (2026-12-06 사용자 "보강좀하자" -> "우공만의 전쟁 중점", "대아대전 전 준비하는 느낌으로").
# 본편 대아대전 가지(공유 중점, 우리공화당 트리에서는 x 29~41) 오른쪽 x 44~52, y 11~15 에 아홉 칸. 19번(총리 고르기) 뒤, 대아대전 전에 열린다.
# 광장(토요일 광장 값 TFRKPHN_cr), 유튜브 생중계, 청년 전역병, 유족, 김진태와 김문수가 다르게 치르는 후방.
# 정권이 무너지면(TFRKPHN_kjt_fallen, TFRKPHN_hjr_formed) 닫힌다. 사건 7517~7519. 글은 Claude가 씀. 실존 인물에게 지어낸 죄 없음.
# 다시 돌려도 된다 (# cho_war 표시). 중점은 35일(cost 5), 우리공화당 트리와 같다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
CR = lambda n: f'custom_effect_tooltip = TFRKPHN_cw_cr{n}_tt hidden_effect = {{ set_temp_variable = {{ cr_add = {n} }} TFRKPHN_cr_add = yes }}'
KP = lambda n: f'hidden_effect = {{ if = {{ limit = {{ has_country_flag = TFRKPHN_kp_init NOT = {{ has_country_flag = TFRKPHN_kp_closed }} }} add_to_variable = {{ TFRKPHN_kp_real = {n} }} TFRKPHN_kp_refresh = yes }} }}'
CB = lambda k, v: f'hidden_effect = {{ if = {{ limit = {{ has_country_flag = TFRKPHN_cb_on }} add_to_variable = {{ TFRKPHN_cb_{k} = {v} }} force_update_dynamic_modifier = yes }} }}'
# 사용자 02시 49분 "전쟁중점은 대아대전 전 준비하는 느낌으로": 대아대전 전에 연다. 조원진이 총리(다음 후보)를 고른 19번 뒤, 본편 국방개혁 가지와 같은 때.
OPEN = 'has_completed_focus = TFRKPHN_cho_19 NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed }'
F = [
 ('w0', 48, 11, [], '', '다가오는 전쟁',
  '해협의 전쟁은 끝났지만 아무도 그것이 마지막이라고 믿지 않습니다. 대륙과 바다 사이의 긴장은 날마다 커지고, 정부는 다음 전쟁이 반도를 비켜 가지 않으리라고 봅니다. 토요일 광장의 연단 아래에 예비 의용대 등록 탁자가 놓입니다. 이 정부는 광장에서 태어났고, 광장은 이제 다음 전쟁을 준비합니다.',
  'add_war_support = 0.10 ' + CR(10) + ' country_event = { id = tfrkphn.7517 days = 1 }'),
 ('w1', 44, 12, [['w0']], '', '태극기 의용대',
  '광장의 질서 유지대와 청년 당원들을 묶어 예비 의용대를 꾸립니다. 주말마다 예비군 훈련장에서 사격과 행군을 배웁니다. 장비는 낡았지만, 그들은 전쟁이 나면 누구보다 먼저 가겠다고 합니다.',
  'division_template = { name = "Taegeukgi Uiyongdae" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { engineer = { x = 0 y = 0 } } } '
  '1041 = { create_unit = { division = "division_template = \\"Taegeukgi Uiyongdae\\" start_experience_factor = 0.2 start_equipment_factor = 0.8" owner = KOR count = 3 } } ' + CR(-5)),
 ('w2', 48, 12, [['w0']], '', '안보 생중계',
  '대통령이 매주 밤 유튜브로 안보 상황을 직접 설명합니다. 해협의 함대, 대륙의 비행장, 우리의 탄약고. 방송국 뉴스보다 길고 자세합니다. 조회수와 함께 다음 전쟁을 대비해야 한다는 목소리도 커집니다.',
  'add_war_support = 0.05 ' + CR(10) + ' ' + KP(3) + ' country_event = { id = tfrkphn.7518 days = 1 }'),
 ('w3', 52, 12, [['w0']], '', '천막에서 벙커로',
  '전시에 쓸 지하 지휘소를 새로 다지고, 토요일 국무회의를 한 달에 한 번 그곳에서 엽니다. 연단의 구호는 줄고 지도와 숫자가 늘어납니다. 광장의 정부가 전쟁의 정부가 되는 연습을 합니다.',
  'add_political_power = 100 add_stability = 0.03'),
 ('w4', 46, 13, [['w1']], '', '전역병의 귀환',
  '해협에서 돌아온 청년 전역병들을 예비군 간부로 다시 교육합니다. 정착금과 공공 주택을 받았던 그들은 전쟁이 나면 하사관과 소대장이 되어 신병을 이끌 것입니다.',
  'add_manpower = 30000 army_experience = 25 ' + CB('atk', 0.03)),
 ('w5', 50, 13, [['w2', 'w3']], '', '해협의 유족',
  '해협에서 아들과 딸을 잃은 가족들이 광장 맨 앞줄에 섭니다. 그들은 다시는 준비 없이 아이들을 보내지 않겠다고 말합니다. 유족 단체가 국방 예산 증액을 지지하는 성명을 냅니다.',
  'add_war_support = 0.05 add_stability = 0.02 ' + CB('def', 0.03)),
 ('w6', 46, 14, [['w4', 'w5']], 'NOT = { has_country_flag = TFRKPHN_kmu_pres }', '간첩 없는 후방',
  '전쟁이 나기 전에 후방부터 비웁니다. 외국 대리인 명단을 전시 방첩 명단으로 넓히고, 검사들이 항만과 발전소, 통신 시설을 미리 점검합니다. 후방은 조용해지고, 사람들의 말수는 더 줄어듭니다.\n\n§Y김진태 정부(또는 조원진 정부)의 길입니다.§!',
  'add_ideas = TFRKPHN_cw_ci ' + KP(-3)),
 ('w7', 50, 14, [['w4', 'w5']], 'has_country_flag = TFRKPHN_kmu_pres', '공단의 전시 협약',
  '대통령이 금속 노조 위원장과 공장 식당에 마주 앉습니다. 전쟁이 나면 파업을 멈추고 전시 생산으로 바꾸는 대신, 야근 수당과 전쟁 뒤의 일자리를 미리 약속합니다. 공단의 군수 라인이 시험 가동을 시작합니다.\n\n§Y김문수 정부의 길입니다.§!',
  'add_ideas = TFRKPHN_cw_ind random_owned_controlled_state = { limit = { free_building_slots = { building = arms_factory size > 1 include_locked = yes } } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }'),
 ('w8', 48, 15, [['w6', 'w7']], '', '이길 준비가 된 나라',
  '광장의 정부는 늘 이기는 나라를 약속했습니다. 의용대와 지휘소, 후방과 공단이 모두 준비를 마쳤습니다. 전쟁이 오면, 이번에는 준비 없이 맞지 않을 것입니다.',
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
 7517: ('토요일의 등록', '토요일 오후, 광화문의 연단 아래에 접이식 탁자 열두 개가 놓였다. 탁자마다 병무청 직원이 앉았고, 위에는 예비 의용대 등록이라고 적힌 종이가 붙었다. 연단에서 구호를 외치던 사회자는 그날 한 번도 마이크를 잡지 않았다.\n\n'
  '줄은 세종대로를 따라 시청 앞까지 이어졌다. 태극기를 접어 배낭에 꽂은 청년, 해협에서 돌아온 전역증을 든 스물여섯 살, 아들의 사진을 든 채 등록서를 내미는 쉰 살 남자도 있었다. 직원은 나이 제한을 말했고, 남자는 탁자 옆에 오래 서 있다가 물병을 나눠 주는 일을 맡았다.\n\n'
  '오후 다섯 시에 탁자를 접을 때까지 등록서는 만 이천 장이었다. 아직 전쟁은 없었다. 대통령은 그 숫자를 저녁 방송에서 두 번 읽었다.',
  '광장이 다음 전쟁을 준비한다.'),
 7518: ('안보 생중계', '밤 열 시, 대통령의 채널에 빨간 생방송 표시가 떴다. 배경은 새로 지은 지하 지휘소의 상황판이었다. 대통령은 해협 건너 비행장의 위성 사진과 우리 탄약고의 숫자를 손가락으로 짚어 가며 말했다. 다음 전쟁은 해협에서 그치지 않을 것이라고 했다.\n\n'
  '방송국 뉴스보다 길고 자세했고, 대통령이 댓글을 소리 내어 읽어 주었다. 동시 접속자는 첫 주 사십만, 셋째 주 백만을 넘었다. 국방 예산을 늘리자는 댓글이 가장 많은 공감을 받았다.\n\n'
  '같은 시각, 외국 서버에 있는 다른 채널도 생방송을 켰다. 그 채널은 대통령이 전쟁을 정치에 쓰고 있다고 말했다. 두 채널의 접속자 수는 한동안 나란히 올랐다.',
  '다음 주에도 방송은 켜진다.'),
 7519: ('준비된 나라', '연말의 대규모 연습 마지막 날, 대통령은 지하 지휘소에서 밤을 새웠다. 화면 위에서 가상의 적이 해안과 하늘로 밀려왔고, 예비 의용대와 전역병 간부들이 이틀 만에 진지에 들어갔다. 공단의 군수 라인은 시험 가동에서 목표의 구할을 채웠다.\n\n'
  '새벽에 연습이 끝나자 대통령은 짧은 성명을 냈다. 이 정부는 처음부터 이기는 나라를 약속했고, 이제 준비가 되었다는 내용이었다. 성명은 세 문장이었고, 광장의 사회자가 그것을 다섯 번 읽었다.\n\n'
  '그날 광장의 천막 몇 개가 걷혔다. 사람들은 집으로 돌아가면서 해협 쪽 하늘을 자꾸 돌아봤다. 전쟁은 아직 오지 않았다.',
  '올 테면 오라.'),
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
for k, v in [('TFRKPHN_cw_ci', '간첩 없는 후방'), ('TFRKPHN_cw_ind', '공단의 전시 협약'), ('TFRKPHN_cw_win', '이길 준비가 된 나라')]:
    L.append(f' {k}:0 "{v}"')
for n in (10, 5, -5):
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

# 아래에서 위로 (사용자 02시 54분 "전체적으로 아래에서 위로 느낌을 보강해"): 정부가 시키기 전에 사람들이 먼저 움직인 장면 넷.
#   7521 만 원의 행렬 (중점 1 열흘 뒤): 대선 자금이 소액 후원으로.
#   7522 이백만 명의 서명 (중점 8 사흘 뒤, 해산 명령 전): 국회 해산 청원이 먼저.
#   7523 천막의 법안 (중점 15 사흘 뒤): 청년 정착금은 천막에서 시민이 낸 안.
#   7524 자원봉사자 명부 (후계자 선거 중점 21 / k21 사흘 뒤): 당 조직이 아니라 자원봉사자가 치른 선거.
UP = {
 7521: ('cho_01', 10, '만 원의 행렬', '취임 열흘째, 선거관리위원회가 대선 회계 보고서를 공개했다. 기자들은 가장 큰 후원자부터 찾았지만 찾을 수 없었다. 후원금 대부분이 만 원, 삼만 원, 오만 원짜리였다. 후원자는 팔십칠만 명이었고, 그중 절반이 처음 정치에 돈을 낸 사람이었다.\n\n'
   '당에는 재벌도, 큰 노조도, 오래된 조직도 없었다. 광장에서 깃발을 들던 사람들이 퇴근길에 휴대전화로 돈을 보냈고, 동네 식당 주인이 계산대 옆에 모금함을 놓았다. 대선 마지막 주에는 하루 후원자가 이만 명을 넘었다.\n\n'
   '야당 의원 한 사람이 보고서를 넘기다 말했다. 저 사람들을 이긴 게 아니라 저 사람들 뒤의 팔십칠만 명한테 진 거라고. 그 말은 녹음되지 않았지만 국회 복도에서 오래 돌았다.',
   '팔십칠만 명이 고른 대통령이다.'),
 7522: ('cho_08', 3, '이백만 명의 서명', '국회 해산을 요구하는 국민 청원 게시판이 열린 지 스무하루 만에 서명이 이백만 명을 넘었다. 청원을 올린 사람은 대구의 택배 기사였다. 국회가 장관 열두 명을 탄핵소추하고 예산을 세 번 부결하는 동안 자기 동네 다리 공사가 두 해째 멈춰 있다고 그는 적었다.\n\n'
   '청와대가 시킨 청원이 아니었다. 대통령실 관계자들은 서명 숫자를 매일 아침 보고받았지만 한마디도 덧붙이지 않았다. 광장의 토요일 집회는 그 청원의 숫자를 대형 화면에 띄웠고, 숫자가 바뀔 때마다 함성이 났다.\n\n'
   '대통령은 해산 명령 초안을 서랍에서 꺼냈다가 다시 넣었다. 그는 이것이 자기가 시작한 일이 아니라는 것을 알았다. 그리고 그 사실이 이 일을 더 무겁게 만든다는 것도 알았다.',
   '국민이 먼저 말했다.'),
 7523: ('cho_15', 3, '천막의 법안', '청년 정착금 법안의 초안은 청와대가 아니라 광화문의 천막에서 나왔다. 토요일 국무회의 옆에 놓인 의견함에 해협에서 돌아온 전역병들이 쪽지를 넣었다. 정착금, 공공 주택, 전우회. 같은 세 낱말이 쪽지마다 반복됐다.\n\n'
   '정책실은 쪽지 사천 장을 상자째 가져가 분류했다. 법안의 조문 열한 개 가운데 일곱 개가 쪽지의 문장을 거의 그대로 옮긴 것이었다. 국회 공청회에 나온 진술인도 장관이 아니라 쪽지를 쓴 스물일곱 살 전역병이었다.\n\n'
   '쪽지 가운데 몇 장은 법안과 상관이 없었다. 동기의 이름과 전사한 날짜, 그리고 잊지 말아 달라는 한 줄뿐이었다. 정책실은 그 쪽지들을 따로 모아 법안의 맨 앞장에 붙였다. 제1조는 그 이름들을 나라가 기억하고 그 빚을 갚는다는 문장이 되었다.',
   '광장이 법을 쓴다.'),
 7524: (('cho_21', 'cho_k21'), 3, '자원봉사자 명부', '여당 선거대책본부의 가장 큰 방은 조직국이 아니라 자원봉사자 접수처였다. 명부에 이름을 올린 사람은 서른한만 명이었다. 당원보다 많았다. 그들은 각자 자기 동네의 투표소 위치를 외웠고, 주말마다 시장 입구에 접이식 탁자를 폈다.\n\n'
   '선거 운동은 위에서 내려온 지시보다 아래에서 올라온 제안으로 굴러갔다. 공단 앞 출근길 인사를 처음 제안한 것도, 전역병들의 지역 순회를 짠 것도 자원봉사자 단체 대화방이었다. 본부는 그 대화방의 제안을 매일 아침 회의에서 읽었다.\n\n'
   '개표 방송이 당선을 알린 밤, 본부 직원들은 명부를 동네별로 나눠 감사 문자를 보냈다. 서른한만 통이 다 나가는 데 사흘이 걸렸다.',
   '그들이 치른 선거다.'),
}
ev3 = ['# [안내] tools/cho_war.py 가 만든다. 아래에서 위로: 사람들이 먼저 움직인 장면.', 'add_namespace = tfrkphn']
for n, (f, d, t, body, a) in UP.items():
    ev3.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = GFX_report_event_kor_party1\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{n}.a {CR(5)} }}\n}}')
open(R + 'events/TFRKPHN_cho_up_events.txt', 'w', encoding='utf-8', newline='').write(('\n'.join(ev3) + '\n').replace('\n', nl))
_t = open(_lp, encoding='utf-8-sig').read().rstrip('\r\n')
for n, (f, d, t, body, a) in UP.items():
    if f'tfrkphn.{n}.t' not in _t:
        _t += f'{nl} tfrkphn.{n}.t:0 "{t}"{nl} tfrkphn.{n}.d:0 "{esc(body)}"{nl} tfrkphn.{n}.a:0 "{a}"'
_t += nl
for c in _t: assert ('가' <= c <= '힣') or ord(c) < 128 or c in '§﻿', c
open(_lp, 'w', encoding='utf-8-sig', newline='').write(_t)
s = open(p, encoding='utf-8', newline='').read()
for n, (fs, d, t, body, a) in UP.items():
    for f in (fs if isinstance(fs, tuple) else (fs,)):
        tag = f'tfrkphn.{n} days'
        m = re.search(r'\t\tid = TFRKPHN_' + f + r'\r?\n.*?\t\tcompletion_reward = \{' + re.escape(nl), s, re.S)
        assert m, f
        blk_end = s.index(nl + '\t}', m.end())
        if tag in s[m.end():blk_end]: continue
        ins = f'\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.{n} days = {d} }} }}\t# 아래에서 위로 (cho_war.py){nl}'
        s = s[:m.end()] + ins + s[m.end():]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('up ok')
