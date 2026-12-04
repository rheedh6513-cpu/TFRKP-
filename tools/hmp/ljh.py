# 홍문표를 이정현 이야기(더미)에 넣는다 (2026-12-04 19시 20분 사용자 "이정현쪽에 지금만든거 더미로", "늙어서 대통령은 안한다고").
# 국회 폭발 뒤 계룡에 모인 생존자 가운데 가장 선수가 높은 홍문표가 대통령은 사양하고 이정현을 밀며, 총리로 곁을 지킨다.
# 이정현 중점 TFRKPHN_ljh_02 가 사건 7457 을 부른다. 글과 선택지는 더미. 다시 돌려도 된다 (# hmp_ljh 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# hmp_ljh'
p = 'common/national_focus/TFRKPHN_ljh_focus.txt'
t = open(R + p, encoding='utf-8-sig', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
i = t.index('id = TFRKPHN_ljh_02'); a = 'completion_reward = { add_political_power = 25 }'; j = t.index(a, i)
if M not in t:
    t = t[:j] + 'completion_reward = { add_political_power = 25 country_event = { id = tfrkphn.7457 days = 1 } }\t' + M + t[j + len(a):]
    open(R + p, 'w', encoding='utf-8', newline='').write(t)
open(R + 'events/TFRKPHN_hmp_ljh_events.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 이정현 이야기 (더미): 계룡의 노인 홍문표. tools/hmp/ljh.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7457
	title = tfrkphn.7457.t
	desc = tfrkphn.7457.d
	picture = GFX_TFRKPHN_hmpp_elder
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7457.a
		custom_effect_tooltip = TFRKPHN_ljh_hmp_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_hmp if = { limit = { NOT = { has_idea = TFRKPHN_hong_moon_pyo_HM } } add_ideas = TFRKPHN_hong_moon_pyo_HM } }
	}
	option = {
		name = tfrkphn.7457.b
		add_political_power = 50
	}
}
''')
D = """계룡 임시 청사의 회의실에는 의자가 남아돌았다. 국회에서 살아 나온 사람은 손가락으로 셀 만큼이었고, 그나마 절반은 회의에 나오지 않았다.

맨 끝자리에 홍문표가 앉아 있었다. 여든을 넘긴 그는 원래 이런 자리에 앉을 사람이 아니었다. 충청에서 다음 대통령감으로 꼽히던 사람들은 숙청과 국회 폭발 속에 하나도 남지 않았다. 도지사도, 젊은 재선 의원들도, 당 대표를 노리던 중진들도 이름만 남았다. 빈자리를 세다 보니 마지막에 남은 사람이 그였다. 어쩌다 보니 그는 충청의 사실상 지도자가 되어 있었다.

계룡에 모인 피란민 대표들은 날마다 그를 찾아와 결정을 물었고, 그는 묻는 대로 답했다. 원해서 맡은 자리가 아니었지만 대신 맡겠다는 사람도 없었다.

회의가 시작되자 누군가 이제 그가 나서야 한다고 말했다. 홍문표는 고개를 저었다. 자기는 너무 늙었고, 이 나라를 다시 세우는 데는 십 년이 넘게 걸릴 텐데 그 끝을 볼 자신이 없다고 했다. 대통령은 끝을 볼 사람이 해야 한다는 것이었다.

그는 대신 이정현을 바라보았다. 절대 이길 수 없는 곳에서 끝까지 출마했던 사람이라면, 아무도 나서지 않는 지금도 나설 거라고 했다. 자기는 그 옆에서 서류를 들겠다고 했다. 큰 그림은 젊은 사람이 그리고, 예산서는 늙은이가 끝까지 읽으면 된다는 것이었다.

회의가 끝나고 두 사람은 청사 뒤편 운동장을 한 바퀴 걸었다. 무슨 말을 나눴는지는 아무도 듣지 못했다."""
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
open(R + 'localisation/korean/TFRKPHN_hmp_ljh_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
 'l_korean:\n # [안내] 이정현 이야기 (더미): 계룡의 노인. tools/hmp/ljh.py 가 만든다.\n'
 ' tfrkphn.7457.t:0 "계룡의 노인"\n'
 f' tfrkphn.7457.d:0 "{esc(D)}"\n'
 ' tfrkphn.7457.a:0 "서류는 노인에게 맡긴다."\n'
 ' tfrkphn.7457.b:0 "혼자 짊어진다."\n'
 ' TFRKPHN_ljh_hmp_tt:0 "§Y홍문표§!가 국무총리가 됩니다. 대통령 자리는 맡지 않습니다."\n')
print('ok', len(D.replace('\n', '')))
