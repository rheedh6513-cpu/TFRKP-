# 김진태가 지도자가 안 되는 버그 (2026-12-04 사용자 게임 기록: "recruit_character: Unknown character KOR_TFRKPHN_kim_jin_tae_char" 4천 번).
# 인물 파일(common/characters/TFRKPHN_kjt_characters.txt)의 김진태를 게임이 찾지 못한다. 원인을 다 밝히기 전까지,
# 찾지 못하면 그 자리에서 지도자를 새로 만든다(create_country_leader). 지킴이도 만든 지도자가 있으면 건드리지 않는다.
# 다시 돌려도 된다 (# kjt_leader_fix 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# kjt_leader_fix'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s): open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
MAKE = ('if = { limit = { NOT = { has_character = KOR_TFRKPHN_kim_jin_tae_char } NOT = { has_country_flag = TFRKPHN_kjt_made } } '
        'set_country_flag = TFRKPHN_kjt_made log = "[TFRKPHN] kjt character missing, create_country_leader" '
        'create_country_leader = { name = KOR_TFRKPHN_kim_jin_tae_char desc = TFRKPHN_kjt_desc picture = GFX_portrait_TFRKPHN_kim_jin_tae expire = "2065.1.1" ideology = ultra_conservatism traits = { TFRKPHN_trait_leader_kjt } } }')
p = 'events/TFRKPHN_cho3_events.txt'; t = rd(p)
a = '\t\t\tKOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism }\n'
if MARK not in t:
    assert t.count(a) == 1
    t = t.replace(a, '\t\t\tif = { limit = { has_character = KOR_TFRKPHN_kim_jin_tae_char } KOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism } }\n\t\t\t' + MAKE + f'\t{MARK}\n')
    wr(p, t)
p = 'common/on_actions/TFRKPHN_regime_guard_on_actions.txt'; t = rd(p)
a = 'else_if = { limit = { has_country_flag = TFRKPHN_kjt_pres } if = { limit = { NOT = { has_character = KOR_TFRKPHN_kim_jin_tae_char } } recruit_character = KOR_TFRKPHN_kim_jin_tae_char } KOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism } }'
b = ('else_if = { limit = { has_country_flag = TFRKPHN_kjt_pres } if = { limit = { has_country_flag = TFRKPHN_kjt_made } } '
     'else_if = { limit = { has_character = KOR_TFRKPHN_kim_jin_tae_char } KOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism } } '
     'else = { recruit_character = KOR_TFRKPHN_kim_jin_tae_char if = { limit = { has_character = KOR_TFRKPHN_kim_jin_tae_char } KOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism } } else = { ' + MAKE + ' } } }\t' + MARK)
if MARK not in t:
    assert t.count(a) == 1
    t = t.replace(a, b); wr(p, t)
p = 'common/on_actions/TFRKPHN_kjt_kmu_cabinet_on_actions.txt'; t = rd(p)
a = '\t\t\t\tif = { limit = { NOT = { has_character = KOR_TFRKPHN_kim_jin_tae_char } } recruit_character = KOR_TFRKPHN_kim_jin_tae_char }\n\t\t\t\tKOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism }\n'
if a in t:
    t = t.replace(a, '\t\t\t\tif = { limit = { NOT = { has_character = KOR_TFRKPHN_kim_jin_tae_char } } recruit_character = KOR_TFRKPHN_kim_jin_tae_char }\n\t\t\t\tif = { limit = { has_character = KOR_TFRKPHN_kim_jin_tae_char } KOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism } }\n\t\t\t\t' + MAKE + '\n')
    t = t.replace('NOT = { has_country_leader = { character = KOR_TFRKPHN_kim_jin_tae_char ruling_only = yes } } }', 'NOT = { has_country_leader = { character = KOR_TFRKPHN_kim_jin_tae_char ruling_only = yes } } NOT = { has_country_flag = TFRKPHN_kjt_made } }', 1)
    wr(p, t)
print('ok')
