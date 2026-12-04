# 이정현 이야기(내전): 현역 장군 셋이 전사, 중상, 부상 전역으로 빠지고 예비역 셋이 돌아온다
# (2026-12-04 19시 58분 사용자 "내전 루트에서 현역 장군들 몇명을 은퇴시키고 사망이나 부상등으로 하고 그 자리를 예비역으로").
# 인물은 모두 본편(TFR/KP) 인물과 그림을 쓴다: 고창준 KOR_go_chang_jun_char, 손식 KOR_son_sik_char, 곽종근 KOR_kuak_jong_kun_char,
# 남영신 KOR_nam_young_sin_char, 김용우 KOR_kim_yong_woo_char, 박찬주 KOR_park_chan_ju_char (김용우, 박찬주는 본편 깃발 KOR_retired_generals_are_comming_flag 가 있어야 보인다).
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
IN = ['KOR_nam_young_sin_char', 'KOR_kim_yong_woo_char', 'KOR_park_chan_ju_char']
eff = ' '.join(f'if = {{ limit = {{ has_character = {c} }} {c} = {{ retire = yes }} }}' for c in OUT)
rec = ' '.join(f'if = {{ limit = {{ NOT = {{ has_character = {c} }} }} recruit_character = {c} }}' for c in IN)
open(R + 'events/TFRKPHN_ljh_gen_events.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 이정현 이야기(내전): 빈 지휘소. tools/hmp/ljh_gen.py 가 만든다.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7459
	title = tfrkphn.7459.t
	desc = tfrkphn.7459.d
	picture = GFX_TFRKPHN_ph_7337	# 임시
	is_triggered_only = yes
	fire_only_once = yes
	option = {{
		name = tfrkphn.7459.a
		custom_effect_tooltip = TFRKPHN_ljh_gen_tt
		hidden_effect = {{
			{eff}
			set_country_flag = KOR_retired_generals_are_comming_flag	# 본편 예비역 장성(김용우, 박찬주)이 보이게
			set_country_flag = TFRKPHN_ljh_reserve
			{rec}
		}}
	}}
}}
''')
D = """계룡 임시 사령부의 상황판에는 지휘관 이름표가 붙어 있던 자리마다 빈칸이 생겨 있었다. 작전참모가 빈칸을 하나씩 짚으며 보고했다.

제2작전사령관 고창준 장군은 대전 남쪽 방어선에서 전사했다. 사령부가 포격을 받았을 때 그는 지하 지휘소로 내려가지 않고 통신실에 남아 있었다고 했다. 지상작전사령관 손식 장군은 후퇴하던 차량 행렬이 공격을 받으면서 중상을 입었다. 목숨은 건졌지만 다시 지휘봉을 잡기는 어렵다는 것이 군의관의 판단이었다. 특수전사령관 곽종근 장군은 부상에서 회복하는 중이었으나 본인이 먼저 전역을 신청했다.

남은 현역 장성들로는 전선을 다 메울 수 없었다. 국방 담당 참모가 명단 한 장을 내밀었다. 이미 군복을 벗은 사람들의 이름이었다.

맨 위에는 남영신의 이름이 있었다. 육군참모총장을 지내고 전역한 그는 이미 구국군을 이끌고 서울로 올라가 있었다. 그 아래에 전 육군참모총장 김용우와 전 제2작전사령관 박찬주의 이름이 있었다. 둘 다 오래전에 군복을 벗은 사람들이었다.

이정현은 명단을 오래 들여다보았다. 예비역을 다시 불러들이면 군은 또 한 번 정치 한가운데로 들어오게 된다. 그러나 지금은 군이 없으면 정부도 없었다. 그는 세 사람에게 소집 통지서를 보내라고 했다."""
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
open(R + 'localisation/korean/TFRKPHN_ljh_gen_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
 'l_korean:\n # [안내] 이정현 이야기(내전): 빈 지휘소. tools/hmp/ljh_gen.py 가 만든다.\n'
 ' tfrkphn.7459.t:0 "빈 지휘소"\n'
 f' tfrkphn.7459.d:0 "{esc(D)}"\n'
 ' tfrkphn.7459.a:0 "소집 통지서를 보낸다."\n'
 ' TFRKPHN_ljh_gen_tt:0 "§R고창준(전사), 손식(중상), 곽종근(부상 전역)§!이 지휘관 명단에서 빠집니다.\\n§G남영신, 김용우, 박찬주§!가 예비역에서 돌아옵니다."\n')
print('ok', len(D.replace('\n', '')))
