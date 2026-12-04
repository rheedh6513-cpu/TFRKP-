# 미국 내전으로 본편 「주한미군」(korea.192, 미 8군 편입)이 뜨면 사흘 뒤 미 7공군 편입 사건 7462를 띄운다
# (사용자 2026-12-04 23시 43분 "미국 내전나면 본편의 미육군 편입이벤처럼 미공군 관련 이벤도나오게").
# 사실: 주한 미 7공군 사령부는 오산, 51전투비행단(오산, F-16과 A-10), 8전투비행단(군산, F-16).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
D = ("본토의 내전 소식이 전해진 지 사흘째, 오산 공군기지 활주로에서는 비행기가 한 대도 뜨지 않았습니다. 주한 미 7공군 사령부에는 워싱턴에서 서로 다른 명령이 두 통 와 있었습니다. 한쪽은 귀환하라고 했고, 다른 쪽은 기지를 지키라고 했습니다. 어느 명령서에 적힌 서명도 사령부 사람들에게는 낯설었습니다.\n\n"
     "육군은 이미 결정을 내렸습니다. 8군이 한국군 지휘 아래로 들어갔다는 소식이 퍼지자 조종사 대기실의 분위기가 바뀌었습니다. 군산의 8전투비행단에서도 같은 이야기가 돌았습니다. 돌아갈 곳이 어디인지 아무도 확실히 말하지 못했습니다. 연료와 부품은 이미 한국 공군 보급창에서 받아 쓰고 있었고, 정비사들의 가족 상당수는 기지 밖 송탄과 평택에 살고 있었습니다.\n\n"
     "7공군 사령관은 합동참모본부에 면담을 요청했습니다. 그는 오산의 51전투비행단과 군산의 8전투비행단, F-16 전투기와 A-10 공격기, 그리고 조종사와 정비사 수천 명을 한국군에 넘기겠다고 밝혔습니다. 다만 이 비행기들이 본토의 어느 편 싸움에도 쓰이지 않고 한반도의 하늘을 지키는 데 쓰여야 한다는 조건을 달았습니다.\n\n"
     "활주로와 격납고는 이미 한국 땅에 있습니다. 이제 남은 것은 동체의 표식을 어떻게 할지, 그리고 조종석에 누구를 앉힐지입니다. 결정은 서울의 몫입니다.")
def eq(f16, a10):
    return ('if = { limit = { has_dlc = "By Blood Alone" } '
            f'add_equipment_to_stockpile = {{ type = small_plane_airframe_1 amount = {f16} producer = USA }} '
            f'add_equipment_to_stockpile = {{ type = small_plane_cas_airframe_1 amount = {a10} producer = USA }} }} '
            f'else = {{ add_equipment_to_stockpile = {{ type = fighter_equipment_2 amount = {f16} producer = USA }} '
            f'add_equipment_to_stockpile = {{ type = CAS_equipment_2 amount = {a10} producer = USA }} }}')
EV = f'''# [안내] 미 7공군 편입. tools/usaf/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7462
	title = tfrkphn.7462.t
	desc = tfrkphn.7462.d
	picture = GFX_report_event_f35_come
	is_triggered_only = yes
	fire_only_once = yes
	option = {{
		name = tfrkphn.7462.a
		{eq(60, 24)}
		army_experience = 0
		air_experience = 25
	}}
	option = {{
		name = tfrkphn.7462.b
		{eq(36, 12)}
		add_manpower = 6000
		air_experience = 50
	}}
}}
'''.replace('\t\tarmy_experience = 0\n', '')
open(R + 'events/TFRKPHN_usaf_events.txt', 'w', encoding='utf-8', newline='\n').write(EV)
esc = lambda t: t.replace('\n', '\\n').replace('"', '\\"')
L = ['l_korean:', ' # [안내] 미 7공군 편입. tools/usaf/build.py 가 만든다.',
     ' tfrkphn.7462.t:0 "오산의 활주로"',
     f' tfrkphn.7462.d:0 "{esc(D)}"',
     ' tfrkphn.7462.a:0 "비행단을 통째로 받아들인다."',
     ' tfrkphn.7462.b:0 "비행기는 받고, 사람은 우리 공군에 녹인다."']
open(R + 'localisation/korean/TFRKPHN_usaf_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
# 본편 korea.192(미 8군 편입) 끝에서 사흘 뒤 7462를 부른다
p = R + 'events/TFR_events_KOR.txt'; s = open(p, encoding='utf-8', newline='').read()
key = '# usaf 7462'
if key not in s:
    i = s.index('\tid = korea.192\r\n') if '\tid = korea.192\r\n' in s else s.index('\tid = korea.192\n'); j = s.index('after = {', i); k = s.index('hidden_effect = {', j) + len('hidden_effect = {')
    nl = '\r\n' if '\r\n' in s[j:j + 200] else '\n'
    s = s[:k] + nl + '\t\t\tcountry_event = { id = tfrkphn.7462 days = 3 }\t' + key + s[k:]
    open(p, 'w', encoding='utf-8', newline='').write(s)
print(len(D))

# 일본판 (사용자 2026-12-04 23시 49분 "일본에도 비슷한 이벤넣어줘"): 7462를 부르는 같은 자리에서 일본에 7463.
# 사실: 주일 미 5공군 사령부는 요코타, 18비행단(가데나, F-15), 35전투비행단(미사와, F-16), 이와쿠니 해병 항공대(F-35B).
DJ = ("본토의 내전 소식이 전해진 지 나흘째, 도쿄 서쪽 요코타 기지의 주일 미 5공군 사령부는 정문을 걸어 잠갔습니다. 워싱턴에서 온 두 통의 명령은 서로 반대였고, 사령부는 어느 쪽에도 답하지 않았습니다.\n\n"
      "바다 건너 한국에서는 이미 주한미군이 한국군 지휘 아래로 들어갔다는 소식이 들려왔습니다. 오키나와 가데나의 18비행단, 아오모리 미사와의 35전투비행단, 야마구치 이와쿠니의 해병 항공대도 같은 질문 앞에 섰습니다. 연료와 부품은 이미 일본 정부의 지원으로 들어오고 있었고, 기지 주변 상점들은 달러를 받지 않기 시작했습니다.\n\n"
      "5공군 사령관은 방위성을 찾아 F-15와 F-16 전투기, 해병대의 F-35B, 그리고 조종사와 정비사들을 자위대에 넘기겠다고 밝혔습니다. 조건은 한국과 같았습니다. 본토의 어느 편 싸움에도 쓰지 말고, 일본의 하늘을 지키는 데만 쓰라는 것이었습니다.\n\n"
      "국회에서는 곧바로 헌법 논쟁이 일었습니다. 외국 군대의 비행기와 사람을 그대로 자위대에 들이는 일이 전수방위 원칙에 맞느냐는 것이었습니다. 그러나 비행기는 이미 일본의 활주로 위에 있습니다. 결정은 도쿄의 몫입니다.")
def eqj(f15, f16, f35):
    return ('if = { limit = { has_dlc = "By Blood Alone" } '
            f'add_equipment_to_stockpile = {{ type = small_plane_airframe_1 amount = {f15 + f16} producer = USA }} '
            f'add_equipment_to_stockpile = {{ type = small_plane_airframe_2 amount = {f35} producer = USA }} }} '
            f'else = {{ add_equipment_to_stockpile = {{ type = fighter_equipment_2 amount = {f15 + f16} producer = USA }} '
            f'add_equipment_to_stockpile = {{ type = fighter_equipment_4 amount = {f35} producer = USA }} }}')
EVJ = f"""country_event = {{
	id = tfrkphn.7463
	title = tfrkphn.7463.t
	desc = tfrkphn.7463.d
	picture = GFX_report_event_f35_come
	is_triggered_only = yes
	fire_only_once = yes
	option = {{
		name = tfrkphn.7463.a
		{eqj(48, 36, 16)}
		air_experience = 25
	}}
	option = {{
		name = tfrkphn.7463.b
		{eqj(30, 20, 10)}
		add_manpower = 8000
		air_experience = 50
	}}
}}
"""
open(R + 'events/TFRKPHN_usaf_events.txt', 'a', encoding='utf-8', newline='\n').write(EVJ)
open(R + 'localisation/korean/TFRKPHN_usaf_l_korean.yml', 'a', encoding='utf-8', newline='\n').write(
    '\n'.join([' tfrkphn.7463.t:0 "요코타의 사령부"', f' tfrkphn.7463.d:0 "{esc(DJ)}"',
               ' tfrkphn.7463.a:0 "주일 미 공군을 자위대 지휘 아래 둔다."',
               ' tfrkphn.7463.b:0 "비행기는 받고, 사람은 항공자위대에 녹인다."']) + '\n')
s = open(p, encoding='utf-8', newline='').read()
key2 = '# usaf 7463'
if key2 not in s:
    i = s.index('# usaf 7462'); e = s.index('\n', i)
    nl = '\r\n' if s[e - 1] == '\r' else '\n'
    e = e - 1 if nl == '\r\n' else e
    s = s[:e + len(nl)] + '\t\t\tif = { limit = { country_exists = JAP } JAP = { country_event = { id = tfrkphn.7463 days = 4 } } }\t' + key2 + nl + s[e + len(nl):]
    open(p, 'w', encoding='utf-8', newline='').write(s)
print(len(DJ))

# 그림 (사용자 2026-12-04 23시 52분: 왼쪽 오산 F-16 = 한국, 오른쪽 미일 국기 앞 사열 = 일본). 500x250으로 자르고 사용자 필터.
import subprocess, sys
from PIL import Image
def pic(src, dst):
    im = Image.open(src).convert('RGB'); w, h = im.size
    if w / h > 2: nw = int(h * 2); a = (w - nw) // 2; im = im.crop((a, 0, a + nw, h))
    else: nh = int(w / 2); t = (h - nh) // 2; im = im.crop((0, t, w, t + nh))
    im.resize((500, 250), Image.LANCZOS).save(R + dst)
P = {'kor': 'gfx/event_pictures/TFRKPHN_usaf_kor.png', 'jap': 'gfx/event_pictures/TFRKPHN_usaf_jap.png'}
for k, d in P.items(): pic(R + f'tools/usaf/photos/src_{k}.jpg', d)
subprocess.run([sys.executable, R + 'tools/event_filter.py', '--force'] + [R + d for d in P.values()], check=True)
open(R + 'interface/TFRKPHN_usaf.gfx', 'w', encoding='utf-8', newline='\n').write('spriteTypes = {\n' + ''.join(f'\tspriteType = {{ name = "GFX_TFRKPHN_usaf_{k}" texturefile = "{d}" }}\n' for k, d in P.items()) + '}\n')
ev = open(R + 'events/TFRKPHN_usaf_events.txt', encoding='utf-8').read()
ev = ev.replace('id = tfrkphn.7462\n\ttitle = tfrkphn.7462.t\n\tdesc = tfrkphn.7462.d\n\tpicture = GFX_report_event_f35_come', 'id = tfrkphn.7462\n\ttitle = tfrkphn.7462.t\n\tdesc = tfrkphn.7462.d\n\tpicture = GFX_TFRKPHN_usaf_kor')
ev = ev.replace('id = tfrkphn.7463\n\ttitle = tfrkphn.7463.t\n\tdesc = tfrkphn.7463.d\n\tpicture = GFX_report_event_f35_come', 'id = tfrkphn.7463\n\ttitle = tfrkphn.7463.t\n\tdesc = tfrkphn.7463.d\n\tpicture = GFX_TFRKPHN_usaf_jap')
open(R + 'events/TFRKPHN_usaf_events.txt', 'w', encoding='utf-8', newline='\n').write(ev)

# 로버트 에이브럼스 (사용자 2026-12-04 23시 53분 "로버트 에이브람스가 한국군 편입 이벤트뜨면 한국 장군으로 들어오게").
# 본편 korea.192(미 8군 편입)의 after 에서 데려온다. 초상화는 TFR 미국 장군 그림을 그대로 쓴다.
# 사실(위키백과): 1960년 서독 출생, 1982년 웨스트포인트 졸업(기갑), 크레이턴 에이브럼스 육군참모총장의 아들,
# 2015~2018 육군 전력사령부 사령관, 2018~2021 주한미군·유엔사·연합사 사령관.
open(R + 'common/characters/TFRKPHN_usaf_characters.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 미 8군 편입 때 한국군에 들어오는 로버트 에이브럼스. tools/usaf/build.py 가 만든다.\ncharacters = {\n'
    '\tKOR_TFRKPHN_robert_abrams = {\n\t\tname = KOR_TFRKPHN_robert_abrams\n\t\tportraits = { army = { large = GFX_portrait_TFRKPHN_robert_abrams } }\n'
    '\t\tfield_marshal = { desc = KOR_TFRKPHN_robert_abrams_desc traits = { career_officer armor_officer organizer } skill = 4 attack_skill = 3 defense_skill = 3 planning_skill = 4 logistics_skill = 4 legacy_id = -1 }\n'
    '\t}\n}\n')
g = open(R + 'interface/TFRKPHN_usaf.gfx', encoding='utf-8').read()
if 'robert_abrams' not in g:
    g = g.rstrip().rstrip('}') + '\tspriteType = { name = "GFX_portrait_TFRKPHN_robert_abrams" texturefile = "gfx/leaders/USA/generals/USA_robert_b_abrams.png" }\n}\n'
    open(R + 'interface/TFRKPHN_usaf.gfx', 'w', encoding='utf-8', newline='\n').write(g)
AB = ('출생: 1960년 서독\\n\\n이력: 미합중국 육군 대장\\n로버트 에이브럼스는 1982년 웨스트포인트를 졸업하고 기갑 장교로 임관했습니다. 육군참모총장을 지낸 크레이턴 에이브럼스 장군의 아들입니다. '
      '2015년부터 2018년까지 육군 전력사령부를 이끌었고, 2018년부터 2021년까지 주한미군 사령관과 유엔군 사령관, 한미연합군 사령관을 겸했습니다.\\n\\n'
      '본토가 둘로 갈라진 뒤 그는 어느 쪽의 귀환 명령에도 따르지 않았습니다. 8군이 한국군 지휘 아래로 들어가던 날, 그도 한국군 장군의 계급장을 받았습니다.')
open(R + 'localisation/korean/TFRKPHN_usaf_l_korean.yml', 'a', encoding='utf-8', newline='\n').write(
    f' KOR_TFRKPHN_robert_abrams:0 "로버트 에이브럼스"\n KOR_TFRKPHN_robert_abrams_desc:0 "{AB}"\n')
p = R + 'events/TFR_events_KOR.txt'; s = open(p, encoding='utf-8', newline='').read()
if '# usaf abrams' not in s:
    i = s.index('# usaf 7462'); e = s.index('\n', i) + 1
    nl = '\r\n' if s[e - 2] == '\r' else '\n'
    s = s[:e] + '\t\t\tif = { limit = { NOT = { has_character = KOR_TFRKPHN_robert_abrams } } recruit_character = KOR_TFRKPHN_robert_abrams }\t# usaf abrams' + nl + s[e:]
    open(p, 'w', encoding='utf-8', newline='').write(s)
