# 위원회(ROK) 대아대전 중점 트리와 결정 탭 「제2차 조국해방전쟁」 (사용자 2026-12-05 20시 23분 "위원회쪽 대아대전 중점은 본편 2차 조국해방전쟁으로").
# 본편 KP 의 이상훈 민중민주당 대아대전 줄기(KOR_lee_reds_focus_37~41, 결정 분류 KOR_lee_reds_dprk)를 본떴다.
# 본편에서는 중국과 싸우지만, 여기서 위원회는 EADI 쪽이고 상대는 구국군(KOR)과 PDTO 다. 그래서 효과와 글은 새로 썼고 그림만 본편 것을 쓴다.
# 갈라지는 날(TFRKPHN_ljh_cw_start, tools/ljh_pre/build.py) ROK 가 이 트리를 불러온다.
# 기준: 실명 정당과 실존 인물에게 지어낸 죄 없음, 사람이 죽는 일은 쓰지 않는다. 노래 가사는 쓰지 않는다 (본편 설명의 가사 줄도 옮기지 않는다).
# 몸글은 해라체, 중점과 결정 설명은 합니다체. 글꼴: 한글, ASCII, § 만.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
W = lambda p, s, enc='utf-8': open(R + p, 'w', encoding=enc, newline='\n').write(s)

F = []
def f(i, x, y, cost, icon, pre, name, desc, eff, avail=''):
    F.append((i, x, y, cost, icon, pre, name, desc, eff, avail))

ROOT_AV = 'original_tag = ROK'
f('root', 6, 0, 1, 'GFX_KOR_lee_reds_focus_37', [], '제2차 조국해방전쟁',
  '위원회는 남쪽의 구국군을 외세의 꼭두각시라 부르고, 이 전쟁을 두 번째 조국해방전쟁이라 이름 붙였습니다. 수도권의 공장과 철도, 방송이 모두 전쟁을 향해 돌아갑니다.\n\n§Y결정 탭 제2차 조국해방전쟁이 열립니다.§!',
  'add_ideas = TFRKPHN_rok_nlw set_country_flag = TFRKPHN_rok_gaw_dec country_event = { id = tfrkphn.7511 days = 1 }')
# 왼쪽: 군
f('m1', 2, 1, 7, 'GFX_goal_generic_defence', [['root']], '수도권 방어선',
  '평택에서 이천을 거쳐 원주로 이어지는 선에 진지를 팝니다. 구국군이 먼저 올라오면 이 선에서 막아야 합니다.',
  '1041 = { add_building_construction = { type = bunker level = 2 province = { all_provinces = yes limit_to_border = yes } instant_build = yes } } '
  '871 = { add_building_construction = { type = bunker level = 1 province = { all_provinces = yes limit_to_border = yes } instant_build = yes } }')
f('m2', 2, 2, 7, 'GFX_goal_generic_army_doctrines', [['m1']], '유신회 돌격대',
  '유신회 장교들이 돌격대를 꾸립니다. 젊고 거칠며, 위원회보다 자기 지휘관의 말을 먼저 듣는 부대입니다.',
  'army_experience = 25 division_template = { name = "Yusinhoe Dolgyeokdae" regiments = { motorized = { x = 0 y = 0 } motorized = { x = 0 y = 1 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { engineer = { x = 0 y = 0 } } } '
  '1041 = { create_unit = { division = "division_template = \\"Yusinhoe Dolgyeokdae\\" start_experience_factor = 0.5 start_equipment_factor = 0.9" owner = ROK count = 2 } }')
f('m3', 0, 3, 7, 'GFX_goal_generic_attack', [['m2']], '남쪽으로',
  '방어선 뒤에 웅크려서는 이길 수 없습니다. 위원회는 충청을 넘어 내려갈 공세 계획을 세웁니다.',
  'add_timed_idea = { idea = TFRKPHN_rok_south days = 180 }', 'has_war_with = KOR')
f('m4', 4, 3, 7, 'GFX_goal_generic_military_sphere', [['m2']], '북에서 온 고문단',
  '북에서 온 군사 고문단이 참모부에 들어옵니다. 그들이 가져온 것은 지도와 교범, 그리고 인민군 부대를 받아들일 수 있다는 약속입니다.\n\n§Y결정 탭에서 근위사단 편성을 할 수 있습니다.§!',
  'army_experience = 15 set_country_flag = TFRKPHN_rok_kpa_ok')
# 가운데: 산업
f('e1', 6, 1, 7, 'GFX_goal_generic_construct_mil_factory', [['root']], '공장은 전선으로',
  '노동자 관리위원회가 다스리는 공장들이 전시 생산으로 바뀝니다. 냉장고를 찍던 라인에서 탄피가 나옵니다.',
  'random_owned_controlled_state = { limit = { free_building_slots = { building = arms_factory size > 1 include_locked = yes } } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }')
f('e2', 6, 2, 7, 'GFX_goal_generic_construct_infrastructure', [['e1']], '경인 철도 군사화',
  '경인선과 경원선의 화물 열차가 위원회 군사부의 시간표를 따릅니다. 승객은 다음 열차를 기다려야 합니다.',
  '1041 = { add_building_construction = { type = infrastructure level = 1 instant_build = yes } } add_political_power = 50')
f('e3', 6, 3, 7, 'GFX_goal_generic_manpower', [['e2']], '전민 동원',
  '적위대와 민중위원회가 징집 명단을 만듭니다. 열여덟 살부터 마흔다섯 살까지, 동네마다 소집 통지서가 붙습니다.',
  'add_manpower = 60000 add_stability = -0.05 add_war_support = 0.05')
# 오른쪽: EADI
f('d1', 10, 1, 7, 'GFX_goal_generic_allies_build_infantry', [['root']], 'EADI 연합 지휘부',
  '산둥과 서울 사이에 연락 장교들이 오갑니다. 위원회는 동맹의 지휘 체계 안으로 들어가고, 그 대가로 장비를 받습니다.',
  'army_experience = 15 if = { limit = { country_exists = PRC } add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = PRC } add_equipment_to_stockpile = { type = artillery_equipment amount = 200 producer = PRC } }')
f('d2', 10, 2, 7, 'GFX_goal_generic_air_fighter', [['d1']], '서해의 하늘',
  '서해 건너 비행장에서 뜬 동맹의 전투기가 수도권 하늘을 지킵니다. 위원회의 조종사들은 그 편대 뒤에서 배웁니다.',
  'air_experience = 25')
f('d3', 10, 3, 7, 'GFX_goal_generic_navy_doctrines_tactics', [['d2']], '인천 보급로',
  '인천항이 동맹의 보급선을 받습니다. 부두 노동자들은 밤에도 하역을 멈추지 않습니다.',
  'if = { limit = { country_exists = PRC } add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = PRC } } navy_experience = 15')
# 마지막
f('f1', 6, 4, 10, 'GFX_KOR_lee_reds_focus_40', [['m3', 'm4'], ['e3'], ['d3']], '남조선을 해방하라',
  '위원회는 남쪽 땅 모두가 해방되어야 할 땅이라고 선언합니다. 구국군과 손잡은 외국 군대도 이제 위원회의 적입니다.',
  'every_state = { limit = { is_owned_by = KOR } add_claim_by = ROK } swap_ideas = { remove_idea = TFRKPHN_rok_nlw add_idea = TFRKPHN_rok_nlw2 }', 'has_war_with = KOR')
f('f2', 6, 5, 10, 'GFX_KOR_lee_reds_focus_41', [['f1']], '통일 조국',
  '부산까지 내려가는 날, 위원회는 반도 전체에 민중위원회를 세우겠다고 약속합니다. 그 약속을 믿는 사람도, 두려워하는 사람도 있습니다.',
  'add_war_support = 0.1 add_stability = 0.05 add_political_power = 100', 'has_war_with = KOR')

o = ['# [안내] 위원회 대아대전 중점 트리 「제2차 조국해방전쟁」. tools/rok_gaw/build.py 가 만든다.', 'focus_tree = {',
     '\tid = TFRKPHN_rok_gaw_tree', '\tcountry = { factor = 0 }', '\tdefault = no', '\tcontinuous_focus_position = { x = 50 y = 900 }']
for i, x, y, cost, icon, pre, name, desc, eff, av in F:
    o += ['\tfocus = {', f'\t\tid = TFRKPHN_rokg_{i}', f'\t\ticon = {icon}', f'\t\tx = {x}', f'\t\ty = {y}', f'\t\tcost = {cost}']
    for grp in pre:
        o.append('\t\tprerequisite = { ' + ' '.join(f'focus = TFRKPHN_rokg_{p}' for p in grp) + ' }')
    o += [f'\t\tavailable = {{ {ROOT_AV} {av} }}', '\t\tai_will_do = { factor = 3 }', f'\t\tcompletion_reward = {{ {eff} }}', '\t}']
o.append('}')
W('common/national_focus/TFRKPHN_rok_gaw_focus.txt', '\n'.join(o) + '\n')

W('common/ideas/TFRKPHN_rok_gaw_ideas.txt', '''# [안내] 위원회 대아대전 국민정신. tools/rok_gaw/build.py 가 만든다. 그림은 본편 「민족해방전쟁」.
ideas = {
	country = {
		TFRKPHN_rok_nlw = {
			picture = KOR_reds_national_liberation_war
			allowed = { always = no }
			targeted_modifier = { tag = KOR attack_bonus_against = 0.1 defense_bonus_against = 0.1 }
			modifier = { war_support_factor = 0.1 army_core_defence_factor = 0.15 }
		}
		TFRKPHN_rok_nlw2 = {
			picture = KOR_reds_national_liberation_war
			allowed = { always = no }
			targeted_modifier = { tag = KOR attack_bonus_against = 0.2 defense_bonus_against = 0.15 }
			modifier = { war_support_factor = 0.15 army_core_defence_factor = 0.15 army_core_attack_factor = 0.1 }
		}
		TFRKPHN_rok_south = {
			picture = generic_army_bonus
			allowed = { always = no }
			modifier = { army_attack_factor = 0.05 planning_speed = 0.2 }
		}
	}
}
''')

# ── 결정 탭 (본편 KOR_lee_reds_dprk 을 본뜸) ──
VIS = 'visible = { hidden_trigger = { has_country_flag = TFRKPHN_rok_gaw_dec } }'
AI = 'ai_will_do = { factor = 1 modifier = { factor = 3 has_war = yes } }'
XP10 = 'custom_cost_trigger = { has_army_experience > 10 } custom_cost_text = KOR_lee_reds_gaw_army_experience_cost_10 complete_effect = { army_experience = -10 }'
CP10 = 'custom_cost_trigger = { command_power > 10 } custom_cost_text = KOR_lee_reds_gaw_command_power_cost_10 complete_effect = { add_command_power = -10 }'
CP25 = 'custom_cost_trigger = { command_power > 25 } custom_cost_text = KOR_lee_reds_gaw_command_power_cost_25 complete_effect = { add_command_power = -25 }'
ICON = 'GFX_decision_icon_KOR_lee_reds_army_dprk_descion_icon'
D = []
def dec(k, cost, days, extra, eff, name, desc, vis=VIS):
    D.append((k, cost, days, extra, eff, name, desc, vis))
GIVER = 'if = { limit = { country_exists = PRK } add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 20000 producer = PRK } add_equipment_to_stockpile = { type = light_mechanized_equipment_1 amount = 300 producer = PRK } } else = { add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 20000 producer = ROK } }'
dec('TFRKPHN_rokd_ind', 40, 60, 'available = { owns_state = 1041 } highlight_states = { highlight_state_targets = { state = 1041 } } modifier = { civilian_factory_use = 1 } ' + XP10,
    '1041 = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }',
    '긴급 산업 전환', '서울의 민수 공장 일부를 군수 공장으로 바꿉니다. 바꾸는 동안 민수 공장 하나를 씁니다.')
dec('TFRKPHN_rokd_kpa_eq', 35, 30, XP10, GIVER, '북의 물자 지원',
    '북에 소총과 장갑차를 요청합니다. 북이 없으면 남은 창고를 털어 채웁니다.')
dec('TFRKPHN_rokd_stock', 40, 30, XP10,
    'add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 1000 producer = ROK } add_equipment_to_stockpile = { type = spaa_equipment amount = 150 producer = ROK } add_equipment_to_stockpile = { type = light_mechanized_equipment_1 amount = 200 producer = ROK }',
    '치장물자 복원', '수도권 동원 사단 창고에 잠들어 있던 장비를 꺼내 손봅니다.')
dec('TFRKPHN_rokd_redeploy', 35, 30, CP10,
    'add_war_support = 0.15 if = { limit = { country_exists = PRC } give_military_access = PRC }',
    '수도군단 재배치 계획', '수도권의 군단들을 충청 전선 쪽으로 다시 배치합니다. 동맹군이 지나갈 길도 엽니다.')
dec('TFRKPHN_rokd_guards', 120, 70, CP25,
    'division_template = { name = "Guards Division" priority = 1 regiments = { motorized = { x = 0 y = 0 } motorized = { x = 0 y = 1 } motorized = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } infantry = { x = 1 y = 3 } light_mechanized = { x = 2 y = 0 } light_mechanized = { x = 2 y = 1 } } support = { engineer = { x = 0 y = 0 } spaa_company = { x = 0 y = 1 } logistics_company = { x = 0 y = 2 } apc_company = { x = 0 y = 3 } } } set_country_flag = TFRKPHN_rok_guards_ready',
    '근위사단 편성', '북에서 온 고문단의 교범대로 근위사단의 틀을 짭니다.\\n§Y근위사단 사단 편제가 생기고, 인민군 부대를 받을 수 있습니다.§!',
    'visible = { hidden_trigger = { has_country_flag = TFRKPHN_rok_gaw_dec has_country_flag = TFRKPHN_rok_kpa_ok } }')
KPA = [('105', 'Ryu Kyong Su 105th Tank Division', '근위 서울 류경수 제105땅크사단', 'modern_armor = { x = 0 y = 0 } modern_armor = { x = 0 y = 1 } modern_armor = { x = 1 y = 0 } modern_armor = { x = 1 y = 1 } mechanized = { x = 2 y = 0 } mechanized = { x = 2 y = 1 } mechanized = { x = 2 y = 2 } modern_sp_artillery_brigade = { x = 3 y = 0 }', 'engineer = { x = 0 y = 0 } logistics_company = { x = 0 y = 1 } armored_car_recon = { x = 0 y = 2 }'),
       ('2', 'Kang Kon 2nd Infantry Division', '근위 강건 제2보병사단', 'infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } motorized = { x = 2 y = 0 } motorized = { x = 2 y = 1 }', 'engineer = { x = 0 y = 0 } artillery = { x = 0 y = 1 } logistics_company = { x = 0 y = 2 }'),
       ('3', 'Seoul 3rd Infantry Division', '근위 서울 제3보병사단', 'infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } motorized = { x = 2 y = 0 } motorized = { x = 2 y = 1 }', 'engineer = { x = 0 y = 0 } artillery = { x = 0 y = 1 } logistics_company = { x = 0 y = 2 }')]
for n, tn, kn, reg, sup in KPA:
    dec(f'TFRKPHN_rokd_kpa_{n}', 50, 10, 'available = { country_exists = PRK } ' + CP25,
        f'division_template = {{ name = "{tn}" priority = 1 regiments = {{ {reg} }} support = {{ {sup} }} }} '
        f'capital_scope = {{ create_unit = {{ division = "name = \\"{tn}\\" division_template = \\"{tn}\\" start_manpower_factor = 0.5 start_experience_factor = 0.4 start_equipment_factor = 0.8" owner = ROK count = 1 }} }}',
        f'§Y인민군 지원§! {kn}', f'북이 {kn}를 지원군으로 보냅니다. 사단은 위원회 군의 지휘를 받습니다.',
        'visible = { hidden_trigger = { has_country_flag = TFRKPHN_rok_gaw_dec has_country_flag = TFRKPHN_rok_guards_ready } }')
dec('TFRKPHN_rokd_vol', 50, 30, 'available = { country_exists = PRC } ' + CP10,
    'division_template = { name = "Jaejung Dongpo Jiwonbyeong" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { artillery = { x = 0 y = 0 } } } '
    'capital_scope = { create_unit = { division = "division_template = \\"Jaejung Dongpo Jiwonbyeong\\" start_experience_factor = 0.2 start_equipment_factor = 0.8" owner = ROK count = 2 } }',
    '§C동원§! 재중동포 지원병', '동북의 조선족 마을에서 지원병을 모읍니다. 두 개 사단이 인천으로 들어옵니다.')
dec('TFRKPHN_rokd_camp', 50, 120, '',
    '', '§Y캠페인§!: 외국 군대는 물러가라', '위원회 방송이 밤낮으로 같은 말을 되풀이합니다. 남쪽에 들어온 외국 군대는 물러가라. 120일 동안 아래 효과를 받습니다.')

o = ['# [안내] 위원회 결정 탭 「제2차 조국해방전쟁」. tools/rok_gaw/build.py 가 만든다. 본편 KOR_lee_reds_dprk 을 본떴다.', 'TFRKPHN_rok_gaw_cat = {']
for k, cost, days, extra, eff, name, desc, vis in D:
    if k == 'TFRKPHN_rokd_camp':
        o.append(f'\t{k} = {{\n\t\ticon = {ICON}\n\t\tcost = {cost}\n\t\tfire_only_once = no\n\t\tdays_remove = {days}\n\t\tdays_re_enable = 120\n\t\t{vis}\n'
                 '\t\tmodifier = { army_org_factor = 0.05 army_morale_factor = 0.1 planning_speed = 0.1 land_reinforce_rate = 0.02 }\n'
                 f'\t\t{AI}\n\t}}')
        continue
    o.append(f'\t{k} = {{\n\t\ticon = {ICON}\n\t\tcost = {cost}\n\t\tai_hint_pp_cost = {cost}\n\t\tfire_only_once = yes\n\t\tdays_remove = {days}\n\t\t{vis}\n\t\t{extra}\n'
             f'\t\tremove_effect = {{ {eff} }}\n\t\t{AI}\n\t}}')
o.append('}')
W('common/decisions/TFRKPHN_rok_gaw_decisions.txt', '\n'.join(o) + '\n')
W('common/decisions/categories/TFRKPHN_rok_gaw_category.txt',
  '# [안내] tools/rok_gaw/build.py 가 만든다. 그림은 본편 「제2차 조국해방전쟁」.\nTFRKPHN_rok_gaw_cat = {\n\ticon = GFX_decision_icon_KOR_lee_reds_dprk_category\n\tpriority = 232\n\tvisible_when_empty = yes\n\tallowed = { original_tag = ROK }\n\tvisible = { has_country_flag = TFRKPHN_rok_gaw_dec }\n}\n')

# ── 사건 7511 ──
EVT = ('두 번째 이름',
  '방송국 주조정실에서 원고가 내려왔다. 맨 위에 적힌 제목은 제2차 조국해방전쟁이었다. 아나운서는 원고를 두 번 읽었다. 첫 번째 조국해방전쟁이 무엇을 가리키는 말인지 그는 알았고, 그 말이 서울의 방송에서 나간 적이 한 번도 없다는 것도 알았다.\n\n'
  '여덟 시 뉴스는 그 제목으로 시작했다. 남쪽의 구국군은 외국 군대를 끌어들인 반역 무리이며, 위원회는 조국의 남반부를 해방할 것이다. 화면 아래로 동원 대상 연령이 흘렀다.\n\n'
  '방송이 끝나고 아나운서는 분장실에서 오래 앉아 있었다. 감독관이 들어와 내일 원고를 건넸다. 제목은 같았다.',
  '전쟁에 이름이 붙었다.')
W('events/TFRKPHN_rok_gaw_events.txt', '# [안내] tools/rok_gaw/build.py 가 만든다.\nadd_namespace = tfrkphn\n\ncountry_event = {\n\tid = tfrkphn.7511\n\ttitle = tfrkphn.7511.t\n\tdesc = tfrkphn.7511.d\n\tpicture = GFX_TFRKPHN_angry_rally\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = { name = tfrkphn.7511.a }\n}\n')

L = ['l_korean:', ' # [안내] 위원회 대아대전 중점과 결정. tools/rok_gaw/build.py 가 만든다. 설명은 Claude가 쓴 글.',
     f' tfrkphn.7511.t:0 "{EVT[0]}"', f' tfrkphn.7511.d:0 "{esc(EVT[1])}"', f' tfrkphn.7511.a:0 "{EVT[2]}"',
     ' TFRKPHN_rok_gaw_cat:0 "제2차 조국해방전쟁"', ' TFRKPHN_rok_gaw_cat_desc:0 "위원회는 남쪽의 구국군과 그 동맹을 상대로 두 번째 조국해방전쟁을 치르고 있습니다."',
     ' TFRKPHN_rok_nlw:0 "제2차 조국해방전쟁"', ' TFRKPHN_rok_nlw_desc:0 "위원회는 이 전쟁을 남반부 해방 전쟁이라 부릅니다."',
     ' TFRKPHN_rok_nlw2:0 "남조선 해방"', ' TFRKPHN_rok_nlw2_desc:0 "위원회는 남쪽 땅 모두를 해방할 땅이라 선언했습니다."',
     ' TFRKPHN_rok_south:0 "남진 계획"', ' TFRKPHN_rok_south_desc:0 "충청을 넘어 내려갈 공세 계획입니다."']
for i, x, y, cost, icon, pre, name, desc, eff, av in F:
    L += [f' TFRKPHN_rokg_{i}:0 "{name}"', f' TFRKPHN_rokg_{i}_desc:0 "{esc(desc)}"']
for k, cost, days, extra, eff, name, desc, vis in D:
    L += [f' {k}:0 "{name}"', f' {k}_desc:0 "{desc}"']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§' for ch in s), s
W('localisation/korean/TFRKPHN_rok_gaw_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
print('ok', len(F), len(D))
