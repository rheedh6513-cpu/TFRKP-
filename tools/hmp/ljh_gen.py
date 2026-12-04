# 이정현 이야기(내전): 현역 장군 셋이 전사, 중상, 부상 전역으로 빠지고 예비역 셋이 돌아온다
# (2026-12-04 19시 58분 사용자 "내전 루트에서 현역 장군들 몇명을 은퇴시키고 사망이나 부상등으로 하고 그 자리를 예비역으로").
# 인물은 모두 본편(TFR/KP) 인물과 그림을 쓴다: 고창준 KOR_go_chang_jun_char, 손식 KOR_son_sik_char, 곽종근 KOR_kuak_jong_kun_char(숙청),
# 돌아오는 예비역은 본편에서 장군이 아닌 사람만 (사용자 20시 1분 "남영신 신원식처럼 본편에서 이미 장군인 사람빼고"): 서욱, 김요환, 전인범. 이 모드가 인물을 새로 만든다.
# 초상화: tools/hmp/photos/src_<줄기>.png 가 있으면 보라 배경으로 바꿔 쓰고, 없으면 임시 그림.
# 이정현 중점 3번이 사건 7459 를 부른다. 다시 돌려도 된다 (# ljh_gen 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# ljh_gen'
p = 'common/national_focus/TFRKPHN_ljh_focus.txt'
t = open(R + p, encoding='utf-8-sig', newline='').read()
if M not in t:
    i = t.index('id = TFRKPHN_ljh_03'); a = 'completion_reward = { add_political_power = 25 }'; j = t.index(a, i)
    t = t[:j] + 'completion_reward = { add_political_power = 25 country_event = { id = tfrkphn.7459 days = 1 } }\t' + M + t[j + len(a):]
    open(R + p, 'w', encoding='utf-8', newline='').write(t)
OUT = ['KOR_go_chang_jun_char', 'KOR_son_sik_char', 'KOR_kuak_jong_kun_char']
IN = ['KOR_TFRKPHN_suh_wook', 'KOR_TFRKPHN_kim_yo_hwan', 'KOR_TFRKPHN_chun_in_bum']
eff = ' '.join(f'if = {{ limit = {{ has_character = {c} }} {c} = {{ retire = yes }} }}' for c in OUT)
rec = ' '.join(f'if = {{ limit = {{ NOT = {{ has_character = {c} }} }} recruit_character = {c} }}' for c in IN)
open(R + 'events/TFRKPHN_ljh_gen_events.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 이정현 이야기(내전): 빈 지휘소. tools/hmp/ljh_gen.py 가 만든다.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7459
	title = tfrkphn.7459.t
	desc = tfrkphn.7459.d
	picture = GFX_TFRKPHN_hmpp_gyeryong	# 사용자가 준 계룡대 사진
	is_triggered_only = yes
	fire_only_once = yes
	trigger = {{ NOT = {{ has_country_flag = TFRKPHN_ljh_cw_reserve }} }}	# 앞이야기 내전에서 이미 예비역을 불렀으면 뜨지 않는다
	option = {{
		name = tfrkphn.7459.a
		custom_effect_tooltip = TFRKPHN_ljh_gen_tt
		hidden_effect = {{
			{eff}
			set_country_flag = TFRKPHN_ljh_reserve
			{rec}
		}}
	}}
}}
''')
D = """계룡 임시 사령부의 상황판에는 지휘관 이름표가 붙어 있던 자리마다 빈칸이 생겨 있었다. 작전참모가 빈칸을 하나씩 짚으며 보고했다.

제2작전사령관 고창준 장군은 대전 남쪽 방어선에서 전사했다. 사령부가 포격을 받았을 때 그는 지하 지휘소로 내려가지 않고 통신실에 남아 있었다고 했다. 지상작전사령관 손식 장군은 후퇴하던 차량 행렬이 공격을 받으면서 중상을 입었다. 목숨은 건졌지만 다시 지휘봉을 잡기는 어렵다는 것이 군의관의 판단이었다. 특수전사령관 곽종근 장군의 자리는 그보다 먼저 비어 있었다. 극좌 정권의 숙청 때 사령부에서 끌려간 뒤로 그의 소식은 끊겼다.

남은 현역 장성들로는 전선을 다 메울 수 없었다. 국방 담당 참모가 명단 한 장을 내밀었다. 이미 군복을 벗은 사람들의 이름이었다.

구국군을 이끄는 남영신은 이미 서울로 올라가 있었다. 명단에 남은 이름은 셋이었다. 전 육군참모총장 서욱과 김요환, 그리고 전 특수전사령관 전인범이었다. 셋 다 오래전에 군복을 벗은 사람들이었다.

이정현은 명단을 오래 들여다보았다. 예비역을 다시 불러들이면 군은 또 한 번 정치 한가운데로 들어오게 된다. 그러나 지금은 군이 없으면 정부도 없었다. 그는 세 사람에게 소집 통지서를 보내라고 했다."""
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
open(R + 'localisation/korean/TFRKPHN_ljh_gen_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
 'l_korean:\n # [안내] 이정현 이야기(내전): 빈 지휘소. tools/hmp/ljh_gen.py 가 만든다.\n'
 ' tfrkphn.7459.t:0 "빈 지휘소"\n'
 f' tfrkphn.7459.d:0 "{esc(D)}"\n'
 ' tfrkphn.7459.a:0 "소집 통지서를 보낸다."\n'
 ' TFRKPHN_ljh_gen_tt:0 "§R고창준(전사), 손식(중상), 곽종근(숙청)§!이 지휘관 명단에서 빠집니다.\\n§G서욱, 김요환, 전인범§!이 예비역에서 돌아옵니다."\n')
# 예비역 세 사람 인물
G = [  # (id 줄기, 이름, 사진 줄기, 설명, 특성, 기술 skill/atk/def/plan/log)
 ('suh_wook', '서욱', 'suh', '출생: 1963년 대한민국 전라남도 광산\n\n이력: 대한민국 육군 예비역 대장\n서욱은 육군사관학교 41기로 임관했습니다. 제25보병사단장과 제1군단장, 합동참모본부 작전본부장을 거쳐 2019년 육군참모총장이 되었고, 2020년 9월 국방부 장관에 올랐습니다.\n\n국회가 무너진 뒤 그는 계룡의 소집 통지서를 받고 다시 군복을 입었습니다.', ['career_officer', 'organizer', 'infantry_leader'], (4, 2, 3, 4, 3)),
 ('kim_yo_hwan', '김요환', 'kyh', '출생: 대한민국 전라북도 부안\n\n이력: 대한민국 육군 예비역 대장\n김요환은 육군사관학교 34기로 임관했습니다. 제3보병사단장과 수도군단장, 육군참모차장, 제2작전사령관을 거쳐 2013년부터 2015년까지 육군참모총장을 지냈습니다.\n\n전역한 지 오래된 그는 계룡의 소집 통지서를 받고 가장 먼저 사령부에 나타났습니다.', ['career_officer', 'old_guard', 'defensive_doctrine'], (3, 2, 4, 3, 3)),
 ('chun_in_bum', '전인범', 'cib', '출생: 1958년 대한민국 서울\n\n이력: 대한민국 육군 예비역 중장\n전인범은 육군사관학교 37기로 임관했습니다. 한미연합사령부에서 오래 일했고 2007년 아프가니스탄에 파견되었습니다. 2013년부터 2015년까지 특수전사령관을 지냈고, 제1야전군 부사령관을 끝으로 2016년 전역했습니다.\n\n특수전 부대를 아는 장군이 모두 빠진 자리에 그가 돌아왔습니다.', ['career_officer', 'commando', 'infantry_leader'], (4, 4, 2, 3, 2)),
 # 내전(이정현 앞이야기) 예비역 추가 (2026-12-05 사용자 "대한민국쪽이 설정상 장군들이 한건데 사람적으니 예비역을 추가하자").
 # 보직은 뉴스핌 2015-09-14, 아주경제 2018-09-17 기사로 확인. 출생을 확인 못 한 사람은 출생 줄을 뺐다.
 ('lee_soon_jin', '이순진', 'lsj', '이력: 대한민국 육군 예비역 대장\n이순진은 육군3사관학교 14기로 임관했습니다. 제2작전사령관을 거쳐 2015년 합동참모의장에 올랐습니다. 3사관학교 출신으로는 처음으로 합참의장이 된 장군이었습니다.\n\n구국군 사령부가 그를 부른 것은 전선보다 후방이 먼저 흔들리고 있었기 때문입니다.', ['career_officer', 'organizer', 'defensive_doctrine'], (4, 2, 4, 3, 4), True),
 ('jang_jun_gyu', '장준규', 'jjg', '이력: 대한민국 육군 예비역 대장\n장준규는 육군사관학교 36기로 임관했습니다. 제1야전군사령관을 거쳐 2015년 육군참모총장에 올랐습니다.\n\n그는 소집 통지서를 받은 날 오후에 군복을 꺼내 입고 계룡으로 내려왔습니다.', ['career_officer', 'old_guard', 'infantry_leader'], (4, 3, 3, 3, 3), True),
 ('kim_hyun_jip', '김현집', 'khj', '이력: 대한민국 육군 예비역 대장\n김현집은 육군사관학교 36기로 임관했습니다. 국방정보본부장과 합동참모차장, 제3야전군사령관을 거쳐 2015년 한미연합사령부 부사령관이 되었습니다.\n\n정보와 연합작전을 아는 사람이 모자라던 구국군 사령부에서 그는 PDTO 쪽 연락을 맡았습니다.', ['career_officer', 'organizer'], (3, 2, 3, 4, 3), False),
 ('eom_ki_hak', '엄기학', 'ekh', '이력: 대한민국 육군 예비역 대장\n엄기학은 육군사관학교 37기로 임관했습니다. 합동참모본부 작전본부장을 지낸 뒤 2015년 제3야전군사령관에 올랐습니다.\n\n수도권을 지키던 야전군을 맡았던 그는 이번에는 그 수도권을 되찾는 계획을 짜게 되었습니다.', ['career_officer', 'offensive_doctrine', 'infantry_leader'], (4, 3, 3, 4, 2), False),
 ('park_han_ki', '박한기', 'phk', '이력: 대한민국 육군 예비역 대장\n박한기는 학군사관 21기로 임관했습니다. 제53보병사단장과 제2작전사령부 참모장, 제8군단장, 제2작전사령관을 거쳐 2018년 합동참모의장에 올라 2020년까지 재임했습니다.\n\n부산과 영남을 오래 지켜 온 그는 구국군의 남쪽 후방을 맡았습니다.', ['career_officer', 'defensive_doctrine', 'organizer'], (4, 2, 4, 3, 3), False)
]
import subprocess as _sp, sys as _sy
from PIL import Image, ImageDraw
import importlib.util as _iuf; _spf = _iuf.spec_from_file_location('portrait_frame', R + 'tools/portrait_frame.py'); _pf = _iuf.module_from_spec(_spf); _spf.loader.exec_module(_pf)	# 본편 비율 (tools/portrait_frame.py)
chars = ['# [안내] 이정현 이야기(내전)에서 돌아오는 예비역 장군. tools/hmp/ljh_gen.py 가 만든다.', 'characters = {']
gfx = ['spriteTypes = {']
locs = []
for st, nm, ph, desc, tr, sk, *fm in G:
    src = R + f'tools/hmp/photos/src_{ph}.png'; out = R + f'gfx/leaders/KOR/TFRKPHN_{st}.png'
    if os.path.exists(src):
        _sp.run([_sy.executable, R + 'tools/hmp/style.py'], check=True)
        im = Image.open(R + f'tools/hmp/photos/{ph}.png').convert('RGB'); W, H = im.size
        if W / H > 156 / 210: nw = int(H * 156 / 210); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
        else: nh = int(W * 210 / 156); im = im.crop((0, int(H * 0.04), W, int(H * 0.04) + nh))
        _fr = _pf.frame(Image.open(R + f'tools/hmp/photos/{ph}.png'))
        (_fr or im.resize((156, 210), Image.LANCZOS)).save(out)
    else:
        im = Image.new('RGB', (156, 210), (58, 62, 70)); dd = ImageDraw.Draw(im)
        dd.ellipse((47, 46, 109, 108), fill=(120, 126, 136)); dd.rounded_rectangle((19, 122, 137, 230), 30, fill=(120, 126, 136)); im.save(out)
    gfx.append(f'\tspriteType = {{ name = "GFX_portrait_TFRKPHN_{st}" texturefile = "gfx/leaders/KOR/TFRKPHN_{st}.png" }}')
    chars.append(f"""	KOR_TFRKPHN_{st} = {{
		name = KOR_TFRKPHN_{st}
		portraits = {{ army = {{ large = GFX_portrait_TFRKPHN_{st} }} }}
		{'field_marshal' if fm and fm[0] else 'corps_commander'} = {{ desc = KOR_TFRKPHN_{st}_desc traits = {{ {' '.join(tr)} }} skill = {sk[0]} attack_skill = {sk[1]} defense_skill = {sk[2]} planning_skill = {sk[3]} logistics_skill = {sk[4]} legacy_id = -1 }}
	}}""")
    locs += [f' KOR_TFRKPHN_{st}:0 "{nm}"', f' KOR_TFRKPHN_{st}_desc:0 "{esc(desc)}"']
chars.append('}'); gfx.append('}')
open(R + 'common/characters/TFRKPHN_ljh_reserve_characters.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(chars) + '\n')
open(R + 'interface/TFRKPHN_ljh_reserve.gfx', 'w', encoding='utf-8', newline='\n').write('\n'.join(gfx) + '\n')
open(R + 'localisation/korean/TFRKPHN_ljh_reserve_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('l_korean:\n # [안내] 예비역 장군. tools/hmp/ljh_gen.py 가 만든다.\n' + '\n'.join(locs) + '\n')
print('ok', len(D.replace('\n', '')), {g[0]: os.path.exists(R + f'tools/hmp/photos/src_{g[2]}.png') for g in G})
