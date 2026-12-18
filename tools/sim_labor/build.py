# 심상정 정부: 실제 공약으로 개혁 두 개를 여러 단계로 나눈다 (2026-12-04 22시 31분 사용자 "1,2,3부터").
# 출처: 뉴시스 2021-11-12 「신노동법 로드맵」, 경향신문 2022-02-24.
#  - 개혁 「주4일제 도입」(rf03) -> 결정 탭 「주4일제 로드맵」 세 단계: 시민추진본부 -> 시범 사업 -> 입법.
#  - 개혁 「노동 존중 사회」(rf06) -> 결정 탭 「신노동법」 여섯 과제: 5인 미만 근로기준법, 전국민 고용보험, 산재보험,
#    동일노동 동일임금 1~3단계(공공부문 직무급 -> 간접고용 -> 민간).
# 국방개혁(rf10)과 같은 틀: 개혁 결정을 고르면 탭이 열리고, 탭의 과제를 모두 마치면 바위가 한 칸 오른다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
HDR = '# [안내] 심상정 정부 주4일제 로드맵과 신노동법. tools/sim_labor/build.py 가 만든다.\n'

def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

def block(s, name):
    i = s.index('\t' + name + ' = {'); d = 0; j = s.index('{', i)
    while True:
        c = s[j]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: return i, j + 1
        j += 1

NEED = ('\t\tavailable = {\n'
        '\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_need_people_tt check_variable = { TFRKPHN_sim_people > 39.5 } }\n'
        '\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_need_dem_tt check_variable = { TFRKPHN_sim_dem > 39.5 } }\n'
        '\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_one_at_a_time_tt NOT = { has_country_flag = TFRKPHN_sim_rf_running } }\n'
        '\t\t}\n')

def opener(rf, key, passed, total, icon):
    return (f'\t{rf} = {{\t# {key}: 결정을 고르면 탭이 열리고, 탭의 과제를 모두 마치면 통과 (tools/sim_labor/build.py)\n'
            f'\t\ticon = {icon}\n\t\tcost = 50\n\t\tfire_only_once = yes\n'
            + (f'\t\tvisible = {{ has_completed_focus = TFRKPHN_sim_p1 NOT = {{ has_country_flag = TFRKPHN_sim_{key}_passed }} }}\n' if key == 'lb' else f'\t\tvisible = {{ NOT = {{ has_country_flag = TFRKPHN_sim_{key}_passed }} }}\n')
            + f'\t\tavailable = {{\n\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_sim_{key}_open }} custom_trigger_tooltip = {{ tooltip = TFRKPHN_sim_{key}_wait_tt always = no }} }}\n'
            '\t\t\telse = {\n'
            '\t\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_need_people_tt check_variable = { TFRKPHN_sim_people > 39.5 } }\n'
            '\t\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_need_dem_tt check_variable = { TFRKPHN_sim_dem > 39.5 } }\n'
            '\t\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_one_at_a_time_tt NOT = { has_country_flag = TFRKPHN_sim_rf_running } }\n'
            '\t\t\t}\n\t\t}\n'
            '\t\tcomplete_effect = {\n\t\t\tTFRKPHN_lij_tire_dec = yes\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_rf_spend_tt\n'
            f'\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{key}_open_tt\n'
            f'\t\t\thidden_effect = {{ set_country_flag = TFRKPHN_sim_rf_running set_country_flag = TFRKPHN_sim_{key}_open set_variable = {{ TFRKPHN_sim_{key}_n = 0 }} subtract_from_variable = {{ TFRKPHN_sim_people = 20 }} subtract_from_variable = {{ TFRKPHN_sim_dem = 20 }} }}\n'
            '\t\t}\n\t\tai_will_do = { factor = 0 }\n\t}')

# 과제: (키, 이름, 정치력, 걸리는 날, 앞 과제, 효과 코드, 툴팁, 설명)
SC = 'add_to_variable = {{ TFRKPHN_sc = {v} }} clamp_variable = {{ var = TFRKPHN_sc min = 0 max = 100 }}'
PEO = 'add_to_variable = {{ TFRKPHN_sim_people = {v} }}'
FD = [
    ('fd_1', '주4일제 시민추진본부', 30, 0, None, PEO.format(v=5),
     '민중 지지도 §G+5§!',
     '노동조합, 자영업자, 중소기업, 대기업 대표가 한 탁자에 앉습니다. 언제, 어디부터, 임금은 어떻게 할지를 함께 정합니다.'),
    ('fd_2', '시범 사업', 50, 180, 'fd_1', PEO.format(v=5) + ' TFRKPHN_sim_dem_minus3 = yes add_stability = 0.02',
     '§Y180일§! 동안 시범 사업을 합니다.\n끝나면 안정도 §G+2%§!, 민중 지지도 §G+5§!\n재계가 반발합니다: 민주당과의 협력 §R-3석§!',
     '교대제 사업장, 여성 노동자가 많은 사업장, 탄소를 많이 내는 사업장에서 먼저 주4일제를 해 봅니다. 주4일제를 들이는 기업에는 세금과 사회보험료를 깎아 줍니다.'),
    ('fd_3', '주4일제 입법', 75, 0, 'fd_2', PEO.format(v=5),
     '민중 지지도 §G+5§!\n국가 정신 §Y주4일제§!를 얻습니다.',
     '시범 사업의 성적표를 들고 국회로 갑니다. 단시간 저임금 노동자에게는 최소 노동시간을 보장하고, 모자라는 소득은 평등수당으로 메웁니다.'),
]
# 2026-12-18 사용자 원안 아홉 과제로 바꿈 (이름과 과반 조건은 사용자, 효과와 설명은 Claude 임시). 'SEAT' = 확보 의석 151 이상.
KKUL = 'country_event = { id = tfrkphn.7911 days = 1 }'
LB = [
    ('lb_1', '노란봉투법 입법', 75, 0, 'SEAT', PEO.format(v=6) + ' TFRKPHN_sim_dem_minus3 = yes ' + SC.format(v=3),
     '민중 지지도 §G+6§!  촛불 §G+3§!\n경제단체가 반발합니다: 민주당과의 협력 §R-3석§!',
     '파업한 노동자에게 회사가 수십억 원의 손해배상을 물리는 일을 막고, 하청 노동자가 원청과 직접 교섭할 수 있게 합니다.'),
    ('lb_2', '공무원 정치기본법 입법', 50, 0, 'SEAT', PEO.format(v=4) + ' add_stability = -0.02',
     '민중 지지도 §G+4§!  안정도 §R-2%§!',
     '공무원과 교사도 퇴근한 뒤에는 시민입니다. 정당에 가입하고 후원하고 자기 생각을 말할 권리를 돌려줍니다.'),
    ('lb_3', '노동조합 확대', 50, 0, None, PEO.format(v=5) + ' ' + SC.format(v=3),
     '민중 지지도 §G+5§!  촛불 §G+3§!',
     '노동조합에 든 노동자는 열에 하나 남짓입니다. 작은 사업장과 비정규직도 노조를 만들고 들어갈 수 있도록 길을 엽니다.'),
    ('lb_4', '외국인 노동자 보호', 40, 0, None, PEO.format(v=2) + ' add_stability = 0.01 ' + KKUL,
     '민중 지지도 §G+2%§!  안정도 §G+1%§!'.replace('§G+2%§!', '§G+2§!'),
     '사업장을 옮길 자유를 주고, 기숙사와 임금 체불을 감독하고, 다친 사람이 산재를 신청해도 쫓겨나지 않게 합니다.'),
    ('lb_5', '작업중지권 보장', 40, 0, None, PEO.format(v=3) + ' ' + SC.format(v=2),
     '민중 지지도 §G+3§!  촛불 §G+2§!',
     '위험하다고 느끼면 노동자가 스스로 기계를 멈출 수 있습니다. 멈췄다는 이유로 불이익을 주면 사업주가 처벌받습니다.'),
    ('lb_6', '휴식권 보장', 40, 0, None, 'add_stability = 0.02',
     '안정도 §G+2%§!',
     '모든 사업장에 쉴 공간을 두게 하고, 일하는 시간 사이에 쉬는 시간을 법으로 못 박습니다.'),
    ('lb_7', '최저임금 인상', 50, 0, None, PEO.format(v=5) + ' TFRKPHN_sim_dem_minus3 = yes',
     '민중 지지도 §G+5§!\n자영업자들이 반발합니다: 민주당과의 협력 §R-3석§!',
     '최저임금으로 한 달을 살 수 있어야 합니다. 대신 영세 자영업자의 카드 수수료와 임대료 부담을 함께 덜어 줍니다.'),
    ('lb_8', '플랫폼, 특수고용 노동자의 노동자성 보장', 50, 0, None, PEO.format(v=4) + ' ' + SC.format(v=3),
     '민중 지지도 §G+4§!  촛불 §G+3§!',
     '배달 기사, 대리기사, 택배 기사, 학습지 교사는 사장님이라 불리지만 앱과 회사의 지시를 받습니다. 이들을 노동자로 보고 최저임금을 적용합니다.'),
    ('lb_9', '기간제법 개정', 75, 0, 'SEAT', PEO.format(v=6) + ' add_stability = -0.02 ' + SC.format(v=3),
     '민중 지지도 §G+6§!  촛불 §G+3§!  안정도 §R-2%§!',
     '제1조. 상시 지속적인 업무에는 기간제 노동자 고용을 금지한다.\n제2조. 기간제 노동자는 법에 정한 사유가 있을 때에만 쓸 수 있다.\n제3조. 정규직과 비정규직간 합리적인 이유없는 임금차별을 금지한다.'),
]
IDEAS = {
    'fd': ('TFRKPHN_sim_idea_4day', '주4일제', {'stability_factor': 0.05, 'political_power_factor': 0.05, 'consumer_goods_factor': 0.02},
           '주 4일 일하고 3일 쉽니다. 임금은 그대로입니다. 공장은 사람을 더 뽑아야 했고, 주말의 거리는 붐볐습니다.'),
    'lb': ('TFRKPHN_sim_idea_labor', '노동존중사회', {'stability_factor': 0.05, 'war_support_factor': -0.02, 'production_speed_buildings_factor': 0.05},
           '일하는 사람은 고용 형태나 사업장 크기와 상관없이 일할 권리, 쉴 권리, 단결할 권리를 누립니다.'),
}

def tasks(key, LST, cat, total):
    out = f'{cat} = {{\n'
    for k, nm, pp, days, prev, eff, tt, desc in LST:
        out += f'\tTFRKPHN_sim_{k} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\t# 임시\n\t\tfire_only_once = yes\n\t\tvisible = {{ always = yes }}\n'
        cond = ('custom_trigger_tooltip = { tooltip = TFRKPHN_sim_def_need_seats_tt check_variable = { TFRKPHN_sim_seats > 150.5 } }' if prev == 'SEAT' else f'has_country_flag = TFRKPHN_sim_{prev}_done') if prev else ''
        out += f'\t\tavailable = {{ {cond} }}\n'
        done = f'set_country_flag = TFRKPHN_sim_{k}_done TFRKPHN_sim_{key}_step = yes'
        if days:
            out += f'\t\tdays_remove = {days}\n\t\tcomplete_effect = {{ }}\n\t\tremove_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt\n\t\t\thidden_effect = {{ {eff} {done} }}\n\t\t}}\n'
        else:
            out += f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt\n\t\t\thidden_effect = {{ {eff} {done} }}\n\t\t}}\n'
        out += '\t\tai_will_do = { factor = 0 }\n\t}\n'
    return out + '}\n'

def step(key, total, idea, ev=None):
    return (f'TFRKPHN_sim_{key}_step = {{\n\tadd_to_variable = {{ TFRKPHN_sim_{key}_n = 1 }}\n'
            '\tclamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 }\n\tclamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 }\n\tTFRKPHN_sim_seats_calc = yes\n'
            f'\tif = {{ limit = {{ check_variable = {{ TFRKPHN_sim_{key}_n > {total - 0.5} }} }}\n'
            '\t\tcustom_effect_tooltip = TFRKPHN_sim_rock_up_tt\n\t\tTFRKPHN_sim_rf_pace = yes\n'
            f'\t\tset_country_flag = TFRKPHN_sim_{key}_passed\n\t\tTFRKPHN_ms_{idea[8:]} = yes\n'
            '\t\tclr_country_flag = TFRKPHN_sim_rf_running\n\t\tadd_to_variable = { TFRKPHN_sim_rock = 1 }\n\t\tclamp_variable = { var = TFRKPHN_sim_rock min = 0 max = 10 }\n'
            '\t\tset_variable = { TFRKPHN_sim_rock_f = TFRKPHN_sim_rock }\n\t\tadd_to_variable = { TFRKPHN_sim_rock_f = 1 }\n\t}\n}\n')

if __name__ == '__main__':
    p = 'common/decisions/TFRKPHN_sim_decisions.txt'
    s = open(R + p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.replace('\r\n', '\n')
    for rf, key, icon in (('TFRKPHN_sim_rf03', 'fd', 'GFX_decision_generic_political_discourse'), ('TFRKPHN_sim_rf06', 'lb', 'GFX_decision_generic_political_discourse')):
        a, b = block(s, rf)
        s = s[:a] + opener(rf, key, None, None, icon) + s[b:]
    open(R + p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
    wr('common/decisions/TFRKPHN_sim_labor_decisions.txt', HDR + tasks('fd', FD, 'TFRKPHN_sim_fd_category', 3) + tasks('lb', LB, 'TFRKPHN_sim_lb_category', 9))
    wr('common/decisions/categories/TFRKPHN_sim_labor_category.txt', HDR +
       'TFRKPHN_sim_fd_category = {\n\ticon = generic_political_actions\n\tpriority = 225\n\tallowed = { original_tag = KOR }\n\tvisible = { has_country_flag = TFRKPHN_sim_fd_open NOT = { has_country_flag = TFRKPHN_sim_fd_passed } }\n}\n'
       'TFRKPHN_sim_lb_category = {\n\ticon = generic_political_actions\n\tpriority = 224\n\tallowed = { original_tag = KOR }\n\tvisible = { has_country_flag = TFRKPHN_sim_lb_open NOT = { has_country_flag = TFRKPHN_sim_lb_passed } }\n}\n')
    wr('common/scripted_effects/TFRKPHN_sim_labor_scripted_effects.txt', HDR + step('fd', 3, IDEAS['fd'][0]) + step('lb', 9, IDEAS['lb'][0]))
    idt = HDR + 'ideas = {\n\tcountry = {\n'
    for k, (iid, nm, mods, d) in IDEAS.items():
        idt += f'\t\t{iid} = {{\n\t\t\tpicture = generic_production_bonus\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{\n' + ''.join(f'\t\t\t\t{a} = {b}\n' for a, b in mods.items()) + '\t\t\t}\n\t\t}\n'
    wr('common/ideas/TFRKPHN_sim_labor_ideas.txt', idt + '\t}\n}\n')
    esc = lambda t: t.replace('\n', '\\n').replace('"', '\\"')
    L = ['l_korean:', ' # [안내] 심상정 정부 주4일제 로드맵과 신노동법. tools/sim_labor/build.py 가 만든다.',
         ' TFRKPHN_sim_fd_category:0 "주4일제 로드맵"',
         ' TFRKPHN_sim_fd_category_desc:0 "주4일제는 한 번에 오지 않습니다. 사회적 합의를 모으고, 시범 사업으로 증명하고, 그다음에 법으로 만듭니다. 세 단계를 모두 마치면 개혁 §Y주4일제 도입§!이 통과합니다. (지금 §Y[?TFRKPHN_sim_fd_n|0]§! / 3)"',
         ' TFRKPHN_sim_p1:0 "노동존중사회"',
         ' TFRKPHN_sim_p1_desc:0 "3000만명의 달하는 대한민국 내 노동자는 지난 70년의 역사간 \\"산업 역군\\" 이라는 이름이래 구조적인 불평등, 낮은 임금, 살인적인 노동강도,산업재해에 시달려 왔습니다. 그러나 노동자는 자본의 이윤을 위해 존재하는 생산수단이 아닌, 자신의 노동에 대한 정당한 대가와 권리를 보장받고 사회운영의 주체적으로 참여해야 하는 존엄한 시민입니다."',  # 사용자 원문 (2026-12-18), 고치지 않는다
         ' TFRKPHN_sim_p1_new_tt:0 "사건 §Y6411§!이 일어납니다.\\n10대 개혁 결정 §Y노동존중사회§!가 열립니다."',
         ' TFRKPHN_sim_lb_category:0 "노동존중사회"',
         ' TFRKPHN_sim_lb_category_desc:0 "일하는 사람은 존엄한 시민입니다. 아홉 과제를 모두 마치면 개혁 §Y노동존중사회§!가 통과합니다. (지금 §Y[?TFRKPHN_sim_lb_n|0]§! / 9)\\n민중 지지도 §Y[?TFRKPHN_sim_people|0]§!   확보 의석 §Y[?TFRKPHN_sim_seats|0]§!"',
         ' TFRKPHN_sim_rf03_desc:0 "사회적 합의, 시범 사업, 입법의 세 단계로 주4일제를 들입니다. 임금은 줄이지 않습니다."',
         ' TFRKPHN_sim_rf06:0 "노동존중사회"',
         ' TFRKPHN_sim_rf06_desc:0 "노란봉투법, 노동조합 확대, 작업중지권과 휴식권, 최저임금, 기간제법까지. 일하는 사람의 권리를 법으로 세웁니다."',
         ' TFRKPHN_sim_fd_open_tt:0 "결정 탭 §Y주4일제 로드맵§!이 열립니다. 세 단계를 모두 마치면 통과합니다."',
         ' TFRKPHN_sim_lb_open_tt:0 "결정 탭 §Y노동존중사회§!가 열립니다. 아홉 과제를 모두 마치면 통과합니다."',
         ' TFRKPHN_sim_fd_wait_tt:0 "결정 탭 §Y주4일제 로드맵§!의 세 단계를 모두 마치면 통과합니다. (지금 §Y[?TFRKPHN_sim_fd_n|0]§! / 3)"',
         ' TFRKPHN_sim_lb_wait_tt:0 "결정 탭 §Y노동존중사회§!의 아홉 과제를 모두 마치면 통과합니다. (지금 §Y[?TFRKPHN_sim_lb_n|0]§! / 9)"']
    for k, nm, pp, days, prev, eff, tt, desc in FD + LB:
        L += [f' TFRKPHN_sim_{k}:0 "{nm}"', f' TFRKPHN_sim_{k}_desc:0 "{esc(desc)}"', f' TFRKPHN_sim_{k}_tt:0 "{esc(tt)}"']
    for k, (iid, nm, mods, d) in IDEAS.items():
        L += [f' {iid}:0 "{nm}"', f' {iid}_desc:0 "{esc(d)}"']
    wr('localisation/korean/replace/zzzzzzzzzzzz_TFRKPHN_sim_labor_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    print('ok')
