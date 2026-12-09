# 안철수 루트 내각과 2~5년차, 결말 넷 (2026-12-08 사용자 "1,2해": 국민의당 내각 확정, 안철수 루트 2년차 이후).
#  내각 (b01_01 에서 앉힘): 총리 천정배, 외교 김근식, 경제 김성식, 내무 금태섭, 정보 박지원, 국방 김중로.
#   여소야대(7560) 연합내각 -> 내무 이정미, 정보 김종대 / 통합내각 -> 총리 유승민, 정보 하태경.
#   고문(정무 보좌): 비서실장 이태규, 원내대표 권은희 (b01_01 에서 들임).
#  해마다: 7564(숨김) 가 TFRKPHN_ahn_year 를 1씩 올린다 (b01_01 에서 1, 365일마다, 5에서 멈춤).
#  2년차: 연합 c2 「연합 공천표」 7565 / 통합 u2 「온건파의 점심」 7566 / 공통 e1 「5-5-2」 7567
#  3년차: 연합 c3 「줄어드는 권한」 7568 / 통합 u3 「노동 유연화」 7569
#  4년차: 연합 c4 「악수」 7570 / 통합 u4 「먼저 떠난 자리」 7571 (통합 계통에서 연합 유지도가 0이 되면 미리 터짐)
#         공통 f1 「2028 총선」: 이기면 7572, 지면 7577
#  5년차: f2 「패치 노트 최종판」 7576 -> 결말 7573 제3의 길(연합+승리, 권은희) / 7574 또 하나의 여당(통합+승리, 유승민) / 7575 원점(패배, 정청래)
#  t08 에 임시로 있던 PDTO 가입은 공통 e2 「동맹 서명」 으로 옮긴다.
# 다시 돌려도 된다 (# ahn_y2 표시 줄을 지우고 다시 쓴다). tools/ahn_y1.py 를 다시 돌리면 이 도구도 다시 돌린다.
import os, re, glob
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# ahn_y2'
V = 'TFRKPHN_ahn_'
K = 'gfx/leaders/KOR/TFRKPHN_'
def wr(p, s, bom=False):
    os.makedirs(os.path.dirname(R + p), exist_ok=True)
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def rd(p): return open(R + p, encoding='utf-8-sig').read()

# ---------------------------------------------------------------- 내각
SLOT = {'HM': 'head_minister', 'FM': 'foreign_minister', 'EM': 'economic_minister', 'IM': 'interior_minister', 'IntelM': 'intelligence_minister', 'TM': 'theorist_minister'}
ROLE = {'HM': '국무총리', 'FM': '외교부 장관', 'EM': '기획재정부 장관', 'IM': '행정안전부 장관', 'IntelM': '국가정보원장', 'TM': '국방부 장관'}
# (묶음, 자리, 줄기, 이름, 그림, 특성 이름, 특성 효과, 출생, 이력, 이 세계에서)
CAB = [
    ('base', 'HM', 'cheon_jung_bae', '천정배', 'TFRKPHN_cheon_jung_bae', '법무부 장관 출신 중진', 'political_power_factor = 0.05\n\t\tstability_factor = 0.02',
     '1954년 대한민국 전라남도 신안', '천정배는 서울대학교 법과대학을 나와 변호사로 일했습니다. 1996년 경기도 안산에서 국회의원이 된 뒤 내리 당선되었고, 노무현 정부에서 법무부 장관을 지냈습니다. 2016년 광주 서구 을에서 다시 국회에 들어가 국민의당 공동대표를 맡았습니다.',
     '안철수 대통령은 호남과 국회를 함께 아는 사람이 필요했습니다. 그는 거대 양당의 원내대표들과 이름으로 부르는 사이입니다. 국무회의는 그가 주재하는 날이 더 많습니다.'),
    ('base', 'FM', 'kim_keun_sik', '김근식', 'TFRKPHN_kim_keun_sik', '북한학 교수', 'opinion_gain_monthly_factor = 0.10',
     '1965년 대한민국', '김근식은 경남대학교 정치외교학과 교수로 북한 정치와 남북 관계를 가르쳤습니다. 2016년 국민의당 후보로 총선에 나섰고, 그 뒤 국민의당과 국민의힘을 오가며 외교 안보 정책을 맡았습니다.',
     '북쪽을 오래 연구한 학자가 외교부를 맡았습니다. 대아 전쟁의 그늘에서 그는 동맹과 대화를 함께 붙들려 합니다.'),
    ('base', 'EM', 'kim_sung_sik', '김성식', 'TFRKPHN_kim_sung_sik', '정책통', 'consumer_goods_factor = -0.03\n\t\tresearch_speed_factor = 0.02',
     '1958년 대한민국', '김성식은 서울 관악구 갑에서 두 번 국회의원에 당선되었습니다. 한나라당을 떠난 뒤 2016년 국민의당 소속으로 다시 당선되었고, 국민의당 정책위원회 의장을 맡았습니다.',
     '숫자와 법안 조문을 함께 읽는 사람입니다. 초격차 펀드와 현금 공약 거부를 숫자로 만드는 일이 그에게 떨어졌습니다.'),
    ('base', 'IM', 'kum_tae_sup', '금태섭', 'TFRKPHN_kum_tae_sup', '검사 출신 개혁파', 'stability_factor = 0.03',
     '1967년 대한민국 서울', '금태섭은 서울대학교 법과대학을 나와 검사로 일했습니다. 2016년 서울 강서구 갑에서 국회의원에 당선되었고, 소속 정당의 당론과 다른 표결로 이름이 알려졌습니다. 2020년 당을 떠났습니다.',
     '당론보다 소신을 앞세워 온 사람이 경찰과 지방 행정을 맡았습니다. 거대 양당 모두 그를 불편해합니다.'),
    ('base', 'IntelM', 'park_jie_won', '박지원', 'TFRKPHN_park_jie_won', '노련한 정보 수장', 'decryption_factor = 0.05\n\t\tencryption_factor = 0.05',
     '1942년 대한민국 전라남도 진도', '박지원은 김대중 정부에서 문화관광부 장관과 대통령 비서실장을 지냈습니다. 전라남도 목포에서 여러 번 국회의원에 당선되었고, 2016년 국민의당 원내대표와 대표를 맡았습니다. 2020년 국가정보원장이 되었습니다.',
     '여의도에서 가장 오래 살아남은 사람 가운데 하나입니다. 대통령은 북쪽과 국회 양쪽의 정보를 그에게 맡겼습니다.'),
    ('base', 'TM', 'kim_jung_ro', '김중로', 'TFRKPHN_kim_jung_ro', '장군 출신 의원', 'army_org_factor = 0.03\n\t\tarmy_morale_factor = 0.03',
     '1950년 대한민국', '김중로는 육군사관학교를 나와 장교로 복무하고 준장으로 전역했습니다. 2016년 국민의당 비례대표로 국회의원이 되어 국방위원회에서 일했고, 바른미래당 최고위원을 지냈습니다.',
     '대통령이 말한 절망적인 국군을 다시 세우는 일이 그에게 맡겨졌습니다. 그는 모병제보다 부사관부터 늘려야 한다고 믿습니다.'),
    ('coal', 'IM', 'lee_jeong_mi', '이정미', 'KOR_lee_jeong_mi', '진보 정당 대표 출신', 'stability_factor = 0.02\n\t\tconsumer_goods_factor = -0.02',
     '1966년 대한민국', '이정미는 노동운동을 거쳐 진보 정당에서 일했습니다. 2016년 정의당 비례대표로 국회의원이 되었고, 2017년부터 정의당 대표를 지냈습니다.',
     '연합내각의 약속에 따라 정의당 몫으로 들어왔습니다. 노동과 안전을 다루는 회의에서 그는 가장 먼저 손을 듭니다.'),
    ('coal', 'IntelM', 'kim_jong_dae', '김종대', 'KOR_kim_jong_dae', '국방 전문 기자 출신', 'decryption_factor = 0.04\n\t\tarmy_org_factor = 0.02',
     '1966년 대한민국', '김종대는 국방 전문 기자로 일하며 군사 잡지의 편집장을 지냈습니다. 2016년 정의당 비례대표로 국회의원이 되어 국방위원회에서 일했습니다.',
     '군을 밖에서 가장 오래 지켜본 사람이 정보기관을 맡았습니다. 장성들은 그의 질문을 두려워합니다.'),
    ('unity', 'HM', 'yoo_seong_min', '유승민', 'TFRKPHN_yoo_seong_min', '개혁 보수의 얼굴', 'political_power_factor = 0.05\n\t\tproduction_speed_buildings_factor = 0.03',
     '1958년 대한민국 대구', '유승민은 미국에서 경제학 박사 학위를 받고 한국개발연구원에서 일했습니다. 대구 동구 을에서 네 번 국회의원에 당선되었고, 새누리당 원내대표를 지냈습니다. 2017년 바른정당 후보로 대통령 선거에 나섰습니다.',
     '통합내각의 약속으로 국민의힘 온건파가 총리 자리를 받았습니다. 연합 안에서는 그를 반기는 사람과 경계하는 사람이 반반입니다.'),
    ('unity', 'IntelM', 'ha_tae_kyung', '하태경', 'KOR_ha_tae_kyung', '북한 인권 활동가 출신', 'decryption_factor = 0.05',
     '1968년 대한민국 부산', '하태경은 북한 인권 단체와 대북 방송을 이끌었습니다. 2012년 부산 해운대구 갑에서 국회의원이 되어 세 번 당선되었고, 바른미래당 최고위원을 지냈습니다.',
     '통합내각의 두 번째 국민의힘 몫입니다. 북쪽 사정에 밝다는 평이지만, 정의당은 그의 임명에 가장 크게 반발했습니다.'),
]
def iid(c): return f'TFRKPHN_ahnc_{c[2]}_{c[1]}'
def tid(c): return f'TFRKPHN_trait_ahnc_{c[2]}'
ADV = [('lee_tae_kyu', '이태규', '비서실장', 'silent_workhorse',
        '1964년 대한민국', '이태규는 2012년 안철수 대선 캠프의 미래기획실장으로 정치에 들어왔습니다. 국민의당 창당 실무와 사무총장을 맡았고, 2016년 비례대표로 국회의원이 되었습니다. 2022년 대선 후보 단일화 협상을 이끌었습니다.',
        '대통령의 복심으로 불립니다. 종이 달력을 쓰고, 날짜를 먼저 쥐는 쪽이 이긴다고 믿습니다.'),
       ('kwon_eun_hee', '권은희', '원내대표', 'popular_figure',
        '1974년 대한민국 광주', '권은희는 경찰대학을 거치지 않고 변호사 특채로 경찰이 되었습니다. 2013년 서울 수서경찰서 수사과장으로 국가정보원 댓글 사건 수사에 외압이 있었다고 증언했습니다. 광주 광산구 을에서 국회의원이 되었고, 2020년 국민의당 비례대표로 다시 국회에 들어가 원내대표를 맡았습니다.',
        '흡수되려고 여기 온 것이 아니라는 말을 입에 달고 삽니다. 법안마다 다수를 새로 만드는 일이 그의 하루입니다.')]

def icon_cards():
    """장관 카드 (62x67): 본편 액자를 쓰는 카드들에서 사진 자리를 구해 그 안만 바꾼다 (tools/hmp/person.py 와 같은 방식)."""
    ref = np.asarray(Image.open(R + 'gfx/interface/ideas/TFRKPHN_chung_jin_suk.png').convert('RGBA')).astype(int)
    ring = np.zeros(ref.shape[:2], bool); ring[:5] = ring[-5:] = True; ring[:, :5] = ring[:, -5:] = True
    same = []
    for f in glob.glob(R + 'gfx/interface/ideas/TFRKPHN_*.png'):
        x = np.asarray(Image.open(f).convert('RGBA')).astype(int)
        if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 1: same.append(x)
    m = np.stack(same)[..., :3].std(0).mean(-1) > 8
    rows = [y for y in range(m.shape[0]) if m[y].sum() > 20]
    y0, y1 = rows[0], rows[-1] + 1
    xs0 = min(np.where(m[y])[0].min() for y in rows); xs1 = max(np.where(m[y])[0].max() for y in rows) + 1
    made = []
    keys = [c[2] for c in CAB if c[4].startswith('TFRKPHN_') and c[2] != 'kim_keun_sik'] + [a[0] for a in ADV]
    for k in keys:
        src = Image.open(R + K + k + '.png').convert('RGB'); W, H = src.size
        z = 1.3; cw = int(W / z); src = src.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H))
        w, h = xs1 - xs0, y1 - y0; W, H = src.size
        if W / H > w / h: nw = int(H * w / h); src = src.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
        else: nh = int(W * h / w); src = src.crop((0, 0, W, nh))
        inner = np.asarray(src.resize((w, h), Image.LANCZOS).convert('RGBA')).astype(int)
        out = ref.copy()
        for y in rows:
            xx = np.where(m[y])[0]; a0, a1 = xx.min(), xx.max() + 1
            out[y, a0:a1] = inner[y - y0, a0 - xs0:a1 - xs0]
        Image.fromarray(out.astype('uint8'), 'RGBA').save(R + f'gfx/interface/ideas/TFRKPHN_{k}.png'); made.append(k)
    return made

def cabinet_files(made):
    s = '# [안내] 안철수 정부 내각 (국민의당). tools/ahn_y2.py 가 만든다.\nideas = {\n'
    for slot, cat in SLOT.items():
        s += f'\t{cat} = {{\n'
        for c in CAB:
            if c[1] != slot: continue
            s += f'\t\t{iid(c)} = {{\n\t\t\tpicture = {c[4]}\n\t\t\tallowed = {{ original_tag = KOR }}\n'
            if slot == 'HM': s += '\t\t\tallowed_to_remove = { head_minister_trigger = yes }\n'
            s += f'\t\t\tavailable = {{ }}\n\t\t\tvisible = {{ has_country_flag = TFRKPHN_ahn_cabinet_set }}\n\t\t\ttraits = {{\n\t\t\t\t{tid(c)}\n\t\t\t}}\n\t\t}}\n'
        s += '\t}\n'
    wr('common/ideas/TFRKPHN_ahn_cabinet_ideas.txt', s + '}\n')
    t = '# [안내] 안철수 정부 장관 특성. tools/ahn_y2.py 가 만든다.\nleader_traits = {\n'
    for c in CAB: t += f'\t# {c[3]}\n\t{tid(c)} = {{\n\t\trandom = no\n\t\t{c[6]}\n\t}}\n'
    wr('common/country_leader/TFRKPHN_ahn_traits_ministers.txt', t + '}\n')
    def add(c): return f'\t\tif = {{ limit = {{ NOT = {{ has_idea = {iid(c)} }} }} add_ideas = {iid(c)} }}\n'
    def rem(c): return f'\t\tif = {{ limit = {{ has_idea = {iid(c)} }} remove_ideas = {iid(c)} }}\n'
    by = lambda g, sl: [c for c in CAB if c[0] == g and c[1] == sl][0]
    e = '# [안내] 안철수 정부 내각 임명과 교체. tools/ahn_y2.py 가 만든다.\n'
    e += 'TFRKPHN_ahn_cabinet_appoint = {\n\tTFRKPHN_clear_all_ministers = yes\n\thidden_effect = {\n\t\tset_country_flag = TFRKPHN_ahn_cabinet_set\n'
    e += ''.join(add(c) for c in CAB if c[0] == 'base')
    e += '\t\tif = { limit = { NOT = { has_character = KOR_TFRKPHN_lee_tae_kyu_char } } recruit_character = KOR_TFRKPHN_lee_tae_kyu_char }\n'
    e += '\t\tif = { limit = { NOT = { has_character = KOR_TFRKPHN_kwon_eun_hee_char } } recruit_character = KOR_TFRKPHN_kwon_eun_hee_char }\n'
    e += '\t\tactivate_advisor = TFRKPHN_lee_tae_kyu_adv\n\t\tactivate_advisor = TFRKPHN_kwon_eun_hee_adv\n'
    e += '\t}\n}\n'
    e += 'TFRKPHN_ahn_cabinet_coal = {\n\thidden_effect = {\n' + rem(by('base', 'IM')) + rem(by('base', 'IntelM')) + add(by('coal', 'IM')) + add(by('coal', 'IntelM')) + '\t}\n}\n'
    e += 'TFRKPHN_ahn_cabinet_unity = {\n\thidden_effect = {\n' + rem(by('base', 'HM')) + rem(by('base', 'IntelM')) + add(by('unity', 'HM')) + add(by('unity', 'IntelM')) + '\t}\n}\n'
    # 정의당이 떠나면 정의당 몫 장관도 떠난다 (연합 계통 4년차)
    e += 'TFRKPHN_ahn_cabinet_jp_leave = {\n\thidden_effect = {\n' + rem(by('coal', 'IM')) + rem(by('coal', 'IntelM')) + add(by('base', 'IM')) + add(by('base', 'IntelM')) + '\t}\n}\n'
    e += 'TFRKPHN_ahn_cabinet_clear = {\n\thidden_effect = {\n' + ''.join(rem(c) for c in CAB) + '\t\tclr_country_flag = TFRKPHN_ahn_cabinet_set\n\t}\n}\n'
    wr('common/scripted_effects/TFRKPHN_ahn_cabinet_scripted_effects.txt', e)
    # 고문 둘과 후임 지도자 (권은희, 유승민)
    ch = '# [안내] 안철수 정부의 사람들 (고문 이태규 권은희, 후임 지도자 권은희 유승민). tools/ahn_y2.py 가 만든다.\ncharacters = {\n'
    for k, nm, role, trait, *_ in ADV:
        ch += f'\tKOR_TFRKPHN_{k}_char = {{\n\t\tname = KOR_TFRKPHN_{k}_char\n\t\tportraits = {{ civilian = {{ large = GFX_portrait_TFRKPHN_{k} small = GFX_idea_TFRKPHN_{k} }} }}\n'
        ch += f'\t\tadvisor = {{\n\t\t\tslot = political_advisor\n\t\t\tidea_token = TFRKPHN_{k}_adv\n\t\t\tdesc = KOR_TFRKPHN_{k}_char_desc\n\t\t\tallowed = {{ original_tag = KOR has_focus_tree = TFRKPHN_ahn_cheol_soo_tree }}\n\t\t\tcost = 0\n\t\t\ttraits = {{ {trait} }}\n\t\t\tai_will_do = {{ factor = 1 }}\n\t\t}}\n'
        if k == 'kwon_eun_hee':
            ch += '\t\tcountry_leader = {\n\t\t\tdesc = KOR_TFRKPHN_kwon_eun_hee_char_desc\n\t\t\tideology = classical_liberalism\n\t\t\ttraits = { }\n\t\t\texpire = "2065.1.1"\n\t\t\tid = -1\n\t\t}\n'
        ch += '\t}\n'
    ch += '\tKOR_TFRKPHN_yoo_seong_min_char = {\n\t\tname = KOR_TFRKPHN_yoo_seong_min_char\n\t\tportraits = { civilian = { large = GFX_portrait_TFRKPHN_yoo_seong_min } }\n'
    ch += '\t\tcountry_leader = {\n\t\t\tdesc = KOR_TFRKPHN_yoo_seong_min_char_desc\n\t\t\tideology = classical_liberalism\n\t\t\ttraits = { }\n\t\t\texpire = "2065.1.1"\n\t\t\tid = -1\n\t\t}\n\t}\n}\n'
    wr('common/characters/TFRKPHN_ahn_characters.txt', ch)
    g = '# [안내] 안철수 정부 장관 카드와 고문 초상. tools/ahn_y2.py 가 만든다.\nspriteTypes = {\n'
    for k in made: g += f'\tspriteType = {{ name = "GFX_idea_TFRKPHN_{k}" texturefile = "gfx/interface/ideas/TFRKPHN_{k}.png" }}\n'
    for k, *_ in ADV: g += f'\tspriteType = {{ name = "GFX_portrait_TFRKPHN_{k}" texturefile = "{K}{k}.png" }}\n'
    wr('interface/TFRKPHN_ahn_cabinet.gfx', g + '}\n')

def cab_loc():
    L = {}
    for c in CAB:
        L[iid(c)] = c[3]; L[tid(c)] = c[5]
        L[iid(c) + '_desc'] = f'출생: {c[7]}\n\n이력: 대한민국의 {ROLE[c[1]]}\n{c[8]}\n\n{c[9]}'
    for k, nm, role, trait, born, life, world in ADV:
        L[f'KOR_TFRKPHN_{k}_char'] = nm; L[f'TFRKPHN_{k}_adv'] = nm
        L[f'KOR_TFRKPHN_{k}_char_desc'] = f'출생: {born}\n\n이력: 안철수 정부의 {role}\n{life}\n\n{world}'
    L['KOR_TFRKPHN_yoo_seong_min_char'] = '유승민'
    L['KOR_TFRKPHN_yoo_seong_min_char_desc'] = '출생: 1958년 대한민국 대구\n\n이력: 대한민국의 대통령\n유승민은 한국개발연구원의 경제학자였습니다. 대구 동구 을에서 네 번 국회의원에 당선되었고 새누리당 원내대표를 지냈습니다. 2017년 바른정당 후보로 대통령 선거에 나섰습니다.\n\n안철수 정부의 통합내각 총리였던 그는 2029년 대통령 선거에서 이겼습니다. 제3지대가 낸 대통령이지만, 그를 뽑은 표의 절반은 보수의 표였습니다.'
    L['TFRKPHN_ahn_cabinet_tt'] = '§Y국민의당 내각§!이 들어섭니다. 총리 천정배, 외교 김근식, 경제 김성식, 내무 금태섭, 정보 박지원, 국방 김중로.\n비서실장 §Y이태규§!, 원내대표 §Y권은희§!가 정무 고문으로 들어옵니다.'
    L['TFRKPHN_ahn_cabinet_coal_tt'] = '§Y연합내각§!: 내무 금태섭, 정보 박지원 대신 정의당의 §Y이정미§!, §Y김종대§!가 입각합니다.'
    L['TFRKPHN_ahn_cabinet_unity_tt'] = '§Y통합내각§!: 총리 천정배, 정보 박지원 대신 국민의힘 온건파 §Y유승민§!, §Y하태경§!이 입각합니다.'
    return L

# ---------------------------------------------------------------- 사건
EV = {}
EV[7565] = ('연합 공천표', '''국민의당 사무처 조직국의 당직자 정은 2026년 지방선거 공천표를 엑셀이 아니라 회의실 벽에 붙였다. 열여섯 칸짜리 표였다. 칸마다 국민의당 후보와 정의당 후보의 이름이 나란히 적혀 있었고, 한 칸에는 한 사람만 남아야 했다.

연합 공천관리위원회는 사흘째 같은 자리에서 맴돌았다. 정의당 쪽 위원은 울산과 경남과 제주를 달라고 했다. 노동자가 많고 진보 정당이 의원을 내 본 땅이었다. 국민의당 쪽 위원은 대전과 세종을 내줄 수 없다고 했다. 과학수도를 내건 대통령의 얼굴이 걸린 곳이었다.

"시스템 공천으로 가요." 권은희 원내대표가 회의실에 들어오며 말했다. "여론조사 두 번, 당원 투표 한 번. 숫자가 높은 사람이 나가요. 우리 사람이 떨어져도요." 정의당 위원이 잠깐 말이 없다가 고개를 끄덕였다.

정은 그날 밤 여론조사 회사가 보낸 표를 칸마다 옮겨 적었다. 결과는 반반이었다. 국민의당이 여덟 곳, 정의당이 여섯 곳, 나머지 두 곳은 연합 밖의 무소속 인사를 함께 밀기로 했다. 떨어진 국민의당 예비후보 하나가 당대표실 앞에서 밤을 새우겠다고 했다. 정이 그에게 담요를 가져다주었다.

다음 날 아침 국회 소통관에서 연합 공천 명단이 발표되었다. 권은희가 열여섯 개 이름을 하나씩 읽었다. 정의당 원내대표가 옆에 서 있었다. 두 사람은 마지막 이름을 읽은 뒤 기자들 앞에서 처음으로 악수했다.''')
EV[7566] = ('온건파의 점심', '''비서실장실 행정관 한은 여의도 한 한식당의 작은 방을 이틀 전에 잡았다. 예약자 이름은 비서실장 본인이 아니라 한의 이름으로 했다. 문 앞에 기자가 서 있으면 안 되는 점심이었다.

열두 시 반에 국민의힘 원내대표가 들어왔다. 이태규 비서실장은 이미 와 있었다. 상에는 된장찌개와 생선구이가 놓였고, 두 사람 사이에는 열여섯 개 시도 이름이 적힌 종이가 한 장 놓였다.

"민주당하고 정면으로 붙는 자리는 단일 후보로 가요." 국민의힘 원내대표가 말했다. "부산, 대구, 경북, 경남은 우리 후보. 대전하고 세종, 충북은 그쪽." 이태규는 종이에 동그라미를 쳤다. "인천은 여론조사로 정하죠. 그리고 정의당 쪽 지역은 아무것도 약속 못 해요." 국민의힘 원내대표가 웃었다. "정의당은 원래 우리 몫이 아니잖아요."

점심이 끝나기 전에 종이 위의 동그라미는 아홉 개가 되었다. 한은 계산을 하고 나오며 휴대전화를 확인했다. 정의당 대변인의 서면 브리핑이 벌써 올라와 있었다. 연합의 이름으로 국민의힘 후보의 선거운동을 하지 않겠다는 내용이었다.

이태규는 사무실로 돌아와 종이 달력을 펼쳤다. 공천 마감일까지 열하루가 남아 있었다. 그는 정의당 지도부와의 면담 칸에 날짜를 또 하나 적었다. 지난달에 적은 날짜들 가운데 열린 것은 하나뿐이었다.''')
EV[7567] = ('5-5-2', '''교육부 학제개편추진단의 사무관 윤은 공청회 자료집 표지를 세 번 고쳤다. 첫 시안의 제목은 학제 개편이었고, 두 번째는 학제 혁신이었다. 세 번째로 남은 제목은 숫자 세 개였다. 5-5-2.

초등학교 5년, 중등학교 5년, 진로탐색학교 2년. 대통령이 2017년 대선에서 처음 내놓은 안이었다. 그때는 공약집 한 쪽에 실린 그림이었다. 지금 윤의 책상에는 그 그림을 실제로 옮기는 데 드는 돈이 적힌 표가 있었다. 교사 정원, 학교 건물, 입시 일정, 바뀌는 학년에 걸린 아이들의 수.

공청회는 세종시 정부청사 대강당에서 열렸다. 앞줄에는 교원단체 대표들이 앉았고, 뒷줄에는 학부모 단체가 들고 온 손팻말이 올라갔다. "우리 아이가 실험 대상입니까." 사회자가 순서를 넘길 때마다 객석에서 고성이 나왔다.

대통령은 공청회에 나오지 않았다. 그날 저녁 대변인이 춘추관에서 대통령의 말을 전했다. 지금의 6-3-3 학제는 1951년에 만든 것이고, 아이들이 사는 세상은 그때와 다르다는 말이었다. 기자 하나가 일정을 물었다. 대변인은 공론화를 거치겠다고만 답했다.

밤 열 시, 윤은 추진단 사무실에서 두 가지 문서를 나란히 열어 두었다. 하나는 공론화위원회 구성안이었고, 다른 하나는 2028학년도부터 시범학교를 여는 시행령 개정안이었다. 위에서 어느 쪽을 고를지는 내일 국무회의에서 정해질 것이었다.''')
EV[7568] = ('줄어드는 권한', '''법제처 헌법개정지원팀의 서기관 오는 개헌안 조문표의 왼쪽 칸에 현행 헌법을, 오른쪽 칸에 정부안을 적었다. 오른쪽 칸이 왼쪽보다 짧은 조문이 많았다. 대통령의 권한이 빠진 자리였다.

대통령이 국무총리를 지명할 때 국회의 추천을 받는다. 감사원은 대통령 밑에서 국회 쪽으로 옮긴다. 대통령의 특별사면은 사면심사위원회의 의결이 없으면 할 수 없다. 오는 이 세 줄을 쓰면서 이런 개헌안을 대통령 쪽에서 낸 적이 있었던가 생각했다. 떠오르는 예가 없었다.

차관회의는 조용히 지나갔다. 국무회의에서는 대통령이 모두발언을 길게 했다. 카메라가 돌아가는 동안 대통령은 백신 이야기를 꺼냈다. 바이러스를 고치는 프로그램이 컴퓨터 전체의 권한을 쥐고 있으면 그 프로그램이 다음 바이러스가 된다는 이야기였다. 카메라가 나가고 비공개 회의로 넘어가자 천정배 총리가 가장 먼저 조문을 짚었다. 국회 추천 총리제가 들어가면 자기 같은 총리는 다시 나오기 어렵다고 웃으며 말했다.

권은희 원내대표는 그날 오후 국회 소통관에서 기자들 앞에 섰다. 개헌안이 국회를 통과하려면 재적 의원 3분의 2가 필요했다. 연합만으로는 턱없이 모자랐다. "법안마다 다수를 만들어 왔어요. 개헌도 마찬가지예요." 권은희가 말했다.

오는 퇴근하기 전에 조문표의 오른쪽 칸 맨 아래에 부칙 한 줄을 더 적었다. 이 헌법은 공포한 뒤 처음 치르는 대통령 선거부터 적용한다. 지금 대통령에게는 해당되지 않는다는 뜻이었다.''')
EV[7569] = ('노동 유연화', '''고용노동부 노동시장정책과 과장 신은 유승민 총리가 주재하는 회의에 처음 들어갔다. 회의실 탁자에는 근로시간 유연화와 해고 요건 완화를 묶은 법안 요약본이 놓여 있었다. 통합내각에 들어오면서 국민의힘 온건파가 내건 조건이었다.

유승민 총리는 표지부터 고치라고 했다. "유연화라고 쓰면 해고 얘기로만 읽혀요. 안전망을 앞에 두세요. 실업급여 기간 늘리는 조항을 첫 장으로." 신은 펜을 들었다가 내려놓았다. 기획재정부에서 온 사무관이 그 조항에 드는 돈을 말했다. 회의실이 잠깐 조용해졌다.

같은 시각 국회 본청 앞 계단에는 정의당 의원들이 천막을 쳤다. 피켓에는 통합내각은 노동 배신 내각이라고 적혀 있었다. 정의당 원내대표가 천막 앞에서 모두발언을 했고, 카메라가 빠진 뒤에는 의원들이 천막 안에서 연합 탈퇴 시점을 두고 언성을 높였다는 말이 나돌았다.

저녁에 이태규 비서실장이 신의 사무실에 전화를 걸었다. 법안을 국회에 넘기는 날짜를 한 주 늦출 수 있느냐는 물음이었다. 신은 총리실에서 정한 날짜라고 답했다. 이태규는 한참 말이 없다가, 그 한 주 동안 정의당과 한 번 더 만나 보겠다고 했다.

밤 열한 시, 신은 고친 요약본을 총리실에 보냈다. 첫 장에는 안전망이라는 말이 크게 적혀 있었다. 둘째 장부터는 처음 그대로였다.''')
EV[7570] = ('악수', '''비서실장실 행정관 한은 합의문 초안을 열두 번째로 출력했다. 제목은 그대로였다. 제3지대 연합의 발전적 해소에 관한 합의. 본문은 한 장 반이었다. 이태규 비서실장이 두 주 동안 정의당 사무총장과 마주 앉아 다듬은 글이었다.

2028년 총선을 넉 달 앞두고 있었다. 연합은 극우만은 안 된다는 한 가지 약속으로 시작했다. 그 약속을 지킨 지 사 년이었다. 총선은 각자의 이름으로 치르기로 했다. 서로의 후보를 비방하지 않는다. 개헌안 표결에는 함께한다. 선거가 끝나면 다시 만난다. 합의문의 조항은 넷뿐이었다.

권은희 원내대표가 낭독을 맡았다. 국회 소통관 기자회견장에는 의자가 모자랐다. 권은희는 첫 줄을 읽기 전에 한 번 숨을 골랐다. "이 합의는 실패의 기록이 아닙니다. 서로 다른 두 당이 사 년 동안 한 정부를 했다는 기록입니다." 정의당 대표가 옆에 서 있었다.

낭독이 끝나자 사진 기자들이 두 사람에게 손을 잡아 달라고 했다. 두 사람은 잠깐 서로를 보다가 악수했다. 플래시가 여러 번 터졌다. 정의당 쪽 장관 둘은 그날 오후 사표를 냈다. 사표에는 같은 날짜가 적혀 있었다.

한은 합의문 원본을 비서실 금고에 넣으며 보관 목록에 한 줄을 적었다. 그 아래 칸은 비어 있었다. 넉 달 뒤에 무엇이 그 칸에 들어갈지는 아무도 몰랐다.''')
EV[7571] = ('먼저 떠난 자리', '''대통령실 정무비서관실 행정관 백은 국회 정론관 생중계 화면을 켜 두고 보도자료 초안을 쓰고 있었다. 화면 속 연단에 정의당 원내대표가 섰다. 백은 그 얼굴이 오늘 무엇을 말할지 이미 알았다. 어젯밤 의원총회가 새벽 두 시에 끝났다는 연락을 받았기 때문이다.

"정의당은 오늘부로 제3지대 연합에서 탈퇴합니다." 원내대표가 첫 문장을 읽었다. 통합내각이 들어선 뒤로 정의당은 노동 법안과 정보원장 인사를 두고 세 번 경고했다. 세 번 모두 대통령실은 다음 주를 약속했다. 탈퇴문에는 그 세 번의 날짜가 그대로 적혀 있었다.

이태규 비서실장의 종이 달력에는 이번 주 금요일에 정의당 대표와의 면담이 잡혀 있었다. 면담은 열리지 않을 것이었다. 백은 달력 사본에서 그 칸에 줄을 그었다.

오후 국무회의 모두발언에서 대통령은 정의당의 결정을 존중한다고 말했다. 카메라가 빠진 뒤에는 유승민 총리가 노동 법안을 서두르자고 했고, 김성식 장관은 국회 의석표를 다시 셌다. 연합이 떠난 자리를 국민의힘 온건파가 채운다면 정부는 더 이상 제3지대가 아니었다. 누구도 그 말을 소리 내어 하지는 않았다.

백은 보도자료의 마지막 줄을 고쳤다. 정부는 앞으로도 모든 정당과 법안마다 협력하겠습니다. 쓰고 나서 보니 연합이라는 낱말이 문서 어디에도 남아 있지 않았다.''')
EV[7572] = ('출구조사', '''국민의당 중앙당사 4층 상황실에는 텔레비전이 세 대 걸려 있었다. 조직국 당직자 정은 오후 다섯 시 오십 분부터 리모컨을 손에 쥐고 있었다. 2028년 국회의원 선거의 투표는 여섯 시에 끝났다. 방송 세 곳이 같은 시각에 출구조사를 내보낼 것이었다.

여섯 시 정각, 화면에 막대그래프가 올라왔다. 거대 양당의 막대가 둘 다 과반선 아래에서 멈췄다. 국민의당의 막대는 지난 총선의 두 배를 넘었다. 상황실에서 누군가 의자를 뒤로 밀며 일어났다. 정은 리모컨을 내려놓지 못했다. 출구조사는 출구조사일 뿐이었다.

권은희 원내대표는 상황실 맨 앞줄에서 휴대전화로 지역구 숫자를 하나씩 확인했다. 이태규 비서실장은 대통령실에 있어야 했지만 밤 아홉 시에 당사에 나타났다. 그는 화이트보드 앞에 서서 접전 지역 이름 옆에 숫자를 적어 나갔다.

자정이 넘어 개표율이 팔십 퍼센트를 지났다. 접전 지역의 숫자가 하나씩 굳었다. 어느 당도 혼자서는 과반을 넘지 못했고, 국민의당이 없으면 어떤 법안도 본회의를 통과할 수 없는 국회가 되었다. 방송사 자막이 처음으로 캐스팅보트라는 낱말을 썼다.

새벽 두 시, 정은 상황실 벽에 붙어 있던 열여섯 칸짜리 지방선거 공천표를 떼어 냈다. 그 자리에 이백오십사 칸짜리 지역구 표를 붙였다. 빈칸이 훨씬 적었다.''')
EV[7577] = ('출구조사', '''국민의당 중앙당사 4층 상황실에는 텔레비전이 세 대 걸려 있었다. 조직국 당직자 정은 오후 다섯 시 오십 분부터 리모컨을 손에 쥐고 있었다. 2028년 국회의원 선거의 투표는 여섯 시에 끝났다. 방송 세 곳이 같은 시각에 출구조사를 내보낼 것이었다.

여섯 시 정각, 화면에 막대그래프가 올라왔다. 한쪽 거대 정당의 막대가 과반선을 넘었다. 다른 쪽도 그 바로 아래까지 올라왔다. 국민의당의 막대는 화면 오른쪽 끝에서 짧게 멈췄다. 상황실이 조용해졌다. 누군가 텔레비전 소리를 줄였다.

권은희 원내대표는 맨 앞줄에서 휴대전화로 지역구 숫자를 하나씩 확인했다. 표정은 바뀌지 않았다. 이태규 비서실장은 대통령실에 남았다. 밤 아홉 시에 그가 보낸 문자는 한 줄이었다. 접전 지역 숫자만 보내 주세요.

자정이 넘어 개표율이 팔십 퍼센트를 지났다. 접전 지역이 하나씩 거대 양당 쪽으로 넘어갔다. 방송사 해설자는 제3지대 실험이 사실상 끝났다고 말했다. 정은 그 말이 나오자 텔레비전을 껐다. 나머지 두 대는 끄지 못했다.

새벽 두 시, 정은 상황실 벽의 지역구 표를 떼어 접었다. 접힌 표는 생각보다 얇았다. 그는 그것을 사무처 서류함 맨 아래 칸에 넣고 서류함 이름표에 2028이라고 적었다.''')
EV[7576] = ('패치 노트 최종판', '''대통령실 디지털 행정관 남은 국정 백신 센터의 로그를 다시 처음부터 출력했다. 1.0을 찍던 날에는 스무 장이 걸리지 않았다. 이번에는 프린터가 두 번 멈췄다. 사 년 동안 쌓인 줄이었다.

맨 앞장에는 국정 백신 센터를 시작했다는 기록이 있었다. 그 뒤로 긴급 패치, 회귀 오류, 연합 회의, 공천, 개헌안, 총선이 이어졌다. 남은 그 가운데 고쳐진 줄에는 파란 형광펜을, 고쳐지지 않은 줄에는 노란 형광펜을 그었다. 노란 줄이 생각보다 많았다.

후임 대통령 선거가 석 달 남아 있었다. 인수인계 지침에 따라 각 부처는 넘겨줄 문서의 목록을 만들고 있었다. 국정 백신 센터를 다음 정부에 넘길지는 정해지지 않았다. 지침 어디에도 그런 프로그램을 다루는 조항은 없었다.

오후에 대통령이 행정관실에 들렀다. 이번에는 출력물을 넘겨 보지 않았다. 맨 마지막 장만 펼쳐 손으로 적힌 숫자들을 보았다. 국군 위험도 [?TFRKPHN_ahn_v1|0], 인재 위험도 [?TFRKPHN_ahn_v2|0], 정치 위험도 [?TFRKPHN_ahn_v3|0], 연합 유지도 [?TFRKPHN_ahn_net|0].

"백신은 끝나는 게 아니에요. 다음 사람이 버전을 올리는 거예요." 대통령은 그렇게 말하고 볼펜을 집었다. 표지의 1.0 옆에 줄을 긋고, 그 아래에 최종판이라고 적었다. 그리고 그 옆에 작은 글씨로 물음표를 하나 붙였다.''')
# 결말 (합니다체)
EV[7573] = ('제3의 길', '''2029년 대통령 선거에서 권은희가 당선되었습니다. 국민의당 후보로 나선 그는 거대 양당 후보를 모두 제쳤습니다. 이태규가 선거대책위원장을 맡았고, 당선 다음 날 비서실장에 다시 임명되었습니다.

안철수 정부의 연합은 극우만은 안 된다는 약속 하나로 시작한 임시 타협이었습니다. 그 연합은 2028년 총선을 앞두고 악수로 끝났습니다. 그러나 연합이 끝난 자리에 거대 양당이 돌아오지는 않았습니다. 법안마다 다수를 새로 만드는 방식이 국회의 습관이 되었습니다.

정의당은 국회에 남았고, 새 정부와 법안마다 손을 잡거나 놓았습니다. 권은희 대통령은 첫 국무회의 모두발언에서 그것을 실패가 아니라 정치라고 불렀습니다.

국정 백신 센터의 로그 맨 아래에는 새 줄이 하나 찍혔습니다. 관리자가 바뀌었습니다.''')
EV[7574] = ('또 하나의 여당', '''2029년 대통령 선거에서 유승민이 당선되었습니다. 통합내각의 총리였던 그는 국민의당과 국민의힘 온건파가 함께 민 단일 후보로 나섰습니다. 제3지대가 낸 대통령이었지만, 그를 뽑은 표의 절반은 보수의 표였습니다.

정의당은 이미 연합을 떠났습니다. 통합내각은 국회 과반을 얻는 대신 제3지대라는 이름을 내주었습니다. 노동 법안은 통과되었고, 개헌안은 국회에 오르지 못했습니다.

여의도에서는 새 대통령을 두고 또 하나의 여당이라는 말이 돌았습니다. 거대 양당 가운데 한쪽이 이름만 바꾸어 돌아왔다는 뜻이었습니다. 국민의당 사람들은 그 말에 반박하지 않았습니다. 반박할 시간이 없을 만큼 국정은 순조로웠습니다.

국정 백신 센터는 다음 정부로 넘어가지 않았습니다. 새 대통령실은 그 프로그램의 이름을 지우고 같은 화면을 다른 이름으로 다시 열었습니다.''')
EV[7575] = ('원점', '''2028년 총선에서 거대 양당이 과반을 되찾았습니다. 이듬해 대통령 선거에서는 더불어민주당 정청래가 당선되었습니다. 국민의힘은 탄핵과 분열의 시간을 끝내고 다시 보수의 본진으로 돌아갔습니다.

제3지대 연합은 극우만은 안 된다는 임시 타협으로 시작했습니다. 극우는 막았습니다. 그러나 그 자리를 새 정치가 채우지는 못했습니다. 연합에 표를 주었던 유권자들은 다시 둘 가운데 하나를 골랐습니다.

안철수 대통령은 퇴임하는 날 청와대를 나서며 기자들에게 짧게 말했습니다. 실패한 버전도 기록으로 남겨야 다음 버전이 나온다는 말이었습니다. 그 말은 그날 저녁 뉴스의 마지막 꼭지로 나갔습니다.

국정 백신 센터의 로그 맨 아래에는 마지막 줄이 찍혔습니다. 프로그램을 종료했습니다.''')
OPT = {7565: '공천표의 열여섯 칸이 다 찼다.', 7566: '동그라미 아홉 개.', 7568: '부칙 한 줄을 더 적는다.', 7569: '안전망을 첫 장으로.', 7570: '악수.', 7571: '연합이라는 낱말이 없다.', 7572: '빈칸이 적다.', 7577: '서류함 맨 아래 칸.', 7573: '관리자가 바뀌었습니다.', 7574: '다른 이름으로 다시 연다.', 7575: '프로그램을 종료했습니다.'}

def events():
    P = 'GFX_TFRKPHN_ph_7030'
    def ev(eid, opts, hidden=False):
        s = f'country_event = {{\n\tid = tfrkphn.{eid}\n'
        if hidden: return s + '\thidden = yes\n\tis_triggered_only = yes\n' + opts + '}'
        s += f'\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {P}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        return s + opts + '}'
    sec = lambda body: f'if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_sec_open }} {body} TFRKPHN_ahn_sec_refresh = yes }}'
    E = ['add_namespace = tfrkphn', '# [안내] 안철수 루트 2~5년차와 결말 (7564~7577). tools/ahn_y2.py 가 만든다.']
    E.append(ev(7564, f'''	immediate = {{
		add_to_variable = {{ {V}year = 1 }}
		if = {{ limit = {{ check_variable = {{ {V}year < 5 }} }} country_event = {{ id = tfrkphn.7564 days = 365 }} }}
	}}
''', hidden=True))
    E.append(ev(7565, f'''	option = {{
		name = tfrkphn.7565.a
		add_political_power = 40
		custom_effect_tooltip = tfrkphn.7565.a_tt
		hidden_effect = {{ {sec(f"add_to_variable = {{ {V}net = 8 }} add_to_variable = {{ {V}v3 = -4 }}")} }}
	}}
'''))
    E.append(ev(7566, f'''	option = {{
		name = tfrkphn.7566.a
		add_stability = 0.03
		custom_effect_tooltip = tfrkphn.7566.a_tt
		hidden_effect = {{ {sec(f"add_to_variable = {{ {V}net = -8 }} add_to_variable = {{ {V}v3 = -6 }}")} }}
	}}
'''))
    E.append(ev(7567, f'''	option = {{
		name = tfrkphn.7567.a
		custom_effect_tooltip = tfrkphn.7567.a_tt
		hidden_effect = {{ set_country_flag = TFRKPHN_ahn_552_slow {sec(f"add_to_variable = {{ {V}v2 = -5 }}")} }}
		ai_will_do = {{ factor = 2 }}
	}}
	option = {{
		name = tfrkphn.7567.b
		add_stability = -0.03
		add_research_slot = 1
		custom_effect_tooltip = tfrkphn.7567.b_tt
		hidden_effect = {{ set_country_flag = TFRKPHN_ahn_552_fast {sec(f"add_to_variable = {{ {V}v2 = -12 }} add_to_variable = {{ {V}v3 = 4 }}")} }}
	}}
'''))
    E.append(ev(7568, f'''	option = {{
		name = tfrkphn.7568.a
		add_political_power = -30
		add_stability = 0.04
		custom_effect_tooltip = tfrkphn.7568.a_tt
		hidden_effect = {{ set_country_flag = TFRKPHN_ahn_amend_bill {sec(f"add_to_variable = {{ {V}v3 = -10 }} add_to_variable = {{ {V}net = 5 }}")} }}
	}}
'''))
    E.append(ev(7569, f'''	option = {{
		name = tfrkphn.7569.a
		add_political_power = 30
		custom_effect_tooltip = tfrkphn.7569.a_tt
		hidden_effect = {{ set_country_flag = TFRKPHN_ahn_labor_bill {sec(f"add_to_variable = {{ {V}net = -15 }} add_to_variable = {{ {V}v2 = -5 }}")} }}
	}}
'''))
    E.append(ev(7570, f'''	option = {{
		name = tfrkphn.7570.a
		add_stability = 0.03
		custom_effect_tooltip = tfrkphn.7570.a_tt
		TFRKPHN_ahn_cabinet_jp_leave = yes
		hidden_effect = {{ set_country_flag = TFRKPHN_ahn_coal_ended {sec(f"set_variable = {{ {V}net = 50 }}")} }}
	}}
'''))
    E.append(ev(7571, f'''	option = {{
		name = tfrkphn.7571.a
		add_stability = -0.05
		custom_effect_tooltip = tfrkphn.7571.a_tt
		hidden_effect = {{ set_country_flag = TFRKPHN_ahn_jp_left {sec(f"set_variable = {{ {V}net = 0 }} add_to_variable = {{ {V}v3 = 5 }}")} }}
	}}
'''))
    for eid in (7572, 7577):
        E.append(ev(eid, f'''	option = {{
		name = tfrkphn.{eid}.a
		custom_effect_tooltip = tfrkphn.{eid}.a_tt
	}}
'''))
    E.append(ev(7576, f'''	option = {{
		name = tfrkphn.7576.a
		custom_effect_tooltip = tfrkphn.7576.a_tt
		hidden_effect = {{
			if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_ge28_win has_country_flag = TFRKPHN_ahn_line_coal }} country_event = {{ id = tfrkphn.7573 days = 30 }} }}
			else_if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_ge28_win }} country_event = {{ id = tfrkphn.7574 days = 30 }} }}
			else = {{ country_event = {{ id = tfrkphn.7575 days = 30 }} }}
		}}
	}}
'''))
    E.append(ev(7573, '''	option = {
		name = tfrkphn.7573.a
		hidden_effect = { set_country_flag = TFRKPHN_ahn_end_third }
		if = { limit = { NOT = { has_character = KOR_TFRKPHN_kwon_eun_hee_char } } recruit_character = KOR_TFRKPHN_kwon_eun_hee_char }
		KOR_TFRKPHN_kwon_eun_hee_char = { promote_character = classical_liberalism }
		add_stability = 0.10
		add_political_power = 100
	}
'''))
    E.append(ev(7574, '''	option = {
		name = tfrkphn.7574.a
		hidden_effect = { set_country_flag = TFRKPHN_ahn_end_party }
		if = { limit = { NOT = { has_character = KOR_TFRKPHN_yoo_seong_min_char } } recruit_character = KOR_TFRKPHN_yoo_seong_min_char }
		KOR_TFRKPHN_yoo_seong_min_char = { promote_character = classical_liberalism }
		add_stability = 0.05
		add_political_power = 50
	}
'''))
    E.append(ev(7575, '''	option = {
		name = tfrkphn.7575.a
		hidden_effect = { set_country_flag = TFRKPHN_ahn_end_reset }
		TFRKPHN_ahn_cabinet_clear = yes
		set_politics = { ruling_party = social_liberal elections_allowed = yes last_election = "[CURRENT_DATE]" election_frequency = 60 }
		if = { limit = { NOT = { has_character = KOR_jeong_chung_rae_char } } recruit_character = KOR_jeong_chung_rae_char }
		KOR_jeong_chung_rae_char = {
			add_country_leader_role = {
				country_leader = { desc = KOR_jeong_chung_rae_char_desc traits = { } ideology = korean_social_liberal }
				promote_leader = yes
			}
		}
	}
'''))
    wr('events/TFRKPHN_ahn_y2_events.txt', '\n'.join(E) + '\n')

# ---------------------------------------------------------------- 중점
def fz(id_, x, y, pre, avail, reward, mutex=None, icon='GFX_goal_generic_political_pressure', cost=5):
    s = f'\tfocus = {{\t{MARK}\n\t\tid = TFRKPHN_ahn_cheol_soo_{id_}\t{MARK}\n\t\ticon = {icon}\t{MARK}\n\t\tx = {x}\t{MARK}\n\t\ty = {y}\t{MARK}\n\t\tcost = {cost}\t{MARK}\n'
    for p in pre: s += f'\t\tprerequisite = {{ {p} }}\t{MARK}\n'
    if mutex: s += f'\t\tmutually_exclusive = {{ focus = TFRKPHN_ahn_cheol_soo_{mutex} }}\t{MARK}\n'
    s += f'\t\tavailable = {{ {avail} }}\t{MARK}\n\t\tai_will_do = {{ factor = 1 }}\t{MARK}\n\t\tcompletion_reward = {{\t{MARK}\n'
    for line in reward.strip('\n').split('\n'): s += f'\t\t\t{line}\t{MARK}\n'
    return s + f'\t\t}}\t{MARK}\n\t}}\t{MARK}\n'
F = 'focus = TFRKPHN_ahn_cheol_soo_'
yr = lambda n: f'check_variable = {{ {V}year > {n - 0.5} }}'
COAL = 'has_country_flag = TFRKPHN_ahn_line_coal'; UNITY = 'has_country_flag = TFRKPHN_ahn_line_unity'
ELECT = f'''custom_effect_tooltip = TFRKPHN_ahn_f1_tt
hidden_effect = {{
	set_temp_variable = {{ ahn_s = {V}v1 }}
	add_to_temp_variable = {{ ahn_s = {V}v2 }}
	add_to_temp_variable = {{ ahn_s = {V}v3 }}
	divide_temp_variable = {{ ahn_s = 3 }}
	multiply_temp_variable = {{ ahn_s = -1 }}
	add_to_temp_variable = {{ ahn_s = 100 }}
	if = {{ limit = {{ has_stability > 0.6 }} add_to_temp_variable = {{ ahn_s = 15 }} }}
	else_if = {{ limit = {{ has_stability > 0.45 }} add_to_temp_variable = {{ ahn_s = 8 }} }}
	if = {{ limit = {{ {COAL} }} set_temp_variable = {{ ahn_n = {V}net }} divide_temp_variable = {{ ahn_n = 4 }} add_to_temp_variable = {{ ahn_s = ahn_n }} }}
	if = {{ limit = {{ {UNITY} }} add_to_temp_variable = {{ ahn_s = 12 }} }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_amend_bill }} add_to_temp_variable = {{ ahn_s = 5 }} }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_g5 }} add_to_temp_variable = {{ ahn_s = 5 }} }}
	set_variable = {{ {V}ge28 = ahn_s }}
	if = {{ limit = {{ check_variable = {{ ahn_s > 74.5 }} }} set_country_flag = TFRKPHN_ahn_ge28_win country_event = {{ id = tfrkphn.7572 days = 1 }} }}
	else = {{ country_event = {{ id = tfrkphn.7577 days = 1 }} }}
}}'''
FOCUS = (
    fz('c2', 0, 2, [F + 'y1a'], f'{COAL} {yr(2)}', 'add_political_power = 25\ncountry_event = { id = tfrkphn.7565 days = 1 }') +
    fz('c3', 0, 3, [F + 'c2'], f'{COAL} {yr(3)}', 'country_event = { id = tfrkphn.7568 days = 1 }', icon='GFX_goal_generic_political_reform') +
    fz('c4', 0, 4, [F + 'c3'], f'{COAL} {yr(4)}', 'custom_effect_tooltip = TFRKPHN_ahn_c4_tt\nhidden_effect = { if = { limit = { NOT = { has_country_flag = TFRKPHN_ahn_coal_ended } } country_event = { id = tfrkphn.7570 days = 1 } } }', icon='GFX_goal_generic_handshake') +
    fz('u2', 8, 2, [F + 'y1b'], f'{UNITY} {yr(2)}', 'add_political_power = 25\ncountry_event = { id = tfrkphn.7566 days = 1 }') +
    fz('u3', 8, 3, [F + 'u2'], f'{UNITY} {yr(3)}', 'add_offsite_building = { type = industrial_complex level = 1 }\ncountry_event = { id = tfrkphn.7569 days = 1 }', icon='GFX_goal_generic_production') +
    fz('u4', 8, 4, [F + 'u3'], f'{UNITY} {yr(4)}', 'custom_effect_tooltip = TFRKPHN_ahn_u4_tt\nhidden_effect = { if = { limit = { NOT = { has_country_flag = TFRKPHN_ahn_jp_left } } country_event = { id = tfrkphn.7571 days = 1 } } }', icon='GFX_goal_generic_scales') +
    fz('e1', 2, 5, [F + 't08'], yr(2), 'country_event = { id = tfrkphn.7567 days = 1 }', icon='GFX_goal_generic_scientific_exchange') +
    fz('e2', 6, 5, [F + 't08'], '', 'add_political_power = 25\nTFRKPHN_pdto_sure = yes\t# PDTO 확정 가입 (gaw_sure.py, t08 에서 옮김)', icon='GFX_goal_generic_major_alliance') +
    fz('f1', 4, 6, [F + 'c4 ' + F + 'u4', F + 'e1'], yr(4), ELECT, icon='GFX_goal_generic_national_unity') +
    fz('f2', 4, 7, [F + 'f1'], yr(5), 'country_event = { id = tfrkphn.7576 days = 1 }', icon='GFX_goal_support_democracy')
)

def focus_patch():
    p = 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
    s = open(R + p, encoding='utf-8').read()
    s = '\n'.join(l for l in s.split('\n') if MARK not in l)
    # t08 의 임시 PDTO 가입을 뺀다 (e2 로 옮김)
    s = s.replace('\t\t\tTFRKPHN_pdto_sure = yes\t# PDTO 확정 가입 (gaw_sure.py 자리: 임시)\n', '')
    # b01_01: 내각, 해마다 세는 사건
    a = '\t\t\tadd_political_power = 50\n\t\t\tadd_stability = 0.03\n'
    assert s.count(a) == 1
    s = s.replace(a, a + f'\t\t\tcustom_effect_tooltip = TFRKPHN_ahn_cabinet_tt\t{MARK}\n\t\t\tTFRKPHN_ahn_cabinet_appoint = yes\t{MARK}\n'
                  f'\t\t\thidden_effect = {{ set_variable = {{ {V}year = 1 }} country_event = {{ id = tfrkphn.7564 days = 365 }} }}\t{MARK}\n')
    s = s.rstrip(); assert s.endswith('}')
    s = s[:-1].rstrip('\n') + '\n' + FOCUS + '}\n'
    open(R + p, 'w', encoding='utf-8', newline='\n').write(s)

ON = f'''# [안내] 안철수 루트: 통합 계통에서 연합 유지도가 0이 되면 정의당이 먼저 떠난다. tools/ahn_y2.py 가 만든다.
on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ has_focus_tree = TFRKPHN_ahn_cheol_soo_tree {UNITY} has_country_flag = TFRKPHN_ahn_sec_open check_variable = {{ {V}net < 0.5 }} NOT = {{ has_country_flag = TFRKPHN_ahn_jp_left }} }}
				country_event = {{ id = tfrkphn.7571 days = 1 }}
				set_country_flag = TFRKPHN_ahn_jp_left
			}}
		}}
	}}
}}
'''

def loc():
    L = cab_loc()
    for eid, (t, d) in EV.items(): L[f'tfrkphn.{eid}.t'] = t; L[f'tfrkphn.{eid}.d'] = d
    for eid, o in OPT.items(): L[f'tfrkphn.{eid}.a'] = o
    L['tfrkphn.7567.a'] = '공론화위원회를 먼저 꾸린다.'
    L['tfrkphn.7567.b'] = '2028학년도 시범학교 시행령을 올린다.'
    L['tfrkphn.7576.a'] = '표지에 최종판이라고 적는다.'
    L['tfrkphn.7565.a_tt'] = '§Y국정 백신 센터§!: 연합 유지도 §G+8§!, 정치 위험도 §G-4§!'
    L['tfrkphn.7566.a_tt'] = '§Y국정 백신 센터§!: 정치 위험도 §G-6§!, 연합 유지도 §R-8§!'
    L['tfrkphn.7567.a_tt'] = '§Y국정 백신 센터§!: 인재 위험도 §G-5§!'
    L['tfrkphn.7567.b_tt'] = '§Y국정 백신 센터§!: 인재 위험도 §G-12§!, 정치 위험도 §R+4§!'
    L['tfrkphn.7568.a_tt'] = '§Y권력 축소형 개헌안§!을 국회에 냅니다 (2028 총선에서 도움).\n§Y국정 백신 센터§!: 정치 위험도 §G-10§!, 연합 유지도 §G+5§!'
    L['tfrkphn.7569.a_tt'] = '§Y국정 백신 센터§!: 인재 위험도 §G-5§!, 연합 유지도 §R-15§!'
    L['tfrkphn.7570.a_tt'] = '§Y제3지대 연합§!이 합의로 풀립니다. 정의당 몫 장관 둘(이정미, 김종대)이 물러나고 금태섭, 박지원이 돌아옵니다.\n연합 유지도는 §Y50§!에서 멈춥니다.'
    L['tfrkphn.7571.a_tt'] = '§R정의당이 연합을 떠났습니다.§!\n§Y국정 백신 센터§!: 연합 유지도 §R0§!, 정치 위험도 §R+5§!'
    L['tfrkphn.7572.a_tt'] = '§G2028년 총선: 거대 양당 모두 과반을 넘지 못했습니다.§! (점수 [?TFRKPHN_ahn_ge28|0], 75 이상이면 승리)'
    L['tfrkphn.7577.a_tt'] = '§R2028년 총선: 거대 양당이 과반을 되찾았습니다.§! (점수 [?TFRKPHN_ahn_ge28|0], 75 이상이면 승리)'
    L['tfrkphn.7576.a_tt'] = '한 달 뒤 §Y2029년 대통령 선거§! 결과가 나옵니다.\n2028 총선 승리 + 연합 계통: §G제3의 길§! / 승리 + 통합 계통: §Y또 하나의 여당§! / 패배: §R원점§!'
    L['TFRKPHN_ahn_c4_tt'] = '연합이 아직 이어지고 있다면 §Y합의로 풀립니다§!. 이미 깨졌다면 아무 일도 없습니다.'
    L['TFRKPHN_ahn_u4_tt'] = '아직 남아 있다면 §R정의당이 연합을 떠납니다§!.'
    L['TFRKPHN_ahn_f1_tt'] = '§Y2028년 총선§!을 치릅니다. 점수 75 이상이면 승리합니다.\n점수 = 100 - 위험도 셋의 평균 + 안정도(60% 넘으면 +15, 45% 넘으면 +8)\n연합 계통: 연합 유지도의 4분의 1 / 통합 계통: +12 / 개헌안 +5 / 초격차 다섯 칸 +5'
    F2 = {
        'c2': ('연합 공천', '2026년 지방선거를 연합의 이름으로 치릅니다. 열여섯 자리를 국민의당과 정의당이 나눕니다.'),
        'c3': ('권력 축소형 개헌안', '대통령이 스스로 권한을 줄이는 개헌안을 냅니다. 국회 추천 총리, 감사원 이관, 사면 제한.'),
        'c4': ('악수', '총선을 앞두고 연합을 합의로 풉니다. 각자의 이름으로 선거를 치르되 서로를 비방하지 않습니다.'),
        'u2': ('온건파와의 단일화', '민주당과 정면으로 붙는 자리에서는 국민의힘 온건파와 단일 후보를 냅니다.'),
        'u3': ('노동 유연화', '통합내각의 약속대로 노동 시장 개혁 법안을 냅니다. 안전망을 앞에 둡니다.'),
        'u4': ('먼저 떠난 자리', '정의당이 연합을 떠난 뒤의 정부입니다. 국회 과반은 남았고, 제3지대라는 이름은 흐려졌습니다.'),
        'e1': ('5-5-2', '초등 5년, 중등 5년, 진로탐색 2년. 2017년 공약의 학제 개편을 꺼냅니다.'),
        'e2': ('동맹 서명', '대아 전쟁의 한가운데에서 PDTO 가입 문서에 서명합니다.'),
        'f1': ('2028 총선', '임기 넷째 해의 국회의원 선거입니다. 지난 사 년의 패치가 성적표가 됩니다.'),
        'f2': ('패치 노트 최종판', '임기 마지막 해, 다음 정부에 넘길 것을 정리합니다. 한 달 뒤 후임 대통령이 정해집니다.'),
    }
    for k, (t, d) in F2.items(): L[f'TFRKPHN_ahn_cheol_soo_{k}'] = t; L[f'TFRKPHN_ahn_cheol_soo_{k}_desc'] = d
    out = ['l_korean:', ' # [안내] 안철수 루트 내각과 2~5년차, 결말. tools/ahn_y2.py 가 만든다.']
    for k, v in L.items():
        out.append(f' {k}:0 "{v.replace(chr(34), chr(92) + chr(34)).replace(chr(10), chr(92) + "n")}"')
    wr('localisation/korean/TFRKPHN_ahn_y2_l_korean.yml', '\n'.join(out) + '\n', bom=True)

if __name__ == '__main__':
    made = icon_cards()
    cabinet_files(made)
    events()
    focus_patch()
    wr('common/on_actions/TFRKPHN_ahn_y2_on_actions.txt', ON)
    loc()
    print('ok', made)
