# 우공(조원진, 김진태, 김문수) 루트 버프 (2026-12-04 사용자 "우공루트 버프가 넘 없는거같아").
# 국가 정신 하나(광화문의 동력)가 중점마다 커진다. 값은 변수로 쌓이고 동적 수정자가 읽는다.
# 정권이 무너지면(TFRKPHN_kjt_fallen, TFRKPHN_hjr_formed) 사라진다. 몰락 가지(kf, ef)에는 붙이지 않는다.
# 다시 돌려도 된다 (# cho_buff 표시). cho_more.py 를 다시 돌린 뒤에는 이것도 다시 돌린다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# cho_buff'
FOCUS = 'common/national_focus/TFRKPHN_cho_focus.txt'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

# 능력치: (변수, 수정자, 이름, 퍼센트로 보이나, 좋은 방향)
STAT = {
    'stab': ('stability_factor', '안정도', True, 1),
    'ws':   ('war_support_factor', '전쟁 지지도', True, 1),
    'pp':   ('political_power_factor', '정치력 획득', True, 1),
    'ic':   ('industrial_capacity_factory', '공장 생산량', True, 1),
    'cg':   ('consumer_goods_factor', '소비재 공장', True, -1),
    'con':  ('production_speed_buildings_factor', '건설 속도', True, 1),
    'res':  ('research_speed_factor', '연구 속도', True, 1),
    'mp':   ('conscription_factor', '징집 인구', True, 1),
    'org':  ('army_org_factor', '육군 조직력', True, 1),
    'atk':  ('army_attack_factor', '사단 공격력', True, 1),
    'def':  ('army_defence_factor', '사단 방어력', True, 1),
}
B = {
    '01': dict(stab=3, pp=5), '02': dict(ws=3), '03': dict(pp=5), '04': dict(ws=4, stab=2), '05': dict(mp=5, ws=2),
    '06': dict(pp=5), '07': dict(pp=5), '08': dict(org=3), '09': dict(stab=2), '10': dict(ws=3),
    '11': dict(org=2), '12': dict(stab=4, pp=5), '13': dict(ws=3, stab=2), '14': dict(con=5, cg=-2), '15': dict(res=2, mp=3),
    '16': dict(pp=5), '17': dict(stab=3), '18': dict(stab=3), '19': dict(pp=3), '20': dict(stab=2),
    '21': dict(stab=3), '22': dict(ws=3), '23': dict(con=3), '24': dict(ic=5, cg=-2), '25': dict(pp=5),
    '26': dict(stab=3), '27': dict(stab=3, pp=5),
    'k21': dict(stab=3, pp=5), 'k22': dict(stab=2), 'k23': dict(ws=3), 'k24': dict(mp=3, stab=2), 'k25': dict(con=5),
    'k26': dict(org=3, ws=3), 'k27': dict(stab=3, pp=5),
    'kh0': dict(stab=2), 'kh1': dict(res=2), 'kh2': dict(pp=3), 'kh3': dict(mp=2), 'kh4': dict(stab=2), 'kh5': dict(con=3),
    'kh6': dict(stab=5, pp=10, ic=5, res=3),
    'eh0': dict(stab=2), 'eh1': dict(pp=5), 'eh2': dict(stab=2), 'eh3': dict(res=2), 'eh4': dict(org=2), 'eh5': dict(ws=3),
    'eh6': dict(stab=5, pp=10, ic=5, res=3),
    's1': dict(ws=3, org=2), 's2': dict(stab=2), 's3': dict(ic=3), 's4': dict(ws=3), 's5': dict(ic=3, cg=-2), 's6': dict(res=3, ic=3),
    'j1': dict(ws=2), 'j2': dict(mp=5), 'j3': dict(stab=2), 'j4': dict(ic=3), 'j5': dict(stab=2), 'j6': dict(ws=3),
    't1': dict(pp=3), 't2': dict(cg=-2), 't3': dict(stab=2), 't4': dict(con=2), 't5': dict(mp=3), 't6': dict(stab=2),
    'm1': dict(ic=2), 'm2': dict(stab=3, ic=2), 'm3': dict(stab=3, con=2), 'm4': dict(res=2), 'm5': dict(con=3), 'm6': dict(mp=3),
    'q1': dict(cg=-2), 'q2': dict(pp=5), 'q3': dict(con=3), 'q4': dict(ws=2), 'q5': dict(res=3, ic=3), 'q6': dict(mp=2, stab=2),
    'q7': dict(mp=3, org=2), 'q8': dict(stab=5),
    'r1': dict(stab=2), 'r2': dict(ic=3), 'r3': dict(stab=3), 'r4': dict(pp=3), 'r5': dict(stab=2), 'r6': dict(ic=2),
    'r7': dict(mp=2), 'r8': dict(stab=3, pp=5),
}
# 한 판에 다 모으면 안정도와 정치력이 넘쳐서 줄인다
# 2026-12-04 사용자 "연구나 사단 공방도주고": 정치 중점 여섯(cho_pol.py)과 군사 중점에 연구, 사단 공격력, 방어력을 더한다
EXTRA = {
    'p1': dict(pp=5, stab=2), 'p2': dict(stab=3), 'p3': dict(pp=5, ic=2),
    'p4': dict(res=4), 'p5': dict(res=3, atk=3), 'p6': dict(atk=3, def_=3),
    '08': dict(atk=2), '11': dict(atk=3), 's1': dict(atk=3), 's4': dict(def_=3), 'j2': dict(def_=3),
    'k26': dict(atk=3), 'q7': dict(def_=3), 'eh4': dict(atk=3, def_=3), 'kh0': dict(def_=3),
    '15': dict(res=2), 'q5': dict(res=2), 'm4': dict(res=2), 'kh1': dict(res=2),
}
for k, d in EXTRA.items():
    B.setdefault(k, {})
    for s, n in d.items():
        s = s.rstrip('_')
        B[k][s] = B[k].get(s, 0) + n
SCALE = {'stab': 0.5, 'pp': 0.5, 'ws': 0.7}
B = {k: {s: (max(1, round(n * SCALE.get(s, 1))) if n > 0 else n) for s, n in d.items()} for k, d in B.items()}
def fid(k): return f'TFRKPHN_cho_{k}'
def v(s): return f'TFRKPHN_cb_{s}'
def val(n): return f'{n / 100:.2f}'

def add_lines(d):
    return ' '.join(f'add_to_variable = {{ {v(s)} = {val(n)} }}' for s, n in d.items())

def reward(k):
    d = B[k]
    first = '' if k != '01' else 'TFRKPHN_cb_start = yes '
    return (f'\t\t\tcustom_effect_tooltip = TFRKPHN_cb_{k}_tt\t{MARK}\n'
            f'\t\t\thidden_effect = {{ {first}if = {{ limit = {{ has_country_flag = TFRKPHN_cb_on }} {add_lines(d)} force_update_dynamic_modifier = yes }} }}\n')

def effects():
    s = '# [안내] 광화문의 동력 (우공 루트 버프). tools/cho_buff.py 가 만든다.\n'
    s += 'TFRKPHN_cb_start = {\n\tif = { limit = { NOT = { has_country_flag = TFRKPHN_cb_on } NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } }\n\t\tset_country_flag = TFRKPHN_cb_on\n'
    for st in STAT: s += f'\t\tset_variable = {{ {v(st)} = 0 }}\n'
    s += '\t\t# 이미 찍은 중점 몫을 한꺼번에 더한다 (예전 저장, 01 이전에 찍은 중점)\n'
    # 01 몫은 01 중점(또는 아래 월간 켜기)이 따로 더한다: 01 보상 안에서 01이 이미 찍힌 것으로 보일 수 있어서
    for k in B:
        if k != '01': s += f'\t\tif = {{ limit = {{ has_completed_focus = {fid(k)} }} {add_lines(B[k])} }}\n'
    s += '\t\tadd_dynamic_modifier = { modifier = TFRKPHN_cb_mod }\n\t\tforce_update_dynamic_modifier = yes\n\t}\n}\n'
    return s

def modifier():
    s = '# [안내] 광화문의 동력 (우공 루트 버프). tools/cho_buff.py 가 만든다.\nTFRKPHN_cb_mod = {\n\tenable = { always = yes }\n'
    s += '\tremove_trigger = { OR = { has_country_flag = TFRKPHN_kjt_fallen has_country_flag = TFRKPHN_hjr_formed NOT = { has_country_flag = TFRKPHN_cb_on } } }\n'
    s += '\ticon = GFX_idea_TFRKP_placehold_idea\n'
    for st, (m, *_r) in STAT.items(): s += f'\t{m} = {v(st)}\n'
    return s + '}\n'

ON = '''# [안내] 광화문의 동력: 예전 저장에서도 켠다 (다른 곳에서 다 쓰는 on_daily_KOR 로). tools/cho_buff.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { has_completed_focus = TFRKPHN_cho_01 NOT = { has_country_flag = TFRKPHN_cb_on } NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } } TFRKPHN_cb_start = yes ONE_LINES force_update_dynamic_modifier = yes }
			if = { limit = { has_country_flag = TFRKPHN_cb_on OR = { has_country_flag = TFRKPHN_kjt_fallen has_country_flag = TFRKPHN_hjr_formed } } clr_country_flag = TFRKPHN_cb_on }
		}
	}
}
'''

def tt(d):
    parts = []
    for st, n in d.items():
        _m, nm, pct, good = STAT[st]
        col = 'G' if n * good > 0 else 'R'
        parts.append(f'{nm} §{col}{n:+d}%§!')
    return ', '.join(parts)

def loc():
    L = ['l_korean:', ' # [안내] 광화문의 동력 (2026-12-04). tools/cho_buff.py 가 만든다.',
         ' TFRKPHN_cb_mod:0 "광화문의 동력"',
         ' TFRKPHN_cb_mod_desc:0 "광화문 천막에서 시작한 정부입니다. 국회는 등을 돌렸지만 거리와 공장, 군대가 아직 정부를 밀어 줍니다. 정책이 하나씩 자리를 잡을 때마다 이 힘이 커집니다. 정권이 무너지면 함께 사라집니다."']
    for k, d in B.items():
        head = '§Y광화문의 동력§!을 얻습니다: ' if k == '01' else '§Y광화문의 동력§!이 커집니다: '
        L.append(f' TFRKPHN_cb_{k}_tt:0 "{head}{tt(d)}"')
    return '\n'.join(L) + '\n'

def patch():
    t = rd(FOCUS)
    n = 0
    for k in B:
        m = re.search(r'\n\t\tid = ' + re.escape(fid(k)) + r'\s*\n', t)
        assert m, k
        e = t.find('\n\tfocus = {', m.end()); e = len(t) if e < 0 else e
        blk = t[m.start():e]
        blk = re.sub(r'\t\t\tcustom_effect_tooltip = TFRKPHN_cb_\w+_tt\t' + re.escape(MARK) + r'\n\t\t\thidden_effect = [^\n]*\n', '', blk)
        a = '\t\tcompletion_reward = {\n'
        assert blk.count(a) == 1, k
        blk = blk.replace(a, a + reward(k), 1)
        t = t[:m.start()] + blk + t[e:]
        n += 1
    wr(FOCUS, t)
    return n

if __name__ == '__main__':
    wr('common/scripted_effects/TFRKPHN_cho_buff_scripted_effects.txt', effects())
    wr('common/dynamic_modifiers/TFRKPHN_cho_buff_dynamic_modifiers.txt', modifier())
    wr('common/on_actions/TFRKPHN_cho_buff_on_actions.txt', ON.replace('ONE_LINES', add_lines(B['01'])))
    wr('localisation/korean/TFRKPHN_cho_buff_l_korean.yml', loc(), bom=True)
    print('patched', patch(), 'of', len(B))
