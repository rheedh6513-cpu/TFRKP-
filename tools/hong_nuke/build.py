# 홍준표 「원전 강국」(TFRKPHN_hong_b03_43): 원전이 있는 주마다 원전 한 단계당 에너지 +2 (사용자 2026-12-06 14시 33분).
# TFR 에서 에너지는 석탄 자원이고, 원전(nuclear_reactor) 한 단계는 local_resources_coal = 12 를 낸다 (TFR_buildings.txt 340행).
# 주 동적 수정자 state_resource_coal 에 주 변수(2 또는 4)를 건다. 매달 다시 센다. 다시 돌려도 된다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def w(p, s, bom=False, crlf=False):
    if crlf: s = s.replace('\n', '\r\n')
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s)

w('common/dynamic_modifiers/TFRKPHN_hong_nuke_dynamic_modifiers.txt', '''# [안내] 원전 강국. tools/hong_nuke/build.py 가 만든다.
TFRKPHN_hong_nuke_state = {
	enable = { always = yes }
	remove_trigger = { OR = { NOT = { nuclear_reactor > 0 } NOT = { owner = { has_country_flag = TFRKPHN_hong_nuclear } } } }
	state_resource_coal = TFRKPHN_hn_nuke
}
''')
w('common/scripted_effects/TFRKPHN_hong_nuke_scripted_effects.txt', '''# [안내] 원전 강국. tools/hong_nuke/build.py 가 만든다.
TFRKPHN_hong_nuke_refresh = {
	every_owned_state = {
		if = {
			limit = { nuclear_reactor > 0 }
			if = { limit = { nuclear_reactor > 1 } set_variable = { TFRKPHN_hn_nuke = 4 } }
			else = { set_variable = { TFRKPHN_hn_nuke = 2 } }
			if = { limit = { NOT = { has_dynamic_modifier = { modifier = TFRKPHN_hong_nuke_state } } } add_dynamic_modifier = { modifier = TFRKPHN_hong_nuke_state } }
			force_update_dynamic_modifier = yes
		}
	}
}
''')
w('common/on_actions/TFRKPHN_hong_nuke_on_actions.txt', '''# [안내] 원전 강국: 새로 지은 원전도 매달 셈에 넣는다. tools/hong_nuke/build.py 가 만든다.
on_actions = {
	on_monthly = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_hong_nuclear } TFRKPHN_hong_nuke_refresh = yes }
		}
	}
}
''')
w('localisation/korean/TFRKPHN_hong_nuke_l_korean.yml', 'l_korean:\n'
  ' TFRKPHN_hong_nuke_state:0 "원전 강국"\n'
  ' TFRKPHN_hong_nuke_tt:0 "원자력 발전소가 있는 주마다 발전소 한 단계당 §G에너지 생산량 +2§!가 붙습니다. 새로 짓는 발전소도 매달 셈에 들어갑니다."\n', bom=True)

fp = R + 'common/national_focus/TFRKPHN_hong_focus.txt'
raw = open(fp, 'rb').read().decode('utf-8'); crlf = '\r\n' in raw; s = raw.replace('\r\n', '\n')
i = s.index('id = TFRKPHN_hong_b03_43\n'); j = s.index('completion_reward = {', i) + len('completion_reward = {')
if 'TFRKPHN_hong_nuclear' not in s[i:i+800]:
    s = s[:j] + '\n\t\t\tcustom_effect_tooltip = TFRKPHN_hong_nuke_tt\n\t\t\tset_country_flag = TFRKPHN_hong_nuclear\n\t\t\tTFRKPHN_hong_nuke_refresh = yes' + s[j:]
open(fp, 'wb').write((s.replace('\n', '\r\n') if crlf else s).encode('utf-8'))
print('ok')
