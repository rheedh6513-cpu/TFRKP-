# 3김 정부 중반 「합당」 7922 (사용자 2026-12-19: 3당 합당 사진, "가운데 노무현"). 1985 신한민주당 → 1987 통일민주당 → 1990 3당 합당 흐름의 마지막 고리.
# 이의를 외치는 사람은 이름 없는 초선 의원. 본문의 1990년 언급은 뺌(사용자), 거두는 선택지 이름이 '1990년의 그 사람처럼'. 사진은 사용자 것, 흐림 없음.
# 3김 트리를 받은 뒤 540일, 여당 의석이 과반이 안 되면 뜬다. 김무성 정부: 헌정회복연대+제3지대+우리공화당 / 김부겸·김동연 정부: 신민당+제3지대+헌정회복연대 절반.
R = '/home/claude/work/'
BODY = '''합당 결의 대회는 일산의 전시장에서 열렸다. 대의원 4천 명의 자리 앞에 세 당의 깃발이 하나로 묶여 걸려 있었다. 단상 위 현수막의 새 당 이름은 아직 흰 천으로 가려져 있었다. 그 천은 결의안이 통과되는 순간 내려오기로 되어 있었다.

사회자가 결의안을 읽고, 이의가 없으면 박수로 통과시키겠다고 했다. 앞줄의 세 당 대표는 이미 일어서서 서로 손을 맞잡을 준비를 하고 있었다. 박수가 시작되려는 순간 왼쪽 세 번째 줄에서 한 사람이 일어났다. 지난 총선에서 처음 국회에 들어온 마흔한 살의 초선 의원이었다.

그는 이의 있습니다라고 외쳤다. 회의장이 잠깐 조용해졌다. 그는 국민이 표로 만든 여소야대를 당 대표 셋이 밀실에서 뒤집을 수는 없다고 했다. 경호원 둘이 그의 팔을 잡았다. 그는 끌려 나가면서도 단상을 향해 손가락을 뻗었다. 다른 손에 쥔 결의안 사본은 구겨져 있었다.

회의장 뒤쪽 대의원석에서 몇 사람이 따라 일어났다. 대부분은 앉은 채로 앞사람의 뒤통수만 보았다. 방송 카메라는 끌려 나가는 초선 의원을 따라 돌아갔고, 생중계 화면 아래로는 합당 결의 대회라는 자막이 그대로 흘렀다.

사회자는 마이크를 내려놓고 단상 옆을 보았다. 청와대에서 온 정무수석이 그 자리에 서 있었다. 모든 눈이 그에게 쏠렸다. 정무수석은 휴대전화를 들고 회의장 밖 복도로 나갔다.'''
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
KMS = 'has_focus_tree = TFRKPHN_kms_tree'
SK = 'OR = { has_focus_tree = TFRKPHN_kbg_tree has_focus_tree = TFRKPHN_kdy_tree has_focus_tree = TFRKPHN_kms_tree }'
EV = f'''# [안내] 3김 「합당」. tools/sk_merge/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7922
	title = tfrkphn.7922.t
	desc = tfrkphn.7922.d
	picture = GFX_TFRKPHN_ph_7922
	is_triggered_only = yes
	fire_only_once = yes
	trigger = {{
		{SK}
		OR = {{
			AND = {{ {KMS} check_variable = {{ KOR_NatAsm_PPP_seats < 150.5 }} }}
			AND = {{ NOT = {{ {KMS} }} check_variable = {{ KOR_NatAsm_DP_seats < 150.5 }} }}
		}}
	}}
	option = {{
		name = tfrkphn.7922.a
		custom_effect_tooltip = tfrkphn.7922.a_tt
		add_stability = -0.05
		add_political_power = 100
		set_country_flag = TFRKPHN_sk_merged
		hidden_effect = {{
			if = {{ limit = {{ {KMS} }}
				add_to_variable = {{ KOR_NatAsm_PPP_seats = KOR_NatAsm_PP_seats }} add_to_variable = {{ KOR_NatAsm_PPP_seats = KOR_NatAsm_ORP_seats }}
				set_variable = {{ KOR_NatAsm_PP_seats = 0 }} set_variable = {{ KOR_NatAsm_ORP_seats = 0 }}
				subtract_from_variable = {{ KOR_NatAsm_PPP_seats = 8 }}
			}}
			else = {{
				set_temp_variable = {{ mg_h = KOR_NatAsm_PPP_seats }} divide_temp_variable = {{ mg_h = 2 }} round_temp_variable = mg_h
				add_to_variable = {{ KOR_NatAsm_DP_seats = KOR_NatAsm_PP_seats }} add_to_variable = {{ KOR_NatAsm_DP_seats = mg_h }}
				subtract_from_variable = {{ KOR_NatAsm_PPP_seats = mg_h }} set_variable = {{ KOR_NatAsm_PP_seats = 0 }}
				subtract_from_variable = {{ KOR_NatAsm_DP_seats = 8 }}
			}}
			add_to_variable = {{ KOR_NatAsm_Ind_seats = 8 }}
		}}
	}}
	option = {{
		name = tfrkphn.7922.b
		custom_effect_tooltip = tfrkphn.7922.b_tt
		add_stability = 0.02
		add_political_power = -50
	}}
}}
'''
open(R + 'events/TFRKPHN_sk_merge_events.txt', 'w', encoding='utf-8', newline='\n').write(EV)
open(R + 'common/on_actions/TFRKPHN_sk_merge_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 3김 「합당」 시계. tools/sk_merge/build.py 가 만든다. 3김 트리를 받은 첫 주에 540일 뒤로 예약 (그때 여당이 과반이면 뜨지 않음).
on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ {SK} NOT = {{ has_country_flag = TFRKPHN_sk_merge_clock }} }}
				set_country_flag = TFRKPHN_sk_merge_clock
				country_event = {{ id = tfrkphn.7922 days = 540 }}
			}}
		}}
	}}
}}
''')
L = ['l_korean:', ' # [안내] tools/sk_merge/build.py 가 만든다. Claude 글. 사진은 사용자 것.',
     ' tfrkphn.7922.t:0 "합당"', f' tfrkphn.7922.d:0 "{esc(BODY)}"',
     ' tfrkphn.7922.a:0 "결의안을 통과시킨다."', ' tfrkphn.7922.b:0 "1990년의 그 사람처럼"',
     ' tfrkphn.7922.a_tt:0 "세 당이 하나가 되어 여당이 과반을 넘깁니다.\\n김무성 정부: 헌정회복연대에 제3지대와 우리공화당이 합쳐집니다.\\n김부겸, 김동연 정부: 신민당에 제3지대와 헌정회복연대 절반이 합쳐집니다.\\n§R반대한 의원 8명이 무소속으로 떠납니다.§!"',
     ' tfrkphn.7922.b_tt:0 "여소야대가 그대로 남습니다."']
open(R + 'localisation/korean/TFRKPHN_sk_merge_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print(len(BODY.replace('\n', '')))
