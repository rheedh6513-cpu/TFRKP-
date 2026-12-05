# 이낙연 중점 6 「개혁구성하기」가 여는 결정 탭 「국민생활기준 2030」 (사용자 2026-12-05 21시 24분 "이낙연 관련 이름으로 개혁탭 열리게, 총 1,2,3,4단계로 나눠짐").
# 이름과 분야는 이낙연이 2021년 2월 2일 국회 교섭단체 대표연설에서 제안한 「국민생활기준 2030」(최저기준 보장, 적정기준 지향).
# 단계마다 결정 하나: 앞 단계를 끝내야 다음 단계가 열린다. 시행에 날이 걸리고(days_remove), 끝나면 효과.
# 설명과 효과 글은 Claude가 쓴 것. 실제 제안 항목: 범국민특별위원회, 아동수당 만 18세까지, 온종일 돌봄 40%, 전국민 상병수당, 전국민고용보험, 산업안전보건청, 대도시권 주택 공급, 기초학력 지원.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def W(p, s, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='').write(s.replace('\n', '\r\n'))
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
MS = lambda n: f'custom_effect_tooltip = TFRKPHN_nak_ms_add{n}_tt hidden_effect = {{ add_to_variable = {{ TFRKPHN_nak_ms = {n} }} TFRKPHN_nak_ms_refresh = yes }}'
GOV = lambda n: f'custom_effect_tooltip = TFRKPHN_nak_gov_add{n}_tt hidden_effect = {{ add_to_variable = {{ TFRKPHN_nak_gov = {n} }} TFRKPHN_nak_ms_refresh = yes }}'
LIQ = lambda n: (f'set_temp_variable = {{ income_trigger_temp_var = {n} }} has_income_with_inflation_greater_than_or_equals = yes', f'set_temp_variable = {{ income_var_temp = -{n} }} add_income_with_inflation = yes')
# (단계, 이름, 정치력, 유동성, 시행 날, 설명, 끝난 뒤 효과, 효과 글)
S = [
 (1, '범국민특별위원회', 50, 0, 30,
  '노동계와 재계, 시민사회와 지방정부가 한 탁자에 앉는 국민생활기준 2030 범국민특별위원회를 꾸립니다. 소득과 주거, 의료와 돌봄, 교육과 노동에서 국가가 지킬 최저기준과 국민이 바랄 적정기준을 정하는 것이 이 위원회의 일입니다.',
  GOV(5), ''),
 (2, '소득과 돌봄', 75, 20, 60,
  '아동수당을 만 18세까지 넓히고, 청년의 최저 생활을 보장합니다. 맞벌이 부모를 위해 온종일 돌봄을 받는 아이의 비율을 40%까지 끌어올립니다.',
  'add_stability = 0.03 ' + MS(10), ''),
 (3, '노동과 의료', 100, 0, 60,
  '아파서 쉬어도 생활비 걱정이 없도록 전국민 상병수당을 도입하고, 고용보험을 모든 일하는 사람에게 넓힙니다. 일터에서 죽고 다치는 일을 막기 위해 산업안전보건청을 세웁니다.',
  'add_stability = 0.03 add_manpower = 10000 ' + MS(10), ''),
 (4, '주거와 교육', 100, 30, 90,
  '서울과 대도시권에 좋은 집을 크게 늘려 공급하고 주택의 공공성을 높입니다. 학교에는 디지털 교육 기반과 기초학력 지원 인력을 들여, 누구도 배움에서 밀려나지 않게 합니다.\n\n§Y네 단계를 모두 마치면 국민정신 국민생활기준 2030을 얻습니다.§!',
  'add_ideas = TFRKPHN_nak_rf_done ' + MS(15) + ' ' + GOV(10), ''),
]
D = ['# [안내] 이낙연 정부 결정 탭 「국민생활기준 2030」. tools/nak_rf/build.py 가 만든다.', 'TFRKPHN_nak_rf_category = {']
for n, nm, pp, liq, days, desc, eff, _ in S:
    vis = f'check_variable = {{ TFRKPHN_nak_rf = {n - 1} }}'
    av = (LIQ(liq)[0] if liq else '')
    pay = (LIQ(liq)[1] + ' ' if liq else '')
    D.append(f'''	TFRKPHN_nak_rf_{n} = {{
		icon = GFX_decision_generic_welfare
		cost = {pp}
		fire_only_once = yes
		days_remove = {days}
		visible = {{ {vis} }}
		available = {{ {av} }}
		complete_effect = {{ {pay}custom_effect_tooltip = TFRKPHN_nak_rf_start_tt }}
		remove_effect = {{ set_variable = {{ TFRKPHN_nak_rf = {n} }} set_variable = {{ TFRKPHN_nak_rf_f = {n + 1} }} {eff} }}
		ai_will_do = {{ factor = 1 }}
	}}''')
D.append('}')
W('common/decisions/TFRKPHN_nak_rf_decisions.txt', '\n'.join(D) + '\n')
W('common/decisions/categories/TFRKPHN_nak_rf_category.txt', '''# [안내] tools/nak_rf/build.py 가 만든다. 중점 6 「개혁구성하기」를 끝내면 열린다.
TFRKPHN_nak_rf_category = {
	icon = generic_political_actions
	priority = 214
	scripted_gui = TFRKPHN_nak_rf_gui	# 피라미드 (tools/nak_rf/pyramid.py, 사용자 21시 25분)
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_nak_rf_open }
	visible_when_empty = yes
}
''')
W('common/ideas/TFRKPHN_nak_rf_ideas.txt', '''# [안내] tools/nak_rf/build.py 가 만든다.
ideas = {
	country = {
		TFRKPHN_nak_rf_done = {
			picture = GFX_idea_KOR_dpk_lead_pre_lee_idea
			allowed = { always = no }
			allowed_civil_war = { always = yes }
			modifier = {
				stability_factor = 0.05
				monthly_population = 0.1
				consumer_goods_factor = 0.02
			}
		}
	}
}
''')
STAGE = '[?TFRKPHN_nak_rf|0]'
L = ['l_korean:', ' # [안내] 이낙연 결정 탭 국민생활기준 2030. tools/nak_rf/build.py 가 만든다. 글은 Claude가 실제 2021년 제안을 바탕으로 쓴 것.',
 ' TFRKPHN_nak_rf_category:0 "국민생활기준 2030"',
 f' TFRKPHN_nak_rf_category_desc:0 "소득, 주거, 의료, 돌봄, 교육, 노동에서 국가가 국민생활의 최저기준을 보장하고 적정기준을 지향합니다.\\n\\n지금 §Y{STAGE}§! / 4단계를 마쳤습니다. 한 단계를 시작하면 정해진 날 동안 시행한 뒤 효과가 나고 다음 단계가 열립니다. 마친 단계만큼 피라미드가 아래에서부터 채워집니다."',
 ' TFRKPHN_nak_rf_start_tt:0 "시행에 들어갑니다. 시행이 끝나면 효과가 나고 다음 단계가 열립니다."',
 ' TFRKPHN_nak_rf_open_tt:0 "결정 탭 §Y국민생활기준 2030§!이 열립니다. 네 단계로 나뉜 개혁을 차례로 시행합니다."',
 ' TFRKPHN_nak_rf_done:0 "국민생활기준 2030"',
 ' TFRKPHN_nak_rf_done_desc:0 "국가가 국민생활의 최저기준을 보장합니다."',
 ' TFRKPHN_nak_b01_06_desc:0 "정부는 흩어진 개혁 과제를 하나의 틀로 묶습니다. 이름은 국민생활기준 2030입니다. 2030년까지 국민 누구나 누려야 할 삶의 바닥을 국가가 정하고 책임진다는 약속입니다.\\n\\n개혁은 네 단계로 나뉩니다. 위원회를 꾸리고, 소득과 돌봄, 노동과 의료, 주거와 교육 순서로 나아갑니다."']
for n, nm, pp, liq, days, desc, eff, _ in S:
    L += [f' TFRKPHN_nak_rf_{n}:0 "{n}단계: {nm}"', f' TFRKPHN_nak_rf_{n}_desc:0 "{esc(desc)}"']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§' for ch in s), s
W('localisation/korean/replace/zzzzz_TFRKPHN_nak_rf_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
# 중점 6
p = R + 'common/national_focus/TFRKPHN_nak_focus.txt'; s = open(p, encoding='utf-8', newline='').read()
a = '\t\t\t# 개혁구성하기 (nak_tree2.py)\r\n\t\t\tadd_political_power = 25\r\n'
b = '\t\t\t# 개혁구성하기: 결정 탭 국민생활기준 2030 (tools/nak_rf)\r\n\t\t\tcustom_effect_tooltip = TFRKPHN_nak_rf_open_tt\r\n\t\t\thidden_effect = { set_country_flag = TFRKPHN_nak_rf_open set_variable = { TFRKPHN_nak_rf = 0 } set_variable = { TFRKPHN_nak_rf_f = 1 } }\r\n'
old_b = b.replace(' set_variable = { TFRKPHN_nak_rf_f = 1 }', '')
if a in s: s = s.replace(a, b)
elif old_b in s: s = s.replace(old_b, b)
assert b in s
open(p, 'w', encoding='utf-8', newline='').write(s)
import subprocess; subprocess.run(['python3', R + 'tools/nak_rf/pyramid.py'], check=True)
print('ok')
