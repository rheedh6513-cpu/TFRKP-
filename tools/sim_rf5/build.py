# 심상정 정부: 임시로 남아 있던 개혁 다섯을 정의당 공약집으로 채운다 (사용자 2026-12-08 21시 17분, 공약집 PDF 12개를 줌).
# 주 출처: 정의당 제20대 대통령선거 정책공약집 「주4일제 복지국가」(2022.2). 쪽수는 공약집 쪽수.
#  - rf02 선거제도 개혁 (ec): 263쪽 비례성과 대표성을 높이는 선거제도 개혁, 269쪽 시스템국회(교섭단체 5석)
#  - rf04 기본권 보장법 (br): 139~145쪽 주거, 163쪽 통합돌봄, 182쪽 병원비 100만원 상한제와 상병수당
#  - rf05 학벌사회 철폐 (hb): 207~213쪽 고교 평준화 법제화, 대학 네트워크, 수능 자격고사화, 학력학벌 차별 조치와 블라인드 채용, 243쪽 지역인재할당제 50%
#  - rf07 전국민 기본소득 (bi): 026쪽 시민평생소득 (시민최저소득 100만원, 전국민소득보험, 범주형 기본소득), 194쪽 농어민 기본소득 월 30만원
#  - rf08 재벌개혁 (jb): 286쪽 재벌 총수 사면 특혜 근절, 309~315쪽 경제력 집중 해소, 최고임금제, 노동자 경영 참여
# 주4일제(sim_labor)와 같은 틀: 개혁 결정을 고르면 탭이 열리고, 다섯 과제를 모두 마치면 통과해 바위가 오른다 (학벌은 반 칸).
# 과제 이름은 공약 문구, 효과 값과 설명 글은 Claude 초안(임시). 다시 돌려도 된다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
HDR = '# [안내] 심상정 정부 개혁 다섯 (정의당 20대 대선 공약집). tools/sim_rf5/build.py 가 만든다.\n'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
def block(s, name):
    i = s.index('\t' + name + ' = {'); d = 0; j = s.index('{', i)
    while True:
        c = s[j]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: return i, j + 1
        j += 1

PEO = 'add_to_variable = {{ TFRKPHN_sim_people = {v} }}'
DEM = 'add_to_variable = {{ TFRKPHN_sim_dem = {v} }}'
AHN = 'if = {{ limit = {{ has_variable = TFRKPHN_sim_ahn NOT = {{ has_country_flag = TFRKPHN_sim_ahn_broken }} }} add_to_variable = {{ TFRKPHN_sim_ahn = {v} }} clamp_variable = {{ var = TFRKPHN_sim_ahn min = 0 max = 100 }} }}'
INC = 'set_temp_variable = {{ income_var_temp = {v} }} add_income_with_inflation = yes'
STB = 'add_stability = {v}'
SEAT = 'custom_trigger_tooltip = { tooltip = TFRKPHN_sim_def_need_seats_tt check_variable = { TFRKPHN_sim_seats > 150.5 } }'

def g(v): return f'§G{v:+g}§!'.replace('+-', '-')
def r(v): return f'§R{v:+g}§!'
def tt_line(name, v, good_if_pos=True, pct=False):
    s = f'{v:+g}' + ('%' if pct else '')
    col = 'G' if (v > 0) == good_if_pos else 'R'
    return f'{name} §{col}{s}§!'

# 과제: (키, 이름, 정치력, 의석 과반 필요, [(종류, 값)], 설명)
#  종류: peo 민중 지지도, dem 민주당 협력도, ahn 국민의당 연합 유지도, inc 유동성, stb 안정도(%), pp 정치력
R5 = {
 'ec': ('TFRKPHN_sim_rf02', '선거제도 개혁', 1, 221, '선거제도 개혁',
   '국민의 표가 그대로 의석이 되는 국회를 만듭니다. 다섯 과제를 모두 마치면 개혁 §Y선거제도 개혁§!이 통과합니다.',
   '100% 연동형 비례대표제와 결선투표제로 거대 양당 체제를 끝냅니다.', [
   ('ec_1', '100% 연동형 비례대표제', 50, True, [('peo', 3), ('ahn', 5)],
    '국민의 정치적 의사를 절반만 반영하던 준연동형을 100% 연동형으로 바꿉니다. 정당이 얻은 표만큼 의석을 가져갑니다.'),
   ('ec_2', '비례대표 의석 1/3 이상으로 확대', 50, True, [('peo', 3), ('dem', -5)],
    '전체 의석의 15.7%에 그치던 비례대표를 적어도 3분의 1로 늘립니다. 지역구를 내줘야 하는 민주당 의원들이 반발합니다.'),
   ('ec_3', '위성정당 재발 방지', 40, False, [('stb', 2), ('peo', 2)],
    '거대 양당이 비례대표용 위성정당을 만들어 선거법 개정 취지를 무너뜨리는 일을 법으로 막습니다.'),
   ('ec_4', '대통령선거 결선투표제', 50, False, [('ahn', 5), ('stb', 1)],
    '1차 투표에서 과반을 얻은 후보가 없으면 14일 뒤 1, 2위 두 사람이 결선투표를 치릅니다. 국민의당도 오래 바라던 제도입니다.'),
   ('ec_5', '교섭단체 기준 5석으로 완화', 40, False, [('pp', 50), ('ahn', 5)],
    '교섭단체 기준을 20석에서 5석으로 낮춥니다. 작은 정당도 국회 운영에 목소리를 냅니다.'),
 ]),
 'br': ('TFRKPHN_sim_rf04', '기본권 보장법', 1, 220, '기본권 보장 사회',
   '살 집과 아플 때의 치료와 돌봄을 시민의 기본권으로 법에 적습니다. 다섯 과제를 모두 마치면 개혁 §Y기본권 보장법§!이 통과합니다.',
   '주거, 의료, 돌봄을 국가가 책임지는 기본권으로 법에 적습니다.', [
   ('br_1', '세입자 계속거주권 보장', 50, False, [('peo', 3), ('stb', -1)],
    '세입자가 원하면 계속 살 수 있게 하고, 임대료 인상에 상한을 둡니다. 집주인 단체가 반발합니다.'),
   ('br_2', '공공주택 20% 실현', 50, False, [('inc', -15), ('stb', 2)],
    '공공택지에는 100% 공공주택을 짓고, 전체 주택의 20%를 공공주택으로 채웁니다.'),
   ('br_3', '병원비 연간 100만원 상한제', 50, True, [('inc', -10), ('peo', 3)],
    '한 사람이 한 해에 내는 병원비가 100만원을 넘지 않게 합니다. 넘는 몫은 건강보험이 냅니다.'),
   ('br_4', '전국민 상병수당 도입', 50, False, [('inc', -10), ('stb', 2)],
    '아파서 일을 못 하는 동안 소득을 보전합니다. 아파도 출근하는 나라를 끝냅니다.'),
   ('br_5', '공공이 책임지는 지역사회 통합돌봄', 40, False, [('peo', 2), ('stb', 1)],
    '돌봄이 필요한 사람이 살던 동네에서 공공의 돌봄을 받게 합니다. 돌봄 노동자는 월급제로 고용합니다.'),
 ]),
 'hb': ('TFRKPHN_sim_rf05', '학벌사회 철폐', 0.5, 219, '학벌사회 철폐',
   '입시 경쟁과 학벌 차별을 함께 끊습니다. 다섯 과제를 모두 마치면 개혁 §Y학벌사회 철폐§!가 통과합니다. (바위 반 칸)',
   '고교 평준화와 대학 네트워크로 입시 경쟁을 줄이고, 학력과 학벌에 따른 차별을 금지합니다.', [
   ('hb_1', '고교 평준화 법제화', 50, False, [('peo', 2), ('stb', -2)],
    '평준화를 기본 체제로 법에 적고, 외고와 국제고와 자사고를 일반고로 바꿉니다. 강남의 학부모 단체가 행정소송을 냅니다.'),
   ('hb_2', '국공립대 네트워크', 50, False, [('inc', -10), ('peo', 2)],
    '전국의 국공립대를 하나의 네트워크로 묶어 공동으로 가르치고 공동 학위를 줍니다.'),
   ('hb_3', '수능 자격고사화', 50, False, [('peo', 3), ('stb', -2)],
    '수능을 줄 세우는 시험이 아니라 대학에서 공부할 자격을 확인하는 시험으로 바꿉니다.'),
   ('hb_4', '학력 학벌 차별 금지와 블라인드 채용', 50, True, [('peo', 3)],
    '취업과 승진과 처우에서 학력과 학벌로 차별하면 바로잡고, 입시와 채용에서 출신 학교를 가립니다.'),
   ('hb_5', '지역인재할당제 50%', 40, False, [('stb', 2)],
    '지방으로 옮긴 공공기관의 신규 채용 절반을 그 지역 인재로 뽑습니다.'),
 ]),
 'bi': ('TFRKPHN_sim_rf07', '전국민 기본소득', 1, 218, '시민평생소득',
   '태어나서 노후까지 누구도 소득을 잃어 삶이 무너지지 않게 합니다. 다섯 과제를 모두 마치면 개혁 §Y전국민 기본소득§!이 통과합니다.',
   '시민최저소득, 전국민소득보험, 범주형 기본소득. 정의당의 시민평생소득입니다.', [
   ('bi_1', '농어민 기본소득 월 30만원', 50, False, [('inc', -10), ('peo', 3)],
    '모든 농어민에게 달마다 30만원을 줍니다. 농어촌에서 기본소득이 시작됩니다.'),
   ('bi_2', '아동청소년수당', 50, False, [('inc', -10), ('stb', 2)],
    '아동수당을 청소년까지 넓힙니다.'),
   ('bi_3', '기초연금 40만원', 50, False, [('inc', -10), ('peo', 2)],
    '저소득층 노인의 기초연금을 생활에 맞는 40만원으로 올립니다.'),
   ('bi_4', '전국민소득보험', 50, False, [('inc', -10), ('stb', 3)],
    '소득이 생기면 사회보험에 저절로 가입되게 바꿉니다. 불안정 취업자도 모두 사회보험 안으로 들어옵니다.'),
   ('bi_5', '시민최저소득 100만원', 75, True, [('inc', -20), ('peo', 5), ('ahn', -5)],
    '중위소득 이하 시민에게 최저소득 100만원을 보장합니다. 생계급여와 근로장려금을 하나로 묶습니다. 국민의당은 재정을 걱정합니다.'),
 ]),
 'jb': ('TFRKPHN_sim_rf08', '재벌개혁', 1, 217, '재벌개혁',
   '불공정을 해소하고 함께 사는 경제를 만듭니다. 다섯 과제를 모두 마치면 개혁 §Y재벌개혁§!이 통과합니다.',
   '경제력 집중을 풀고, 총수 일가의 특혜를 끊고, 노동자가 경영에 참여합니다.', [
   ('jb_1', '경제력 집중 해소: 2층 출자구조', 50, True, [('peo', 3), ('stb', -2)],
    '기업집단의 출자구조를 모회사와 자회사 두 층으로 제한합니다. 재벌 계열사의 거미줄 같은 지분이 풀립니다.'),
   ('jb_2', '재벌 총수 사면과 황제노역 근절', 40, False, [('peo', 3)],
    '재벌 총수의 특별사면과 하루 수억 원짜리 황제노역, 유전무죄의 특혜를 끊습니다.'),
   ('jb_3', '노동이사제: 이사회 1/3을 노동자로', 50, False, [('peo', 2), ('ahn', -5)],
    '공기업과 일정 규모 이상 민간기업 이사회의 3분의 1을 노동자 대표로 채웁니다. 국민의당이 기업 경영권 침해라며 반대합니다.'),
   ('jb_4', '최고임금제', 50, False, [('peo', 4), ('stb', -3)],
    '임원 보수에 최저임금과 연동된 상한을 둡니다. 경제단체가 신문 1면 광고를 냅니다.'),
   ('jb_5', '플랫폼 기업 독점 방지법', 40, False, [('peo', 2), ('pp', 25)],
    '플랫폼 기업의 자사우대와 킬러인수를 막고, 시장지배력을 이용한 문어발 확장을 금지합니다.'),
 ]),
}
NAME = {'peo': '민중 지지도', 'dem': '민주당 협력도', 'ahn': '국민의당과의 연합 유지도', 'inc': '유동성', 'stb': '안정도', 'pp': '정치력'}

def eff_code(effs):
    out = []
    for k, v in effs:
        if k == 'peo': out.append(PEO.format(v=v))
        elif k == 'dem': out.append(DEM.format(v=v))
        elif k == 'ahn': out.append(AHN.format(v=v))
        elif k == 'inc': out.append(INC.format(v=v))
        elif k == 'stb': out.append(STB.format(v=v / 100))
        elif k == 'pp': out.append(f'add_political_power = {v}')
    return ' '.join(out)
def eff_tt(effs):
    return '\n'.join(tt_line(NAME[k], v, True, k == 'stb') for k, v in effs)

def opener(rf, key, icon='GFX_decision_generic_political_discourse'):
    return (f'\t{rf} = {{\t# {key}: 결정을 고르면 탭이 열리고, 다섯 과제를 모두 마치면 통과 (tools/sim_rf5/build.py)\n'
            f'\t\ticon = {icon}\n\t\tcost = 50\n\t\tfire_only_once = yes\n'
            f'\t\tvisible = {{ NOT = {{ has_country_flag = TFRKPHN_sim_{key}_passed }} }}\n'
            f'\t\tavailable = {{\n\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_sim_{key}_open }} custom_trigger_tooltip = {{ tooltip = TFRKPHN_sim_{key}_wait_tt always = no }} }}\n'
            '\t\t\telse = {\n'
            '\t\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_need_people_tt check_variable = { TFRKPHN_sim_people > 39.5 } }\n'
            '\t\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_need_dem_tt check_variable = { TFRKPHN_sim_dem > 39.5 } }\n'
            '\t\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_one_at_a_time_tt NOT = { has_country_flag = TFRKPHN_sim_rf_running } }\n'
            '\t\t\t}\n\t\t}\n'
            '\t\tcomplete_effect = {\n\t\t\tTFRKPHN_lij_tire_dec = yes\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_rf_spend_tt\n'
            f'\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{key}_open_tt\n'
            f'\t\t\thidden_effect = {{ set_country_flag = TFRKPHN_sim_rf_running set_country_flag = TFRKPHN_sim_{key}_open set_variable = {{ TFRKPHN_sim_{key}_n = 0 }} subtract_from_variable = {{ TFRKPHN_sim_people = 20 }} subtract_from_variable = {{ TFRKPHN_sim_dem = 20 }} }}\n'
            '\t\t}\n\t\tai_will_do = { factor = 0 }\n\t}')

def step(key, total, rock):
    up = ('\t\tadd_to_variable = { TFRKPHN_sim_rock = 0.5 }\n' if rock == 0.5 else '\t\tadd_to_variable = { TFRKPHN_sim_rock = 1 }\n')
    tt = 'TFRKPHN_sim_rock_half_tt' if rock == 0.5 else 'TFRKPHN_sim_rock_up_tt'
    return (f'TFRKPHN_sim_{key}_step = {{\n\tadd_to_variable = {{ TFRKPHN_sim_{key}_n = 1 }}\n'
            '\tclamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 }\n\tclamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 }\n\tTFRKPHN_sim_seats_calc = yes\n'
            f'\tif = {{ limit = {{ check_variable = {{ TFRKPHN_sim_{key}_n > {total - 0.5} }} }}\n'
            f'\t\tcustom_effect_tooltip = {tt}\n\t\tTFRKPHN_sim_rf_pace = yes\n'
            f'\t\tset_country_flag = TFRKPHN_sim_{key}_passed\n'
            + ('\t\tcountry_event = { id = tfrkphn.7830 days = 3 }\t# 당신들은 모르겠지 (작가가 쓴 사건, 2026-12-13)\n' if key == 'ec' else '')
            + '\t\tclr_country_flag = TFRKPHN_sim_rf_running\n' + up +
            '\t\tclamp_variable = { var = TFRKPHN_sim_rock min = 0 max = 10 }\n\t\tTFRKPHN_sim_rock_frame = yes\n\t}\n}\n')

def main():
    p = 'common/decisions/TFRKPHN_sim_decisions.txt'
    s = open(R + p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    for key, (rf, *_rest) in R5.items():
        a, b = block(s, rf)
        s = s[:a] + opener(rf, key) + s[b:]
    open(R + p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

    dec = HDR; cat = HDR; eff = HDR
    L = ['l_korean:', ' # [안내] tools/sim_rf5/build.py 가 만든다. 과제 이름은 정의당 20대 대선 공약집 문구, 설명과 효과 값은 Claude 초안.']
    for key, (rf, rname, rock, prio, cname, cdesc, rdesc, T) in R5.items():
        n = len(T)
        dec += f'TFRKPHN_sim_{key}_category = {{\n'
        for k, nm, pp, seat, effs, desc in T:
            dec += (f'\tTFRKPHN_sim_{k} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\n\t\tfire_only_once = yes\n\t\tvisible = {{ always = yes }}\n'
                    f'\t\tavailable = {{ {SEAT if seat else ""} }}\n'
                    f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt\n\t\t\thidden_effect = {{ {eff_code(effs)} set_country_flag = TFRKPHN_sim_{k}_done TFRKPHN_sim_{key}_step = yes }}\n\t\t}}\n'
                    '\t\tai_will_do = { factor = 0 }\n\t}\n')
            L += [f' TFRKPHN_sim_{k}:0 "{nm}"', f' TFRKPHN_sim_{k}_desc:0 "{esc(desc)}"', f' TFRKPHN_sim_{k}_tt:0 "{esc(eff_tt(effs))}"']
        dec += '}\n'
        cat += (f'TFRKPHN_sim_{key}_category = {{\n\ticon = generic_political_actions\n\tpriority = {prio}\n\tallowed = {{ original_tag = KOR }}\n'
                f'\tvisible = {{ has_country_flag = TFRKPHN_sim_{key}_open NOT = {{ has_country_flag = TFRKPHN_sim_{key}_passed }} }}\n}}\n')
        eff += step(key, n, rock)
        L += [f' TFRKPHN_sim_{key}_category:0 "{cname}"',
              f' TFRKPHN_sim_{key}_category_desc:0 "{esc(cdesc)} (지금 §Y[?TFRKPHN_sim_{key}_n|0]§! / {n})\\n민중 지지도 §Y[?TFRKPHN_sim_people|0]§!   확보 의석 §Y[?TFRKPHN_sim_seats|0]§!"',
              f' {rf}_desc:0 "{esc(rdesc)}"',
              f' TFRKPHN_sim_{key}_open_tt:0 "결정 탭이 열립니다: §Y{cname}§!. 다섯 과제를 모두 마치면 통과합니다."',
              f' TFRKPHN_sim_{key}_wait_tt:0 "결정 탭 §Y{cname}§!의 다섯 과제를 모두 마치면 통과합니다. (지금 §Y[?TFRKPHN_sim_{key}_n|0]§! / {n})"']
    wr('common/decisions/TFRKPHN_sim_rf5_decisions.txt', dec)
    wr('common/decisions/categories/TFRKPHN_sim_rf5_category.txt', cat)
    wr('common/scripted_effects/TFRKPHN_sim_rf5_scripted_effects.txt', eff)
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    # 개혁 설명(rf.._desc)이 TFRKPHN_sim_l_korean.yml 에도 있으므로 replace 폴더에 두어 이긴다
    wr('localisation/korean/replace/zzzzzzzzzzzzzzz_TFRKPHN_sim_rf5_l_korean.yml', txt, bom=True)
    print('ok')

if __name__ == '__main__':
    main()
