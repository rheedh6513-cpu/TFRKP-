# 탄핵 뒤 권한대행 이인제가 지도자가 되지 않고 김재섭이 앉는 문제 (2026-12-04 사용자 "탄핵되면 이인제가 아닌 김재섭이 지도자가됨").
# 이인제(KOR_lee_in_je_char)는 lead_fallback.py 의 대상(KOR_TFRKPHN_ 인물)이 아니어서 우회로가 없었다.
# 같은 꼴의 우회로 TFRKPHN_lead_lee_in_je 를 만들고, 탄핵 사건(7023, 7043)과 정권 지킴이의 이인제 줄을 이것으로 바꾼다.
# 게임이 인물을 찾으면 올리고, 못 찾으면 이름과 그림이 같은 지도자를 한 번 새로 만든다. 다시 돌려도 된다.
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s): open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
X = 'KOR_lee_in_je_char'
# 2026-12-04 사용자 화면: 탄핵 가결 뒤 지도자가 김재섭, 이념이 윤석열주의가 됐다. 인물이 있어도 올리기가 안 먹는 경우까지 막는다:
# 올린 뒤에도 이인제가 지도자가 아니면(보수 정부일 때만) 지도자를 새로 만든다.
SE = f'''# [안내] 권한대행 이인제 우회로. tools/acting_lee.py 가 만든다.
TFRKPHN_lead_lee_in_je = {{
	if = {{ limit = {{ has_country_flag = TFRKPHN_made_lee_in_je }} }}
	else = {{
		if = {{ limit = {{ NOT = {{ has_character = {X} }} }} recruit_character = {X} }}
		if = {{ limit = {{ has_character = {X} }} {X} = {{ promote_character = korean_neoconservatism }} }}
		if = {{ limit = {{ has_government = conservative NOT = {{ has_country_leader = {{ character = {X} ruling_only = yes }} }} }}
			set_country_flag = TFRKPHN_made_lee_in_je
			log = "[TFRKPHN] character missing or not promoted: {X}"
			create_country_leader = {{ name = {X} desc = KOR_lee_in_je_char_desc picture = GFX_portrait_KOR_lee_in_je expire = "2065.1.1" ideology = korean_neoconservatism traits = {{ TFRKPHN_trait_leader_phoenix }} }}
		}}
	}}
}}
'''
wr('common/scripted_effects/TFRKPHN_acting_lee_scripted_effects.txt', SE)
n = 0
old1 = f'if = {{ limit = {{ NOT = {{ has_character = {X} }} }} recruit_character = {X} }}'
for p in ('events/TFRKPHN_impeach_events.txt',):
    t = rd(p)
    lines = t.split('\n')
    for i, l in enumerate(lines):
        if l.strip() == old1 and i + 1 < len(lines):
            # 바로 뒤 몇 줄 안의 이인제 올리기를 우회로로 바꾼다
            for j in range(i + 1, min(i + 6, len(lines))):
                if lines[j].strip() == f'{X} = {{ promote_character = korean_neoconservatism }}':
                    ind = lines[j][:len(lines[j]) - len(lines[j].lstrip())]
                    lines[j] = ind + 'TFRKPHN_lead_lee_in_je = yes\t# acting_lee.py'
                    lines[i] = lines[i][:len(lines[i]) - len(lines[i].lstrip())] + '# acting_lee.py: 이인제 데려오기는 아래 우회로가 한다'
                    n += 1; break
    t2 = '\n'.join(lines)
    if t2 != t: open(R + p, 'wb').write(b'\xef\xbb\xbf' * (open(R + p, 'rb').read(3) == b'\xef\xbb\xbf') + t2.encode('utf-8'))
g = 'common/on_actions/TFRKPHN_regime_guard_on_actions.txt'; t = rd(g)
a = f'else_if = {{ limit = {{ always = yes has_character = {X} }} {X} = {{ promote_character = korean_neoconservatism }} }}'
if a in t:
    t = t.replace(a, 'else_if = { limit = { NOT = { has_country_flag = TFRKPHN_lij_dead } NOT = { has_country_leader = { character = KOR_lee_in_je_char ruling_only = yes } } } TFRKPHN_lead_lee_in_je = yes }	# acting_lee.py'); n += 1
    open(R + g, 'wb').write(b'\xef\xbb\xbf' * (open(R + g, 'rb').read(3) == b'\xef\xbb\xbf') + t.encode('utf-8'))
print('replaced', n)
