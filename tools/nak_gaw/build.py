# 이낙연 루트: 방일에서 돌아오는 길에 대아대전이 터진다 (사용자 2026-12-05 20시 52분 "방일하던중 대아대전터짐", 21시 48분 "방일에 나서고 돌아오는길에").
# 방일(중점 9)을 끝내면 사흘 뒤 사건 7515 「귀국길」: 중국이 일본에 선전포고(대아대전 시작). 선택지로 개입과 중립을 고른다.
# 방중(중점 10, 비용 100)은 가짜 칸이라 그대로 둔다. 네 갈래(개입/중립 x 승/패) 중점은 아직 없다: 깃발 TFRKPHN_nak_gaw_join / TFRKPHN_nak_gaw_neutral 만 남긴다.
# 기준: 실존 인물에게 지어낸 죄 없음, 지어낸 말은 따옴표 없이. 몸글은 해라체.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
def W(p, s, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='').write(s.replace('\r\n', '\n').replace('\n', '\r\n'))
W('common/scripted_effects/TFRKPHN_nak_gaw_scripted_effects.txt', '''# [안내] tools/nak_gaw/build.py 가 만든다. 이낙연 루트 대아대전 시작 (본편 TFRKP_GAW_timer_clear_effect 에서 중국 쪽 부분만).
TFRKPHN_nak_gaw_start = {
	if = { limit = { NOT = { has_global_flag = TFRKP_GAW_is_started_flag } }
		set_global_flag = TFRKP_GAW_is_started_flag
		set_country_flag = KOR_great_asia_war
		if = { limit = { country_exists = PRC }
			PRC = {
				remove_mission = PRC_korean_war_joining
				if = { limit = { country_exists = JAP NOT = { has_war_with = JAP } } declare_war_on = { target = JAP type = annex_everything } }
				country_event = { id = china.1008 hours = 6 }
				PRC_gaw_start = yes
			}
		}
	}
}
''')
EV = ('귀국길',
 '도쿄를 떠난 공군 1호기가 동해 위를 지날 무렵, 부속실장이 쪽지 한 장을 들고 집무칸 문을 두드렸다. 대통령은 방일 결과를 정리하던 원고에서 눈을 떼지 않은 채 쪽지를 받았다. 두 줄이었다. 중국이 일본에 선전포고. 오키나와와 규슈의 기지에 미사일.\n\n'
 '기내 화면에서 방송사들이 같은 영상을 되풀이했다. 이틀 전 그가 악수했던 총리의 관저 앞에 기자들이 몰려 있었고, 동중국해 위로 연기가 올랐다. 원고 맨 위에 적어 둔 제목은 한일 관계의 새 출발이었다.\n\n'
 '안보실장이 위성 전화를 들고 들어왔다. 도쿄에서는 동맹으로서 함께해 달라는 요청이 왔고, 베이징에서는 한국이 이 전쟁에 끼어들지 않기를 바란다는 전갈이 왔다. 방중 일정표는 아직 책상 위에 있었다. 서울까지 남은 시간은 한 시간 반이었다.\n\n'
 '대통령은 원고를 덮었다. 연성강국이라는 말이 표지에 그대로 남아 있었다.',
 '동맹과 함께 싸운다', '전쟁에 끼어들지 않는다')
W('events/TFRKPHN_nak_gaw_events.txt', f'''# [안내] tools/nak_gaw/build.py 가 만든다. 중점 9 「방일」이 사흘 뒤 부른다.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7515
	title = tfrkphn.7515.t
	desc = tfrkphn.7515.d
	picture = GFX_TFRKPHN_nak_return	# 사용자 사진 (21시 49분)
	is_triggered_only = yes
	fire_only_once = yes
	immediate = {{ hidden_effect = {{ TFRKPHN_nak_gaw_start = yes }} }}
	option = {{
		name = tfrkphn.7515.a
		custom_effect_tooltip = TFRKPHN_nak_gaw_join_tt
		add_war_support = 0.10
		hidden_effect = {{
			set_country_flag = TFRKPHN_nak_gaw_join
			TFRKPHN_pdto_sure = yes
			if = {{ limit = {{ country_exists = PRC NOT = {{ has_war_with = PRC }} }} declare_war_on = {{ target = PRC type = annex_everything }} }}
		}}
		ai_chance = {{ factor = 1 }}
	}}
	option = {{
		name = tfrkphn.7515.b
		custom_effect_tooltip = TFRKPHN_nak_gaw_neutral_tt
		add_stability = 0.05
		add_war_support = -0.05
		hidden_effect = {{ set_country_flag = TFRKPHN_nak_gaw_neutral }}
		ai_chance = {{ factor = 1 }}
	}}
}}
''')
L = ['l_korean:', ' # [안내] tools/nak_gaw/build.py 가 만든다. 글은 Claude가 쓴 것.',
 f' tfrkphn.7515.t:0 "{EV[0]}"', f' tfrkphn.7515.d:0 "{esc(EV[1])}"', f' tfrkphn.7515.a:0 "{EV[2]}"', f' tfrkphn.7515.b:0 "{EV[3]}"',
 ' TFRKPHN_nak_gaw_join_tt:0 "§Y태평양 쪽 동맹(PDTO)§!에 들어가 §R중국에 선전포고§!합니다.\\n개입 갈래로 나아갑니다."',
 ' TFRKPHN_nak_gaw_neutral_tt:0 "어느 동맹에도 들지 않고 §Y중립§!을 지킵니다.\\n중립 갈래로 나아갑니다."',
 ' TFRKPHN_nak_gaw_soon_tt:0 "§R귀국길에 대아대전이 터집니다.§!"']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§' for ch in s), s
W('localisation/korean/TFRKPHN_nak_gaw_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
p = R + 'common/national_focus/TFRKPHN_nak_focus.txt'; s = open(p, encoding='utf-8', newline='').read()
a = '\t\t\t\tJAP = { add_opinion_modifier = { target = KOR modifier = TFRKPHN_nak_visit_jp_trade } }\r\n\t\t\t}\r\n'
b = a + '\t\t\tcustom_effect_tooltip = TFRKPHN_nak_gaw_soon_tt\r\n\t\t\tcountry_event = { id = tfrkphn.7515 days = 3 }\t# 귀국길에 대아대전 (tools/nak_gaw)\r\n'
if b not in s:
    assert a in s; s = s.replace(a, b, 1); open(p, 'w', encoding='utf-8', newline='').write(s)
from PIL import Image
import subprocess
Image.open(R + 'tools/nak_gaw/src_return.jpg').convert('RGB').crop((0, 30, 640, 350)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_nak_return.png')
subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_nak_return.png'], check=True)
W('interface/TFRKPHN_nak_gaw.gfx', '# [안내] tools/nak_gaw/build.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_nak_return" texturefile = "gfx/event_pictures/TFRKPHN_nak_return.png" }\n}\n')
print('ok')
