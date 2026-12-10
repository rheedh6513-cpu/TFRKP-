# -*- coding: utf-8 -*-
# 삼김 다음 대통령 다섯 사람의 트리 (사용자 2026-12-10 10시 54분 "1,3,4" -> "다섯 사람 각자 트리", "새 결말 1-3-2-1").
#  다음 대선(7141 신민당 단일화 / 7143 분열)에서 당선된 사람의 트리를 불러온다:
#   김부겸 정부 뒤: 김동연(kdy) / 임종석(ijs). 김동연 정부 뒤: 김부겸(kbg) / 홍남기(hng). 분열: 권영세(kys).
#  본 트리 10개 + 결말 1-3-2-1 7개. 갈림 사건 둘(05, 09)의 앞 선택지가 TFRKPHN_n2_sc +1.
#  결말(g9): sc 2 이상이고 안정도 40% 초과면 좋은 결말, 아니면 아쉬운 결말. 아쉬운 결말 30일 뒤에 원래 맺음말(7161 / 권영세는 7162).
#  원래 7141, 7143 이 30일 뒤 바로 부르던 맺음말은 뗐다 (# nx_trees).
#  글은 data.py. 다시 돌려도 된다.
import os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import P
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')

POS = {'01': (5, 0), '02': (3, 1), '03': (3, 2), '04': (3, 3), '05': (3, 4), '06': (7, 1), '07': (7, 2), '08': (7, 3), '09': (7, 4), '10': (5, 5),
       'g0': (5, 7), 'e1': (3, 8), 'e2': (5, 8), 'e3': (7, 8), 'e4': (4, 9), 'e5': (6, 9), 'g9': (5, 10)}
PRE = {'01': [], '02': [['01']], '03': [['02']], '04': [['03']], '05': [['04']], '06': [['01']], '07': [['06']], '08': [['07']], '09': [['08']],
       '10': [['05'], ['09']], 'g0': [['10']], 'e1': [['g0']], 'e2': [['g0']], 'e3': [['g0']], 'e4': [['e1'], ['e2']], 'e5': [['e2'], ['e3']], 'g9': [['e4'], ['e5']]}
ICON = {'01': 'GFX_goal_generic_political_pressure', '02': 'GFX_goal_generic_consumer_goods', '03': 'GFX_goal_generic_national_unity',
        '04': 'GFX_goal_generic_construct_civ_factory', '05': 'GFX_goal_generic_scales', '06': 'GFX_goal_generic_production',
        '07': 'GFX_goal_generic_secret_weapon', '08': 'GFX_goal_generic_construct_infrastructure', '09': 'GFX_goal_generic_scales',
        '10': 'GFX_goal_generic_political_reform', 'g0': 'GFX_goal_generic_occupy_states_ongoing_war',
        'e1': 'GFX_goal_generic_national_unity', 'e2': 'GFX_goal_generic_propaganda', 'e3': 'GFX_goal_generic_construct_infrastructure',
        'e4': 'GFX_goal_generic_trade', 'e5': 'GFX_goal_generic_production', 'g9': 'GFX_goal_generic_political_pressure'}
EFF = {'02': ('add_stability = 0.02', '안정도 §G+2%§!'), '03': ('add_political_power = 50', '정치력 §G+50§!'),
       '04': ('add_stability = 0.01 add_political_power = 25', '안정도 §G+1%§!\n정치력 §G+25§!'), '06': ('add_political_power = 50', '정치력 §G+50§!'),
       '07': ('add_stability = 0.02', '안정도 §G+2%§!'), '08': ('add_offsite_building = { type = industrial_complex level = 1 }', '민간 공장 §G+1§!'),
       '10': ('add_political_power = 100 add_stability = 0.03', '정치력 §G+100§!\n안정도 §G+3%§!'),
       'g0': ('add_political_power = 25', '정치력 §G+25§!'), 'e1': ('add_stability = 0.01', '안정도 §G+1%§!'), 'e2': ('add_stability = 0.01', '안정도 §G+1%§!'),
       'e3': ('add_stability = 0.01', '안정도 §G+1%§!'), 'e4': ('add_political_power = 25', '정치력 §G+25§!'), 'e5': ('add_political_power = 25', '정치력 §G+25§!')}

def tree(w, p):
    o = [f'# [안내] tools/nx_trees/build.py 가 만든다. {p["name"]} 정부 (삼김 다음 대통령).', 'focus_tree = {', f'\tid = TFRKPHN_n2{w}_tree',
         '\tcountry = { factor = 0 }', '\tdefault = no', '\tcontinuous_focus_position = { x = 50 y = 1170 }']
    for slot, nm, desc in p['F']:
        x, y = POS[slot]
        o += ['\tfocus = {', f'\t\tid = TFRKPHN_n2{w}_{slot}', f'\t\ticon = {ICON[slot]}', f'\t\tx = {x}', f'\t\ty = {y}',
              f'\t\tcost = {3.75 if slot == "01" else (2 if slot[0] in "ge" else 7.5)}']
        for grp in PRE[slot]:
            o.append('\t\tprerequisite = { ' + ' '.join(f'focus = TFRKPHN_n2{w}_{q}' for q in grp) + ' }')
        if slot == 'g0':
            o += ['\t\tavailable = { NOT = { has_country_flag = TFRKPHN_n2_term } }\t# mech: 임기 넷째 해가 끝나야']
        o += ['\t\tai_will_do = { factor = 1 }', '\t\tcompletion_reward = {']
        ev = p['ev']
        if slot == '01':
            o.append(f'\t\t\tadd_political_power = 100\n\t\t\tcountry_event = {{ id = tfrkphn.{ev["open"]} days = 1 }}')
        elif slot in ('05', '09'):
            o.append(f'\t\t\tcountry_event = {{ id = tfrkphn.{ev["a" if slot == "05" else "b"]} days = 1 }}')
        elif slot == 'g9':
            o += [f'\t\t\tcustom_effect_tooltip = TFRKPHN_n2_end_tt', '\t\t\thidden_effect = {',
                  '\t\t\t\tset_temp_variable = { n2_total = TFRKPHN_n2_sc }', '\t\t\t\tif = { limit = { has_variable = TFRKPHN_n2_le_pt } add_to_temp_variable = { n2_total = TFRKPHN_n2_le_pt } }',
                  '\t\t\t\tif = { limit = { check_variable = { n2_total > 2.5 } has_stability > 0.4 }',
                  f'\t\t\t\t\tcountry_event = {{ id = tfrkphn.{ev["good"]} days = 1 }}', '\t\t\t\t}',
                  f'\t\t\t\telse = {{ country_event = {{ id = tfrkphn.{ev["bad"]} days = 1 }} }}', '\t\t\t}']
        else:
            o.append(f'\t\t\tcustom_effect_tooltip = TFRKPHN_n2{w}_{slot}_tt\n\t\t\thidden_effect = {{ {EFF[slot][0]} }}')
            if slot == 'g0':
                o.append('\t\t\thidden_effect = { if = { limit = { NOT = { has_country_flag = TFRKPHN_n2_le_done } } set_country_flag = TFRKPHN_n2_le_done TFRKPHN_n2_le_calc = yes country_event = { id = tfrkphn.7768 } } }\t# mech: 임기 안에 지선이 없었으면 여기서')
        o += ['\t\t}', '\t}']
    o += ['\t# Korea Plus 원본의 국방개혁 가지와 대아대전 가지 (사용자 2026-12-10 12시 25분 "본편 군사중점")', '\tshared_focus = KOR_yoon_army_upper', '\tshared_focus = KOR_gwr_reserve_forces']
    o.append('}')
    open(R + f'common/national_focus/TFRKPHN_n2{w}_focus.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')

def events():
    o = ['add_namespace = tfrkphn', '# [안내] tools/nx_trees/build.py 가 만든다. 삼김 다음 대통령 다섯 사람의 사건 (글은 tools/nx_trees/data.py).']
    for w, p in P.items():
        ev, pic = p['ev'], p['pics']
        o.append(f'country_event = {{\n\tid = tfrkphn.{ev["open"]}\n\ttitle = tfrkphn.{ev["open"]}.t\n\tdesc = tfrkphn.{ev["open"]}.d\n\tpicture = {pic["open"]}\n'
                 f'\tis_triggered_only = yes\n\toption = {{ name = tfrkphn.{ev["open"]}.a add_stability = 0.02 }}\n}}')
        for k in ('a', 'b'):
            n = ev[k]
            o.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = {pic[k]}\n\tis_triggered_only = yes\n'
                     f'\toption = {{\n\t\tname = tfrkphn.{n}.a\n\t\tcustom_effect_tooltip = TFRKPHN_n2_bold_tt\n\t\tadd_stability = -0.03\n'
                     f'\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_n2_sc = 1 }} set_country_flag = TFRKPHN_n2_{k}_bold }}\n\t}}\n'
                     f'\toption = {{\n\t\tname = tfrkphn.{n}.b\n\t\tadd_stability = 0.02\n\t\tadd_political_power = 30\n\t}}\n}}')
        n = ev['good']
        o.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = {pic["good"]}\n\tis_triggered_only = yes\n'
                 f'\toption = {{ name = tfrkphn.{n}.a add_stability = 0.05 set_country_flag = TFRKPHN_n2_good set_global_flag = TFRKPHN_n2_ended }}\n}}')
        n = ev['bad']; epi = 7162 if w == 'kys' else 7161
        o.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = {pic["bad"]}\n\tis_triggered_only = yes\n'
                 f'\toption = {{\n\t\tname = tfrkphn.{n}.a\n\t\tset_country_flag = TFRKPHN_n2_bad\n\t\tset_global_flag = TFRKPHN_n2_ended\n'
                 f'\t\thidden_effect = {{ country_event = {{ id = tfrkphn.{epi} days = 30 }} }}\n\t}}\n}}')
    open(R + 'events/TFRKPHN_nx_trees_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')

def loc():
    L = ['l_korean:', ' # [안내] tools/nx_trees/build.py 가 만든다 (글은 data.py, Claude 초안).',
         ' TFRKPHN_n2_end_tt:0 "결말 점수(갈림 사건의 앞 선택지 하나에 §G+1§!, 지방선거 압승 §G+2§! 선전 §G+1§! 참패 §R-1§!)가 §Y3§! 이상이고 안정도가 §Y40%§!를 넘으면 좋은 결말, 아니면 아쉬운 결말로 끝납니다."',
         ' TFRKPHN_n2_bold_tt:0 "결말 점수 §G+1§! (지방선거 점수와 합쳐 3 이상, 안정도 40% 초과면 좋은 결말)"']
    for w, p in P.items():
        for slot, nm, desc in p['F']:
            L += [f' TFRKPHN_n2{w}_{slot}:0 "{esc(nm)}"', f' TFRKPHN_n2{w}_{slot}_desc:0 "{esc(desc)}"']
            if slot in EFF:
                L.append(f' TFRKPHN_n2{w}_{slot}_tt:0 "{esc(EFF[slot][1])}"')
        ev = p['ev']
        t, a, d = p['open']; L += [f' tfrkphn.{ev["open"]}.t:0 "{esc(t)}"', f' tfrkphn.{ev["open"]}.d:0 "{esc(d)}"', f' tfrkphn.{ev["open"]}.a:0 "{esc(a)}"']
        for k in ('a', 'b'):
            t, oa, ob, d = p[k]; n = ev[k]
            L += [f' tfrkphn.{n}.t:0 "{esc(t)}"', f' tfrkphn.{n}.d:0 "{esc(d)}"', f' tfrkphn.{n}.a:0 "{esc(oa)}"', f' tfrkphn.{n}.b:0 "{esc(ob)}"']
        for k in ('good', 'bad'):
            t, a, d = p[k]; n = ev[k]
            L += [f' tfrkphn.{n}.t:0 "{esc(t)}"', f' tfrkphn.{n}.d:0 "{esc(d)}"', f' tfrkphn.{n}.a:0 "{esc(a)}"']
    for w, p in P.items():
        for k in ('open', 'a', 'b', 'good', 'bad'):
            d = p[k][-1]
            assert len(d.replace('\n', '')) >= 450, (w, k, len(d))
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    open(R + 'localisation/korean/TFRKPHN_nx_trees_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(txt)

def patch():
    fp = R + 'events/TFRKPHN_nx_events.txt'
    s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    if '# nx_trees' in s:
        return
    def load(w): return f' load_focus_tree = {{ tree = TFRKPHN_n2{w}_tree keep_completed = no }} mark_focus_tree_layout_dirty = yes set_country_flag = TFRKPHN_n2_{w}\t# nx_trees'
    for a, w in [('KOR_TFRKPHN_kdy_char = { promote_character = yes }', 'kdy'),
                 ('KOR_im_jong_seok_char = { add_country_leader_role = { country_leader = { ideology = centrist expire = "2065.1.1" } promote_leader = yes } }', 'ijs'),
                 ('KOR_TFRKPHN_kbg_char = { promote_character = yes }', 'kbg'),
                 ('KOR_TFRKPHN_hng_char = { promote_character = yes }', 'hng'),
                 ('KOR_TFRKPHN_kys_char = { promote_character = yes }', 'kys')]:
        assert s.count(a) == 1, (w, s.count(a)); s = s.replace(a, a + load(w))
    for n in (7161, 7162):
        a = f'\t\thidden_effect = {{ country_event = {{ id = tfrkphn.{n} days = 30 }} }}\n'
        assert s.count(a) == 1, n; s = s.replace(a, f'\t\t# nx_trees: 맺음말 tfrkphn.{n} 은 이제 다음 대통령 트리의 아쉬운 결말 30일 뒤에 나온다\n')
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

if __name__ == '__main__':
    for w, p in P.items(): tree(w, p)
    events(); loc(); patch(); print('ok')
