# -*- coding: utf-8 -*-
# [안내] 지선 결과를 국정에 잇기: 야당 단체장 지역의 정책 지연 (사용자 2026-12-09 16시 47분 "그래", 2번 묶음).
#  여당 단체장 보너스(localfx, TFRKPHN_ally_apply)와 짝을 이룬다. 같은 계산(권역 상태마다 여당 단체장 수 TFRKPHN_ally_n)을 쓴다.
#  1) 권역마다: 야당 단체장 수 = 그 권역의 자리 수 - 여당 단체장 수. 한 자리마다 그 권역 건설 속도 -3% (상태 동적 수정자 「야당 단체장」).
#  2) 나라 전체: 야당 단체장이 9곳 이상이면 국가 동적 수정자 「지방 권력의 반대」: 8을 넘는 한 곳마다 정치력 획득 -3%.
#  여당이라는 개념이 있는 정부(보수 정부, 우공 지선 뒤, 제3지대 지선 뒤)에서만 켠다. 그 밖에는 모두 뗀다.
#  다달이 여당 단체장 계산 바로 뒤에 돈다 (on_actions 의 「여당 단체장」 줄 다음, # local_opp 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
HDR = '# [안내] 야당 단체장 지역의 정책 지연. tools/local_opp/build.py 가 만든다.\n'
POSTS = {525: 4, 869: 4, 870: 1, 871: 1, 1041: 3, 1409: 1, 1410: 1, 1411: 1, 1412: 1}  # 권역 상태: 시도지사 자리 수 (869 는 광주전남 통합이면 3)
ON = ('NOT = { has_variable = TFRKPHN_sk_le_wins } OR = { has_government = conservative has_government = nationalist '
      'AND = { has_government = authoritarian_democrat OR = { has_country_flag = TFRKPHN_gov_jl_done has_country_flag = TFRKPHN_gov_orp } } '
      'AND = { has_country_flag = TFRKPHN_gov_jt_done OR = { has_government = market_liberal has_government = social_democrat } } }')

def build():
    s = HDR + 'TFRKPHN_opp_apply = {\n\tset_variable = { TFRKPHN_opp_total = 0 }\n'
    s += f'\tif = {{ limit = {{ {ON} }}\n'
    for st, p in POSTS.items():
        pv = p
        s += f'\t\t{st} = {{\n\t\t\tset_variable = {{ TFRKPHN_opp_n = {pv} }}\n'
        if st == 869:
            s += '\t\t\tif = { limit = { ROOT = { has_country_flag = TFRKPHN_gov_merged } } set_variable = { TFRKPHN_opp_n = 3 } }\n'
        s += ('\t\t\tif = { limit = { has_variable = TFRKPHN_ally_n } subtract_from_variable = { TFRKPHN_opp_n = TFRKPHN_ally_n } }\n'
              '\t\t\tclamp_variable = { var = TFRKPHN_opp_n min = 0 max = 4 }\n'
              '\t\t\tset_variable = { TFRKPHN_opp_malus = TFRKPHN_opp_n }\n\t\t\tmultiply_variable = { TFRKPHN_opp_malus = -0.03 }\n'
              '\t\t\tROOT = { add_to_variable = { TFRKPHN_opp_total = PREV.TFRKPHN_opp_n } }\n'
              '\t\t\tif = { limit = { check_variable = { TFRKPHN_opp_n > 0 } is_owned_by = KOR NOT = { has_dynamic_modifier = { modifier = TFRKPHN_local_opp } } } add_dynamic_modifier = { modifier = TFRKPHN_local_opp } }\n'
              '\t\t\tif = { limit = { check_variable = { TFRKPHN_opp_n < 1 } has_dynamic_modifier = { modifier = TFRKPHN_local_opp } } remove_dynamic_modifier = { modifier = TFRKPHN_local_opp } }\n\t\t}\n')
    s += ('\t\tset_variable = { TFRKPHN_opp_nat = TFRKPHN_opp_total }\n\t\tsubtract_from_variable = { TFRKPHN_opp_nat = 8 }\n'
          '\t\tclamp_variable = { var = TFRKPHN_opp_nat min = 0 max = 17 }\n\t\tmultiply_variable = { TFRKPHN_opp_nat = -0.03 }\n'
          '\t\tif = { limit = { check_variable = { TFRKPHN_opp_total > 8.5 } NOT = { has_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } } } add_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } }\n'
          '\t\tif = { limit = { check_variable = { TFRKPHN_opp_total < 8.5 } has_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } } remove_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } }\n\t}\n')
    s += ('\telse_if = { limit = { has_variable = TFRKPHN_sk_le_wins } # le_next 삼김의 지방선거: 16 - 여당 승리 수\n'
          '\t\tset_variable = { TFRKPHN_opp_total = 16 } subtract_from_variable = { TFRKPHN_opp_total = TFRKPHN_sk_le_wins }\n'
          '\t\tset_variable = { TFRKPHN_opp_nat = TFRKPHN_opp_total } subtract_from_variable = { TFRKPHN_opp_nat = 8 }\n'
          '\t\tclamp_variable = { var = TFRKPHN_opp_nat min = 0 max = 17 } multiply_variable = { TFRKPHN_opp_nat = -0.03 }\n'
          '\t\tif = { limit = { check_variable = { TFRKPHN_opp_total > 8.5 } NOT = { has_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } } } add_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } }\n'
          '\t\tif = { limit = { check_variable = { TFRKPHN_opp_total < 8.5 } has_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } } remove_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } }\n')
    for st in POSTS: s += f'\t\t{st} = {{ if = {{ limit = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_local_opp }} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_opp }} }} }}\n'
    s += '\t}\n'
    s += '\telse = {\n'
    for st in POSTS:
        s += f'\t\t{st} = {{ if = {{ limit = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_local_opp }} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_local_opp }} }} }}\n'
    s += '\t\tif = { limit = { has_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } } remove_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } }\n\t}\n}\n'
    wr('common/scripted_effects/TFRKPHN_local_opp_scripted_effects.txt', s)
    wr('common/dynamic_modifiers/TFRKPHN_local_opp_dynamic_modifiers.txt', HDR +
       'TFRKPHN_local_opp = {\n\ticon = GFX_modifiers_TFRKPHN_local_ally\n\tenable = { is_controlled_by = KOR }\n\tremove_trigger = { NOT = { is_owned_by = KOR } }\n'
       '\tstate_production_speed_buildings_factor = TFRKPHN_opp_malus\n}\n'
       'TFRKPHN_local_opp_nat = {\n\ticon = GFX_modifiers_TFRKPHN_local_ally\n\tpolitical_power_factor = TFRKPHN_opp_nat\n}\n')
    wr('localisation/korean/TFRKPHN_local_opp_l_korean.yml',
       'l_korean:\n # [안내] tools/local_opp/build.py 가 만든다.\n'
       ' TFRKPHN_local_opp:0 "야당 단체장"\n'
       ' TFRKPHN_local_opp_desc:0 "이 지역의 시장이나 도지사가 정부와 다른 당입니다. 중앙정부 사업마다 협의가 늘어지고, 착공 승인과 예산 집행이 한 박자씩 늦습니다. 야당 단체장 한 자리마다 건설 속도가 3% 느려집니다."\n'
       ' TFRKPHN_local_opp_nat:0 "지방 권력의 반대"\n'
       ' TFRKPHN_local_opp_nat_desc:0 "시도지사 열일곱 자리 가운데 야당이 [?TFRKPHN_opp_total|0]자리를 쥐고 있습니다. 시도지사 협의회는 정부 정책마다 공동 성명을 내고, 지방비 분담을 거부합니다. 8자리를 넘는 한 자리마다 정치력 획득이 3% 줄어듭니다. 다음 지방선거에서 되찾아야 풀립니다."\n', bom=True)
    p = R + 'common/on_actions/TFRKPHN_on_actions.txt'; t = open(p, encoding='utf-8').read()
    if 'TFRKPHN_opp_apply' in t: return
    a = 'if = { limit = { NOT = { has_country_flag = TFRKPHN_ally_tick } } set_country_flag = { flag = TFRKPHN_ally_tick days = 30 value = 1 } TFRKPHN_ally_apply = yes }\n'
    assert t.count(a) == 1
    t = t.replace(a, 'if = { limit = { NOT = { has_country_flag = TFRKPHN_ally_tick } } set_country_flag = { flag = TFRKPHN_ally_tick days = 30 value = 1 } TFRKPHN_ally_apply = yes TFRKPHN_opp_apply = yes }\t# local_opp 야당 단체장 (tools/local_opp/build.py)\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(t)

if __name__ == '__main__':
    build(); print('ok')
