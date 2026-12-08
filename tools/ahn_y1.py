# 안철수 루트 1년차 (2026-12-08 사용자 "이렇게하고"). 사건 7560 「여소야대」가 계통도를 가른다.
#  선택지 1 연합내각 -> 깃발 TFRKPHN_ahn_line_coal (연합 계통, 새정치)
#  선택지 2 통합내각 -> 깃발 TFRKPHN_ahn_line_unity (통합 계통, 실용 연대)
#  계통 첫 칸: y1a 「원내대표의 의석표」(연합, 권은희) / y1b 「비서실장의 달력」(통합, 이태규). 고르지 않은 쪽은 잠긴 채 보인다.
#  연차 보고 7563 「패치 노트 1.0」: 국정 백신 센터가 열리고 300일 뒤.
#  국정 백신 센터가 열리기 전에 고르면 깃발만 세우고, 센터가 열릴 때(TFRKPHN_ahn_sec_init) 유지도와 위험도에 반영한다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
V = 'TFRKPHN_ahn_'
MARK = '# ahn_y1'

EV = {}
EV[7560] = ('여소야대', '''취임 한 달째 밤, 비서실장 이태규는 국회 의석표를 세 번째로 다시 셌다. 연합의 의석은 전체의 4분의 1이 되지 않았다. 법안 하나를 넘기려면 거대 양당 가운데 한쪽이 손을 들어 줘야 했다.

열한 시에 권은희 원내대표의 전화가 왔다. "실장님, 내일 아침에 국민의힘 원내대표를 만나요. 그쪽 첫 조건은 장관 자리일 거예요. 두 자리쯤." 이태규는 수첩에 둘이라고 적었다. "정의당은요?" 권은희가 잠깐 말이 없었다. "아까 심 위원장님 쪽에서 연락 왔어요. 국민의힘 사람이 한 명이라도 입각하면 연합은 거기서 끝이라고요."

집무실 불은 아직 켜져 있었다. 대통령은 책상에 국회 의석 분포도와 정당별 지지율 표를 펼쳐 놓고 있었다. 이태규가 의석표를 내려놓자 대통령이 두 장을 번갈아 가리켰다.

"통합내각을 하면 국회는 쉬워지겠죠. 그 대신 연합이 흔들리고." 대통령은 의자에 등을 기댔다. "2012년에 저 한 번 물러났잖아요. 단일화하겠다고. 그때 배운 게 하나 있어요. 연합은 서명 한 번으로 유지되는 게 아니에요. 매주 다시 맞춰야 해요. 백신처럼."

이태규는 메모 두 장을 꺼냈다. 한 장에는 정의당 출신 장관 후보 둘이, 다른 한 장에는 국민의힘 온건파 후보 둘의 이름이 적혀 있었다. 대통령은 두 장을 나란히 놓고 오래 보았다. 창밖으로 청와대 앞길의 가로등이 하나씩 꺼지고 있었다.''')
EV[7561] = ('원내대표의 의석표', '''국민의당 원내행정실의 막내 행정관 서는 원내대표실 화이트보드를 아침마다 새로 썼다. 왼쪽에는 이번 달 본회의에 올릴 법안, 오른쪽에는 법안마다 찬성을 기대할 수 있는 의석 수였다. 연합 의석만으로는 어느 법안도 과반에 닿지 않았다.

권은희 원내대표는 그 숫자를 보고도 표정이 바뀌지 않았다. 통합내각은 하지 않기로 했다. 장관 자리를 내주고 국민의힘의 표를 한꺼번에 사 오는 길은 닫혔다. 남은 길은 하나였다. 법안마다 따로 표를 구하는 것이었다.

"흡수되려고 여기 온 게 아니잖아요." 권은희가 화이트보드 앞에서 말했다. "법안마다 다수를 새로 만들면 돼요. 이건 민주당하고, 이건 국민의힘하고. 어떤 건 둘 다하고." 서는 그 말을 들으며 오른쪽 칸 숫자 옆에 작은 글씨로 정당 이름을 적어 넣었다. 법안마다 짝이 달랐다.

첫 주에는 거절이 많았다. 민주당은 연합이 결국 보수 쪽으로 갈 것이라고 의심했고, 국민의힘은 연합이 정의당에 끌려다닌다고 비웃었다. 권은희는 상임위원회 간사들을 한 사람씩 찾아갔다. 점심을 세 번 먹은 날도 있었다.

둘째 주 금요일 오후, 과학기술 인재 법안의 오른쪽 칸 숫자가 처음으로 과반을 넘었다. 민주당 의원 열둘과 국민의힘 의원 아홉이 함께 이름을 올렸다. 서가 그 숫자를 빨간 펜으로 동그라미 치자 권은희가 처음으로 웃었다. 그리고 바로 다음 줄의 법안을 가리켰다.''')
EV[7562] = ('비서실장의 달력', '''비서실장실 행정관 한은 이태규의 책상 위 달력을 정리하는 일을 맡았다. 달력은 종이였다. 실장은 휴대전화 일정표를 믿지 않았다. 지우면 흔적이 남지 않는다는 이유였다.

통합내각으로 가기로 한 다음 날부터 달력은 빽빽해졌다. 국민의힘 원내대표와의 조찬, 입각할 장관 후보 둘의 검증 일정, 정의당 지도부와의 면담. 한이 보기에 가장 어려운 칸은 마지막 것이었다. 정의당은 면담 날짜를 두 번 미뤘다.

국민의힘 원내대표는 장관 두 자리 말고도 조건을 하나 더 내밀었다. 첫 국정과제 발표에 자기 당의 노동 공약 하나를 넣어 달라는 것이었다. 이태규는 그 자리에서 답하지 않았다. 사무실로 돌아와 달력을 펴고, 발표 날짜까지 남은 칸을 세었다.

"단일화도 결국 달력 싸움이었어요." 이태규가 한에게 말했다. "날짜를 먼저 쥐는 쪽이 이겨요. 발표일은 우리가 정하고, 그 전에 정의당을 한 번 더 만나야 돼요." 한은 정의당 쪽 칸에 세 번째 날짜를 연필로 적었다.

세 번째 면담은 열렸다. 정의당 지도부는 연합을 당장 깨지는 않겠다고 했다. 다만 국민의힘 장관이 노동 법안을 맡는 순간 다시 이야기하자고 했다. 이태규는 고개를 끄덕였다. 그날 저녁 그는 달력의 국무회의 날짜에 동그라미를 쳤다. 동그라미 옆에는 작은 글씨로 정의당이라고 적혀 있었다.''')
EV[7563] = ('패치 노트 1.0', '''대통령실 디지털 행정관 남은 국정 백신 센터가 켜진 지 300일째 되는 날, 그동안의 로그를 처음부터 끝까지 출력했다. 종이는 생각보다 얇았다. 한 해 동안 쌓인 줄이 모두 들어가는 데 스무 장이 걸리지 않았다.

첫 줄은 국정 백신 센터를 시작했다는 기록이었다. 그 아래로 긴급 패치, 회귀 오류, 새 위협 탐지가 번갈아 이어졌다. 남은 회귀 오류 줄에 노란 형광펜을 그었다. 생각보다 많았다. 하나를 고치면 다른 데서 무엇인가가 튀어나왔다.

오후에 대통령이 행정관실에 들렀다. 출력물을 넘겨 보다가 맨 아래 장에서 손을 멈췄다. 남은 오늘 자 숫자를 맨 마지막 장에 손으로 적어 두었다. 국군 위험도 [?TFRKPHN_ahn_v1|0], 인재 위험도 [?TFRKPHN_ahn_v2|0], 정치 위험도 [?TFRKPHN_ahn_v3|0], 연합 유지도 [?TFRKPHN_ahn_net|0], 엔진 버전 1.[?TFRKPHN_ahn_ver|0].

대통령은 그 숫자를 오래 보았다. "처음 만든 백신도 이랬어요. 일 년 지나니까 고친 것보다 새로 나온 게 더 많았죠. 그래서 버전을 올린 거예요."

비서실장 이태규가 문간에서 다음 일정을 알렸다. 내년 지방선거 공천 회의였다. 권은희 원내대표가 이미 회의실에 와 있다고 했다.

대통령은 출력물을 남에게 돌려주며 표지에 제목을 하나 붙이라고 했다. 남은 볼펜으로 적었다. 패치 노트 1.0.''')
OPT = {7561: '첫 법안의 이름을 지운다. 다음 줄로.', 7562: '달력의 첫 칸에 동그라미를 친다.', 7563: '표지에 1.0이라고 적는다.'}

FOCUS = '''
	focus = {	# ahn_y1
		id = TFRKPHN_ahn_cheol_soo_y1a	# ahn_y1 연합 계통 첫 칸
		icon = GFX_goal_generic_political_pressure	# ahn_y1
		x = 0	# ahn_y1
		y = 1	# ahn_y1
		cost = 5	# ahn_y1
		prerequisite = { focus = TFRKPHN_ahn_cheol_soo_b01_01 }	# ahn_y1
		mutually_exclusive = { focus = TFRKPHN_ahn_cheol_soo_y1b }	# ahn_y1
		available = { has_country_flag = TFRKPHN_ahn_line_coal }	# ahn_y1
		ai_will_do = { factor = 1 }	# ahn_y1
		completion_reward = {	# ahn_y1
			add_political_power = 50	# ahn_y1
			custom_effect_tooltip = TFRKPHN_ahn_y1a_tt	# ahn_y1
			hidden_effect = { if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open } add_to_variable = { TFRKPHN_ahn_net = 5 } add_to_variable = { TFRKPHN_ahn_v3 = -5 } TFRKPHN_ahn_sec_refresh = yes } country_event = { id = tfrkphn.7561 days = 1 } }	# ahn_y1
		}	# ahn_y1
	}	# ahn_y1
	focus = {	# ahn_y1
		id = TFRKPHN_ahn_cheol_soo_y1b	# ahn_y1 통합 계통 첫 칸
		icon = GFX_goal_generic_political_pressure	# ahn_y1
		x = 8	# ahn_y1
		y = 1	# ahn_y1
		cost = 5	# ahn_y1
		prerequisite = { focus = TFRKPHN_ahn_cheol_soo_b01_01 }	# ahn_y1
		mutually_exclusive = { focus = TFRKPHN_ahn_cheol_soo_y1a }	# ahn_y1
		available = { has_country_flag = TFRKPHN_ahn_line_unity }	# ahn_y1
		ai_will_do = { factor = 1 }	# ahn_y1
		completion_reward = {	# ahn_y1
			add_stability = 0.03	# ahn_y1
			custom_effect_tooltip = TFRKPHN_ahn_y1b_tt	# ahn_y1
			hidden_effect = { if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open } add_to_variable = { TFRKPHN_ahn_net = -5 } add_to_variable = { TFRKPHN_ahn_v3 = -8 } TFRKPHN_ahn_sec_refresh = yes } country_event = { id = tfrkphn.7562 days = 1 } }	# ahn_y1
		}	# ahn_y1
	}	# ahn_y1
'''

def main():
    # 사건
    E = ['add_namespace = tfrkphn', '# [안내] 안철수 루트 1년차 (7560~7563). tools/ahn_y1.py 가 만든다.']
    E.append('''country_event = {
	id = tfrkphn.7560
	title = tfrkphn.7560.t
	desc = tfrkphn.7560.d
	picture = GFX_TFRKPHN_ph_7030
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7560.a
		custom_effect_tooltip = tfrkphn.7560.a_tt
		custom_effect_tooltip = TFRKPHN_ahn_cabinet_coal_tt
		TFRKPHN_ahn_cabinet_coal = yes
		hidden_effect = {
			set_country_flag = TFRKPHN_ahn_line_coal
			if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open } add_to_variable = { TFRKPHN_ahn_net = 10 } TFRKPHN_ahn_sec_refresh = yes }
		}
		ai_will_do = { factor = 1 }
	}
	option = {
		name = tfrkphn.7560.b
		custom_effect_tooltip = tfrkphn.7560.b_tt
		custom_effect_tooltip = TFRKPHN_ahn_cabinet_unity_tt
		TFRKPHN_ahn_cabinet_unity = yes
		hidden_effect = {
			set_country_flag = TFRKPHN_ahn_line_unity
			if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open } add_to_variable = { TFRKPHN_ahn_net = -15 } add_to_variable = { TFRKPHN_ahn_v3 = -10 } TFRKPHN_ahn_sec_refresh = yes }
		}
		ai_will_do = { factor = 1 }
	}
}''')
    for eid in (7561, 7562, 7563):
        E.append(f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = GFX_TFRKPHN_ph_7030\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{eid}.a }}\n}}')
    open(R + 'events/TFRKPHN_ahn_y1_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(E) + '\n')
    # 글
    L = {}
    for eid, (t, d) in EV.items():
        L[f'tfrkphn.{eid}.t'] = t; L[f'tfrkphn.{eid}.d'] = d
    for eid, o in OPT.items(): L[f'tfrkphn.{eid}.a'] = o
    L['tfrkphn.7560.a'] = '정의당 쪽 메모를 집는다.'
    L['tfrkphn.7560.b'] = '두 장을 다 국회로 보낸다.'
    L['tfrkphn.7560.a_tt'] = '§Y연합내각§!: §Y연합 계통§!(새정치) 중점이 열립니다.\n연합 유지도 §G+10§!'
    L['tfrkphn.7560.b_tt'] = '§Y통합내각§!: §Y통합 계통§!(실용 연대) 중점이 열립니다.\n정치 위험도 §G-10§!, 연합 유지도 §R-15§!'
    L['TFRKPHN_ahn_cheol_soo_y1a'] = '원내대표의 의석표'
    L['TFRKPHN_ahn_cheol_soo_y1a_desc'] = '장관 자리로 표를 사 오지 않는다. 법안마다 다수를 새로 만든다. 연합내각을 고른 정부의 국회 전략이다.'
    L['TFRKPHN_ahn_cheol_soo_y1b'] = '비서실장의 달력'
    L['TFRKPHN_ahn_cheol_soo_y1b_desc'] = '국민의힘 온건파에게 장관 두 자리를 내주고 국회 과반을 얻는다. 날짜를 먼저 쥐는 쪽이 이긴다.'
    L['TFRKPHN_ahn_y1a_tt'] = '§Y국정 백신 센터§!: 연합 유지도 §G+5§!, 정치 위험도 §G-5§!'
    L['TFRKPHN_ahn_y1b_tt'] = '§Y국정 백신 센터§!: 정치 위험도 §G-8§!, 연합 유지도 §R-5§!'
    out = ['l_korean:', ' # [안내] 안철수 루트 1년차. tools/ahn_y1.py 가 만든다.']
    for k, v in L.items():
        out.append(f' {k}:0 "{v.replace(chr(34), chr(92)+chr(34)).replace(chr(10), chr(92)+"n")}"')
    open(R + 'localisation/korean/TFRKPHN_ahn_y1_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(out) + '\n')
    # 중점: 계통 첫 칸 둘 + b01_01 에서 여소야대
    p = R + 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
    s = open(p, encoding='utf-8').read()
    s = '\n'.join(l for l in s.split('\n') if MARK not in l)
    a = '\t\t\tadd_political_power = 50\n\t\t\tadd_stability = 0.03\n'
    assert s.count(a) == 1
    s = s.replace(a, a + f'\t\t\tcountry_event = {{ id = tfrkphn.7560 days = 3 }}\t{MARK}\n')
    s = s.rstrip()
    assert s.endswith('}')
    s = s[:-1].rstrip('\n') + '\n' + FOCUS + '}\n'
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    # 센터가 열릴 때 깃발 반영, 300일 뒤 연차 보고
    p = R + 'common/scripted_effects/TFRKPHN_ahn_sec_scripted_effects.txt'
    s = open(p, encoding='utf-8').read()
    s = '\n'.join(l for l in s.split('\n') if MARK not in l)
    a = '\tcountry_event = { id = tfrkphn.7557 days = 45 }\n'
    assert s.count(a) == 1
    s = s.replace(a, a + f'\tcountry_event = {{ id = tfrkphn.7563 days = 300 }}\t{MARK}\n'
                  f'\tif = {{ limit = {{ has_country_flag = TFRKPHN_ahn_line_coal }} add_to_variable = {{ {V}net = 10 }} }}\t{MARK}\n'
                  f'\tif = {{ limit = {{ has_country_flag = TFRKPHN_ahn_line_unity }} add_to_variable = {{ {V}net = -15 }} add_to_variable = {{ {V}v3 = -10 }} }}\t{MARK}\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('ok')

if __name__ == '__main__':
    main()
