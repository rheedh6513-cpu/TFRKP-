# 미국 내전으로 본편 「주한미군」(korea.192, 미 8군 편입)이 뜨면 사흘 뒤 미 7공군 편입 사건 7462를 띄운다
# (사용자 2026-12-04 23시 43분 "미국 내전나면 본편의 미육군 편입이벤처럼 미공군 관련 이벤도나오게").
# 사실: 주한 미 7공군 사령부는 오산, 51전투비행단(오산, F-16과 A-10), 8전투비행단(군산, F-16).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
D = ("본토의 내전 소식이 전해진 지 사흘째, 오산 공군기지 활주로에서는 비행기가 한 대도 뜨지 않았습니다. 주한 미 7공군 사령부에는 워싱턴에서 서로 다른 명령이 두 통 와 있었습니다. 한쪽은 귀환하라고 했고, 다른 쪽은 기지를 지키라고 했습니다. 어느 명령서에 적힌 서명도 사령부 사람들에게는 낯설었습니다.\n\n"
     "육군은 이미 결정을 내렸습니다. 8군이 한국군 지휘 아래로 들어갔다는 소식이 퍼지자 조종사 대기실의 분위기가 바뀌었습니다. 군산의 8전투비행단에서도 같은 이야기가 돌았습니다. 돌아갈 곳이 어디인지 아무도 확실히 말하지 못했습니다. 연료와 부품은 이미 한국 공군 보급창에서 받아 쓰고 있었고, 정비사들의 가족 상당수는 기지 밖 송탄과 평택에 살고 있었습니다.\n\n"
     "7공군 사령관이자 주한미군 부사령관인 스콧 플로이스 중장은 합동참모본부에 면담을 요청했습니다. 그는 오산의 51전투비행단과 군산의 8전투비행단, F-16 전투기와 A-10 공격기, 그리고 조종사와 정비사 수천 명을 한국군에 넘기겠다고 밝혔습니다. 다만 이 비행기들이 본토의 어느 편 싸움에도 쓰이지 않고 한반도의 하늘을 지키는 데 쓰여야 한다는 조건을 달았습니다.\n\n"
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
P = {'kor': 'gfx/event_pictures/TFRKPHN_usaf_kor.png', 'jap': 'gfx/event_pictures/TFRKPHN_usaf_jap.png', 'opcon': 'gfx/event_pictures/TFRKPHN_usaf_opcon.png', 'stay': 'gfx/event_pictures/TFRKPHN_usaf_stay.png'}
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
    f' KOR_TFRKPHN_robert_abrams:0 "우병수"\n KOR_TFRKPHN_robert_abrams_desc:0 "{AB}"\n')
p = R + 'events/TFR_events_KOR.txt'; s = open(p, encoding='utf-8', newline='').read()
if '# usaf abrams' not in s:
    i = s.index('# usaf 7462'); e = s.index('\n', i) + 1
    nl = '\r\n' if s[e - 2] == '\r' else '\n'
    s = s[:e] + '\t\t\tif = { limit = { NOT = { has_character = KOR_TFRKPHN_robert_abrams } } recruit_character = KOR_TFRKPHN_robert_abrams }\t# usaf abrams' + nl + s[e:]
    open(p, 'w', encoding='utf-8', newline='').write(s)

# 8군 편입 뒤 이어지는 두 사건 (사용자 2026-12-05 0시 "1번과 7번으로"): 7464 전작권, 7465 남은 사람들. 합니다체(본편처럼).
D64 = ("8군과 7공군이 한국군 지휘 아래로 들어온 지 열흘째, 합동참모본부 지하 상황실에는 서류 상자가 쌓였습니다. 평택의 한미연합군사령부에서 넘어온 상자들이었습니다. 전시 작전 계획과 표적 목록, 연합 훈련 일정표가 들어 있었습니다.\n\n"
       "한국은 수십 년 동안 전시작전통제권을 되찾겠다고 말해 왔습니다. 정부가 바뀔 때마다 전환 시점이 정해졌다가 다시 미뤄졌습니다. 이제 그 시점은 누구의 결정도 없이 와 버렸습니다. 연합사의 미군 참모들은 대부분 평택에 남았지만, 그들이 따르던 지휘 계통은 더 이상 존재하지 않습니다.\n\n"
       "합참의장은 두 가지 안을 보고받았습니다. 하나는 합참이 오늘부터 연합사의 모든 기능을 넘겨받는 안입니다. 작전 계획을 다시 짤 시간은 없지만 지휘 계통은 하루 만에 하나가 됩니다. 다른 하나는 남아 있는 연합사 참모들과 함께 반년에 걸쳐 차근차근 넘겨받는 안입니다. 그동안 한국군은 미군 출신 장교들의 손을 빌려야 합니다.\n\n"
       "상황실 벽에는 아직 연합사 문장이 걸려 있습니다. 누구도 그것을 떼라고 지시하지 않았습니다.")
D65 = ("평택 캠프 험프리스 정문 앞에는 매일 아침 줄이 늘어섰습니다. 군인이 아니라 그 가족들이었습니다. 본토의 내전이 시작된 뒤 미국으로 가는 정기 항공편은 끊겼고, 남은 전세기는 어느 쪽 정부가 보냈는지에 따라 탈 수 있는 사람이 달랐습니다.\n\n"
       "주한미군과 함께 한국에 와 있던 가족과 군무원, 계약업체 직원은 수만 명이었습니다. 아이들은 기지 안 학교에 다니고 있었고, 배우자 가운데 상당수는 한국인이었습니다. 송탄과 안정리의 상인들은 이들이 떠나면 동네가 무너진다고 걱정했습니다. 반대로 서울에서는 미국인들에게 왜 특혜를 주느냐는 목소리도 나왔습니다.\n\n"
       "법무부는 두 가지 안을 올렸습니다. 체류 자격을 주어 지금처럼 살게 하는 안과, 원하는 사람에게 귀화의 길을 열어 주는 안입니다. 기지의 정비사와 통신 기술자, 의료진 가운데 상당수가 한국에 남기를 바란다는 조사 결과도 함께 올라왔습니다.\n\n"
       "험프리스의 학교는 그 주에도 문을 열었습니다. 교사들은 출석부에서 빠진 이름을 지우지 않았습니다.")
IDE = {
    'TFRKPHN_opcon_rush': ('전작권 혼란', {'army_org_factor': -0.10, 'planning_speed': -0.15}, '연합사의 기능을 하루 만에 넘겨받았습니다. 작전 계획은 낡았고, 참모들은 처음 보는 서류와 씨름하고 있습니다.'),
    'TFRKPHN_opcon_own': ('홀로 선 지휘 체계', {'army_org_factor': 0.05, 'planning_speed': 0.05}, '전시작전통제권은 이제 한국군의 것입니다. 명령은 평택이 아니라 합참에서 나옵니다.'),
    'TFRKPHN_usk_stay': ('평택의 미국인들', {'research_speed_factor': 0.02, 'production_speed_buildings_factor': 0.03}, '기지의 정비사와 통신 기술자, 의료진이 한국에 남았습니다.'),
    'TFRKPHN_usk_natural': ('새 국민', {'research_speed_factor': 0.03, 'production_speed_buildings_factor': 0.03, 'stability_factor': -0.02}, '귀화를 택한 미국인들이 한국 국적을 얻었습니다. 모두가 반긴 것은 아닙니다.'),
}
EV2 = '''country_event = {
	id = tfrkphn.7464
	title = tfrkphn.7464.t
	desc = tfrkphn.7464.d
	picture = GFX_TFRKPHN_usaf_opcon
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7464.a
		add_political_power = 50
		add_timed_idea = { idea = TFRKPHN_opcon_rush days = 180 }
		add_ideas = TFRKPHN_opcon_own
	}
	option = {
		name = tfrkphn.7464.b
		add_political_power = -50
		add_ideas = TFRKPHN_opcon_own
	}
}
country_event = {
	id = tfrkphn.7465
	title = tfrkphn.7465.t
	desc = tfrkphn.7465.d
	picture = GFX_TFRKPHN_usaf_stay
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7465.a
		add_political_power = -25
		add_ideas = TFRKPHN_usk_stay
	}
	option = {
		name = tfrkphn.7465.b
		add_political_power = -50
		add_manpower = 3000
		add_ideas = TFRKPHN_usk_natural
	}
}
'''
open(R + 'events/TFRKPHN_usaf_events.txt', 'a', encoding='utf-8', newline='\n').write(EV2)
idt = '# [안내] 8군 편입 뒤 전작권과 남은 미국인. tools/usaf/build.py 가 만든다.\nideas = {\n\tcountry = {\n'
for iid, (nm, mods, d) in IDE.items():
    idt += f'\t\t{iid} = {{\n\t\t\tpicture = generic_production_bonus\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{\n' + ''.join(f'\t\t\t\t{a} = {b}\n' for a, b in mods.items()) + '\t\t\t}\n\t\t}\n'
open(R + 'common/ideas/TFRKPHN_usaf_ideas.txt', 'w', encoding='utf-8', newline='\n').write(idt + '\t}\n}\n')
L2 = [' tfrkphn.7464.t:0 "전작권"', f' tfrkphn.7464.d:0 "{esc(D64)}"',
      ' tfrkphn.7464.a:0 "오늘부터 합참이 모두 넘겨받는다."', ' tfrkphn.7464.b:0 "연합사 참모들과 함께 반년에 걸쳐 넘겨받는다."',
      ' tfrkphn.7465.t:0 "남은 사람들"', f' tfrkphn.7465.d:0 "{esc(D65)}"',
      ' tfrkphn.7465.a:0 "체류 자격을 주고 머물게 한다."', ' tfrkphn.7465.b:0 "원하는 사람에게 귀화의 길을 연다."']
for iid, (nm, mods, d) in IDE.items(): L2 += [f' {iid}:0 "{nm}"', f' {iid}_desc:0 "{esc(d)}"']
open(R + 'localisation/korean/TFRKPHN_usaf_l_korean.yml', 'a', encoding='utf-8', newline='\n').write('\n'.join(L2) + '\n')
p = R + 'events/TFR_events_KOR.txt'; s = open(p, encoding='utf-8', newline='').read()
if '# usaf 7464' not in s:
    i = s.index('# usaf 7462'); e = s.index('\n', i) + 1
    nl = '\r\n' if s[e - 2] == '\r' else '\n'
    s = s[:e] + '\t\t\tcountry_event = { id = tfrkphn.7464 days = 10 }\t# usaf 7464' + nl + '\t\t\tcountry_event = { id = tfrkphn.7465 days = 20 }\t# usaf 7465' + nl + s[e:]
    open(p, 'w', encoding='utf-8', newline='').write(s)
print(len(D64), len(D65))

# 스콧 플로이스 (사용자 2026-12-05 0시 38분 "둘다 넣어"): 주한미군 부사령관 겸 7공군 사령관. 7462 본문에 이름을 넣고, 어느 선택지든 공군 참모 고문으로 들어온다.
# 한글 표기는 우리 공군의 2022년 「공군을 빛낸 인물」 시상 기사(충청타임즈)를 따른다. 초상화는 사용자 사진을 받기 전까지 빈 그림.
s = open(R + 'events/TFRKPHN_usaf_events.txt', encoding='utf-8').read()
REC = 'if = { limit = { NOT = { has_character = KOR_TFRKPHN_scott_pleus } } recruit_character = KOR_TFRKPHN_scott_pleus }'
for o in ('a', 'b'):
    a = f'\t\tname = tfrkphn.7462.{o}\n'
    if a + '\t\t' + REC not in s: s = s.replace(a, a + '\t\t' + REC + '\n', 1)
open(R + 'events/TFRKPHN_usaf_events.txt', 'w', encoding='utf-8', newline='\n').write(s)
c = open(R + 'common/characters/TFRKPHN_usaf_characters.txt', encoding='utf-8').read()
if 'scott_pleus' not in c:
    c = c.rstrip().rstrip('}') + ('\tKOR_TFRKPHN_scott_pleus = {\n\t\tname = KOR_TFRKPHN_scott_pleus\n'
        '\t\tportraits = { army = { large = GFX_portrait_TFRKPHN_scott_pleus small = GFX_idea_TFRKPHN_adv_scott_pleus } }\n'
        '\t\tadvisor = {\n\t\t\tdesc = KOR_TFRKPHN_scott_pleus_desc\n\t\t\tslot = air_chief\n\t\t\tidea_token = TFRKPHN_scott_pleus_air_chief\n'
        '\t\t\tallowed = { original_tag = KOR }\n\t\t\tcost = 100\n\t\t\ttraits = { air_chief_all_weather_2 }\n\t\t\tai_will_do = { factor = 1 }\n\t\t}\n\t}\n}\n')
    open(R + 'common/characters/TFRKPHN_usaf_characters.txt', 'w', encoding='utf-8', newline='\n').write(c)
import os as _os, glob as _glob
import numpy as _np
# 초상화 (사용자 2026-12-05 0시 41분, 초록 배경 사진): 다른 지도자처럼 보라 배경과 가로줄로 바꾸고(tools/hmp/style.py),
# 큰 초상화 156x210, 고문 아이콘은 이영수 공군참모총장 아이콘과 같은 액자에 사진 자리만 바꿔 넣는다.
import importlib.util as _iu
_sp = _iu.spec_from_file_location('hmpstyle', R + 'tools/hmp/style.py'); _st = _iu.module_from_spec(_sp); _sp.loader.exec_module(_st)
_src = R + 'tools/usaf/photos/src_pleus_green.png'; _sty = R + 'tools/usaf/photos/pleus_styled.png'
def _face(w, h, zoom=1.0):
    im = Image.open(_sty).convert('RGB'); W, H = im.size
    if zoom != 1.0:
        cw = int(W / zoom); im = im.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H)); W, H = im.size
    if W / H > w / h: nw = int(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: nh = int(W * h / w); top = int(H * 0.04); im = im.crop((0, top, W, top + nh))
    return im.resize((w, h), Image.LANCZOS)
if _os.path.exists(_src):
    _st.stylize(_src, _sty)
    import importlib.util as _iuf; _spf = _iuf.spec_from_file_location('portrait_frame', R + 'tools/portrait_frame.py'); _pf = _iuf.module_from_spec(_spf); _spf.loader.exec_module(_pf)	# 본편 비율 (tools/portrait_frame.py)
    (_pf.frame(Image.open(_sty)) or _face(156, 210)).save(R + 'gfx/leaders/KOR/TFRKPHN_scott_pleus.png')
    import importlib.util as _iu2; _sf = _iu2.spec_from_file_location('skin_fix', R + 'tools/skin_fix.py'); _skin = _iu2.module_from_spec(_sf); _sf.loader.exec_module(_skin)	# 피부색 맞추기 (tools/skin_fix.py)
    _skin.fix(R + 'gfx/leaders/KOR/TFRKPHN_scott_pleus.png')
    _ref = _np.asarray(Image.open(R + 'gfx/interface/ideas/TFRKPHN_advisors/TFRKPHN_lee_young_soo.png').convert('RGBA')).astype(int)
    _ring = _np.zeros(_ref.shape[:2], bool); _ring[:4] = _ring[-4:] = True; _ring[:, :4] = _ring[:, -4:] = True
    _same = []
    for f in _glob.glob(R + 'gfx/interface/ideas/TFRKPHN_advisors/*.png'):
        x = _np.asarray(Image.open(f).convert('RGBA')).astype(int)
        if x.shape == _ref.shape and _np.abs(x - _ref)[_ring].mean() < 2: _same.append(x)
    _m = _np.stack(_same)[..., :3].std(0).mean(-1) > 8
    _rows = [y for y in range(_m.shape[0]) if _m[y].sum() > 10]
    _y0, _y1 = _rows[0], _rows[-1] + 1
    _x0 = min(_np.where(_m[y])[0].min() for y in _rows); _x1 = max(_np.where(_m[y])[0].max() for y in _rows) + 1
    _in = _np.asarray(_face(_x1 - _x0, _y1 - _y0, zoom=1.3).convert('RGBA')).astype(int)
    _out = _ref.copy()
    for y in _rows:
        xx = _np.where(_m[y])[0]; a0, a1 = xx.min(), xx.max() + 1
        _out[y, a0:a1] = _in[y - _y0, a0 - _x0:a1 - _x0]
    Image.fromarray(_out.astype('uint8'), 'RGBA').save(R + 'gfx/leaders/KOR/TFRKPHN_adv_scott_pleus.png')
    print('pleus same-frame icons', len(_same))
g = open(R + 'interface/TFRKPHN_usaf.gfx', encoding='utf-8').read()
if 'scott_pleus' not in g:
    g = g.rstrip().rstrip('}') + ('\tspriteType = { name = "GFX_portrait_TFRKPHN_scott_pleus" texturefile = "gfx/leaders/KOR/TFRKPHN_scott_pleus.png" }\n'
                                 '\tspriteType = { name = "GFX_idea_TFRKPHN_adv_scott_pleus" texturefile = "gfx/leaders/KOR/TFRKPHN_adv_scott_pleus.png" }\n}\n')
    open(R + 'interface/TFRKPHN_usaf.gfx', 'w', encoding='utf-8', newline='\n').write(g)
PL = ('출생: 1967년 미합중국 위스콘신주 슈피리어\\n\\n이력: 미합중국 공군 중장\\n스콧 플로이스는 2020년 6월부터 주한미군 부사령관 겸 제7공군 사령관을 맡아 오산에서 한반도의 하늘을 지켰습니다. '
      '북한의 도발이 이어질 때마다 B-52와 B-1B, F-22 같은 전략 자산의 한반도 전개를 이끌었고, 2022년 대한민국 공군이 뽑은 공군을 빛낸 인물 특별 부문에 선정되었습니다.\\n\\n'
      '본토가 갈라진 뒤 그는 오산과 군산의 비행단을 한국군에 넘기는 협상을 직접 이끌었습니다. 이제 그는 한국 공군의 참모로 같은 활주로를 지킵니다.')
open(R + 'localisation/korean/TFRKPHN_usaf_l_korean.yml', 'a', encoding='utf-8', newline='\n').write(
    f' KOR_TFRKPHN_scott_pleus:0 "스콧 플로이스"\n KOR_TFRKPHN_scott_pleus_desc:0 "{PL}"\n TFRKPHN_scott_pleus_air_chief:0 "스콧 플로이스"\n')
