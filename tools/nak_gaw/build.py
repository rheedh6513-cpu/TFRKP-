# 이낙연 루트: 방일에서 돌아오는 길에 중국이 대만을 친다 (양안전쟁). 사건 7515 「무너진 이상」.
# 사용자 2026-12-05 21시 48분 "방일에 나서고 돌아오는길에", 21시 51분 "선택지는 홍준표 개입처럼 이상이 무너지고,
#   한국은 전쟁에 참여하는것도 본편 이재명같은 대한민국의 양안전쟁 참전으로만 진짜 전쟁대신", "양안전쟁은 무조건 중국이 일으키게".
# 그래서 대아대전을 여는 대신 본편 이재명 양안전쟁 줄기(KOR_lee_ideals_collapsed -> KOR_lee_overseas_dispatch / KOR_lee_neutral)의 효과를 그대로 쓴다.
#   파병: 본편 깃발 KOR_lee_has_intervened_in_taiwan_flag 와 대만 수호 변수, 본편 사건 가운데 이재명 이름이 없는 것만.
#   이 깃발 덕에 전쟁이 끝나면 본편이 KOR_lee_taiwan_war_victory(_supported) / defeat(_supported) 를 세워 준다 -> 네 갈래.
# 언제: 양안전쟁(PRC_ongoing_taiwan_war)이 시작된 뒤, 방일을 마쳤으면 사흘 뒤. 방일을 아직 못 했으면 전쟁 30일째에 그냥 뜬다.
# 전쟁은 반드시 중국이 일으킨다 (사용자 21시 51분 "양안전쟁은 무조건 중국이 일으키게"): 방일을 끝내면 이틀 뒤 중국에게 TFR 원작 사건 china.124
#   (A Cardinal Solution to the Problem: 양안전쟁 트리를 불러 「마오가 시작한 일을 끝내라」까지 끝내 대만에 선전포고)를 건다. TFR 3350890356 events/TFR_events_PRC.txt.
import os, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
def W(p, s, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='').write(s.replace('\r\n', '\n').replace('\n', '\r\n'))
if os.path.exists(R + 'common/scripted_effects/TFRKPHN_nak_gaw_scripted_effects.txt'): os.remove(R + 'common/scripted_effects/TFRKPHN_nak_gaw_scripted_effects.txt')
TWG = '''set_variable = { KOR_taiwan_guardian_public_opinion_var = 0 }
			clr_country_flag = KOR_twg_taipei_chi_control clr_country_flag = KOR_twg_taipei_prc_control
			clr_country_flag = KOR_twg_taichung_chi_control clr_country_flag = KOR_twg_taichung_prc_control
			clr_country_flag = KOR_twg_tainan_chi_control clr_country_flag = KOR_twg_tainan_prc_control
			clr_country_flag = KOR_twg_okinawa_jap_control clr_country_flag = KOR_twg_okinawa_prc_control
			if = { limit = { CHI = { controls_state = 1148 } } set_country_flag = KOR_twg_taipei_chi_control } else_if = { limit = { PRC = { controls_state = 1148 } } set_country_flag = KOR_twg_taipei_prc_control }
			if = { limit = { CHI = { controls_state = 1149 } } set_country_flag = KOR_twg_taichung_chi_control } else_if = { limit = { PRC = { controls_state = 1149 } } set_country_flag = KOR_twg_taichung_prc_control }
			if = { limit = { CHI = { controls_state = 1150 } } set_country_flag = KOR_twg_tainan_chi_control } else_if = { limit = { PRC = { controls_state = 1150 } } set_country_flag = KOR_twg_tainan_prc_control }
			if = { limit = { JAP = { controls_state = 526 } } set_country_flag = KOR_twg_okinawa_jap_control } else_if = { limit = { PRC = { controls_state = 526 } } set_country_flag = KOR_twg_okinawa_prc_control }'''
W('events/TFRKPHN_nak_gaw_events.txt', f'''# [안내] tools/nak_gaw/build.py 가 만든다. 양안전쟁이 터지면 (방일을 마쳤으면 귀국길에).
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7515
	title = tfrkphn.7515.t
	desc = tfrkphn.7515.d
	picture = GFX_TFRKPHN_nak_return
	is_triggered_only = yes
	fire_only_once = yes
	immediate = {{ add_stability = -0.15 }}	# 본편 「무너진 이상」
	option = {{	# 파병 (본편 KOR_lee_overseas_dispatch)
		name = tfrkphn.7515.a
		add_stability = -0.1
		add_war_support = -0.1
		set_rule = {{ can_send_volunteers = yes }}
		set_country_flag = KOR_lee_has_intervened_in_taiwan_flag
		custom_effect_tooltip = TFRKPHN_nak_tw_join_tt
		hidden_effect = {{
			set_country_flag = TFRKPHN_nak_tw_join
			{TWG}
			country_event = {{ id = korea.512 days = 10 }}
			news_event = {{ id = kor_news.36 days = 2 }}
			country_event = {{ id = korea.769 days = 11 }}
			country_event = {{ id = korea.598 days = 300 }}
			country_event = {{ id = korea.579 days = 600 }}
			news_event = {{ id = kor_news.7 days = 13 }}
		}}
		ai_chance = {{ factor = 1 }}
	}}
	option = {{	# 중립 (본편 KOR_lee_neutral)
		name = tfrkphn.7515.b
		add_stability = 0.05
		add_war_support = 0.05
		custom_effect_tooltip = TFRKPHN_nak_tw_neutral_tt
		hidden_effect = {{ set_country_flag = TFRKPHN_nak_tw_neutral }}
		ai_chance = {{ factor = 1 }}
	}}
}}
''')
W('common/on_actions/TFRKPHN_nak_gaw_on_actions.txt', '''# [안내] tools/nak_gaw/build.py 가 만든다. 양안전쟁이 터지면 사건 7515.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { has_focus_tree = TFRKPHN_nak_tree has_global_flag = PRC_ongoing_taiwan_war NOT = { has_global_flag = PRC_taiwan_war_won } NOT = { has_global_flag = PRC_taiwan_war_lost } NOT = { has_country_flag = TFRKPHN_nak_tw_fired } }
				add_to_variable = { TFRKPHN_nak_tw_days = 1 }
				if = { limit = { OR = { has_completed_focus = TFRKPHN_nak_b01_09 check_variable = { TFRKPHN_nak_tw_days > 29.5 } } }
					set_country_flag = TFRKPHN_nak_tw_fired
					country_event = { id = tfrkphn.7515 days = 3 }
				}
			}
		}
	}
}
''')
EV = ('무너진 이상',
 '도쿄를 떠난 공군 1호기가 동해 위를 지날 무렵, 부속실장이 쪽지 한 장을 들고 집무칸 문을 두드렸다. 대통령은 방일 결과를 정리하던 원고에서 눈을 떼지 않은 채 쪽지를 받았다. 두 줄이었다. 중국군, 대만 본섬 상륙 개시. 타이베이 상공에 미사일.\n\n'
 '기내 화면에서 방송사들이 같은 영상을 되풀이했다. 해협 위로 연기가 올랐고, 중국 국방부 대변인이 통일을 가로막는 분리주의 세력을 쓸어 내겠다고 읽었다. 전쟁을 시작한 쪽은 베이징이었다. 원고 맨 위에 적어 둔 제목은 한일 관계의 새 출발이었고, 다음 장에는 방중 일정표가 끼워져 있었다.\n\n'
 '안보실장이 위성 전화를 들고 들어왔다. 도쿄와 타이베이에서는 함께해 달라는 요청이 왔고, 베이징에서는 한국이 끼어들지 않기를 바란다는 전갈이 왔다. 베이징과 도쿄를 잇는 다리가 되겠다던 연성강국의 원고는, 이제 어느 쪽 끝에도 닿지 않았다.\n\n'
 '대통령은 원고를 덮었다. 서울까지 남은 시간은 한 시간 반이었다. 공항에 내리기 전에 답을 정해야 했다.',
 '대만에 부대를 보낸다', '전쟁에 끼어들지 않는다')
L = ['l_korean:', ' # [안내] tools/nak_gaw/build.py 가 만든다. 글은 Claude가 쓴 것.',
 f' tfrkphn.7515.t:0 "{EV[0]}"', f' tfrkphn.7515.d:0 "{esc(EV[1])}"', f' tfrkphn.7515.a:0 "{EV[2]}"', f' tfrkphn.7515.b:0 "{EV[3]}"',
 ' TFRKPHN_nak_tw_join_tt:0 "본편 이재명 정부처럼 §Y양안전쟁에 파병§!합니다. 선전포고 없이 부대를 보내 대만을 돕습니다.\\n전쟁이 끝나면 §Y개입 승리§! 또는 §Y개입 패배§! 갈래로 나아갑니다."',
 ' TFRKPHN_nak_tw_neutral_tt:0 "어느 쪽에도 부대를 보내지 않고 §Y중립§!을 지킵니다.\\n전쟁이 끝나면 §Y중립 승리§! 또는 §Y중립 패배§! 갈래로 나아갑니다."',
 ' TFRKPHN_nak_gaw_soon_tt:0 "§R귀국길에 중국이 대만을 칩니다.§! 양안전쟁이 시작됩니다."']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§' for ch in s), s
W('localisation/korean/TFRKPHN_nak_gaw_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
# 방일: 이틀 뒤 중국이 대만을 친다 (china.124). 사건 7515 는 전쟁이 시작된 뒤 on_actions 가 부른다
p = R + 'common/national_focus/TFRKPHN_nak_focus.txt'; s = open(p, encoding='utf-8', newline='').read()
s = s.replace('\t\t\tcustom_effect_tooltip = TFRKPHN_nak_gaw_soon_tt\r\n\t\t\tcountry_event = { id = tfrkphn.7515 days = 3 }\t# 귀국길에 대아대전 (tools/nak_gaw)\r\n', '')
a = '\t\t\t\tJAP = { add_opinion_modifier = { target = KOR modifier = TFRKPHN_nak_visit_jp_trade } }\r\n\t\t\t}\r\n'
b = a + '\t\t\tcustom_effect_tooltip = TFRKPHN_nak_gaw_soon_tt\r\n\t\t\thidden_effect = { if = { limit = { country_exists = PRC NOT = { has_global_flag = PRC_ongoing_taiwan_war } NOT = { has_global_flag = PRC_taiwan_war_won } NOT = { has_global_flag = PRC_taiwan_war_lost } } PRC = { country_event = { id = china.124 days = 2 } } } }\t# 중국이 반드시 대만을 친다 (tools/nak_gaw)\r\n'
if b not in s:
    assert a in s; s = s.replace(a, b, 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
Image.open(R + 'tools/nak_gaw/src_return.jpg').convert('RGB').crop((0, 30, 640, 350)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_nak_return.png')
subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_nak_return.png'], check=True)
W('interface/TFRKPHN_nak_gaw.gfx', '# [안내] tools/nak_gaw/build.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_nak_return" texturefile = "gfx/event_pictures/TFRKPHN_nak_return.png" }\n}\n')
print('ok')
