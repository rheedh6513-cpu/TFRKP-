# 이낙연 중점 6 「개혁구성하기」가 여는 결정 탭 「국민생활기준 2030」 (사용자 2026-12-05 21시 24분 "이낙연 관련 이름으로 개혁탭 열리게, 총 1,2,3,4단계로 나눠짐").
# 이름과 분야는 이낙연이 2021년 2월 2일 국회 교섭단체 대표연설에서 제안한 「국민생활기준 2030」(최저기준 보장, 적정기준 지향).
# 사용자 21시 28분 "디시전 여러개로 나누고 각각 50정치력으로, 누를수록 피라미드 색이 들어오는": 단계마다 결정 셋, 각 정치력 50. 21시 30분 "결정 5개로": 단계마다 다섯.
# 결정 하나를 누를 때마다 피라미드 칸이 3분의 1씩 아래에서부터 찬다 (tools/nak_rf/pyramid.py). 한 단계의 셋을 다 하면 단계 보너스와 다음 단계.
# 실제 제안 항목: 범국민특별위원회, 아동수당 만 18세까지, 청년 최저 생활, 온종일 돌봄 40%, 전국민 상병수당, 전국민고용보험, 산업안전보건청,
# 대도시권 주택 공급과 공공성, 디지털 교육과 기초학력 지원. 설명과 효과 글은 Claude가 쓴 것.
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def W(p, s, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='').write(s.replace('\n', '\r\n'))
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
MS = lambda n: f'custom_effect_tooltip = TFRKPHN_nak_ms_add{n}_tt hidden_effect = {{ add_to_variable = {{ TFRKPHN_nak_ms = {n} }} TFRKPHN_nak_ms_refresh = yes }}'
GOV = lambda n: f'custom_effect_tooltip = TFRKPHN_nak_gov_add{n}_tt hidden_effect = {{ add_to_variable = {{ TFRKPHN_nak_gov = {n} }} TFRKPHN_nak_ms_refresh = yes }}'
# 사용자 21시 31분 "한 디시전 찍으면 그 기간동안 다른 디시전못함": 결정마다 시행 기간, 그동안 이 탭의 다른 결정은 막힌다. 효과와 피라미드는 시행이 끝날 때.
DAYS = 30
STAGES = [
 ('범국민특별위원회', GOV(5), [
   ('특별위원회를 꾸린다', '노동계와 재계, 시민사회와 지방정부가 한 탁자에 앉는 국민생활기준 2030 범국민특별위원회를 꾸립니다.', GOV(2)),
   ('최저기준을 정한다', '소득과 주거, 의료와 돌봄, 교육과 노동에서 국가가 반드시 지킬 최저기준을 정합니다.', GOV(2)),
   ('2030 적정기준을 내건다', '2030년까지 국민이 누려야 할 적정기준을 목표로 내겁니다. 3만 달러 소득에 걸맞은 복지가 목표입니다.', GOV(2)),
   ('전국을 돌며 공청회를 연다', '위원들이 시도마다 공청회를 열어 국민이 바라는 삶의 기준을 직접 듣습니다.', GOV(2)),
   ('재원 계획을 세운다', '2030년까지 필요한 돈을 어디서 마련할지 해마다 나눠 재원 계획을 세웁니다.', GOV(2))]),
 ('소득과 돌봄', 'add_stability = 0.03', [
   ('아동수당을 만 18세까지', '만 7세까지 주던 아동수당을 만 18세까지 넓힙니다.', MS(3)),
   ('청년의 최저 생활', '일자리를 찾는 청년이 최저 생활을 이어 갈 수 있게 소득을 지원합니다.', MS(3)),
   ('온종일 돌봄 40%', '맞벌이 부모를 위해 온종일 돌봄을 받는 아이의 비율을 40%까지 끌어올립니다.', MS(3)),
   ('어르신 돌봄', '혼자 사는 어르신을 지역 돌봄 체계로 이어, 끼니와 병원과 안부를 챙깁니다.', MS(3)),
   ('지역 돌봄센터', '읍면동마다 아이와 어르신을 함께 돌보는 지역 돌봄센터를 세웁니다.', MS(3))]),
 ('노동과 의료', 'add_stability = 0.03', [
   ('전국민 상병수당', '아파서 쉬어도 생활비 걱정이 없도록 전국민 상병수당을 도입합니다.', MS(3)),
   ('전국민고용보험', '고용보험을 플랫폼 노동자와 자영업자까지 모든 일하는 사람에게 넓힙니다.', 'add_manpower = 5000 ' + MS(3)),
   ('산업안전보건청', '일터에서 죽고 다치는 일을 막기 위해 산업안전보건청을 세웁니다.', MS(3)),
   ('필수노동자 보호', '감염병과 재난 속에서도 일을 멈출 수 없는 필수노동자를 법으로 보호하고 지원합니다.', MS(3)),
   ('전 국민 주치의', '동네 의원 한 곳을 내 주치의로 정해, 아프기 전부터 건강을 돌보게 합니다.', MS(3))]),
 ('주거와 교육', GOV(10), [
   ('대도시권 주택 공급', '서울과 대도시권에 좋은 집을 크게 늘려 공급합니다.', MS(3)),
   ('주택의 공공성', '주택의 공공성을 높이고, 시장의 수요에도 함께 답합니다.', MS(3)),
   ('청년 공공임대', '청년과 신혼부부가 오래 살 수 있는 공공임대주택을 역세권에 짓습니다.', MS(3)),
   ('디지털 교육 기반', '모든 학교에 디지털 교육 기반을 깔아 원격 수업에서도 배움이 끊기지 않게 합니다.', MS(3)),
   ('기초학력 지원', '학교에 기초학력 지원 인력을 들여 누구도 배움에서 밀려나지 않게 합니다.', MS(3))]),
]
D = ['# [안내] 이낙연 정부 결정 탭 「국민생활기준 2030」. tools/nak_rf/build.py 가 만든다.', 'TFRKPHN_nak_rf_category = {']
for si, (snm, sbonus, decs) in enumerate(STAGES, 1):
    for di, (dnm, ddesc, deff) in enumerate(decs, 1):
        D.append(
            f'\tTFRKPHN_nak_rf_{si}_{di} = {{\n\t\ticon = GFX_decision_generic_welfare\n\t\tcost = 50\n\t\tfire_only_once = yes\n'
            f'\t\tdays_remove = {DAYS}\n'
            f'\t\tvisible = {{ check_variable = {{ TFRKPHN_nak_rf > {si - 1.5} }} }}\n'
            f'\t\tavailable = {{ custom_trigger_tooltip = {{ tooltip = TFRKPHN_nak_rf_busy_tt NOT = {{ has_country_flag = TFRKPHN_nak_rf_busy }} }} }}\n'
            f'\t\tcomplete_effect = {{ custom_effect_tooltip = TFRKPHN_nak_rf_run_tt hidden_effect = {{ set_country_flag = TFRKPHN_nak_rf_busy }} }}\n'
            f'\t\tremove_effect = {{\n\t\t\tclr_country_flag = TFRKPHN_nak_rf_busy\n\t\t\t{deff}\n'
            f'\t\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_nak_rf_n = 1 }} set_variable = {{ TFRKPHN_nak_rf_f = TFRKPHN_nak_rf_n }} add_to_variable = {{ TFRKPHN_nak_rf_f = 1 }} add_to_variable = {{ TFRKPHN_nak_rf_s{si} = 1 }} TFRKPHN_nak_wf_refresh = yes }}\n'
            f'\t\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_nak_rf_s{si} > 4.5 }} }}\n\t\t\t\tcustom_effect_tooltip = TFRKPHN_nak_rf_stage{si}_tt\n\t\t\t\tset_variable = {{ TFRKPHN_nak_rf = {si} }}\n\t\t\t\t{sbonus}\n\t\t\t}}\n\t\t}}\n'
            f'\t\tai_will_do = {{ factor = 1 }}\n\t}}')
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
# 신복지 동적 국민정신 (사용자 21시 36분 "찍을수록 버프가 늘고 최종적으론 오른쪽 버프 들어오게"): 결정 0개면 최저기준, 20개면 적정기준. 그 사이는 고르게.
BASE = {'stability_factor': 0.04, 'political_power_factor': 0.0, 'monthly_population': 0.05, 'production_speed_buildings_factor': 0.0, 'research_speed_factor': 0.0, 'consumer_goods_factor': 0.02}
FIN = {'stability_factor': 0.15, 'political_power_factor': 0.15, 'monthly_population': 0.15, 'production_speed_buildings_factor': 0.10, 'research_speed_factor': 0.05, 'consumer_goods_factor': 0.02}
VN = {'stability_factor': 'st', 'political_power_factor': 'pp', 'monthly_population': 'pop', 'production_speed_buildings_factor': 'bld', 'research_speed_factor': 'rs', 'consumer_goods_factor': 'cg'}
W('common/dynamic_modifiers/TFRKPHN_nak_welfare_dynamic_modifiers.txt', '# [안내] 신복지. tools/nak_rf/build.py 가 만든다. 값은 TFRKPHN_nak_wf_refresh 가 정한다.\nTFRKPHN_nak_welfare_dyn = {\n\tenable = { always = yes }\n\ticon = GFX_idea_KOR_dpk_lead_pre_lee_idea\n'	# 국민정신 그림도 일단 임시 (사용자 22시 7분). 사진 그림은 GFX_idea_TFRKPHN_nak_welfare 로 만들어 둠
  + ''.join(f'\t{m} = TFRKPHN_nak_wf_{VN[m]}\n' for m in BASE) + '}\n')
E = ['# [안내] 신복지 값: 기본 + (최종 - 기본) x 마친 결정 수 / 20. tools/nak_rf/build.py 가 만든다.', 'TFRKPHN_nak_wf_refresh = {',
     '\tset_temp_variable = { TFRKPHN_nak_wf_t = 0 }', '\tif = { limit = { has_variable = TFRKPHN_nak_rf_n } set_temp_variable = { TFRKPHN_nak_wf_t = TFRKPHN_nak_rf_n } }',
     '\tdivide_temp_variable = { TFRKPHN_nak_wf_t = 20 }']
for m in BASE:
    v = VN[m]
    E.append(f'\tset_variable = {{ TFRKPHN_nak_wf_{v} = {round(FIN[m] - BASE[m], 4)} }} multiply_variable = {{ TFRKPHN_nak_wf_{v} = TFRKPHN_nak_wf_t }} add_to_variable = {{ TFRKPHN_nak_wf_{v} = {BASE[m]} }}')
E += ['\tforce_update_dynamic_modifier = yes', '}']
W('common/scripted_effects/TFRKPHN_nak_welfare_scripted_effects.txt', '\n'.join(E) + '\n')
if os.path.exists(R + 'common/ideas/TFRKPHN_nak_rf_ideas.txt'): os.remove(R + 'common/ideas/TFRKPHN_nak_rf_ideas.txt')
L = ['l_korean:', ' # [안내] 이낙연 결정 탭 국민생활기준 2030. tools/nak_rf/build.py 가 만든다. 글은 Claude가 실제 2021년 제안을 바탕으로 쓴 것.',
 ' TFRKPHN_nak_rf_category:0 "국민생활기준 2030"',
 ' TFRKPHN_nak_rf_category_desc:0 "소득, 주거, 의료, 돌봄, 교육, 노동에서 국가가 국민생활의 최저기준을 보장하고 적정기준을 지향합니다.\\n\\n지금 §Y[?TFRKPHN_nak_rf|0]§! / 4단계를 마쳤습니다 (결정 §Y[?TFRKPHN_nak_rf_n|0]§! / 20). 단계마다 결정이 다섯 있고, 하나에 정치력 50입니다. 결정 하나를 시행하는 30일 동안은 다른 결정을 할 수 없습니다. 시행이 끝날 때마다 피라미드가 아래에서부터 채워지고, 한 단계의 다섯을 모두 하면 단계 보너스와 함께 다음 단계가 열립니다."',
 ' TFRKPHN_nak_rf_busy_tt:0 "지금 시행 중인 개혁이 없어야 합니다."',
 ' TFRKPHN_nak_rf_run_tt:0 "§Y30일§! 동안 시행합니다. 그동안 이 탭의 다른 결정은 할 수 없습니다. 시행이 끝나면 아래 효과가 나고 피라미드가 채워집니다."',
 ' TFRKPHN_nak_rf_open_tt:0 "결정 탭 §Y국민생활기준 2030§!이 열립니다. 네 단계로 나뉜 개혁을 차례로 시행합니다."',
 ' TFRKPHN_nak_welfare_dyn:0 "신복지"',
 ' TFRKPHN_nak_wf_tt:0 "동적 국민정신 §Y신복지§!를 얻습니다. 처음에는 적정기준 초기 실험(안정도 §G+4%§!, 월간 인구 §G+5%§!, 소비재 공장 §R+2%§!)에서 시작해, §Y국민생활기준 2030§! 결정을 마칠 때마다 커집니다.\\n20개를 모두 마치면 전국에 적정기준: 안정도 §G+15%§!, 정치력 획득 §G+15%§!, 월간 인구 §G+15%§!, 건설 속도 §G+10%§!, 연구 속도 §G+5%§!, 소비재 공장 §R+2%§!"',
 ' TFRKPHN_nak_welfare_dyn_desc:0 "이낙연 정부의 신복지입니다. 국민생활기준 2030의 적정기준을 몇몇 시군에서 먼저 시범으로 실시하는 초기 실험에서 출발했습니다. 국민생활기준 2030을 하나씩 이룰 때마다 실험이 전국으로 넓어집니다.\\n\\n지금 결정 §Y[?TFRKPHN_nak_rf_n|0]§! / 20"',
 ' TFRKPHN_nak_b01_06_desc:0 "정부는 흩어진 개혁 과제를 하나의 틀로 묶습니다. 이름은 국민생활기준 2030입니다. 2030년까지 국민 누구나 누려야 할 삶의 바닥을 국가가 정하고 책임진다는 약속입니다.\\n\\n개혁은 네 단계로 나뉩니다. 위원회를 꾸리고, 소득과 돌봄, 노동과 의료, 주거와 교육 순서로 나아갑니다."']
for si, (snm, sbonus, decs) in enumerate(STAGES, 1):
    L.append(f' TFRKPHN_nak_rf_stage{si}_tt:0 "§G{si}단계 {snm}§!을 마칩니다. 다음 단계가 열립니다."' if si < 4 else f' TFRKPHN_nak_rf_stage{si}_tt:0 "§G{si}단계 {snm}§!을 마칩니다. §Y신복지§!가 적정기준에 이릅니다."')
    for di, (dnm, ddesc, deff) in enumerate(decs, 1):
        L += [f' TFRKPHN_nak_rf_{si}_{di}:0 "{si}단계: {dnm}"', f' TFRKPHN_nak_rf_{si}_{di}_desc:0 "{esc(ddesc)}"']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§%' for ch in s), s
W('localisation/korean/replace/zzzzz_TFRKPHN_nak_rf_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
p = R + 'common/national_focus/TFRKPHN_nak_focus.txt'; s = open(p, encoding='utf-8', newline='').read()
b = '\t\t\t# 개혁구성하기: 결정 탭 국민생활기준 2030 (tools/nak_rf)\r\n\t\t\tcustom_effect_tooltip = TFRKPHN_nak_rf_open_tt\r\n\t\t\thidden_effect = { set_country_flag = TFRKPHN_nak_rf_open set_variable = { TFRKPHN_nak_rf = 0 } set_variable = { TFRKPHN_nak_rf_n = 0 } set_variable = { TFRKPHN_nak_rf_f = 1 } }\r\n'
for a in ('\t\t\t# 개혁구성하기 (nak_tree2.py)\r\n\t\t\tadd_political_power = 25\r\n',
          b.replace(' set_variable = { TFRKPHN_nak_rf_n = 0 }', ''),
          b.replace(' set_variable = { TFRKPHN_nak_rf_n = 0 } set_variable = { TFRKPHN_nak_rf_f = 1 }', '')):
    if a in s: s = s.replace(a, b)
assert b in s
open(p, 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['python3', R + 'tools/nak_rf/pyramid.py'], check=True)
subprocess.run(['python3', R + 'tools/nak_rf/welfare_icons.py'], check=True)
print('ok')

# 사건 7513: 개혁구성하기를 끝내면 국민생활기준 2030 설명과 비전 (사용자 21시 40분 "개혁구상하기 이벤트는 2030정책 설명과 비전으로")
# 그림: 사용자가 준 국민생활기준 2030 범국민특별위원회 간담회 사진 (21시 42분). 현수막이 보이게 잘라 500x250, 이벤트 필터.
from PIL import Image
_src = Image.open(R + 'tools/nak_rf/src_ev.jpg').convert('RGB')
_src.crop((40, 70, 1300, 700)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_nak_rf_ev.png')
subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_nak_rf_ev.png'], check=True)
open(R + 'interface/TFRKPHN_nak_rf_ev.gfx', 'w', encoding='utf-8', newline='\r\n').write('# [안내] tools/nak_rf/build.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_nak_rf_ev" texturefile = "gfx/event_pictures/TFRKPHN_nak_rf_ev.png" }\n}\n')
EVT = ('국민생활기준 2030',
 '국회 본회의장의 전광판에 숫자 하나가 떴다. 2030. 대통령은 시정연설 원고의 첫 장을 넘기고 안경을 고쳐 썼다.\n\n'
 '그는 먼저 숫자를 읊었다. 국민소득은 3만 달러를 넘었는데 복지는 아직 2만 달러에 머물러 있다. 아파도 쉬지 못하는 노동자가 있고, 아이를 맡길 곳이 없어 일을 그만두는 부모가 있고, 월급을 모아도 서울에 집 한 칸 마련할 수 없는 청년이 있다. 나라가 부자가 되는 동안 삶의 바닥은 그대로였다는 것이 그의 진단이었다.\n\n'
 '그래서 정부는 바닥부터 정하겠다고 했다. 소득, 주거, 의료, 돌봄, 교육, 노동. 여섯 분야마다 국가가 반드시 지킬 최저기준을 정하고, 2030년까지 국민이 바라는 적정기준으로 끌어올린다. 모두에게 똑같이 나눠 주는 기본소득이 아니라, 누구도 그 아래로 떨어지지 않게 받치는 그물이다. 그물은 위원회에서 시작해 소득과 돌봄, 노동과 의료, 주거와 교육으로 한 층씩 쌓아 올린다.\n\n'
 '연설은 이십삼 분이었다. 야당 의석에서는 재원은 어디서 나오느냐는 고함이 몇 번 나왔고, 여당 의석의 박수는 끝 무렵에야 길어졌다. 대통령은 원고를 덮으며 마지막 문장을 원고 없이 말했다. 2030년에 이 연단에 서는 사람이 오늘의 약속을 숫자로 확인할 수 있게 하겠다고.',
 '삶의 바닥은 국가가 책임진다.')
open(R + 'events/TFRKPHN_nak_rf_events.txt', 'w', encoding='utf-8', newline='\r\n').write(
 '# [안내] tools/nak_rf/build.py 가 만든다. 중점 6 「개혁구성하기」가 부른다.\nadd_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7513\n\ttitle = tfrkphn.7513.t\n\tdesc = tfrkphn.7513.d\n\tpicture = GFX_TFRKPHN_nak_rf_ev\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = { name = tfrkphn.7513.a }\n}\n')
_lp = R + 'localisation/korean/replace/zzzzz_TFRKPHN_nak_rf_l_korean.yml'
_t = open(_lp, encoding='utf-8-sig').read().rstrip('\n')
_t += f'\n tfrkphn.7513.t:0 "{EVT[0]}"\n tfrkphn.7513.d:0 "{esc(EVT[1])}"\n tfrkphn.7513.a:0 "{EVT[2]}"\n'
for _c in _t:
    assert ('가' <= _c <= '힣') or ord(_c) < 128 or _c in '§%﻿', _c
open(_lp, 'w', encoding='utf-8-sig', newline='').write(_t.replace('\r\n', '\n').replace('\n', '\r\n'))
_p = R + 'common/national_focus/TFRKPHN_nak_focus.txt'; _s2 = open(_p, encoding='utf-8', newline='').read()
_a = 'set_variable = { TFRKPHN_nak_rf_f = 1 } }\r\n'
if 'tfrkphn.7513' not in _s2:
    assert _a in _s2
    _s2 = _s2.replace(_a, _a + '\t\t\tcountry_event = { id = tfrkphn.7513 days = 1 }\r\n', 1)
    open(_p, 'w', encoding='utf-8', newline='').write(_s2)
print('ev ok')

# 사건 7514: 중점 11 신복지 (적정기준 초기 실험). 그림: 사용자가 준 신복지정책 지지선언 사진 (21시 44분).
_w = Image.open(R + 'tools/nak_rf/src_welfare.jpg').convert('RGB')
_w.crop((0, 40, 588, 334)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_nak_welfare_ev.png')
subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_nak_welfare_ev.png'], check=True)
open(R + 'interface/TFRKPHN_nak_rf_ev.gfx', 'w', encoding='utf-8', newline='\r\n').write('# [안내] tools/nak_rf/build.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_nak_rf_ev" texturefile = "gfx/event_pictures/TFRKPHN_nak_rf_ev.png" }\n\tspriteType = { name = "GFX_TFRKPHN_nak_welfare_ev" texturefile = "gfx/event_pictures/TFRKPHN_nak_welfare_ev.png" }\n}\n')
EV2 = ('신복지, 첫 시범 지역',
 '보건복지부 브리핑룸의 화면에 지도 한 장이 떴다. 전국 지도 위에 세 곳만 색이 칠해져 있었다. 도시 한 곳, 농촌 한 곳, 공단 한 곳. 신복지 적정기준을 먼저 시험할 지역이었다.\n\n'
 '시범 지역 주민에게는 다음 달부터 동네 돌봄센터가 저녁 아홉 시까지 문을 열고, 혼자 사는 어르신에게는 주 두 번 방문 간호사가 찾아간다. 아파서 일을 쉬면 상병수당이 나오고, 월세가 소득의 삼분의 일을 넘는 집에는 주거비가 보태진다. 정부는 이 모든 것을 일 년 동안 해 본 뒤 숫자로 내놓겠다고 했다.\n\n'
 '시범 지역 발표가 나간 날, 광주의 한 기자회견장에서는 복지 현장의 일꾼들이 글자 판을 하나씩 들고 섰다. 판을 이어 붙이면 한 문장이 되었다. 신복지, 내 삶을 지켜. 다른 지역에서는 왜 우리 동네는 빠졌느냐는 전화가 시청과 군청에 쏟아졌다.',
 '먼저 해 보고, 숫자로 말한다.')
open(R + 'events/TFRKPHN_nak_welfare_events.txt', 'w', encoding='utf-8', newline='\r\n').write(
 '# [안내] tools/nak_rf/build.py 가 만든다. 중점 11 「신복지」가 부른다.\nadd_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7514\n\ttitle = tfrkphn.7514.t\n\tdesc = tfrkphn.7514.d\n\tpicture = GFX_TFRKPHN_nak_welfare_ev\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = { name = tfrkphn.7514.a }\n}\n')
_t = open(_lp, encoding='utf-8-sig').read().rstrip('\n')
if 'tfrkphn.7514.t' not in _t:
    _t += f'\n tfrkphn.7514.t:0 "{EV2[0]}"\n tfrkphn.7514.d:0 "{esc(EV2[1])}"\n tfrkphn.7514.a:0 "{EV2[2]}"\n'
for _c in _t:
    assert ('가' <= _c <= '힣') or ord(_c) < 128 or _c in '§%﻿', _c
open(_lp, 'w', encoding='utf-8-sig', newline='').write(_t.replace('\r\n', '\n').replace('\n', '\r\n'))
_s2 = open(_p, encoding='utf-8', newline='').read()
_a = '\t\t\thidden_effect = { add_dynamic_modifier = { modifier = TFRKPHN_nak_welfare_dyn } TFRKPHN_nak_wf_refresh = yes }\r\n'
if 'tfrkphn.7514' not in _s2:
    assert _a in _s2
    _s2 = _s2.replace(_a, _a + '\t\t\tcountry_event = { id = tfrkphn.7514 days = 1 }\r\n', 1)
    open(_p, 'w', encoding='utf-8', newline='').write(_s2)
print('ev2 ok')
