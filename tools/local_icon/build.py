# 여당, 야당 단체장 지역 변동치의 로고를 정부와 지역에 따라 바꾼다 (2026-12-10 22시 2분 사용자).
#  여당 단체장: 안철수 정부 = 국민의당 로고(_pp), 심상정 정부 = 정의당 로고(_jp). 그 밖은 원래대로 (국민의힘, 민주당).
#  야당 단체장: 그 지역 야당 단체장이 민주당 쪽이면 민주당 로고(_dp). 보수 정부에서는 늘 민주당, 제3지대 정부에서는 지선 당선 깃발로 센다.
# 효과 값은 원래 변동치와 같은 변수를 쓴다. 원래 계산(ally_apply, opp_apply)이 끝난 뒤 그림만 바꿔 끼운다.
# 그림: gfx/interface/state_modifiers/TFRKPHN_local_ally_pp.png, _jp.png (68x68). 로고 그림을 받기 전에는 원래 그림을 복사해 둔다.
import os, shutil, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def w(p, t): open(R + p, 'w', encoding='utf-8', newline='\n').write(t)
SM = 'gfx/interface/state_modifiers/'
for v in ('pp', 'jp'):
    if not os.path.exists(R + SM + f'TFRKPHN_local_ally_{v}.png'): shutil.copy(R + SM + 'TFRKPHN_local_ally.png', R + SM + f'TFRKPHN_local_ally_{v}.png')
w('interface/TFRKPHN_local_icon.gfx', 'spriteTypes = {\n' + ''.join(f'\tspriteType = {{ name = "GFX_modifiers_TFRKPHN_local_ally_{v}" texturefile = "{SM}TFRKPHN_local_ally_{v}.png" }}\n' for v in ('pp', 'jp')) + '}\n')
def mod(name, icon, var): return f'{name} = {{\n\ticon = {icon}\n\tenable = {{ is_controlled_by = KOR }}\n\tremove_trigger = {{ NOT = {{ is_owned_by = KOR }} }}\n\tstate_production_speed_buildings_factor = {var}\n}}\n'
w('common/dynamic_modifiers/TFRKPHN_local_icon_dynamic_modifiers.txt', '# [안내] 단체장 변동치의 로고 갈래. tools/local_icon/build.py 가 만든다.\n'
  + mod('TFRKPHN_local_ally_pp', 'GFX_modifiers_TFRKPHN_local_ally_pp', 'TFRKPHN_ally_bonus') + mod('TFRKPHN_local_ally_jp', 'GFX_modifiers_TFRKPHN_local_ally_jp', 'TFRKPHN_ally_bonus')
  + mod('TFRKPHN_local_opp_dp', 'GFX_modifiers_TFRKPHN_local_ally_dp', 'TFRKPHN_opp_malus'))
SEAT = {1: 1041, 2: 1409, 3: 1411, 4: 1041, 6: 525, 7: 1410, 8: 525, 9: 1041, 10: 871, 11: 525, 12: 525, 13: 869, 14: 869, 15: 870, 16: 1412, 17: 869}
H = lambda m: f'has_dynamic_modifier = {{ modifier = {m} }}'
cnt = ''.join(f'\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_jt_w{n}_d }} {s} = {{ add_to_variable = {{ TFRKPHN_oppd = 1 }} }} }}\n\t\tif = {{ limit = {{ OR = {{ has_country_flag = TFRKPHN_jt_w{n}_p has_country_flag = TFRKPHN_jt_w{n}_u has_country_flag = TFRKPHN_jt_w{n}_i }} }} {s} = {{ add_to_variable = {{ TFRKPHN_oppd = -1 }} }} }}\n' for n, s in SEAT.items())
JT = 'has_country_flag = TFRKPHN_gov_jt_done OR = { has_government = market_liberal has_government = social_democrat }'
w('common/scripted_effects/TFRKPHN_local_icon_scripted_effects.txt', f'''# [안내] tools/local_icon/build.py 가 만든다. ally_apply, opp_apply 바로 뒤에 부른다.
TFRKPHN_local_icon_pass = {{
	every_owned_state = {{ set_variable = {{ TFRKPHN_oppd = 0 }} }}
	if = {{ limit = {{ {JT} }}
{cnt}	}}
	else_if = {{ limit = {{ OR = {{ has_government = conservative has_government = nationalist }} }} every_owned_state = {{ set_variable = {{ TFRKPHN_oppd = 1 }} }} }}
	every_owned_state = {{
		# 여당 단체장
		if = {{ limit = {{ {H('TFRKPHN_local_ally_pp')} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_ally_pp }} }}
		if = {{ limit = {{ {H('TFRKPHN_local_ally_jp')} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_ally_jp }} }}
		if = {{ limit = {{ {H('TFRKPHN_local_ally')} ROOT = {{ {JT} has_focus_tree = TFRKPHN_sim_tree }} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_ally }} add_dynamic_modifier = {{ modifier = TFRKPHN_local_ally_jp }} }}
		else_if = {{ limit = {{ {H('TFRKPHN_local_ally')} ROOT = {{ {JT} }} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_ally }} add_dynamic_modifier = {{ modifier = TFRKPHN_local_ally_pp }} }}
		# 야당 단체장
		if = {{ limit = {{ {H('TFRKPHN_local_opp_dp')} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_opp_dp }} }}
		if = {{ limit = {{ {H('TFRKPHN_local_opp')} check_variable = {{ TFRKPHN_oppd > -0.5 }} ROOT = {{ OR = {{ AND = {{ {JT} }} has_government = conservative has_government = nationalist }} }} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_opp }} add_dynamic_modifier = {{ modifier = TFRKPHN_local_opp_dp }} }}
	}}
}}
''')
# 부르는 곳
p = 'common/on_actions/TFRKPHN_on_actions.txt'; s = open(R + p, encoding='utf-8').read()
a = 'TFRKPHN_ally_apply = yes TFRKPHN_opp_apply = yes }'
if 'TFRKPHN_local_icon_pass' not in s:
    assert s.count(a) == 1
    s = s.replace(a, 'TFRKPHN_ally_apply = yes TFRKPHN_opp_apply = yes TFRKPHN_local_icon_pass = yes }\nif = { limit = { NOT = { has_country_flag = TFRKPHN_local_icon_once } } set_country_flag = TFRKPHN_local_icon_once TFRKPHN_ally_apply = yes TFRKPHN_opp_apply = yes TFRKPHN_local_icon_pass = yes }\t# local_icon: 예전 저장에서도 바로')
    w(p, s)
# 여당 단체장을 확인하는 곳은 갈래도 함께 본다
OR4 = 'OR = { ' + ' '.join(H(m) for m in ('TFRKPHN_local_ally', 'TFRKPHN_local_ally_pp', 'TFRKPHN_local_ally_jp')) + ' }'
for p in ('common/decisions/TFRKPHN_allyfac_decisions.txt', 'common/decisions/categories/TFRKPHN_allyfac_decision_categories.txt'):
    s = open(R + p, encoding='utf-8').read()
    if 'TFRKPHN_local_ally_pp' not in s: w(p, s.replace(H('TFRKPHN_local_ally'), OR4))
L = R + 'localisation/korean/TFRKPHN_local_icon_l_korean.yml'
open(L, 'w', encoding='utf-8-sig', newline='\n').write('l_korean:\n # [안내] tools/local_icon/build.py 가 만든다.\n TFRKPHN_local_ally_pp:0 "$TFRKPHN_local_ally$"\n TFRKPHN_local_ally_pp_desc:0 "$TFRKPHN_local_ally_desc$"\n TFRKPHN_local_ally_jp:0 "$TFRKPHN_local_ally$"\n TFRKPHN_local_ally_jp_desc:0 "$TFRKPHN_local_ally_desc$"\n TFRKPHN_local_opp_dp:0 "$TFRKPHN_local_opp$"\n TFRKPHN_local_opp_dp_desc:0 "$TFRKPHN_local_opp_desc$"\n')
print('ok')
