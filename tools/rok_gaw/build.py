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

# 본편 대아대전 GWR 줄기 (KOR_gwr_*, 좌익 정권이면 _reds 그림과 이름) 를 그대로 본뜬다 (사용자 20시 27분 "본편 좌익정권의 대아대전때 생기는 트리").
# 자리, 선후, 서로 배타, 그림은 본편과 같고, 방향만 북과 만주에서 남쪽(구국군)으로 바꿨다. 이름은 맞는 것은 본편 그대로, 방향이 다른 것만 바꿨다.
# 본편의 동적 수정자 KOR_great_asian_war_dynamic 은 KOR 전용이라 같은 꼴의 TFRKPHN_rok_gaw_dynamic 을 따로 만든다.
F = []
def f(i, x, y, cost, pre, name, desc, eff, avail='', mx=None):
    F.append((i, x, y, cost, pre, name, desc, eff, avail, mx))
V = 'TFRKPHN_rok_gawd_'
def sv(**kw): return 'hidden_effect = { ' + ' '.join(f'set_variable = {{ {V}{k} = {v} }}' for k, v in kw.items()) + ' }'
DUMMY = lambda idea: f'effect_tooltip = {{ add_ideas = {idea} }}'
X0 = 7
f('reserve_forces', 0, 0, 3, [], '예비군 동원',
  '위원회는 수도권의 예비군을 모두 소집합니다. 적위대 완장을 찬 동원 사단들이 한강 남쪽으로 내려갑니다.\n\n§Y결정 탭 제2차 조국해방전쟁이 열립니다.§!',
  'effect_tooltip = { add_ideas = TFRKPHN_rok_gaw_dummy } ' + sv(war_support_factor=0.15, conscription_factor=0.15) + ' add_dynamic_modifier = { modifier = TFRKPHN_rok_gaw_dynamic } '
  'set_country_flag = TFRKPHN_rok_gaw_dec custom_effect_tooltip = KOR_gwr_reserve_forces_tt '
  'hidden_effect = { division_template = { name = "Dongwon Yebi Sadan" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { artillery = { x = 0 y = 0 } } } '
  '1041 = { create_unit = { division = "division_template = \\"Dongwon Yebi Sadan\\" start_experience_factor = 0.1 start_equipment_factor = 0.7" owner = ROK count = 6 } } } '
  'country_event = { id = tfrkphn.7511 hours = 6 }')
f('plan', -1, 1, 2, [['reserve_forces']], '작계 5025',
  '작계 5025는 위원회 군사부가 새로 짠 작전계획입니다. 미군도 연합사도 없이, 오직 한국군의 손으로 남쪽을 되찾는 계획입니다.',
  'add_timed_idea = { idea = TFRKPHN_rokg_plan_idea days = 90 }')
f('kill_chain', 1, 1, 2, [['reserve_forces']], '킬 체인',
  '북을 겨누던 체계가 이제 남쪽을 겨눕니다. 구국군의 지휘소와 발사대를 먼저 찾아 먼저 칩니다.',
  DUMMY('TFRKPHN_rok_gaw_dummy') + ' ' + sv(air_superiority_efficiency=0.15, ground_attack_factor=0.1, air_strategic_bomber_bombing_factor=0.1))
f('seoul_fortification', 0, 2, 3, [['reserve_forces', 'plan', 'kill_chain']], '수도권 남부 요새화',
  '평택과 안성, 이천을 잇는 선에 콘크리트를 붓습니다. 서울을 지키는 마지막 선은 한강이 아니라 이곳이어야 합니다.',
  DUMMY('TFRKPHN_rok_gaw_dummy') + ' ' + sv(production_speed_bunker_factor=0.2) + ' 1041 = { add_building_construction = { type = bunker level = 3 province = { all_provinces = yes limit_to_border = yes } instant_build = yes } }')
f('preparation_winter_war', -2, 2, 3, [['plan', 'kill_chain']], '동계전 준비',
  '소백산맥의 겨울은 길고 춥습니다. 방한복과 연료를 미리 쌓아 두지 않으면 겨울이 먼저 우리를 칠 것입니다.',
  DUMMY('TFRKPHN_rok_gaw_dummy') + ' ' + sv(max_planning_factor=0.1, winter_attrition_factor=-0.15))
f('moving_industrial', 2, 2, 5, [['plan', 'kill_chain']], '산업 시설 대피',
  '수도권 남부의 공장들은 구국군 포병의 사거리 안에 있습니다. 설비를 뜯어 강원도의 골짜기로 옮깁니다.',
  'custom_effect_tooltip = KOR_gwr_moving_industrial_tt 1041 = { remove_building = { type = industrial_complex level = 2 } } '
  '871 = { add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 1 instant_build = yes } add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }')
PRE3 = [['moving_industrial', 'preparation_winter_war', 'seoul_fortification']]
f('plan_sandong', -1, 3, 4, PRE3, '§Y어라하§!',
  '경부선을 따라 내려가는 길은 구국군도 알고 있습니다. 그렇다면 바다로 돌아 옛 백제 땅, 군산과 서천에 내립니다.',
  'add_timed_idea = { idea = TFRKPHN_rokg_landing_idea days = 120 }', 'has_war_with = KOR', 'attack_to_sanhaekuan')
f('attack_to_sanhaekuan', -3, 3, 4, PRE3, '§Y추풍령을 넘어라§!',
  '서울에서 부산으로 가는 가장 빠른 길은 언제나 추풍령이었습니다. 경부선과 경부고속도로를 따라 곧장 밀고 내려갑니다.',
  'add_timed_idea = { idea = TFRKPHN_rokg_rail_idea days = 120 }', 'has_war_with = KOR', 'plan_sandong')
f('attack_to_prc', -2, 4, 4, [['plan_sandong', 'attack_to_sanhaekuan']], '전진!',
  '대전이 눈앞에 들어왔고, 구국군은 생각보다 질겼습니다. 그래도 멈추면 지는 전쟁입니다.',
  'add_timed_idea = { idea = TFRKPHN_rokg_forward_idea days = 365 }')
f('attack_to_wonsan', 1, 3, 4, PRE3, '§R포항 폭격§!',
  '동해안 축선의 끝에는 포항이 있습니다. 항구와 제철소가 멈추면 구국군의 보급도 멈춥니다.',
  'army_experience = 10 air_experience = 15', '', 'attack_to_chongjin')
f('attack_to_chongjin', 3, 3, 4, PRE3, '§R후방 급습§!',
  '바다 건너 동맹군이 구국군을 돕기 전에, 중부 내륙을 꿰뚫어 그들의 뒤를 칩니다.',
  'army_experience = 15 add_timed_idea = { idea = TFRKPHN_rokg_raid_idea days = 90 }', '', 'attack_to_wonsan')
f('attack_to_nk', 2, 4, 4, [['attack_to_chongjin', 'attack_to_wonsan']], '민족해방',
  '통일이 목전에 다가왔습니다. 외국 군대를 끌어들인 자들만 걷어내면, 반도는 다시 하나가 됩니다.',
  'add_war_support = 0.1 add_stability = 0.03')
f('dawn_east_asia', 0, 4, 4, PRE3, '동아의 새벽',
  '미국과 일본의 그늘 아래 지낸 날들은 끝났습니다. 위원회는 동아시아의 새벽이 서울에서 시작된다고 말합니다.',
  DUMMY('TFRKPHN_rok_gaw_dummy') + ' ' + sv(industrial_capacity_factory=0.1, production_factory_max_efficiency_factor=0.1, army_morale_factor=0.1))
f('faith_in_steel', -1, 5, 4, [['dawn_east_asia']], '철통같은 믿음으로',
  '민중이 이 나라의 주인이라는 믿음은 강철처럼 단단해야 합니다. 그 믿음이 흔들리는 순간 전선도 흔들립니다.',
  DUMMY('TFRKPHN_rok_gaw_dummy') + ' ' + sv(army_core_attack_factor=0.15, army_core_defence_factor=0.15))
f('navy', 1, 5, 4, [['dawn_east_asia']], '신들의 황혼',
  '남은 함대는 많지 않습니다. 그러나 서해와 동해에서 물러서지 않는다면, 바다도 우리 편이 될 것입니다.',
  DUMMY('TFRKPHN_rok_gaw_dummy') + ' ' + sv(navy_capital_ship_attack_factor=0.1, navy_capital_ship_defence_factor=0.1, navy_screen_attack_factor=0.1, navy_screen_defence_factor=0.1, screening_efficiency=0.1, navy_org_factor=0.1))
f('partisan', 4, 2, 5, [['plan'], ['kill_chain']], '봉기 계획',
  '남쪽의 노동자와 농민에게 전단과 무전기를 보냅니다. 구국군의 뒤에서 그들이 일어서기를 기다립니다.',
  'if = { limit = { country_exists = KOR } KOR = { add_stability = -0.1 add_war_support = -0.1 } } if = { limit = { country_exists = JAP } JAP = { add_war_support = -0.05 } } add_stability = 0.03 add_war_support = 0.03')
f('sunrising_plan', 6, 2, 5, [['plan'], ['kill_chain']], '대남 방송',
  '휴전선에서 북을 향하던 확성기가 이제 남쪽을 향합니다. 위원회 방송은 구국군 병사들에게 총을 내려놓으라고 말합니다.',
  'add_war_support = 0.15')
f('stabilization_prk', 5, 3, 5, [['partisan'], ['sunrising_plan']], '우리 민족끼리',
  '반도의 일은 반도 사람들이 정해야 합니다. 북에서 온 고문단도 그 말에 고개를 끄덕입니다.\n\n§Y결정 탭에서 근위사단 편성을 할 수 있습니다.§!',
  'add_timed_idea = { idea = TFRKPHN_rokg_minjok_idea days = 60 } set_country_flag = TFRKPHN_rok_kpa_ok', 'has_war_with = KOR')
f('chines_expulsion', -4, 2, 5, [['plan'], ['kill_chain']], '중국인 협력자',
  '대아대전은 우리 혼자 치르는 전쟁이 아닙니다. 산둥에서 건너온 연락 장교들과 기술자들이 위원회 군사부에 자리를 잡습니다.',
  'add_war_support = 0.05 if = { limit = { country_exists = PRC } add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = PRC } add_equipment_to_stockpile = { type = artillery_equipment amount = 200 producer = PRC } }', '', 'korean')
f('korean', -6, 2, 5, [['plan'], ['kill_chain']], '조선족 통합',
  '미우나 고우나 동북의 조선족은 우리와 같은 핏줄입니다. 그들 가운데 총을 들겠다는 젊은이들이 인천으로 들어옵니다.',
  'division_template = { name = "Jaejung Dongpo Jiwonbyeong" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { artillery = { x = 0 y = 0 } } } '
  'capital_scope = { create_unit = { division = "division_template = \\"Jaejung Dongpo Jiwonbyeong\\" start_experience_factor = 0.2 start_equipment_factor = 0.8" owner = ROK count = 2 } }', '', 'chines_expulsion')
f('stabilization_manchuria', -5, 3, 7, [['korean', 'chines_expulsion']], '동북 후방 기지',
  '압록강 건너 동북 땅이 위원회 군의 후방이 됩니다. 탄약과 연료가 단둥을 거쳐 내려옵니다.',
  'army_experience = 20 add_war_support = 0.05')

o = ['# [안내] 위원회 대아대전 중점 트리. tools/rok_gaw/build.py 가 만든다. 본편 대아대전 GWR 줄기(좌익 정권)를 본떴다.', 'focus_tree = {',
     '\tid = TFRKPHN_rok_gaw_tree', '\tcountry = { factor = 0 }', '\tdefault = no', '\tcontinuous_focus_position = { x = 50 y = 900 }']
for i, x, y, cost, pre, name, desc, eff, av, mx in F:
    o += ['\tfocus = {', f'\t\tid = TFRKPHN_rokg_{i}', f'\t\ticon = GFX_focus_KOR_gwr_{i}_reds', f'\t\tx = {x + X0}', f'\t\ty = {y}', f'\t\tcost = {cost}']
    for grp in pre:
        o.append('\t\tprerequisite = { ' + ' '.join(f'focus = TFRKPHN_rokg_{p}' for p in grp) + ' }')
    if mx: o.append(f'\t\tmutually_exclusive = {{ focus = TFRKPHN_rokg_{mx} }}')
    o += [f'\t\tavailable = {{ original_tag = ROK {av} }}', '\t\tai_will_do = { factor = 3 }', f'\t\tcompletion_reward = {{ {eff} }}', '\t}']
o.append('}')
W('common/national_focus/TFRKPHN_rok_gaw_focus.txt', '\n'.join(o) + '\n')

DYN = ['war_support_factor', 'conscription_factor', 'air_superiority_efficiency', 'ground_attack_factor', 'air_strategic_bomber_bombing_factor',
       'production_speed_bunker_factor', 'max_planning_factor', 'winter_attrition_factor', 'industrial_capacity_factory',
       'production_factory_max_efficiency_factor', 'army_morale_factor', 'navy_capital_ship_attack_factor', 'navy_capital_ship_defence_factor',
       'navy_screen_attack_factor', 'navy_screen_defence_factor', 'screening_efficiency', 'navy_org_factor', 'army_core_attack_factor', 'army_core_defence_factor']
W('common/dynamic_modifiers/TFRKPHN_rok_gaw_dynamic_modifiers.txt',
  '# [안내] tools/rok_gaw/build.py 가 만든다. 본편 KOR_great_asian_war_dynamic 과 같은 꼴 (그쪽은 KOR 전용).\nTFRKPHN_rok_gaw_dynamic = {\n\tenable = { original_tag = ROK }\n\ticon = GFX_idea_KOR_great_asian_war_dynamic_idea\n'
  + ''.join(f'\t{m} = {V}{m}\n' for m in DYN) + '}\n')

def idea(k, pic, body): return f'\t\t{k} = {{\n\t\t\tpicture = {pic}\n\t\t\tallowed = {{ always = no }}\n\t\t\t{body}\n\t\t}}\n'
W('common/ideas/TFRKPHN_rok_gaw_ideas.txt', '# [안내] 위원회 대아대전 국민정신. tools/rok_gaw/build.py 가 만든다. 그림은 본편 것.\nideas = {\n\tcountry = {\n'
  + idea('TFRKPHN_rok_gaw_dummy', 'KOR_great_asian_war_dynamic_idea', 'modifier = { }')
  + idea('TFRKPHN_rokg_plan_idea', 'KOR_GAW', 'targeted_modifier = { tag = KOR attack_bonus_against = 0.25 defense_bonus_against = 0.25 } modifier = { army_speed_factor = 0.15 }')
  + idea('TFRKPHN_rokg_landing_idea', 'KOR_GAW', 'modifier = { amphibious_invasion = 0.3 invasion_preparation = -0.3 }')
  + idea('TFRKPHN_rokg_rail_idea', 'KOR_GAW', 'modifier = { army_speed_factor = 0.1 attrition = -0.1 supply_consumption_factor = -0.1 }')
  + idea('TFRKPHN_rokg_forward_idea', 'KOR_GAW', 'targeted_modifier = { tag = KOR attack_bonus_against = 0.15 defense_bonus_against = 0.15 }')
  + idea('TFRKPHN_rokg_raid_idea', 'KOR_GAW', 'modifier = { breakthrough_factor = 0.1 }')
  + idea('TFRKPHN_rokg_minjok_idea', 'KOR_reds_national_liberation_war', 'targeted_modifier = { tag = KOR attack_bonus_against = 0.15 } modifier = { war_support_factor = 0.05 }')
  + '\t}\n}\n')
IDEA_LOC = [('TFRKPHN_rok_gaw_dynamic', '용쟁호투'), ('TFRKPHN_rok_gaw_dummy', '용쟁호투'), ('TFRKPHN_rokg_plan_idea', '작계 5025'),
            ('TFRKPHN_rokg_landing_idea', '어라하'), ('TFRKPHN_rokg_rail_idea', '추풍령을 넘어라'), ('TFRKPHN_rokg_forward_idea', '전진'),
            ('TFRKPHN_rokg_raid_idea', '후방 급습'), ('TFRKPHN_rokg_minjok_idea', '우리 민족끼리')]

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
     ] + [f' {k}:0 "{v}"' for k, v in IDEA_LOC]
for i, x, y, cost, pre, name, desc, eff, av, mx in F:
    L += [f' TFRKPHN_rokg_{i}:0 "{name}"', f' TFRKPHN_rokg_{i}_desc:0 "{esc(desc)}"']
for k, cost, days, extra, eff, name, desc, vis in D:
    L += [f' {k}:0 "{name}"', f' {k}_desc:0 "{desc}"']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§' for ch in s), s
W('localisation/korean/TFRKPHN_rok_gaw_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
print('ok', len(F), len(D))

# 위원회 엔딩 가지를 트리 아래에 다시 넣는다 (tools/ggg_tree/build.py)
import runpy; runpy.run_path(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ggg_tree', 'build.py'))
