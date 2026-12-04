# 우공 루트 대통령 선거 중점(김진태 「대통령 선거」 cho_21, 김문수 「압승」 k21)은 손으로 찍지 않고
# 선거일에 저절로 끝난다 (2026-12-04 사용자 "대통령선거 중점은 실제 선거일에 자동으로 통과되게").
# 선거일 = 조원진이 불출마를 밝힌(후보가 정해진, 깃발 TFRKPHN_cho_heir_named) 뒤 처음 오는 3월 3일.
# 제21대 대선(2027년 3월 3일)과 같은 날짜를 쓴다. 다시 돌려도 된다 (# pe_auto 표시).
# 마지막 해(20)를 안 찍어도 선거는 온다 (2026-12-04 사용자 "2번으로"): 광화문의 대통령(01)을 끝내고 3년(1095일)이 지나도록
# 후보가 안 정해졌으면 그 뒤 처음 오는 3월 3일을 선거일로 잡는다. 그날 20을 대신 끝내 후보를 정하고(19를 안 찍었으면 김진태),
# 후보가 정해진 다음 날 선거 중점이 끝난다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# pe_auto'
FOCUS = 'common/national_focus/TFRKPHN_cho_focus.txt'
YEARS = range(2026, 2041)
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

SE = '# [안내] 우공 루트 대통령 선거일. tools/pe_auto.py 가 만든다.\n'
SE += 'TFRKPHN_pe_set = {\t# 후보가 정해진 날 뒤 처음 오는 3월 3일을 선거일로 잡는다\n\tset_country_flag = TFRKPHN_pe_set\n'
first = True
for y in YEARS:
    SE += f'\t{"if" if first else "else_if"} = {{ limit = {{ date < {y}.3.3 }} set_country_flag = TFRKPHN_pe_{y} }}\n'; first = False
SE += '}\n'

ON = '# [안내] 우공 루트: 대통령 선거 중점을 선거일(3월 3일)에 저절로 끝낸다. tools/pe_auto.py 가 만든다.\non_actions = {\n\ton_daily_KOR = {\n\t\teffect = {\n'
ON += '\t\t\tif = { limit = { has_country_flag = TFRKPHN_cho_heir_named NOT = { has_country_flag = TFRKPHN_pe_set } } TFRKPHN_pe_set = yes }\n'
ON += '\t\t\t# 마지막 해를 안 찍어도: 01 뒤 3년이 지나면 선거일을 잡는다\n'
ON += '\t\t\tif = { limit = { has_completed_focus = TFRKPHN_cho_01 NOT = { has_country_flag = TFRKPHN_pe_set } NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } NOT = { has_country_flag = TFRKPHN_cho_suspended } NOT = { has_country_flag = TFRKPHN_cho_removed } NOT = { has_country_flag = TFRKPHN_cho_backed_down } }\n'
ON += '\t\t\t\tadd_to_variable = { TFRKPHN_pe_wait = 1 }\n'
ON += '\t\t\t\tif = { limit = { check_variable = { TFRKPHN_pe_wait > 1094.5 } } set_country_flag = TFRKPHN_pe_forced TFRKPHN_pe_set = yes }\n'
ON += '\t\t\t}\n'
DUE = ' '.join(f'AND = {{ has_country_flag = TFRKPHN_pe_{y} date > {y}.3.2 }}' for y in YEARS)
ON += f'\t\t\t# 선거일인데 마지막 해가 없으면 20을 대신 끝낸다 (후보를 정하는 사건 7173 또는 7284가 다음 날 뜬다)\n'
ON += f'\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_pe_set NOT = {{ has_country_flag = TFRKPHN_pe_done }} NOT = {{ has_completed_focus = TFRKPHN_cho_20 }} NOT = {{ has_country_flag = TFRKPHN_kjt_fallen }} NOT = {{ has_country_flag = TFRKPHN_hjr_formed }} NOT = {{ has_country_flag = TFRKPHN_cho_suspended }} NOT = {{ has_country_flag = TFRKPHN_cho_removed }} NOT = {{ has_country_flag = TFRKPHN_cho_backed_down }} OR = {{ {DUE} }} }} complete_national_focus = TFRKPHN_cho_20 }}\n'
ON += f'\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_pe_set NOT = {{ has_country_flag = TFRKPHN_pe_done }} NOT = {{ has_completed_focus = TFRKPHN_cho_21 }} NOT = {{ has_completed_focus = TFRKPHN_cho_k21 }} has_completed_focus = TFRKPHN_cho_20 has_country_flag = TFRKPHN_cho_heir_named OR = {{ {DUE} }} }}\n'
ON += '\t\t\t\tset_country_flag = TFRKPHN_pe_done\n'
ON += '\t\t\t\tif = { limit = { has_country_flag = TFRKPHN_kmu_route } complete_national_focus = TFRKPHN_cho_k21 }\n'
ON += '\t\t\t\telse = { complete_national_focus = TFRKPHN_cho_21 }\n'
ON += '\t\t\t}\n\t\t}\n\t}\n}\n'

AV = '\t\tavailable = { always = no }\t' + MARK + ' 선거일(3월 3일)에 저절로 끝난다\n'

if __name__ == '__main__':
    t = rd(FOCUS)
    t = re.sub(r'\t\tavailable = \{ always = no \}\t' + re.escape(MARK) + r'[^\n]*\n', '', t)
    a = '\t\tid = TFRKPHN_cho_21\n'
    i = t.index(a); j = t.index('\t\tprerequisite = { focus = TFRKPHN_cho_20 }\n', i)
    t = t[:j] + AV + t[j:]
    k21 = '\t\tavailable = { has_country_flag = TFRKPHN_kmu_route }\n\t\tprerequisite = { focus = TFRKPHN_cho_20 }\n'
    if k21 in t: t = t.replace(k21, '\t\tprerequisite = { focus = TFRKPHN_cho_20 }\n')
    i = t.index('\t\tid = TFRKPHN_cho_k21\n'); j = t.index('\t\tprerequisite = { focus = TFRKPHN_cho_20 }\n', i)
    t = t[:j] + AV + t[j:]
    wr(FOCUS, t)
    wr('common/scripted_effects/TFRKPHN_pe_auto_scripted_effects.txt', SE)
    wr('common/on_actions/TFRKPHN_pe_auto_on_actions.txt', ON)
    print('ok', t.count(MARK))
