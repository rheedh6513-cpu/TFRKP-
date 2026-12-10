# -*- coding: utf-8 -*-
# 삼김 다음 대통령 트리의 내각과 지방선거 (사용자 2026-12-10 12시 14분 "2,3"). build.py 뒤에 돌린다. 다시 돌려도 된다.
#  내각: 당선과 함께 TFRKPHN_n2_cab_<w> (장관 자리 비우고 여섯 자리 임명). 새 장관은 장관 비우기 효과에도 넣는다 (# nx_cab).
#  임기: 당선 때 TFRKPHN_n2_term 깃발 1460일. 결말 맨 위 중점(g0)은 그 깃발이 사라진 뒤(임기 넷째 해 끝)에야 고를 수 있다.
#  지방선거: 임기 안의 6월 지선(2034/2038/2042)에 사건 7768. 이긴 광역 수 = 8 + 안정도(±2/±4) + 왼쪽 줄 끝(05) +1 + 오른쪽 줄 끝(09) +1 (권영세 소수 여당 -2).
#   압승 10+ / 선전 7~9 / 패배 4~6 / 참패 3 이하 -> 결말 점수 +2 / +1 / 0 / -1, 안정도 +5 / +2 / -2 / -5%.
#  결말: 갈림 점수(0~2) + 지선 점수(-1~+2) 가 3 이상이고 안정도 40% 초과면 좋은 결말.
import os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import P, CAB, LE, WIN
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
CAT = {'HM': 'head_minister', 'FM': 'foreign_minister', 'EM': 'economic_minister', 'IM': 'interior_minister', 'IntelM': 'intelligence_minister', 'TM': 'theorist_minister'}
def iname(w, k, role): return f'TFRKPHN_n2_{w}_{k}_{role}'

def ideas():
    o = ['# [안내] tools/nx_trees/mech.py 가 만든다. 삼김 다음 대통령 다섯 정부의 내각.', 'ideas = {']
    for role, cat in CAT.items():
        o.append(f'\t{cat} = {{')
        for w, rows in CAB.items():
            for r, k, nm, fac, tr in rows:
                if r != role: continue
                o += [f'\t\t{iname(w, k, r)} = {{', f'\t\t\tpicture = KOR_{k}', '\t\t\tallowed = { original_tag = KOR }']
                if role == 'HM': o.append('\t\t\tallowed_to_remove = { head_minister_trigger = yes }')
                o += ['\t\t\tavailable = { }', f'\t\t\tvisible = {{ has_country_flag = TFRKPHN_n2_{w}_cabinet_set }}', '\t\t\ttraits = {', f'\t\t\t\t{fac}', f'\t\t\t\t{tr}', '\t\t\t}', '\t\t}']
        o.append('\t}')
    o.append('}')
    open(R + 'common/ideas/TFRKPHN_n2_cabinet_ideas.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')

def effects():
    o = ['# [안내] tools/nx_trees/mech.py 가 만든다. 다음 대통령 다섯 정부의 내각과 지방선거 계산.']
    for w, rows in CAB.items():
        o += [f'TFRKPHN_n2_cab_{w} = {{', '\tTFRKPHN_clear_all_ministers = yes', f'\tcustom_effect_tooltip = TFRKPHN_n2_cab_{w}_tt', '\thidden_effect = {',
              f'\t\tset_country_flag = TFRKPHN_n2_{w}_cabinet_set', '\t\tset_variable = { TFRKPHN_n2_sc = 0 }'] + [f'\t\tif = {{ limit = {{ has_idea = TFRKPHN_sk_cos_{x} }} deactivate_advisor = TFRKPHN_sk_cos_{x} }}' for x in ('kbg', 'kdy', 'kms')] + [f'\t\tadd_ideas = {iname(w, k, r)}' for r, k, nm, fac, tr in rows] + ['\t}', '}']
    any_c = ' '.join(f'has_completed_focus = TFRKPHN_n2{w}_{{s}}' for w in P)
    o += ['TFRKPHN_n2_le_calc = {', '\tset_variable = { TFRKPHN_n2_le_wins = 8 }', '\tset_temp_variable = { n2_t = 0 }',
          '\tif = { limit = { has_stability > 0.7 } set_temp_variable = { n2_t = 4 } }', '\telse_if = { limit = { has_stability > 0.6 } set_temp_variable = { n2_t = 2 } }',
          '\telse_if = { limit = { has_stability < 0.3 } set_temp_variable = { n2_t = -4 } }', '\telse_if = { limit = { has_stability < 0.4 } set_temp_variable = { n2_t = -2 } }',
          '\tadd_to_variable = { TFRKPHN_n2_le_wins = n2_t }',
          '\tif = { limit = { OR = { ' + any_c.format(s='05') + ' } } add_to_variable = { TFRKPHN_n2_le_wins = 1 } }',
          '\tif = { limit = { OR = { ' + any_c.format(s='09') + ' } } add_to_variable = { TFRKPHN_n2_le_wins = 1 } }',
          '\tif = { limit = { has_country_flag = TFRKPHN_n2_kys } add_to_variable = { TFRKPHN_n2_le_wins = -2 } }',
          '\tclamp_variable = { var = TFRKPHN_n2_le_wins min = 1 max = 16 }', '\tround_variable = TFRKPHN_n2_le_wins',
          '\tif = { limit = { check_variable = { TFRKPHN_n2_le_wins > 9.5 } } set_variable = { TFRKPHN_n2_le_g = 4 } }',
          '\telse_if = { limit = { check_variable = { TFRKPHN_n2_le_wins > 6.5 } } set_variable = { TFRKPHN_n2_le_g = 3 } }',
          '\telse_if = { limit = { check_variable = { TFRKPHN_n2_le_wins > 3.5 } } set_variable = { TFRKPHN_n2_le_g = 2 } }',
          '\telse = { set_variable = { TFRKPHN_n2_le_g = 1 } }', '}']
    open(R + 'common/scripted_effects/TFRKPHN_n2_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
    trees = ' '.join(f'has_focus_tree = TFRKPHN_n2{w}_tree' for w in P)
    win = ' '.join(f'AND = {{ date > {y}.6.2 date < {y}.7.1 }}' for y in (2034, 2038, 2042))
    oa = ['# [안내] tools/nx_trees/mech.py 가 만든다. 다음 대통령 임기 안의 지방선거.', 'on_actions = {', '\ton_weekly_KOR = {', '\t\teffect = {',
          f'\t\t\tif = {{ limit = {{ OR = {{ {trees} }} OR = {{ {win} }} NOT = {{ has_country_flag = TFRKPHN_n2_le_done }} NOT = {{ has_country_flag = {{ flag = TFRKPHN_n2_term days < 300 }} }} }}',
          '\t\t\t\tset_country_flag = TFRKPHN_n2_le_done', '\t\t\t\tTFRKPHN_n2_le_calc = yes', f'\t\t\t\tcountry_event = {{ id = tfrkphn.{LE["ev"]} }}', '\t\t\t}', \
          '\t\t\tif = { limit = { has_global_flag = PRC_japanese_gaw_victory_global NOT = { has_country_flag = TFRKPHN_n2_gaw_seen } }', '\t\t\t\tset_country_flag = TFRKPHN_n2_gaw_seen'] + \
          [f'\t\t\t\tif = {{ limit = {{ has_focus_tree = TFRKPHN_n2{w}_tree }} country_event = {{ id = tfrkphn.{WIN[w][0]} days = 1 }} }}' for w in P] + ['\t\t\t}', '\t\t}', '\t}', '}']
    open(R + 'common/on_actions/TFRKPHN_n2_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(oa) + '\n')
    sl = ['# [안내] tools/nx_trees/mech.py 가 만든다.', 'defined_text = {', '\tname = TFRKPHN_n2_party',
          '\ttext = { trigger = { has_country_flag = TFRKPHN_n2_kys } localization_key = TFRKPHN_sk_party_hjr }', '\ttext = { localization_key = TFRKPHN_sk_party_new }', '}',
          'defined_text = {', '\tname = TFRKPHN_n2_le_dt'] + [f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_n2_le_g = {g} }} }} localization_key = TFRKPHN_n2_le_d{g} }}' for g in (4, 3, 2, 1)] + ['}']
    open(R + 'common/scripted_localisation/TFRKPHN_n2_scripted_loc.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(sl) + '\n')

def event():
    n = LE['ev']
    pts = {4: (2, 0.05), 3: (1, 0.02), 2: (0, -0.02), 1: (-1, -0.05)}
    o = ['add_namespace = tfrkphn', '# [안내] tools/nx_trees/mech.py 가 만든다. 다음 대통령 임기 안의 지방선거.',
         f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = GFX_TFRKPHN_ph_7113\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{\n\t\tname = tfrkphn.{n}.a']
    for g, (pt, st) in pts.items():
        o.append(f'\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_n2_le_g = {g} }} }} add_stability = {st} custom_effect_tooltip = TFRKPHN_n2_le_tt{g} hidden_effect = {{ set_variable = {{ TFRKPHN_n2_le_pt = {pt} }} }} }}')
    o.append('\t}\n}')
    for w, (n, t, a_, d) in WIN.items():
        o.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = GFX_TFRKPHN_ph_7248\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
                 f'\toption = {{\n\t\tname = tfrkphn.{n}.a\n\t\tadd_stability = 0.05\n\t\tadd_political_power = 100\n\t\tcustom_effect_tooltip = TFRKPHN_n2_win_tt\n\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_n2_sc = 1 }} }}\n\t}}\n}}')
    open(R + 'events/TFRKPHN_n2_le_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')

def loc():
    L = ['l_korean:', ' # [안내] tools/nx_trees/mech.py 가 만든다.']
    for w, rows in CAB.items():
        for r, k, nm, fac, tr in rows: L.append(f' {iname(w, k, r)}:0 "{nm}"')
        L.append(f' TFRKPHN_n2_cab_{w}_tt:0 "새 내각: ' + ', '.join(f'{ {"HM":"총리","FM":"외교","EM":"경제","IM":"내무","IntelM":"정보","TM":"국방"}[r]} §Y{nm}§!' for r, k, nm, fac, tr in rows) + '"')
    n = LE['ev']
    assert len(LE['body'].replace('\n', '')) >= 450
    L += [f' tfrkphn.{n}.t:0 "{LE["title"]}"', f' tfrkphn.{n}.d:0 "{esc(LE["body"])}"', f' tfrkphn.{n}.a:0 "{LE["a"]}"']
    for g, d in LE['d'].items(): L.append(f' TFRKPHN_n2_le_d{g}:0 "{esc(d)}"')
    tt = {4: '안정도 §G+5%§!\n결말 점수 §G+2§!', 3: '안정도 §G+2%§!\n결말 점수 §G+1§!', 2: '안정도 §R-2%§!\n결말 점수 §Y+0§!', 1: '안정도 §R-5%§!\n결말 점수 §R-1§!'}
    for g, t in tt.items(): L.append(f' TFRKPHN_n2_le_tt{g}:0 "{esc(t)}"')
    for w, (n, t, a_, d) in WIN.items():
        assert len(d.replace('\n', '')) >= 450, (w, len(d))
        L += [f' tfrkphn.{n}.t:0 "{t}"', f' tfrkphn.{n}.d:0 "{esc(d)}"', f' tfrkphn.{n}.a:0 "{a_}"']
    L.append(' TFRKPHN_n2_win_tt:0 "결말 점수 §G+1§! (전쟁을 끝낸 대통령)"')
    L.append(' TFRKPHN_n2_term_tt:0 "임기 넷째 해가 끝나야 고를 수 있습니다."')
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    open(R + 'localisation/korean/TFRKPHN_n2_mech_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(txt)

def patch():
    # 1) 장관 비우기에 새 장관을 넣는다
    fp = R + 'common/scripted_effects/TFRKPHN_cab_clear_scripted_effects.txt'
    s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    s = re.sub(r'\t\tif = \{ limit = \{ has_idea = TFRKPHN_n2_\w+ \} remove_ideas = TFRKPHN_n2_\w+ \}\t# nx_cab\n', '', s)
    for role, cat in CAT.items():
        head = f'TFRKPHN_clear_{cat} = {{\n\thidden_effect = {{\n'
        assert head in s, cat
        add = ''.join(f'\t\tif = {{ limit = {{ has_idea = {iname(w, k, r)} }} remove_ideas = {iname(w, k, r)} }}\t# nx_cab\n'
                      for w, rows in CAB.items() for r, k, nm, fac, tr in rows if r == role)
        s = s.replace(head, head + add, 1)
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
    # 2) 당선 때 내각과 임기 깃발
    fp = R + 'events/TFRKPHN_nx_events.txt'
    s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    if '# nx_cab' not in s:
        for w in P:
            a = f'set_country_flag = TFRKPHN_n2_{w}\t# nx_trees'
            assert s.count(a) == 1, w
            s = s.replace(a, f'set_country_flag = TFRKPHN_n2_{w} TFRKPHN_n2_cab_{w} = yes set_country_flag = {{ flag = TFRKPHN_n2_term days = 1460 }} if = {{ limit = {{ has_global_flag = PRC_japanese_gaw_victory_global }} set_country_flag = TFRKPHN_n2_gaw_seen }}\t# nx_trees # nx_cab # nx_win')
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

if __name__ == '__main__':
    ideas(); effects(); event(); loc(); patch(); print('ok')
