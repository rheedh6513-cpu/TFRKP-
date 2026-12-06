# 심상정 루트: 중점과 개혁 「정의로운 전환」 (사용자 2026-12-06 16시 33분, 중점 설명과 선택지 다섯은 사용자 원안 [사람이 씀]).
# 국방개혁(rf10)과 같은 틀: 중점이 탭을 열고, 탭의 다섯 과제를 모두 마치면 개혁이 통과해 바위가 한 칸 오른다.
# 같은 날 사건 「전장연 지하철 시위 중단」(7525, 2022.2.23)도 여기서 만든다. 다시 돌려도 된다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
HDR = '# [안내] 심상정 정부 정의로운 전환. tools/sim_jt/build.py 가 만든다.\n'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')

INC = 'set_temp_variable = {{ income_var_temp = {v} }} add_income_with_inflation = yes'
PEO = 'add_to_variable = {{ TFRKPHN_sim_people = {v} }}'
A2C = ('random_owned_controlled_state = { limit = { arms_factory > 0 } remove_building = { type = arms_factory level = 1 } '
       'add_building_construction = { type = industrial_complex level = 1 instant_build = yes } }')
MAJ = ('custom_trigger_tooltip = { tooltip = TFRKPHN_sim_def_need_seats_tt check_variable = { TFRKPHN_sim_seats > 150.5 } } '
       'custom_trigger_tooltip = { tooltip = TFRKPHN_sim_def_need_people_tt check_variable = { TFRKPHN_sim_people > 50.5 } }')
# (키, 이름, 정치력, 조건, 효과, 툴팁, 설명)
T = [
 ('jt_1', '석탄화력 발전소 전환', 50, '',
  'add_resource = { type = coal amount = -10 state = 525 } 869 = { TFRKPHN_sim_jt_farm2 = yes } 871 = { TFRKPHN_sim_jt_farm2 = yes }',
  '충청도의 에너지 §R-10§!\n전라도에 에너지 농장 §G+2§!\n강원도에 에너지 농장 §G+2§!\n§g원전이나 화력 발전소가 있어 농장을 지을 수 없는 도에는 같은 몫의 에너지(+8)가 대신 붙습니다.§!',
  '충청 해안의 석탄화력 발전소를 차례로 멈춥니다. 그 자리를 전라도와 강원도의 바람과 햇빛이 메웁니다.'),
 ('jt_2', '고용승계 보장', 50, '',
  INC.format(v=-10) + ' add_stability = 0.025 ' + PEO.format(v=5),
  '유동성 §R-10§!\n안정도 §G+2.5%§!\n민중 지지도 §G+5§!',
  '문을 닫는 발전소와 공장의 노동자를 새 재생에너지 사업장이 그대로 받습니다. 일자리를 잃는 사람 없이 일터만 바뀝니다.'),
 ('jt_3', '전환 기금 설립', 50, '',
  INC.format(v=-10) + ' add_stability = 0.025 ' + PEO.format(v=5),
  '유동성 §R-10§!\n안정도 §G+2.5%§!\n민중 지지도 §G+5§!',
  '연기금과 공공 재원으로 전환 기금을 세웁니다. 전환을 겪는 노동자의 재교육과 생계, 지역의 새 산업에 이 돈이 쓰입니다.'),
 ('jt_4', '죽음의 산업 전환', 50, '',
  ' '.join([A2C] * 4),
  '군수 공장 §R4개§!가 민간 공장 §G4개§!로 바뀝니다.',
  '무기를 만들던 공장의 기계를 바꿉니다. 같은 노동자가 같은 공장에서 이제 다른 물건을 만듭니다.'),
 ('jt_5', '정의로운 전환 특별법 통과', 75, MAJ,
  'set_country_flag = TFRKPHN_sim_jt_law TFRKPHN_sim_jt_refresh = yes add_stability = 0.025 ' + INC.format(v=-10) + ' add_ideas = TFRKPHN_sim_idea_jt',
  '에너지 농장 한 단계마다 에너지 §G+1§!\n안정도 §G+2.5%§!\n유동성 §R-10§!\n국가 정신 §Y정의로운 전환§!을 얻습니다: 민간 공장 건설 속도 §G+10%§!',
  '고용승계와 전환 기금, 지역 재생을 하나의 법으로 묶습니다. 전환의 부담은 노동자와 지역이 아니라 사회 전체가 나눠 집니다.'),
]
FOCUS_DESC = '기후 위기와 산업구조의 전환은 피할수 없는 시대정신이 되었습니다.\n고용승계와 펀드연금 등으로 전환 과정에서 일자리와 생계를 잃을 위험에 처한 노동자와 지역사회를 보호하고 전환의 부담을 공정하게 나눠야 할 것입니다.'

# ---------- 결정 ----------
out = HDR + 'TFRKPHN_sim_jt_category = {\n'
for k, nm, pp, cond, eff, tt, desc in T:
    out += (f'\tTFRKPHN_sim_{k} = {{\n\t\ticon = GFX_decision_generic_construction\n\t\tcost = {pp}\n\t\tfire_only_once = yes\n\t\tvisible = {{ always = yes }}\n'
            f'\t\tavailable = {{ {cond} }}\n'
            f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt\n\t\t\thidden_effect = {{ {eff} set_country_flag = TFRKPHN_sim_{k}_done TFRKPHN_sim_jt_step = yes }}\n\t\t}}\n'
            '\t\tai_will_do = { factor = 0 }\n\t}\n')
wr('common/decisions/TFRKPHN_sim_jt_decisions.txt', out + '}\n')
wr('common/decisions/categories/TFRKPHN_sim_jt_category.txt', HDR +
   'TFRKPHN_sim_jt_category = {\n\ticon = generic_political_actions\n\tpriority = 223\n\tallowed = { original_tag = KOR }\n'
   '\tvisible = { has_country_flag = TFRKPHN_sim_jt_open NOT = { has_country_flag = TFRKPHN_sim_jt_passed } }\n}\n')

# ---------- 효과 ----------
wr('common/scripted_effects/TFRKPHN_sim_jt_scripted_effects.txt', HDR +
   'TFRKPHN_sim_jt_step = {\n\tadd_to_variable = { TFRKPHN_sim_jt_n = 1 }\n'
   '\tclamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 }\n\tclamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 }\n\tTFRKPHN_sim_seats_calc = yes\n'
   '\tif = { limit = { check_variable = { TFRKPHN_sim_jt_n > 4.5 } }\n'
   '\t\tcustom_effect_tooltip = TFRKPHN_sim_rock_up_tt\n\t\tTFRKPHN_sim_rf_pace = yes\n\t\tset_country_flag = TFRKPHN_sim_jt_passed\n'
   '\t\tclr_country_flag = TFRKPHN_sim_rf_running\n\t\tadd_to_variable = { TFRKPHN_sim_rock = 1 }\n\t\tclamp_variable = { var = TFRKPHN_sim_rock min = 0 max = 10 }\n'
   '\t\tset_variable = { TFRKPHN_sim_rock_f = TFRKPHN_sim_rock }\n\t\tadd_to_variable = { TFRKPHN_sim_rock_f = 1 }\n\t}\n}\n'
   '# 석탄화력 전환: 농장 2단계. TFR 규칙상 원전/화력 발전소와 같은 주에는 농장을 못 지으므로(전라도는 원전이 있다)\n'
   '# 그런 주에는 농장 2단계 몫(농장 1단계 = 에너지 4)을 주 수정자로 대신 준다. 특별법 뒤에는 단계당 +1 도 함께.\n'
   'TFRKPHN_sim_jt_farm2 = {\n\tif = {\n\t\tlimit = { OR = { nuclear_reactor > 0 power_plant > 0 } }\n'
   '\t\tset_variable = { TFRKPHN_sim_jt_vf = 2 }\n\t\tTFRKPHN_sim_jt_vcalc = yes\n'
   '\t\tif = { limit = { NOT = { has_dynamic_modifier = { modifier = TFRKPHN_sim_jt_virtual } } } add_dynamic_modifier = { modifier = TFRKPHN_sim_jt_virtual } }\n'
   '\t\tforce_update_dynamic_modifier = yes\n\t}\n'
   '\telse = { add_building_construction = { type = energy_farm level = 2 instant_build = yes } }\n}\n'
   'TFRKPHN_sim_jt_vcalc = {\n\tset_variable = { TFRKPHN_sim_jt_ve = TFRKPHN_sim_jt_vf }\n\tmultiply_variable = { TFRKPHN_sim_jt_ve = 4 }\n'
   '\tif = { limit = { owner = { has_country_flag = TFRKPHN_sim_jt_law } } add_to_variable = { TFRKPHN_sim_jt_ve = TFRKPHN_sim_jt_vf } }\n}\n'
   '# 특별법: 에너지 농장 한 단계마다 에너지(석탄 자원) +1. 매달 다시 센다.\n'
   'TFRKPHN_sim_jt_refresh = {\n\tevery_owned_state = {\n\t\tif = { limit = { has_dynamic_modifier = { modifier = TFRKPHN_sim_jt_virtual } } TFRKPHN_sim_jt_vcalc = yes force_update_dynamic_modifier = yes }\n\t\tif = {\n\t\t\tlimit = { energy_farm > 0 }\n\t\t\tset_variable = { TFRKPHN_sim_jt_e = 1 }\n'
   + ''.join(f'\t\t\tif = {{ limit = {{ energy_farm > {i} }} set_variable = {{ TFRKPHN_sim_jt_e = {i + 1} }} }}\n' for i in range(1, 10)) +
   '\t\t\tif = { limit = { NOT = { has_dynamic_modifier = { modifier = TFRKPHN_sim_jt_state } } } add_dynamic_modifier = { modifier = TFRKPHN_sim_jt_state } }\n'
   '\t\t\tforce_update_dynamic_modifier = yes\n\t\t}\n\t}\n}\n')
wr('common/dynamic_modifiers/TFRKPHN_sim_jt_dynamic_modifiers.txt', HDR +
   'TFRKPHN_sim_jt_state = {\n\tenable = { always = yes }\n'
   '\tremove_trigger = { OR = { NOT = { energy_farm > 0 } NOT = { owner = { has_country_flag = TFRKPHN_sim_jt_law } } } }\n'
   '\tstate_resource_coal = TFRKPHN_sim_jt_e\n}\n'
   '# 농장을 못 짓는 주에 대신 붙는 재생에너지 몫\n'
   'TFRKPHN_sim_jt_virtual = {\n\tenable = { always = yes }\n\tstate_resource_coal = TFRKPHN_sim_jt_ve\n}\n')
wr('common/on_actions/TFRKPHN_sim_jt_on_actions.txt', HDR +
   'on_actions = {\n\ton_monthly = {\n\t\teffect = {\n\t\t\tif = { limit = { has_country_flag = TFRKPHN_sim_jt_law } TFRKPHN_sim_jt_refresh = yes }\n\t\t}\n\t}\n'
   '\ton_daily_KOR = {\n\t\teffect = {\n'
   '\t\t\t# 2022.2.23 전장연 지하철 시위 중단 (심상정 칩거 사건 152 와 같은 조건)\n'
   '\t\t\tif = {\n\t\t\t\tlimit = {\n\t\t\t\t\tNOT = { date < 2022.2.23 }\n\t\t\t\t\tdate < 2022.3.9\n'
   '\t\t\t\t\thas_country_flag = TFRKP_HN_PPP_hong\n\t\t\t\t\thas_country_flag = TFRKP_HN_DPK_lee_nakyeon\n'
   '\t\t\t\t\tNOT = { has_global_flag = TFRKPHN_sim_jjy_0223 }\n\t\t\t\t}\n'
   '\t\t\t\tset_global_flag = TFRKPHN_sim_jjy_0223\n\t\t\t\tcountry_event = { id = tfrkphn.7525 }\n\t\t\t}\n'
   '\t\t}\n\t}\n}\n')
wr('common/ideas/TFRKPHN_sim_jt_ideas.txt', HDR + 'ideas = {\n\tcountry = {\n\t\tTFRKPHN_sim_idea_jt = {\n\t\t\tpicture = generic_production_bonus\n'
   '\t\t\tallowed = { always = no }\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {\n\t\t\t\tproduction_speed_industrial_complex_factor = 0.1\n\t\t\t}\n\t\t}\n\t}\n}\n')

# ---------- 사건 7525 ----------
wr('events/TFRKPHN_sim_jjy_events.txt', '# [안내] 사건 「전장연 지하철 시위 중단」 [사람이 씀] (사용자 2026-12-06 16시 33분). 2022.2.23, tools/sim_jt/build.py 가 만든다.\n'
   'add_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7525\n\ttitle = tfrkphn.7525.t\n\tdesc = tfrkphn.7525.d\n'
   '\tpicture = GFX_TFRKPHN_sim_jjy\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7525.a\n\t}\n}\n')
wr('interface/TFRKPHN_sim_jjy.gfx', 'spriteTypes = {\n\tspriteType = {\n\t\tname = "GFX_TFRKPHN_sim_jjy"\n\t\ttexturefile = "gfx/event_pictures/TFRKPHN_sim_jjy.png"\n\t}\n}\n')
EV_T = '전장연 지하철 시위 중단... "심상정 외 다른 후보도 약속해 달라"'
EV_D = ('KBS 뉴스\n\n'
 '전장연 측은 "지난 21일 심상정 후보가 TV토론에서 장애인 이동권 보장에 대해 언급하고, 오늘은 출근 선전전에 방문하기로 했다"면서, 오늘부터는 출근길에 지하철에 타고 내리는 방식의 시위는 멈추겠다고 밝혔습니다.\n\n'
 '집회 현장을 방문한 정의당 심상정 대선 후보는 "이동을 해야 일을 하고, 교육을 받고, 삶을 살아갈 수 있다"며 "장애인들이 비난을 감수하고 투쟁한 것"이라고 말했습니다. 그러면서 "이낙연, 홍준표, 안철수 후보도 장애인 이동권 예산 확보를 확실히 보장할 수 있도록 입장을 말해달라"고 덧붙였습니다.\n\n'
 '앞서 심상정 후보는 그제(21일) 대선 TV토론 마무리 발언에서 "(출근길 시위의) 책임은 시위하는 장애인에 있는 게 아니라, 세계 10위 경제선진국임에도 불구하고 장애인들에게 이동권조차 보장하지 못한 정치권에 있다"고 말했습니다.\n\n'
 '다만, 이들은 다음 달 2일에 예정된 \'사회 분야\' 대선 TV 토론회에서 다른 대선 후보들이 장애인의 권리를 기획재정부의 예산을 통해 보장한다는 약속을 하지 않으면 출근길 시위를 재개할 것이라고 밝혔습니다.')

# ---------- 중점 ----------
fp = R + 'common/national_focus/TFRKPHN_sim_focus.txt'
s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
if 'id = TFRKPHN_sim_10' not in s:
    fx = ('\tfocus = {\n\t\tid = TFRKPHN_sim_10\t# 정의로운 전환 (사용자 2026-12-06 16시 33분). 10대 개혁의 하나: 진행 중인 개혁이 없어야 고를 수 있다\n'
          '\t\ticon = GFX_goal_generic_construct_civ_factory\n\t\tx = 10\n\t\ty = 2\n\t\tcost = 3.75\n\t\tprerequisite = { focus = TFRKPHN_sim_02 }\n'
          '\t\tavailable = {\n\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_one_at_a_time_tt NOT = { has_country_flag = TFRKPHN_sim_rf_running } }\n\t\t}\n'
          '\t\tai_will_do = { factor = 1 }\n\t\tcompletion_reward = {\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_10_tt\n'
          '\t\t\thidden_effect = {\n\t\t\t\tset_country_flag = TFRKPHN_sim_jt_open\n\t\t\t\tset_country_flag = TFRKPHN_sim_rf_running\n\t\t\t\tset_variable = { TFRKPHN_sim_jt_n = 0 }\n\t\t\t}\n\t\t}\n\t}\n')
    i = s.index('\tfocus = {\n\t\tid = TFRKPHN_sim_m1')
    s = s[:i] + fx + s[i:]
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

# ---------- 개혁 결정 rf09 를 rf10 처럼 자리표시로 ----------
dp = R + 'common/decisions/TFRKPHN_sim_decisions.txt'
s = open(dp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
i = s.index('\tTFRKPHN_sim_rf09 = {'); d = 0; j = s.index('{', i)
while True:
    if s[j] == '{': d += 1
    elif s[j] == '}':
        d -= 1
        if d == 0: break
    j += 1
new = ('\tTFRKPHN_sim_rf09 = {\t# 정의로운 전환: 중점 정의로운 전환으로 열고, 탭의 다섯 과제를 모두 마치면 통과 (tools/sim_jt/build.py)\n'
       '\t\ticon = GFX_decision_generic_construction\n'
       '\t\tvisible = { has_completed_focus = TFRKPHN_sim_10 NOT = { has_country_flag = TFRKPHN_sim_jt_passed } }\n'
       '\t\tavailable = { custom_trigger_tooltip = { tooltip = TFRKPHN_sim_jt_wait_tt always = no } }\n'
       '\t\tcomplete_effect = { }\n\t\tai_will_do = { factor = 0 }\n\t}')
s = s[:i] + new + s[j + 1:]
open(dp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

# ---------- 글 ----------
L = ['l_korean:', ' # [안내] tools/sim_jt/build.py 가 만든다.',
     ' TFRKPHN_sim_10:0 "정의로운 전환"', f' TFRKPHN_sim_10_desc:0 "{esc(FOCUS_DESC)}"',
     ' TFRKPHN_sim_10_tt:0 "§Y10대 개혁§!의 하나인 §Y정의로운 전환§!이 국회에 올라갑니다.\\n결정 탭 §Y정의로운 전환§!이 열립니다. 다섯 과제를 모두 마치면 개혁이 통과합니다."',
     ' TFRKPHN_sim_rf09_desc:0 "석탄 발전소를 닫고, 무기 공장을 바꾸고, 그곳에서 일하던 노동자와 지역의 생계를 지킵니다. 중점 §Y정의로운 전환§!으로 엽니다."',
     ' TFRKPHN_sim_jt_wait_tt:0 "결정 탭 §Y정의로운 전환§!의 다섯 과제를 모두 마치면 통과합니다. (지금 §Y[?TFRKPHN_sim_jt_n|0]§! / 5)"',
     ' TFRKPHN_sim_jt_category:0 "정의로운 전환"',
     ' TFRKPHN_sim_jt_category_desc:0 "전환의 부담을 노동자와 지역에만 지우지 않습니다. 다섯 과제를 모두 마치면 개혁 §Y정의로운 전환§!이 통과합니다. (지금 §Y[?TFRKPHN_sim_jt_n|0]§! / 5)"',
     ' TFRKPHN_sim_jt_state:0 "정의로운 전환"',
     ' TFRKPHN_sim_jt_virtual:0 "재생에너지 단지"',
     ' TFRKPHN_sim_idea_jt:0 "정의로운 전환"',
     ' TFRKPHN_sim_idea_jt_desc:0 "전환의 부담은 사회 전체가 나눠 집니다. 문을 닫은 발전소 자리에 새 공장이 섭니다."',
     f' tfrkphn.7525.t:0 "{esc(EV_T)}"', f' tfrkphn.7525.d:0 "{esc(EV_D)}"', ' tfrkphn.7525.a:0 "이제 편히 출근좀 하려나?"']
for k, nm, pp, cond, eff, tt, desc in T:
    L += [f' TFRKPHN_sim_{k}:0 "{nm}"', f' TFRKPHN_sim_{k}_desc:0 "{esc(desc)}"', f' TFRKPHN_sim_{k}_tt:0 "{esc(tt)}"']
txt = '\n'.join(L) + '\n'
bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
assert not bad, bad
wr('localisation/korean/replace/zzzzzzzzzzzzzzz_TFRKPHN_sim_jt_l_korean.yml', txt, bom=True)
print('ok')
