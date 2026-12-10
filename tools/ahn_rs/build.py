# 안철수 중점 연구 속도 보너스 + 지도자 설명 (2026-12-10 21시 59분 사용자 "안철수 중점에 연구속도 보너스좀 팍팍줘 / 그리고 안철수 지도자설명")
# 다시 돌려도 된다 (# ahn_rs 표시 줄을 지우고 다시 넣는다). ahn_y1/y2/pol 도구를 다시 돌린 뒤에는 이것도 다시 돌린다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
MARK = '# ahn_rs'
F = 'TFRKPHN_ahn_cheol_soo_'
RS = {'t04': 5, 't06': 5, 't07': 3, 't08': 3, 'e1': 4, 'p3': 4, 'p10': 5, 'q4': 7, 'q5': 7, 'q6': 5, 'q7': 5, 'q8': 3}
def w(p, t, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(t)
p = 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
s = open(R + p, encoding='utf-8').read()
s = ''.join(l for l in s.splitlines(True) if MARK not in l)
for k, v in RS.items():
    m = re.search(r'\t\tid = ' + F + k + r'\b.*?\n\t\tcompletion_reward = \{[^\n]*\n', s, re.S)
    assert m, k
    add = f'\t\t\tcustom_effect_tooltip = TFRKPHN_ahn_rs_{v}_tt\t{MARK}\n\t\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_ahn_rs = {v / 100} }} TFRKPHN_ahn_rs_on = yes }}\t{MARK}\n'
    s = s[:m.end()] + add + s[m.end():]
w(p, s)
w('common/dynamic_modifiers/TFRKPHN_ahn_rs_dynamic_modifiers.txt', f'''# [안내] 안철수 정부의 과학기술 우선 (중점마다 연구 속도가 쌓인다). tools/ahn_rs/build.py 가 만든다.
TFRKPHN_ahn_rs_mod = {{
	enable = {{ always = yes }}
	remove_trigger = {{ NOT = {{ has_focus_tree = TFRKPHN_ahn_cheol_soo_tree }} }}
	icon = GFX_idea_TFRKP_placehold_idea
	research_speed_factor = TFRKPHN_ahn_rs
}}
''')
retro = ''.join(f'\t\tif = {{ limit = {{ has_completed_focus = {F}{k} }} add_to_variable = {{ TFRKPHN_ahn_rs = {v / 100} }} }}\n' for k, v in RS.items())
w('common/scripted_effects/TFRKPHN_ahn_rs_scripted_effects.txt', f'''# [안내] tools/ahn_rs/build.py 가 만든다.
TFRKPHN_ahn_rs_on = {{
	set_country_flag = TFRKPHN_ahn_rs_init
	if = {{ limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_ahn_rs_mod }} }} }} add_dynamic_modifier = {{ modifier = TFRKPHN_ahn_rs_mod }} }}
	force_update_dynamic_modifier = yes
}}
# 예전 저장: 이미 끝낸 중점의 몫을 한 번 더해 준다
TFRKPHN_ahn_rs_retro = {{
	if = {{ limit = {{ NOT = {{ has_variable = TFRKPHN_ahn_rs }} }} set_variable = {{ TFRKPHN_ahn_rs = 0 }} }}
{retro}	TFRKPHN_ahn_rs_on = yes
}}
TFRKPHN_ahn_leader_desc_set = {{
	set_country_flag = TFRKPHN_ahn_desc_set
	set_country_leader_description = {{ ideology = market_liberal desc = TFRKPHN_ahn_leader_desc }}
}}
''')
w('common/on_actions/TFRKPHN_ahn_rs_on_actions.txt', '''# [안내] tools/ahn_rs/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree NOT = { has_country_flag = TFRKPHN_ahn_rs_init } } TFRKPHN_ahn_rs_retro = yes }
			if = { limit = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree has_country_flag = TFRKPHN_e21_ahn NOT = { has_country_flag = TFRKPHN_ahn_desc_set } } TFRKPHN_ahn_leader_desc_set = yes }
			# 제3지대 연합: 사회민주주의(정의당)와 연정. 연합이 깨지거나 정의당이 떠나면 연정에서도 나간다 (2026-12-10 22시 8분 사용자)
			if = { limit = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree has_government = market_liberal NOT = { has_country_flag = TFRKPHN_ahn_sd_coal } NOT = { has_country_flag = TFRKPHN_ahn_coal_ended } NOT = { has_country_flag = TFRKPHN_ahn_jp_left } }
				set_country_flag = TFRKPHN_ahn_sd_coal
				set_temp_variable = { coalition_partner_var_temp = token:social_democrat } add_to_coalition = yes
			}
			if = { limit = { has_country_flag = TFRKPHN_ahn_sd_coal OR = { has_country_flag = TFRKPHN_ahn_coal_ended has_country_flag = TFRKPHN_ahn_jp_left NOT = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree } NOT = { has_government = market_liberal } } }
				clr_country_flag = TFRKPHN_ahn_sd_coal
				if = { limit = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree has_government = market_liberal } end_coalition = yes }
			}
		}
	}
}
''')
DESC = ('출생: 1962년 2월 26일\\n출생지: 부산광역시\\n\\n'
 '안철수는 부산에서 의사의 아들로 태어나 서울대학교 의과대학을 졸업하고 같은 대학원에서 의학 박사 학위를 받았습니다. 의대 박사 과정에 있던 1988년, 자기 컴퓨터에 들어온 브레인 바이러스를 직접 분석해 국내 첫 백신 프로그램 V3의 뿌리가 된 프로그램을 만들었습니다. 그 뒤 일곱 해 동안 낮에는 의학을 공부하고 새벽에는 백신을 고쳐 무료로 나눠 주었습니다.\\n\\n'
 '해군 군의관으로 복무를 마친 뒤 1995년 안철수컴퓨터바이러스연구소를 세웠습니다. 2005년 대표 자리에서 물러나 미국에서 경영학을 공부했고, 돌아와서는 카이스트 석좌교수와 서울대학교 융합과학기술대학원장을 지냈습니다.\\n\\n'
 '2011년 서울시장 보궐선거를 앞두고 박원순에게 후보를 양보하며 정치 한복판에 들어섰습니다. 2012년 대통령 선거에 무소속으로 나섰다가 물러났고, 2013년 서울 노원구 병 보궐선거에서 국회의원이 됐습니다. 2014년 새정치민주연합 공동대표를 지냈으며, 2016년에는 국민의당을 만들어 총선에서 서른여덟 석을 얻었습니다. 2017년 대통령 선거에서는 21.4퍼센트로 3위를 했습니다.\\n\\n'
 '대통령이 탄핵으로 물러난 뒤 치른 선거에서 그는 제3지대 단일 후보로 나서 당선됐습니다. 국회에는 여당이라 부를 만한 의석이 없고, 그가 가진 것은 숫자를 읽는 버릇과 오래 고쳐 써 온 사람의 끈기입니다.')
w('localisation/korean/TFRKPHN_ahn_rs_l_korean.yml', 'l_korean:\n # [안내] tools/ahn_rs/build.py 가 만든다.\n TFRKPHN_ahn_rs_mod:0 "과학기술 우선"\n TFRKPHN_ahn_rs_mod_desc:0 "의사이자 개발자, 창업자였던 대통령은 예산 회의에서 연구개발 항목부터 봅니다. 중점을 끝낼 때마다 연구 속도가 쌓입니다."\n'
  + ''.join(f' TFRKPHN_ahn_rs_{v}_tt:0 "§Y과학기술 우선§!: 연구 속도 §G+{v}%§!"\n' for v in sorted(set(RS.values())))
  + f' TFRKPHN_ahn_leader_desc:0 "{DESC}"\n', bom=True)
print('ok', sum(RS.values()))
