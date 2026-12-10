# 제3지대 정부(안철수, 심상정) 정치력 버프 (2026-12-10 21시 47분 사용자 "전체적으로 3지대에 정치력 버프좀")
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
COND = 'OR = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree has_focus_tree = TFRKPHN_sim_tree }'
def w(p, t, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(t)
w('common/dynamic_modifiers/TFRKPHN_jt_pp_dynamic_modifiers.txt', f'''# [안내] 제3지대의 협상력 (안철수, 심상정 정부 정치력 버프). tools/jt_pp/build.py 가 만든다.
TFRKPHN_jt_pp_mod = {{
	enable = {{ always = yes }}
	remove_trigger = {{ NOT = {{ {COND} }} }}
	icon = GFX_idea_TFRKP_placehold_idea
	political_power_gain = 0.5
	political_power_factor = 0.15
}}
''')
w('common/on_actions/TFRKPHN_jt_pp_on_actions.txt', f'''# [안내] 제3지대의 협상력: 예전 저장에서도 켠다. tools/jt_pp/build.py 가 만든다.
on_actions = {{
	on_daily_KOR = {{
		effect = {{
			if = {{ limit = {{ {COND} NOT = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_jt_pp_mod }} }} }} add_dynamic_modifier = {{ modifier = TFRKPHN_jt_pp_mod }} }}
			if = {{ limit = {{ has_country_flag = TFRKPHN_gov_jt_done NOT = {{ has_country_flag = TFRKPHN_gov_jt_mfix }} date < 2030.1.1 }} TFRKPHN_gov_jt_mayor_fix = yes }}
			else_if = {{ limit = {{ has_country_flag = TFRKPHN_gov_jt_done NOT = {{ has_country_flag = TFRKPHN_gov_jt_mfix }} }} set_country_flag = TFRKPHN_gov_jt_mfix }}
		}}
	}}
}}
''')
w('localisation/korean/TFRKPHN_jt_pp_l_korean.yml', '''l_korean:
 # [안내] tools/jt_pp/build.py 가 만든다.
 TFRKPHN_jt_pp_mod:0 "제3지대의 협상력"
 TFRKPHN_jt_pp_mod_desc:0 "거대 양당 어느 쪽도 과반을 쥐지 못한 국회에서, 법안 하나를 통과시키려면 정부가 직접 의원 한 명 한 명을 설득해야 합니다. 제3지대 정부는 그 협상을 가장 많이 해 본 사람들로 꾸려졌습니다."
''', bom=True)
print('ok')
