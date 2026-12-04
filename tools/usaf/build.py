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
