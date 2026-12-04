# 미국 내전으로 본편 「주한미군」(korea.192, 미 8군 편입)이 뜨면 사흘 뒤 미 7공군 편입 사건 7462를 띄운다
# (사용자 2026-12-04 23시 43분 "미국 내전나면 본편의 미육군 편입이벤처럼 미공군 관련 이벤도나오게").
# 사실: 주한 미 7공군 사령부는 오산, 51전투비행단(오산, F-16과 A-10), 8전투비행단(군산, F-16).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
D = ("본토의 내전 소식이 전해진 지 사흘째, 오산 공군기지 활주로에서는 비행기가 한 대도 뜨지 않았다. 주한 미 7공군 사령부에는 워싱턴에서 서로 다른 명령이 두 통 와 있었다. 한쪽은 귀환하라고 했고, 다른 쪽은 기지를 지키라고 했다. 어느 명령서에 적힌 서명도 사령부 사람들에게는 낯설었다.\n\n"
     "육군은 이미 결정을 내렸다. 8군이 한국군 지휘 아래로 들어갔다는 소식이 기지에 퍼지자 조종사 대기실의 공기가 바뀌었다. 군산의 8전투비행단에서도 같은 이야기가 돌았다. 돌아갈 곳이 어디인지 아무도 확실히 말하지 못했다. 연료와 부품은 이미 한국 공군 보급창에서 받아 쓰고 있었고, 정비사들의 가족 상당수는 기지 밖 송탄과 평택에 살았다.\n\n"
     "7공군 사령관은 합동참모본부에 면담을 청했다. 그는 회의실에 앉자마자 숫자부터 꺼냈다. 오산의 51전투비행단과 군산의 8전투비행단, F-16 전투기와 A-10 공격기, 그리고 조종사와 정비사 수천 명이었다. 그는 이 비행기들이 본토의 어느 편 싸움에도 쓰이지 않기를 바란다고 했다. 한반도의 하늘을 지키는 데 쓰인다면 부하들도 받아들일 것이라고 했다.\n\n"
     "합참의장은 공군참모총장과 눈을 마주쳤다. 활주로와 격납고는 이미 한국 땅에 있었다. 남은 것은 동체에 그려진 표식을 어떻게 할지, 그리고 조종석에 누구를 앉힐지였다.\n\n"
     "그날 밤 기지 정문 앞 송탄 거리의 식당들은 평소보다 일찍 문을 닫았다. 격납고에서는 정비사들이 이튿날 비행 계획표를 벽에 붙였다. 기체 번호와 정비 시간은 빼곡했지만 출격 칸은 비어 있었다. 그 칸을 누가 채울지는 서울에서 정할 일이었다.")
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
