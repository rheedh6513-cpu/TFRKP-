# [안내] 조갑제 칼럼 사건 7587 「항복문서」 (사용자 2026-12-09 12시 45분 "예전에쓴 조갑제 논평 거기다넣어").
# 안철수 루트, 2028년 4월 12일 총선 120일 전(2027-12-14)에 뜬다. 칼럼 글은 Claude가 2024년 이후 조갑제 문체로 쓴 것.
# 그림: tools/cho_gj/pics.py 의 GFX_TFRKPHN_ph_cho_gj_2 (책장 앞 인터뷰).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
HDR = '# [안내] 조갑제 칼럼 사건. tools/cho_gj/event.py 가 만든다.\n'

def wr(p, s, bom=False):
    with open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n') as f: f.write(s)

T = '항복문서'
D = ('12월 14일 아침, 조갑제닷컴에 칼럼 한 편이 올라왔다. 제목은 \'음모론은 패배를 미리 써 둔 항복문서다\'였다. 점심 무렵에는 기사가 마흔 개 넘게 붙었고, 보수 유튜브 채널 몇 곳이 생방송으로 글을 읽으며 욕을 했다.\n\n'
     '§Y4월 12일 총선까지 꼭 120일 남았다. 중앙선관위가 어제 발표한 사전투표소는 3,565곳이다. 이 숫자를 의심하는 사람들이 광화문에 다시 모였다. 경찰 추산 2,000명이다. 숫자가 줄었다. 줄어든 것은 사람만이 아니다. 논리도, 품위도, 염치도 줄었다.\n\n'
     '부정선거 음모론은 선거를 하기도 전에 패배를 인정하는 문서이다. 이길 자신이 있는 정당은 투표함을 의심하지 않는다. 투표함을 의심하는 정당은 유권자를 의심하는 것이고, 유권자를 의심하는 정당은 민주공화정을 부정하는 것이다.\n\n'
     '멍청한 극우는 영악한 극좌에게 가장 좋은 선거운동원이다. 극우가 광장에서 소리를 지를수록 극좌는 국회에서 의석을 줍는다. 두 세력은 서로를 먹고 산다.\n\n'
     '보수가 살 길은 하나다. 헌법, 사실, 상식. 이 세 가지로 무장한 사람을 공천하는 것이다. 음모론자와 손을 끊지 못하는 당권파부터 정리해야 중원이 열린다. 정리하지 못하면 4월 12일 밤, 보수는 또 개표 방송을 보며 기계 탓을 하고 있을 것이다.§!\n\n'
     '대통령실 디지털 행정관 남은 칼럼을 출력해 국정 백신 센터 로그 옆에 붙였다. 중원이라는 낱말에 형광펜을 그었다. 그 자리를 차지하겠다고 나선 지 4년째인 정부였다.')
A = '중원은 비어 있지 않다.'
TT = '§Y국정 백신 센터§!: 정치 위험도 §G-3§!'

EV = HDR + f'''add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7587
	title = tfrkphn.7587.t
	desc = tfrkphn.7587.d
	picture = GFX_TFRKPHN_ph_cho_gj_2
	is_triggered_only = yes
	fire_only_once = yes
	option = {{
		name = tfrkphn.7587.a
		custom_effect_tooltip = tfrkphn.7587.a_tt
		hidden_effect = {{ if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_sec_open }} add_to_variable = {{ TFRKPHN_ahn_v3 = -3 }} TFRKPHN_ahn_sec_refresh = yes }} }}
	}}
}}
'''
ON = HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree date > 2027.12.13 NOT = { has_country_flag = TFRKPHN_cho_gj_7587 } }
				set_country_flag = TFRKPHN_cho_gj_7587
				country_event = { id = tfrkphn.7587 }
			}
		}
	}
}
'''
def esc(s): return s.replace('\n', '\\n')
wr('events/TFRKPHN_cho_gj_events.txt', EV)
wr('common/on_actions/TFRKPHN_cho_gj_on_actions.txt', ON)
wr('localisation/korean/TFRKPHN_cho_gj_l_korean.yml',
   'l_korean:\n # [안내] tools/cho_gj/event.py 가 만든다. Claude가 쓴 글 (조갑제 2024년 이후 문체).\n'
   f' tfrkphn.7587.t:0 "{T}"\n tfrkphn.7587.d:0 "{esc(D)}"\n tfrkphn.7587.a:0 "{A}"\n tfrkphn.7587.a_tt:0 "{TT}"\n', bom=True)
print('ok')
