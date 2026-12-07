# 구국군 트리와 위원회 엔딩 가지 (사용자 2026-12-07 10시 24분 "2번하자", 답: 엔딩 가지 / 군사위원회, 베이징, 평양 /
# 갈라진 날~서울 탈환 / 부산 임시수도, 예비군과 자치 위원회, PDTO 지원, 군 안의 갈등).
#  - 구국군 트리 TFRKPHN_ggg_tree: 갈라진 날(KOR 깃발 TFRKPHN_ljh_cw) 이튿날 KOR 에 걸린다. 서울을 되찾으면 「북진」, 「혁명 다음 날」,
#    이정현 이야기(7337, ljh 트리)로 넘어가므로 그 사이에만 쓰인다. 사건 7526~7532.
#  - 위원회 엔딩 가지: 위원회가 이긴 뒤(전역 깃발 TFRKPHN_ljh_nec_won, 사건 7484 붉은 반도) 위원회 트리(rok_gaw) 아래에 1-3-2-1 로 열린다.
#    가운데 셋(군사위원회, 베이징, 평양)은 하나만 고른다. 마지막 사건 7539 가 점수로 세 결말 가운데 하나를 고른다. 사건 7533~7536, 7539.
# 기준: 실존 인물(남영신, 윤의철, 이상훈 외)에게 지어낸 범죄를 씌우지 않는다. 실명 정당 민중민주당은 국가의 강압 조치까지.
# 사건 본문은 해라체, 중점 설명과 툴팁은 합니다체. 아이콘은 임시. 다시 돌려도 된다. tools/rok_gaw/build.py 끝에서도 불린다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def W(p, s, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='\n').write(s)
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 구국군 트리와 위원회 엔딩 가지. tools/ggg_tree/build.py 가 만든다.\n'

# ───────── 구국군 트리 ─────────
# (id, x, y, 선행[또는 'or:..'], 배타, 아이콘, 이름, 설명, 효과, 툴팁)
G = [
 ('root', 6, 0, [], None, 'GFX_goal_generic_military_deal', '구국군 비상지휘부',
  '서울은 위원회에 넘어갔고 정부는 부산으로 내려왔습니다. 남은 것은 군 일부와 남쪽의 도시들, 그리고 무기고를 연 시민들입니다. 이 나라를 다시 하나로 묶을 때까지 비상지휘부가 나라를 맡습니다.',
  'add_political_power = 50 add_war_support = 0.05', ''),
 ('a1', 1, 1, ['root'], None, 'GFX_goal_generic_construct_civ_factory', '임시수도 부산',
  '정부 부처가 부산의 관공서와 학교 건물로 흩어져 들어갑니다. 국무회의는 시청 대회의실에서 열립니다.',
  'add_stability = 0.03 1409 = { add_building_construction = { type = industrial_complex level = 1 instant_build = yes } } country_event = { id = tfrkphn.7526 days = 1 }',
  '부산에 민간 공장 §G+1§!'),
 ('a2', 1, 2, ['a1'], None, 'GFX_goal_generic_more_civ_factories', '피난민 수용',
  '수도권과 충청에서 내려온 피난민이 부산과 경남으로 몰립니다. 학교 운동장에 천막이 서고, 피난민 가운데 젊은 사람들은 군에 지원합니다.',
  'add_manpower = 15000 add_stability = -0.02', ''),
 ('a3', 1, 3, ['a2'], None, 'GFX_goal_generic_trade', '부산항의 배급선',
  '부산항에 들어오는 배가 나라 전체의 살림을 실어 나릅니다. 쌀과 연료는 배급으로 나누고, 공장은 전쟁 물자를 먼저 만듭니다.',
  'add_timed_idea = { idea = TFRKPHN_ggg_port days = 365 }', ''),
 ('a4', 1, 4, ['a3'], None, 'GFX_goal_generic_political_pressure', '부산에 모인 의원들',
  '여의도를 빠져나온 의원들이 부산의 한 체육관에 모입니다. 정족수는 모자라지만, 이 나라에 아직 국회가 있다는 것을 보여 줄 수는 있습니다.',
  'add_political_power = 75 add_stability = 0.03 country_event = { id = tfrkphn.7527 days = 1 }', ''),
 ('b1', 4, 1, ['root'], None, 'GFX_goal_generic_army_doctrines', '무기고를 연다',
  '향토 예비군 무기고의 열쇠를 동네마다 나눠 줍니다. 군복을 입어 본 사람이면 누구나 총을 받을 수 있습니다.',
  'division_template = { name = "Gugukgun Yebi Sadan" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } } '
  '1409 = { create_unit = { division = "division_template = \\"Gugukgun Yebi Sadan\\" start_experience_factor = 0.1 start_equipment_factor = 0.7" owner = KOR count = 4 } } country_event = { id = tfrkphn.7528 days = 1 }',
  '부산에 예비군 사단 §G4개§!가 섭니다.'),
 ('b2', 3, 2, ['b1'], None, 'GFX_goal_generic_political_rally', '도별 자치 위원회',
  '무기고를 연 시민들이 도마다 자치 위원회를 꾸립니다. 위원회는 군의 명령을 받지 않지만 군과 함께 싸웁니다. 정부는 그들의 손을 빌리는 대신 그들의 목소리도 들어야 합니다.',
  'add_ideas = TFRKPHN_ggg_local', ''),
 ('b3', 5, 2, ['b1'], None, 'GFX_goal_generic_manpower', '향토 예비군',
  '전역한 지 십 년이 안 된 사람은 모두 향토 예비군에 다시 편성됩니다. 훈련은 주말마다 학교 운동장에서 합니다.',
  'add_ideas = TFRKPHN_ggg_militia', ''),
 ('b4', 4, 3, ['b2', 'b3'], None, 'GFX_goal_generic_national_unity', '창원의 서약',
  '자치 위원회 대표들과 구국군 지휘관들이 창원에서 한 장의 서약서에 서명합니다. 서울을 되찾으면 군은 병영으로 돌아가고, 나라는 선거로 다시 세운다는 약속입니다.',
  'add_war_support = 0.1 country_event = { id = tfrkphn.7529 days = 1 }', ''),
 ('c1', 8, 1, ['root'], None, 'GFX_goal_generic_diplomatic_treaty', '도쿄로 간 특사',
  '비상지휘부의 특사가 도쿄로 갑니다. PDTO 회원국으로서 지원을 요청하고, 위원회가 동아시아 방위조약에 든 이상 이 전쟁이 한반도만의 전쟁이 아니라는 것을 설명합니다.',
  'if = { limit = { country_exists = JAP } add_opinion_modifier = { target = JAP modifier = TFRKPHN_ggg_envoy } JAP = { add_opinion_modifier = { target = KOR modifier = TFRKPHN_ggg_envoy } } } country_event = { id = tfrkphn.7530 days = 1 }', ''),
 ('c2', 7, 2, ['c1'], None, 'GFX_goal_generic_construct_naval_dockyard', '대한해협의 수송선',
  '일본의 항구에서 무기와 탄약을 실은 수송선이 밤마다 대한해협을 건너 부산으로 들어옵니다.',
  'add_equipment_to_stockpile = { type = infantry_equipment amount = 5000 producer = JAP }', '보병 장비 §G5000§!'),
 ('c3', 9, 2, ['c1'], None, 'GFX_goal_generic_air_fighter', 'PDTO 공군의 우산',
  'PDTO 공군이 부산과 경남 하늘을 지킵니다. 위원회 폭격기는 낙동강을 넘어오지 못합니다.',
  'add_timed_idea = { idea = TFRKPHN_ggg_aircover days = 180 }', ''),
 ('c4', 8, 3, ['c2', 'c3'], None, 'GFX_goal_generic_amphibious_assault', '상륙 부대 도착',
  'PDTO 상륙 부대가 부산항에 내립니다. 그들은 낙동강 전선의 뒤를 맡고, 구국군은 북쪽으로 나아갈 수 있습니다.',
  'if = { limit = { country_exists = JAP } JAP = { division_template = { name = "PDTO Jeungwon Sadan" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { artillery = { x = 0 y = 0 } } } '
  '1409 = { create_unit = { division = "division_template = \\"PDTO Jeungwon Sadan\\" start_experience_factor = 0.4 start_equipment_factor = 1" owner = JAP count = 3 } } } }',
  '일본이 부산에 원정 사단 §G3개§!를 더 보냅니다.'),
 ('d1', 12, 1, ['root'], None, 'GFX_goal_generic_military_sphere', '계룡의 두 의자',
  '비상지휘부 안에서 두 목소리가 맞섭니다. 남영신은 군이 나라를 맡는 기간을 짧게 하자고 하고, 윤의철은 전쟁이 끝날 때까지 모든 것을 군이 쥐자고 합니다. 어느 쪽을 따를지 정해야 합니다.',
  'country_event = { id = tfrkphn.7531 days = 1 }', ''),
 ('d2', 11, 2, ['d1'], 'd3', 'GFX_goal_generic_neutrality_focus', '군은 물러설 준비를 한다',
  '남영신의 길입니다. 비상지휘부는 행정을 자치 위원회와 남은 관료에게 돌려주고 전쟁에만 매달립니다. 전쟁이 끝나면 군은 병영으로 돌아갑니다.',
  'add_stability = 0.05 add_political_power = 50 set_country_flag = TFRKPHN_ggg_moderate', ''),
 ('d3', 13, 2, ['d1'], 'd2', 'GFX_goal_generic_major_war', '전시 계엄',
  '윤의철의 길입니다. 전국에 계엄을 펴고, 신문과 방송과 철도를 군이 맡습니다. 전쟁은 빨라지지만 자치 위원회는 불만을 품습니다.',
  'add_war_support = 0.1 add_stability = -0.05 add_ideas = TFRKPHN_ggg_martial set_country_flag = TFRKPHN_ggg_hardline', ''),
 ('d4', 12, 3, ['or:d2,d3'], None, 'GFX_goal_generic_army_tanks', '지휘 일원화',
  '구국군과 예비군, 자치 위원회의 부대를 한 지휘 아래 묶습니다.',
  'army_experience = 25 add_war_support = 0.03', ''),
 ('f1', 6, 5, ['a4', 'b4', 'c4', 'd4'], None, 'GFX_goal_generic_attack_soviet', '서울로',
  '부산에서 시작한 길이 한강 남쪽에 닿았습니다. 이제 서울을 되찾을 차례입니다.',
  'add_war_support = 0.05 add_timed_idea = { idea = TFRKPHN_ggg_seoul days = 120 } country_event = { id = tfrkphn.7532 days = 1 }', ''),
]
GIDEA = {
 'TFRKPHN_ggg_port': ('부산항의 배급선', '나라의 살림이 부산항 한 곳을 지납니다.', 'consumer_goods_factor = -0.03 production_speed_buildings_factor = 0.05'),
 'TFRKPHN_ggg_local': ('도별 자치 위원회', '무기고를 연 시민들이 도마다 위원회를 꾸려 군과 함께 싸웁니다.', 'stability_factor = 0.05 political_power_factor = -0.05 conscription_factor = 0.05'),
 'TFRKPHN_ggg_militia': ('향토 예비군', '주말마다 학교 운동장에서 훈련합니다.', 'conscription_factor = 0.1 army_org_factor = -0.05'),
 'TFRKPHN_ggg_aircover': ('PDTO 공군의 우산', 'PDTO 공군이 남쪽 하늘을 지킵니다.', 'army_defence_factor = 0.1'),
 'TFRKPHN_ggg_martial': ('전시 계엄', '신문과 방송과 철도를 군이 맡습니다.', 'war_support_factor = 0.1 army_attack_factor = 0.05 political_power_factor = -0.1'),
 'TFRKPHN_ggg_seoul': ('서울로', '부산에서 시작한 길이 한강 남쪽에 닿았습니다.', 'army_attack_factor = 0.1 army_morale_factor = 0.1'),
}

def focus_txt(prefix, F, extra_avail=''):
    o = []
    for fid, x, y, pre, me, icon, name, desc, eff, tt in F:
        b = [f'\tfocus = {{', f'\t\tid = {prefix}{fid}', f'\t\ticon = {icon}', f'\t\tx = {x}', f'\t\ty = {y}', '\t\tcost = 2']
        for p in pre:
            if p.startswith('or:'):
                b.append('\t\tprerequisite = { ' + ' '.join(f'focus = {prefix}{q}' for q in p[3:].split(',')) + ' }')
            else:
                b.append(f'\t\tprerequisite = {{ focus = {prefix}{p} }}')
        if me: b.append('\t\tmutually_exclusive = { ' + ' '.join(f'focus = {prefix}{m}' for m in me.split()) + ' }')
        if extra_avail and not pre: b.append(f'\t\t{extra_avail}')
        b.append('\t\tai_will_do = { factor = 1 }')
        ttl = f'custom_effect_tooltip = {prefix}{fid}_tt ' if tt else ''
        b.append(f'\t\tcompletion_reward = {{ {ttl}{"hidden_effect = { " + eff + " }" if tt else eff} }}')
        b.append('\t}')
        o += b
    return '\n'.join(o) + '\n'

W('common/national_focus/TFRKPHN_ggg_focus.txt', HDR +
  'focus_tree = {\n\tid = TFRKPHN_ggg_tree\n\tcountry = { factor = 0 }\n\tdefault = no\n\tcontinuous_focus_position = { x = 50 y = 900 }\n'
  + focus_txt('TFRKPHN_ggg_', G) + '}\n')
W('common/ideas/TFRKPHN_ggg_ideas.txt', HDR + 'ideas = {\n\tcountry = {\n' + ''.join(
  f'\t\t{k} = {{\n\t\t\tpicture = generic_manpower_bonus\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{ {m} }}\n\t\t}}\n' for k, (n, d, m) in GIDEA.items())
  + '\t}\n}\n')
W('common/opinion_modifiers/TFRKPHN_ggg_opinion.txt', HDR + 'opinion_modifiers = {\n\tTFRKPHN_ggg_envoy = { value = 30 }\n\tTFRKPHN_nec_bj_debt = { value = 40 }\n}\n')
W('common/on_actions/TFRKPHN_ggg_on_actions.txt', HDR +
  'on_actions = {\n\ton_daily_KOR = {\n\t\teffect = {\n'
  '\t\t\t# 갈라진 이튿날 구국군 트리를 건다. 서울을 되찾은 뒤에는 걸지 않는다 (그 뒤는 이정현 이야기의 트리).\n'
  '\t\t\tif = { limit = { has_country_flag = TFRKPHN_ljh_cw NOT = { has_country_flag = TFRKPHN_ggg_loaded } NOT = { has_country_flag = TFRKPHN_ljh_seoul } }\n'
  '\t\t\t\tset_country_flag = TFRKPHN_ggg_loaded\n\t\t\t\tload_focus_tree = { tree = TFRKPHN_ggg_tree keep_completed = no }\n\t\t\t\tmark_focus_tree_layout_dirty = yes\n\t\t\t}\n'
  '\t\t}\n\t}\n}\n')

# ───────── 위원회 엔딩 가지 (rok_gaw 트리 아래) ─────────
E = [
 ('e0', 7, 7, [], None, 'GFX_goal_generic_political_pressure', '포성이 멎은 날',
  '부산에 위원회의 깃발이 올라갔습니다. 반도는 하나가 되었습니다. 이제 그 하나가 어떤 나라가 될지 정해야 합니다.',
  'add_stability = 0.05 country_event = { id = tfrkphn.7533 days = 1 }', ''),
 ('e1', 5, 8, ['e0'], 'e2 e3', 'GFX_goal_generic_military_sphere', '대령들의 의자',
  '유신회 대령들이 위원회 상임위원회에 군사위원회의 자리를 요구합니다. 전쟁을 이긴 것은 그들이었습니다.',
  'add_to_variable = { TFRKPHN_nec_end_mil = 3 } army_experience = 25 country_event = { id = tfrkphn.7534 days = 1 }', 'TFRKPHN_nec_e_mil'),
 ('e2', 7, 8, ['e0'], 'e1 e3', 'GFX_goal_generic_trade', '베이징의 청구서',
  '전쟁 동안 받은 무기와 차관의 청구서가 베이징에서 날아옵니다. 갚을 돈은 없고, 내줄 수 있는 것은 항구와 광산뿐입니다.',
  'add_to_variable = { TFRKPHN_nec_end_bj = 3 } add_political_power = 50 country_event = { id = tfrkphn.7535 days = 1 }', 'TFRKPHN_nec_e_bj'),
 ('e3', 9, 8, ['e0'], 'e1 e2', 'GFX_goal_generic_national_unity', '평양에서 온 전보',
  '평양이 연방을 제안하는 전보를 보내옵니다. 한 민족 두 제도라는 말이 적혀 있지만, 연방최고회의는 평양에 두자고 합니다.',
  'add_to_variable = { TFRKPHN_nec_end_py = 3 } add_war_support = 0.05 country_event = { id = tfrkphn.7536 days = 1 }', 'TFRKPHN_nec_e_py'),
 ('e4', 6, 9, ['or:e1,e2,e3'], None, 'GFX_goal_generic_construct_civ_factory', '새 헌법',
  '국회 없이 쓰인 새 헌법이 공포됩니다. 첫 조문은 주권이 민중에게 있다고 하고, 마지막 조문은 위원회가 그 민중을 대신한다고 합니다.',
  'add_political_power = 75', ''),
 ('e5', 8, 9, ['or:e1,e2,e3'], None, 'GFX_goal_generic_political_rally', '첫 번째 기념일',
  '혁명 한 돌을 맞아 광화문에서 기념 행진이 열립니다. 행진하는 사람들은 지정된 자리에서 지정된 구호를 외칩니다.',
  'add_stability = 0.03', ''),
 ('e6', 7, 10, ['e4', 'e5'], None, 'GFX_goal_generic_attack_soviet', '반도의 운명',
  '어떤 나라가 되었는지 이제 돌아볼 차례입니다.',
  'TFRKPHN_nec_end_score = yes country_event = { id = tfrkphn.7539 days = 1 }', ''),
]
inj = '\t# ── 위원회 엔딩 가지 (tools/ggg_tree/build.py 가 넣는다) ──\n' + focus_txt('TFRKPHN_nec_', E,
      'available = { has_global_flag = TFRKPHN_ljh_nec_won }').replace('\t\tid = TFRKPHN_nec_e0\n', '\t\tid = TFRKPHN_nec_e0\n\t\tallow_branch = { has_global_flag = TFRKPHN_ljh_nec_won }\n')
fp = R + 'common/national_focus/TFRKPHN_rok_gaw_focus.txt'
s = open(fp, encoding='utf-8').read()
s = re.sub(r'\t# ── 위원회 엔딩 가지.*?(?=\n\}\s*$)', '', s, flags=re.S).rstrip()
assert s.endswith('}')
s = s[:-1].rstrip('\n') + '\n' + inj + '}\n'
open(fp, 'w', encoding='utf-8', newline='\n').write(s)

W('common/scripted_effects/TFRKPHN_nec_end_scripted_effects.txt', HDR +
  '# 결말 점수: 고른 가운데 중점 +3, 동방 동맹에 들어 있으면 베이징 +1, 북한이 남아 있으면 평양 +1, 전쟁 지지가 높으면 군사위원회 +1. 같으면 군사위원회 > 베이징 > 평양.\n'
  'TFRKPHN_nec_end_score = {\n'
  '\tif = { limit = { country_exists = PRC is_in_faction_with = PRC } add_to_variable = { TFRKPHN_nec_end_bj = 1 } }\n'
  '\tif = { limit = { country_exists = PRK } add_to_variable = { TFRKPHN_nec_end_py = 1 } }\n'
  '\tif = { limit = { has_war_support > 0.6 } add_to_variable = { TFRKPHN_nec_end_mil = 1 } }\n'
  '\t# 같은 점수를 가르는 작은 덧점 (군사위원회 > 베이징 > 평양)\n'
  '\tadd_to_variable = { TFRKPHN_nec_end_mil = 0.2 }\n\tadd_to_variable = { TFRKPHN_nec_end_bj = 0.1 }\n'
  '\tif = { limit = { check_variable = { TFRKPHN_nec_end_mil > TFRKPHN_nec_end_bj } check_variable = { TFRKPHN_nec_end_mil > TFRKPHN_nec_end_py } } set_country_flag = TFRKPHN_nec_end_is_mil }\n'
  '\telse_if = { limit = { check_variable = { TFRKPHN_nec_end_bj > TFRKPHN_nec_end_py } } set_country_flag = TFRKPHN_nec_end_is_bj }\n'
  '\telse = { set_country_flag = TFRKPHN_nec_end_is_py }\n}\n')
NIDEA = {
 'TFRKPHN_nec_end_mil_idea': ('군사위원회의 나라', '위원회의 결정문 아래에는 이제 군사위원회의 서명이 먼저 들어갑니다.', 'army_attack_factor = 0.1 army_org_factor = 0.05 stability_factor = -0.05 political_power_factor = -0.1'),
 'TFRKPHN_nec_end_bj_idea': ('베이징의 위성국', '항구와 광산은 차관을 갚는 동안 베이징의 것입니다.', 'consumer_goods_factor = -0.05 political_power_factor = -0.15 production_speed_buildings_factor = 0.1'),
 'TFRKPHN_nec_end_py_idea': ('연방의 남쪽', '연방최고회의는 평양에 있고, 서울의 대표는 부의장 자리에 앉습니다.', 'war_support_factor = 0.1 conscription_factor = 0.1 political_power_factor = -0.2'),
}
W('common/ideas/TFRKPHN_nec_end_ideas.txt', HDR + 'ideas = {\n\tcountry = {\n' + ''.join(
  f'\t\t{k} = {{\n\t\t\tpicture = generic_pp_unity_bonus\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{ {m} }}\n\t\t}}\n' for k, (n, d, m) in NIDEA.items())
  + '\t}\n}\n')

# ───────── 사건 ─────────
EV = {}
EV[7526] = ('부산의 첫 국무회의', 'GFX_TFRKPHN_hmm_ship',
 "부산 시청 대회의실의 탁자는 서른 사람이 앉기에는 짧았다. 장관의 절반은 서울에 남았거나 연락이 닿지 않았다. 빈자리에는 차관과 국장들이 앉았고, 그 뒤 벽에는 군복을 입은 사람들이 섰다.\n\n"
 "첫 안건은 정부가 어디에 있느냐였다. 기획재정부는 해운대의 호텔 한 층을 썼고, 국방부는 해군작전사령부의 부두 창고를 썼다. 교육부는 문을 닫은 초등학교로 들어갔다. 공무원들은 출근 첫날 자기 책상이 어느 건물에 있는지 몰라 시청 로비에서 줄을 섰다.\n\n"
 "회의가 끝날 무렵 비서관이 쪽지 하나를 들고 들어왔다. 부산역 광장에 서울에서 내려온 피난민이 만 명을 넘었다는 내용이었다. 누군가 창문을 열었다. 역 쪽에서 확성기 소리가 희미하게 들려왔다.\n\n"
 "회의록 맨 아래에는 한 줄이 적혔다. 임시수도 부산.",
 '정부는 여기 있다.')
EV[7527] = ('부산에 모인 의원들', 'GFX_TFRKPHN_imp_gavel',
 "체육관 바닥에 접이식 의자 백십 개가 놓였다. 도착한 의원은 아흔넷이었다. 나머지 의원들은 서울에 남았거나, 여의도의 밤 뒤로 소식이 끊겼다.\n\n"
 "의장석은 농구 골대 아래에 놓였다. 가장 선수가 높은 의원이 임시 의장을 맡았다. 그는 의사봉 대신 학교에서 빌려 온 출석부로 탁자를 두드렸다. 정족수가 모자란다는 것을 모두 알았다. 그래서 의결은 하지 않기로 했다. 대신 의원 아흔넷이 한 사람씩 일어나 자기 이름과 지역구를 말했다.\n\n"
 "방송사 카메라 한 대가 그 장면을 끝까지 찍었다. 서울에서는 그 방송을 막았지만, 휴대전화로 옮겨진 영상은 다음 날 아침까지 수백만 번 재생되었다.\n\n"
 "이름을 다 부르는 데 한 시간 십 분이 걸렸다. 마지막 의원이 앉자 체육관 관중석에서 박수가 나왔다. 관중석에 앉은 사람들은 대부분 피난민이었다.",
 '이 나라에는 아직 국회가 있다.')
EV[7528] = ('무기고 앞의 줄', 'GFX_TFRKPHN_mil_b_reserve',
 "김해의 향토 예비군 무기고 앞에 줄이 선 것은 새벽 여섯 시였다. 맨 앞에는 쉰을 넘긴 택시 기사가 섰다. 그는 예비군 훈련을 마지막으로 받은 지 이십 년이 넘었다고 했다. 그 뒤로 조선소 용접공, 대학원생, 편의점 주인이 줄을 이었다.\n\n"
 "무기고 관리 상사는 명단을 확인하지 않았다. 명단은 서울의 전산망에 있었고, 그 전산망은 이제 위원회의 것이었다. 그는 대신 한 사람씩 군번을 물었다. 군번을 외우는 사람은 거의 없었다. 그래도 소총은 한 자루씩 나갔다.\n\n"
 "정오가 되자 무기고가 비었다. 줄은 아직 길었다. 상사는 남은 사람들에게 내일 다시 오라고 했다. 내일 무엇이 들어올지는 그도 알지 못했다.",
 '총을 받은 사람들이 군이 된다.')
EV[7529] = ('창원의 서약', 'GFX_TFRKPHN_angry_rally',
 "창원 시청 강당에는 두 줄의 의자가 마주 놓였다. 한쪽에는 구국군 지휘관들이 앉았고, 다른 쪽에는 도마다 꾸려진 자치 위원회의 대표들이 앉았다. 대표들 가운데는 노조 위원장도 있었고, 교회 장로도 있었고, 동네 이장도 있었다.\n\n"
 "서약서는 한 장이었다. 서울을 되찾으면 군은 병영으로 돌아간다. 나라는 선거로 다시 세운다. 그때까지 자치 위원회는 군과 함께 싸우고, 군은 자치 위원회의 일에 손대지 않는다.\n\n"
 "서명은 지휘관 쪽이 먼저 했다. 자치 위원회 쪽에서 한 대표가 펜을 들었다가 내려놓고 물었다. 이 종이를 지키지 않으면 누가 책임을 지느냐고. 지휘관 쪽에서 대답이 나오기까지 한참이 걸렸다. 대답은 우리가 지지 않으면 당신들이 지게 될 것이라는 말이었다.\n\n"
 "그 대표는 다시 펜을 들었다.",
 '종이 한 장이 군과 시민을 묶는다.')
EV[7530] = ('도쿄의 회의실', 'GFX_TFRKPHN_imp_gavel',
 "특사가 안내된 회의실은 생각보다 작았다. 탁자 건너편에는 PDTO 사무국 관리 셋과 일본 외무성 국장 하나가 앉았다. 특사는 지도 한 장을 펴고 낙동강에 그은 선을 짚었다.\n\n"
 "국장은 지도를 오래 보았다. 그는 위원회가 동아시아 방위조약에 들었다는 사실을 먼저 꺼냈다. 그렇다면 이것은 한반도의 내전이 아니라 동맹과 동맹 사이의 일이라고 했다. 특사는 그것이 바로 자신이 하러 온 말이라고 했다.\n\n"
 "회의는 사십 분 만에 끝났다. 약속은 문서로 나오지 않았다. 그러나 그날 밤 후쿠오카 항에서 수송선 두 척이 불을 켠 채 출항 준비를 했다.",
 '바다 건너에 동맹이 있다.')
EV[7531] = ('계룡의 두 의자', 'GFX_TFRKPHN_salute_soldier',
 "비상지휘부 회의는 늘 같은 자리에서 시작했다. 상황판 앞 가운데 의자에는 남영신이, 그 오른쪽 의자에는 윤의철이 앉았다. 두 사람은 사관학교 선후배였고, 같은 지도를 보고 있었다. 다만 그 지도에서 보는 것이 달랐다.\n\n"
 "윤의철은 전쟁이 끝날 때까지 모든 것을 군이 쥐어야 한다고 했다. 철도와 신문과 방송까지. 자치 위원회는 총을 든 민간인일 뿐이며, 명령 계통 밖의 총은 언젠가 다른 쪽을 향한다고 했다.\n\n"
 "남영신은 군이 나라를 맡는 기간이 길어질수록 위원회와 닮아 간다고 했다. 서울의 위원회도 비상이라는 말로 시작했다고 했다. 군은 전쟁을 맡고, 나머지는 돌려주어야 한다고 했다.\n\n"
 "참모들은 두 사람 사이에서 서류를 들고 기다렸다. 어느 쪽 서명을 먼저 받아야 하는지 아무도 정해 주지 않았다.",
 '어느 쪽 서명을 먼저 받을지 정해야 한다.')
EV[7532] = ('한강 남쪽', 'GFX_TFRKPHN_rok_armed_forces',
 "선두 부대가 과천을 지나 한강이 보이는 언덕에 닿은 것은 해 질 무렵이었다. 강 건너 서울에는 불이 거의 켜지지 않았다. 남산 타워만 붉은 조명을 밝히고 있었다.\n\n"
 "대대장은 쌍안경을 내리고 무전기를 들었다. 부산에서 여기까지 오는 데 몇 달이 걸렸다. 무전기 너머에서 사령부는 명령을 기다리라고 했다.\n\n"
 "병사들은 언덕에 흩어져 앉았다. 군복을 입은 병사와 예비군 조끼를 입은 사람과 자치 위원회 완장을 찬 사람이 섞여 있었다. 누군가 담배에 불을 붙였다가 소대장의 눈치를 보고 껐다. 강 건너는 조용했다.",
 '서울이 보인다.')
EV[7533] = ('포성이 멎은 날', 'GFX_TFRKPHN_army_after',
 "전쟁이 끝난 날 위원회는 축포를 쏘지 않았다. 대신 모든 방송이 같은 화면을 틀었다. 부산 시청 앞에 붉은 깃발이 올라가는 장면이었다. 화면은 깃발이 꼭대기에 닿을 때까지 오 분 동안 끊기지 않았다.\n\n"
 "상임위원회는 그날 밤 늦게까지 열렸다. 안건은 많았지만 첫 안건은 하나였다. 이제 누가 이 나라를 다스리는가. 위원회인가, 위원회를 지킨 군인가, 위원회에 무기를 대 준 나라들인가.\n\n"
 "회의록에는 그 질문이 적히지 않았다. 적힌 것은 다음 회의 날짜뿐이었다.",
 '하나가 된 반도는 누구의 것인가.')
EV[7534] = ('대령들의 의자', 'GFX_TFRKPHN_army_poster',
 "유신회 대령 일곱이 상임위원회 회의실에 들어온 것은 회의가 시작되고 십 분이 지나서였다. 그들은 노크하지 않았다. 계급장 없는 군복은 이제 다림질이 되어 있었다.\n\n"
 "가장 앞에 선 대령이 종이 한 장을 탁자에 놓았다. 군사위원회를 상임위원회와 같은 급으로 둔다는 결정문 초안이었다. 서명란은 비어 있었다. 위원장은 종이를 오래 보았다. 위원들은 위원장을 보았다.\n\n"
 "누구도 반대하지 않았다. 반대할 이유를 말하는 사람이 없었던 것이 아니라, 반대를 들어 줄 사람이 그 방에 없었다.",
 '군사위원회에 자리를 내준다.')
EV[7535] = ('베이징의 청구서', 'GFX_TFRKPHN_nec_fate',
 "청구서는 외교 행낭에 담겨 왔다. 두께는 손가락 두 마디였다. 무기, 탄약, 연료, 식량. 품목마다 날짜와 금액이 적혀 있었고, 맨 끝에는 합계와 이자율이 있었다.\n\n"
 "재정위원은 합계를 세 번 다시 셌다. 나라의 일 년 예산보다 큰 숫자였다. 청구서 뒤에는 친절하게도 상환 방법이 붙어 있었다. 평택항과 광양항의 운영권, 강원의 광산 채굴권, 그리고 경제 고문단의 상주.\n\n"
 "위원회가 그 조건을 받아들였다는 소식은 신문에 나지 않았다. 다만 다음 달부터 평택항의 크레인에 낯선 글자가 적힌 표지판이 붙었다.",
 '갚을 것은 항구와 광산뿐이다.')
EV[7536] = ('평양에서 온 전보', 'GFX_TFRKPHN_nk_soldier',
 "전보는 짧았다. 두 혁명 정부가 하나의 연방으로 합치자는 제안이었다. 한 민족 두 제도. 연방최고회의는 평양에 두고, 서울에는 부의장 자리를 준다고 했다.\n\n"
 "상임위원회는 사흘 동안 그 전보를 두고 다퉜다. 받으면 전쟁 동안 받은 빚의 절반을 평양이 나눠 지겠다고 했다. 거절하면 휴전선 너머의 전차들이 언제든 다시 내려올 수 있었다.\n\n"
 "나흘째 아침, 위원회는 답신을 보냈다. 답신의 첫 문장은 민족의 숙원이라는 말로 시작했다. 그 문장을 쓴 사람은 그날 오후 집에 일찍 들어갔다.",
 '연방을 받아들인다.')
EV[7539] = ('반도의 운명', 'GFX_TFRKPHN_nec_fate', None, '이것이 우리가 만든 나라다.')
END = {
 'mil': ("혁명 두 돌을 맞은 아침, 광화문의 기념 연단에 선 것은 위원장이 아니었다. 군사위원회 의장이 된 대령이 군복 차림으로 마이크 앞에 섰다. 위원장은 연단 뒤 둘째 줄에 앉아 있었다.\n\n"
         "이제 위원회의 결정문에는 군사위원회의 서명이 먼저 들어갔다. 민중위원회는 동네마다 남았지만, 회의를 여는 날짜는 지역 부대장이 정했다. 공장의 생산 목표 옆에는 징집 목표가 붙었다.\n\n"
         "그 대령은 서른넷이었다. 해협에서 중대원 절반을 잃고 돌아온 사람이었다. 그는 연설에서 장군들이 나라를 망쳤다고 했다. 연설이 끝나자 광장의 병사들이 일제히 경례했다. 광장의 시민들은 박수를 쳤다. 박수를 치지 않는 사람이 누구인지 보는 사람들이 광장 곳곳에 서 있었다.\n\n"
         "혁명은 국가가 공장을 갖고, 국가가 은행을 갖고, 국가가 사람을 길러야 한다고 했다. 이제 그 국가는 군복을 입고 있었다.", 'TFRKPHN_nec_end_mil_idea'),
 'bj':  ("혁명 두 돌을 맞은 아침, 기념식장의 맨 앞줄에는 외국 손님들이 앉았다. 가장 가운데 자리는 경제 고문단장의 것이었다. 위원장의 연설 원고는 전날 밤 고문단의 검토를 거쳤다.\n\n"
         "평택항과 광양항의 크레인은 이제 다른 나라의 배를 먼저 받았다. 강원의 광산에서 캔 것은 철도로 항구까지 가서 그대로 바다를 건넜다. 위원회는 그것을 국제 연대라고 불렀다. 차관 장부의 숫자는 해마다 줄었고, 다음 해마다 새 차관으로 다시 늘었다.\n\n"
         "외국군은 나가라던 현수막은 아직 국회의사당 자리에 걸려 있었다. 그 아래로 고문단 차량이 매일 아침 지나갔다. 현수막을 내리자는 사람도, 그 문장을 소리 내어 읽는 사람도 없었다.\n\n"
         "마지막 수송기가 떠난 날 이 나라를 지켜 줄 약속도 함께 떠났다고 했다. 이제 새 약속이 들어와 있었다. 그 약속의 문장은 다른 나라의 말로 쓰여 있었다.", 'TFRKPHN_nec_end_bj_idea'),
 'py':  ("혁명 두 돌을 맞은 아침, 서울의 기념식은 평양의 기념식이 끝난 뒤에 열렸다. 텔레비전은 평양의 행사를 먼저 틀었고, 서울의 행사는 그 뒤에 십오 분 동안 틀었다.\n\n"
         "연방최고회의에서 서울의 대표는 부의장 자리에 앉았다. 회의는 평양에서 열렸고, 안건은 평양에서 정해졌다. 서울의 위원들은 회의가 끝나면 열차를 타고 돌아왔다. 열차는 판문점을 지나 서울역에 닿았고, 그 철길은 이 반도에서 가장 많이 쓰이는 철길이 되었다.\n\n"
         "통일은 이루어졌다고 신문은 썼다. 다만 그 통일의 수도가 어디인지는 신문마다 쓰지 않았다. 쓸 필요가 없었다.\n\n"
         "서울의 위원장은 연설에서 민족의 숙원이라는 말을 세 번 썼다. 그 말은 연설문을 쓴 사람이 고른 것이 아니었다. 원고는 그 전날 북쪽에서 내려온 것이었다.", 'TFRKPHN_nec_end_py_idea'),
}

out = ['add_namespace = tfrkphn']
for i, (t, pic, d, a) in EV.items():
    if i == 7539:
        descs = '\n'.join(f'\tdesc = {{ trigger = {{ has_country_flag = TFRKPHN_nec_end_is_{k} }} text = tfrkphn.7539.d_{k} }}' for k in END)
        opt = ' '.join(f'if = {{ limit = {{ has_country_flag = TFRKPHN_nec_end_is_{k} }} add_ideas = {END[k][1]} }}' for k in END)
        out.append(f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n{descs}\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{i}.a {opt} set_global_flag = TFRKPHN_nec_ending_done }}\n}}')
    else:
        out.append(f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n\tdesc = tfrkphn.{i}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{i}.a }}\n}}')
W('events/TFRKPHN_ggg_events.txt', HDR + '\n'.join(out) + '\n')

L = ['l_korean:', ' # [안내] 구국군 트리와 위원회 엔딩 가지. tools/ggg_tree/build.py 가 만든다. 글은 Claude가 씀.']
for pre, F in (('TFRKPHN_ggg_', G), ('TFRKPHN_nec_', E)):
    for fid, x, y, p, me, icon, name, desc, eff, tt in F:
        L += [f' {pre}{fid}:0 "{name}"', f' {pre}{fid}_desc:0 "{esc(desc)}"']
        if tt and pre == 'TFRKPHN_ggg_': L.append(f' {pre}{fid}_tt:0 "{esc(tt)}"')
L += [' TFRKPHN_nec_e1_tt:0 "결말 점수: §Y군사위원회의 나라§! +3"', ' TFRKPHN_nec_e2_tt:0 "결말 점수: §Y베이징의 위성국§! +3"', ' TFRKPHN_nec_e3_tt:0 "결말 점수: §Y연방의 남쪽§! +3"']
# e1~e3 툴팁 키 이름 맞추기
for fid, x, y, p, me, icon, name, desc, eff, tt in E:
    if tt: pass
for k, (n, d, m) in list(GIDEA.items()) + list(NIDEA.items()):
    L += [f' {k}:0 "{n}"', f' {k}_desc:0 "{d}"']
L += [' TFRKPHN_ggg_envoy:0 "도쿄로 간 특사"', ' TFRKPHN_nec_bj_debt:0 "베이징의 차관"']
for i, (t, pic, d, a) in EV.items():
    L += [f' tfrkphn.{i}.t:0 "{t}"', f' tfrkphn.{i}.a:0 "{a}"']
    if d: L.append(f' tfrkphn.{i}.d:0 "{esc(d)}"')
for k, (d, idea) in END.items():
    L.append(f' tfrkphn.7539.d_{k}:0 "{esc(d)}"')
txt = '\n'.join(L) + '\n'
bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§')}
assert not bad, bad
W('localisation/korean/TFRKPHN_ggg_l_korean.yml', txt, 'utf-8-sig')
print('ok', len(G), len(E), len(EV))
