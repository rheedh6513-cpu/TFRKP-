# 위원회(ROK) 군 조언관 (사용자 2026-12-05 19시 38분 "군대 조언관은 어떻게 하지", 19시 49분 "이렇게 해").
# 본편 조언관은 모두 allowed = { original_tag = KOR } 라 위원회가 쓸 수 없다. 그래서 수도권과 강원에서 근무한 여섯 사람을
# 위원회용 인물로 다시 적고(본편 이름, 설명, 초상화, 능력치, 특성 그대로), 갈라지는 날 대한민국의 본편 인물은 물러나게 하고 위원회가 새 인물을 들인다.
#   육군 참모총장: 안준석(5군단, 경기 북부), 이두희(28사단, 연천)   지휘부: 신희현(36사단, 강원 남부)
#   해군 참모총장: 이종호(2함대, 수도권 서쪽 바다)   공군 참모총장: 정상화(15특수임무비행단, 성남)   지휘부(공군): 박기완(35비행전대, 수도권)
# 본편 인물 정의는 KP TFR_characters_KOR.txt 에서 옮겨 적었다 (allowed 와 idea_token 만 바꿈).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def port(k, large=True):
    s = f'\t\tportraits = {{ army = {{ small = GFX_portrait_KOR_{k}_army_small' + (f' large = GFX_portrait_KOR_{k}_army_large' if large else '') + ' } }\n'
    return s
def adv(k, slot, ledger, trait):
    return (f'\t\tadvisor = {{ desc = KOR_{k}_char_desc slot = {slot} idea_token = ROK_TFRKPHN_{k}_{slot} ledger = {ledger}\n'
            f'\t\t\tallowed = {{ original_tag = ROK }} traits = {{ {trait} }} cost = 100 ai_will_do = {{ factor = 1 }} }}\n')
P = []	# (본편 키, 초상화 키, large 있음, 조언관, 지휘관 줄)
P.append(('an_jun_suck', 'an_jun_suck_char', True, ('army_chief', 'army', 'army_logistics_1'),
          'field_marshal = { desc = KOR_an_jun_suck_char_desc traits = { infantry_officer organizer unyielding_defender } skill = 3 attack_skill = 2 defense_skill = 3 planning_skill = 5 logistics_skill = 2 }'))
P.append(('lee_doo_hee', 'lee_doo_hee_char', True, ('army_chief', 'army', 'army_chief_maneuver_1'),
          'corps_commander = { desc = KOR_lee_doo_hee_char_desc traits = { panzer_leader skilled_staffer bearer_of_artillery } skill = 3 attack_skill = 3 defense_skill = 4 planning_skill = 4 logistics_skill = 3 }'))
P.append(('sin_hee_heun', 'sin_hee_heun_char', True, ('high_command', 'army', 'army_regrouping_1'),
          'corps_commander = { desc = KOR_sin_hee_heun_char_desc traits = { organizer inspirational_leader organisational_leader trait_reckless } skill = 3 attack_skill = 3 defense_skill = 5 planning_skill = 3 logistics_skill = 4 }'))
P.append(('lee_jong_ho', 'lee_jong_ho_char', True, ('navy_chief', 'navy', 'navy_submarine_2'),
          'navy_leader = { desc = KOR_lee_jong_ho_char_desc traits = { seawolf spotter } skill = 3 attack_skill = 3 defense_skill = 3 maneuvering_skill = 4 coordination_skill = 2 }'))
P.append(('jung_sanghwa', 'jung_sanghwa', False, ('air_chief', 'air', 'air_chief_reform_1'), ''))
P.append(('park_giwan', 'park_giwan', False, ('high_command', 'air', 'air_air_superiority_1'), ''))
o = ['# [안내] 위원회(ROK) 군 조언관. 본편 인물을 위원회용으로 다시 적은 것. tools/ljh_adv/build.py 가 만든다.', 'characters = {']
for k, pk, large, (slot, ledger, tr), cmd in P:
    o.append(f'\tROK_TFRKPHN_{k} = {{\n\t\tname = KOR_{k}_char\n' + port(pk, large) + adv(k, slot, ledger, tr) + (f'\t\t{cmd}\n' if cmd else '') + '\t}')
o.append('}')
open(R + 'common/characters/TFRKPHN_rok_adv_characters.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
# 갈라지는 날 효과 (tools/ljh_pre/build.py 의 TFRKPHN_ljh_cw_start 에 붙인다)
EFF = ''.join(f'\t\tif = {{ limit = {{ has_character = KOR_{k}_char }} retire_character = KOR_{k}_char }} ROK = {{ recruit_character = ROK_TFRKPHN_{k} }}\n' for k, *_ in P)
open(R + 'tools/ljh_adv/eff.txt', 'w', encoding='utf-8', newline='\n').write(EFF)
print('ok', len(P))
# 조언관 칸 이름 (idea_token)
NM = {'an_jun_suck': '안준석', 'lee_doo_hee': '이두희', 'sin_hee_heun': '신희현', 'lee_jong_ho': '이종호', 'jung_sanghwa': '정상화', 'park_giwan': '박기완'}
open(R + 'localisation/korean/TFRKPHN_rok_adv_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
    'l_korean:\n' + ''.join(f' ROK_TFRKPHN_{k}_{slot}:0 "{NM[k]}"\n' for k, pk, large, (slot, ledger, tr), cmd in P))
