# 우리 모드 지도자 인물을 게임이 못 찾을 때(김진태에서 실제로 일어남, 2026-12-04 게임 기록) 그 자리에서 지도자를 새로 만드는 우회로를
# 모든 우리 모드 지도자 인물에 붙인다 (사용자 "그렇게하고"). 인물마다 효과 TFRKPHN_lead_<인물> 을 만들고,
# 「없으면 데려오고 올린다」 꼴의 줄을 이 효과 부르기로 바꾼다. 다시 돌려도 된다.
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
def rd(p): return open(p, encoding='utf-8-sig').read()
CH = {}
for f in glob.glob(R + 'common/characters/TFRKP*_characters.txt'):
    t = rd(f)
    for m in re.finditer(r'\n\t(KOR_TFRKPHN_\w+) = \{(.*?)\n\t\}', t, re.S):
        b = m.group(2)
        cl = re.search(r'country_leader = \{(.*?)\n\t\t\}', b, re.S)
        if not cl: continue
        c = cl.group(1)
        g = lambda k: (re.search(k + r' = (\S+)', c) or [None, None])[1]
        tr = re.search(r'traits = \{([^}]*)\}', c)
        pic = re.search(r'large = (\S+)', b)
        CH[m.group(1)] = dict(ideo=g('ideology'), desc=g('desc'), traits=tr.group(1).strip() if tr else '', pic=pic.group(1) if pic else None)
SE = '# [안내] 우리 모드 지도자 인물의 우회로: 인물이 있으면 올리고, 게임이 인물을 못 찾으면 한 번만 지도자를 새로 만든다. tools/lead_fallback.py 가 만든다.\n'
for x, d in sorted(CH.items()):
    short = x[len('KOR_TFRKPHN_'):]
    made = f'TFRKPHN_made_{short}'
    pic = f' picture = {d["pic"]}' if d['pic'] else ''
    desc = f' desc = {d["desc"]}' if d['desc'] else ''
    tr = f' traits = {{ {d["traits"]} }}' if d['traits'] else ''
    SE += (f'TFRKPHN_lead_{short} = {{\n'
           f'\tif = {{ limit = {{ has_country_flag = {made} }} }}\n'
           f'\telse = {{\n'
           f'\t\tif = {{ limit = {{ NOT = {{ has_character = {x} }} }} recruit_character = {x} }}\n'
           f'\t\tif = {{ limit = {{ has_character = {x} }} {x} = {{ promote_character = {d["ideo"]} }} }}\n'
           f'\t\telse = {{ set_country_flag = {made} log = "[TFRKPHN] character missing: {x}" create_country_leader = {{ name = {x}{desc}{pic} expire = "2065.1.1" ideology = {d["ideo"]}{tr} }} }}\n'
           f'\t}}\n}}\n')
open(R + 'common/scripted_effects/TFRKPHN_lead_fallback_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(SE)
n = 0
for f in glob.glob(R + 'common/**/*.txt', recursive=True) + glob.glob(R + 'events/*.txt'):
    if 'lead_fallback' in f: continue
    t = rd(f); o = t
    for x, d in CH.items():
        short = x[len('KOR_TFRKPHN_'):]
        pat = re.compile(r'if = \{ limit = \{ NOT = \{ has_character = ' + x + r' \} \} recruit_character = ' + x + r' \} ' + x + r' = \{ promote_character = (?:' + re.escape(d['ideo']) + r'|yes) \}')
        t, k = pat.subn(f'TFRKPHN_lead_{short} = yes', t); n += k
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); print(os.path.relpath(f, R))
print('characters', len(CH), 'replaced', n)
