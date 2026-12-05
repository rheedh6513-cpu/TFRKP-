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

# ── 북한 고문단 장군 다섯도 조언관으로 (사용자 19시 53분 "사진 있으니 만들어") ──
# 예전에는 create_field_marshal / create_corps_commander 로 장군만 만들었다. 이제 장군과 조언관을 함께 가진 인물로 적고 recruit_character 로 들인다.
# 초상화: tools/hmp/nk_gen.py 가 만든 gfx/leaders/KOR/TFRKPHN_rokg_<키>.png. 조언관 아이콘은 이영수 고문 아이콘 액자에 사진을 넣어 만든다.
import sys, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, R + 'tools')
import portrait_frame
NK = [  # 키, 사진 줄기, 원수?, (기술, 공, 방, 계, 보), 장군 특성, 조언관 칸, 조언관 특성, 설명
 ('pak_jong_chon', 'pjc', True, (4, 4, 3, 3, 3), 'career_officer', 'army_chief', 'army_chief_offensive_2', '조선인민군 총참모장을 지냈습니다(2019~2021). 원수 칭호를 받았습니다.'),
 ('ri_yong_gil', 'ryg', False, (4, 3, 4, 3, 3), 'career_officer', 'high_command', 'army_artillery_2', '조선인민군 총참모장을 두 차례 지냈습니다.'),
 ('rim_kwang_il', 'rki', False, (3, 3, 2, 3, 2), 'commando', 'high_command', 'army_commando_2', '정찰총국을 거쳐 조선인민군 총참모장을 지냈습니다(2021~2022).'),
 ('ri_thae_sop', 'rts', False, (3, 3, 3, 2, 3), 'career_officer', 'high_command', 'army_infantry_2', '조선인민군 총참모장을 지냈습니다(2022).'),
 ('kang_sun_nam', 'ksn', False, (3, 2, 3, 3, 3), 'career_officer', 'army_chief', 'army_chief_defensive_1', '국방상을 지냈습니다(2022~2024).'),
]
ADV = R + 'gfx/interface/ideas/TFRKPHN_advisors/'
ref = np.asarray(Image.open(ADV + 'TFRKPHN_lee_young_soo.png').convert('RGBA')).astype(int)
ring = np.zeros(ref.shape[:2], bool); ring[:4] = ring[-4:] = True; ring[:, :4] = ring[:, -4:] = True
same = [x for x in (np.asarray(Image.open(f).convert('RGBA')).astype(int) for f in glob.glob(ADV + '*.png')) if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 2]
msk = np.stack(same)[..., :3].std(0).mean(-1) > 8
rows = [y for y in range(msk.shape[0]) if msk[y].sum() > 10]; y0, y1 = rows[0], rows[-1] + 1
x0 = min(np.where(msk[y])[0].min() for y in rows); x1 = max(np.where(msk[y])[0].max() for y in rows) + 1
gfx = ['# [안내] 위원회로 오는 북한 장군 초상화와 조언관 아이콘. tools/ljh_adv/build.py 가 만든다.', 'spriteTypes = {']
chars = []
for k, ph, fm, sk, tr, slot, atr, desc in NK:
    big = portrait_frame.frame(Image.open(R + f'tools/hmp/photos/{ph}.png'), 156, 210) or Image.open(R + f'gfx/leaders/KOR/TFRKPHN_rokg_{k}.png').convert('RGB')
    ic = np.asarray(big.crop((14, 8, 142, 180)).resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(int)
    a = ref.copy()
    for y in rows:
        xx = np.where(msk[y])[0]; a[y, xx, :3] = ic[y - y0, xx - x0, :3]
    Image.fromarray(a.astype('uint8'), 'RGBA').save(ADV + f'TFRKPHN_rokg_{k}.png')
    gfx += [f'\tspriteType = {{ name = "GFX_portrait_TFRKPHN_rokg_{k}" texturefile = "gfx/leaders/KOR/TFRKPHN_rokg_{k}.png" }}',
            f'\tspriteType = {{ name = "GFX_idea_TFRKPHN_rokg_{k}" texturefile = "gfx/interface/ideas/TFRKPHN_advisors/TFRKPHN_rokg_{k}.png" }}']
    kind = 'field_marshal' if fm else 'corps_commander'
    chars.append(f'\tROK_TFRKPHN_nk_{k} = {{\n\t\tname = TFRKPHN_rokg_{k}\n\t\tportraits = {{ army = {{ large = GFX_portrait_TFRKPHN_rokg_{k} small = GFX_idea_TFRKPHN_rokg_{k} }} }}\n'
                 f'\t\tadvisor = {{ desc = ROK_TFRKPHN_nk_{k}_desc slot = {slot} idea_token = ROK_TFRKPHN_nk_{k}_{slot} ledger = army allowed = {{ original_tag = ROK }} traits = {{ {atr} }} cost = 100 ai_will_do = {{ factor = 1 }} }}\n'
                 f'\t\t{kind} = {{ desc = ROK_TFRKPHN_nk_{k}_desc traits = {{ {tr} }} skill = {sk[0]} attack_skill = {sk[1]} defense_skill = {sk[2]} planning_skill = {sk[3]} logistics_skill = {sk[4]} legacy_id = -1 }}\n\t}}')
gfx.append('}')
open(R + 'interface/TFRKPHN_rokg.gfx', 'w', encoding='utf-8', newline='\n').write('\n'.join(gfx) + '\n')
t = open(R + 'common/characters/TFRKPHN_rok_adv_characters.txt', encoding='utf-8').read().rstrip('\n')
assert t.endswith('}')
open(R + 'common/characters/TFRKPHN_rok_adv_characters.txt', 'w', encoding='utf-8', newline='\n').write(t[:-1] + '\n'.join(chars) + '\n}\n')
NMK = {'pak_jong_chon': '박정천', 'ri_yong_gil': '리영길', 'rim_kwang_il': '림광일', 'ri_thae_sop': '리태섭', 'kang_sun_nam': '강순남'}
with open(R + 'localisation/korean/TFRKPHN_rok_adv_l_korean.yml', 'a', encoding='utf-8', newline='\n') as f:
    for k, ph, fm, sk, tr, slot, atr, desc in NK:
        f.write(f' ROK_TFRKPHN_nk_{k}_{slot}:0 "{NMK[k]}"\n ROK_TFRKPHN_nk_{k}_desc:0 "{desc}\\n\\n북한 군사 고문단을 이끌고 위원회군에 들어왔습니다."\n')
open(R + 'tools/ljh_adv/nk_eff.txt', 'w', encoding='utf-8', newline='\n').write(' '.join(f'recruit_character = ROK_TFRKPHN_nk_{k}' for k, *_ in NK))
print('nk ok', len(same))
