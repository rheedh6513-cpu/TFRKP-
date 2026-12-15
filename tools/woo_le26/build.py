# [안내] 우원식 정부의 2026 지방선거 (2026-12-15).
# 사용자: "우원식때 지방선거는 민주 국힘 구도임" → "상대후보는 극좌 극우" → "실제로 할수있게, 전에 우원식 전용 무너짐과 개혁동력으로 극단주의 체포, 되돌리지 못한다고".
# 3월 20일(또는 우원식 정부가 선 날)부터 6월 2일까지 결정 탭 「아홉 번째 지방선거」가 열린다.
#   무너짐(TFRKPHN_woo_collapse): 45에서 시작해 하루 0.1씩 오른다. 높을수록 양 끝 후보가 이긴다.
#   개혁 동력(TFRKPHN_woo_reform): 20에서 시작해 하루 0.2씩 오른다. 결정의 비용.
#   결정: 연정 후보 단일화, 시장 유세, 지방 재정 분권 공약, 청년 애국단 체포(7897), 민중연대 체포(7898). 체포는 되돌릴 수 없다(개방 -10).
# 6월 3일 7895에서 결과. 7896은 선거전이 열릴 때.
import subprocess
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
def chk(t,minlen=630):
    for b in BAN: assert b not in t,(b,t[:30])
    import re
    n=len(re.sub(r'\[[^\]]*\]','',t).replace('\n',''))
    assert n>=minlen,(n,t[:30]); return n
EV={}
EV[7896]=('집회와 투표 사이','선거 상황판을 펼친다.','''3월 하순, 중앙선거관리위원회가 제9회 전국동시지방선거 일정을 공고했다. 두 해 사이에 대통령 두 명이 탄핵으로 물러난 나라에서 치르는 첫 전국 선거였다. 민주당은 해산되었고 국민의힘 사람들은 헌정회복연대로 옮겨 갔다. 옛 민주당 사람들은 당명을 쓸 수 없어 무소속으로 출마를 준비했다.

광장은 비어 있지 않았다. 토요일마다 서울역과 광화문에는 태극기를 든 사람들이 모였고, 청년 애국단은 완장을 차고 행렬 앞에 섰다. 그들은 두 번의 탄핵을 의회 쿠데타라고 불렀고, 우리공화당은 그 행렬에서 후보를 골랐다. 일요일에는 반대편 사람들이 같은 자리를 메웠다. 노동계 강경파와 학생 단체들이 만든 민중연대는 재벌 해체와 미군 철수를 외치며 연정을 배신자의 정부라고 불렀다.

여론조사 회사들은 숫자를 내놓기를 망설였다. 응답을 거부하는 사람이 절반을 넘었고, 응답한 사람들의 표는 양쪽 끝으로 몰렸다. 헌정회복연대 지도부는 수도권에서도 승리를 장담하지 못했고, 민주계 무소속 후보들은 아직 같은 점퍼 색을 정하지도 못했다.

청와대 정무수석실은 두 개의 숫자를 따로 적어 올렸다. 하나는 거리의 분노가 얼마나 쌓였는지였고, 다른 하나는 연정이 아직 쓸 수 있는 개혁의 힘이었다. 우원식 대통령은 보고서를 읽고 선거일까지 매주 그 두 숫자를 직접 보고받겠다고 지시했다.''')
EV[7897]=('완장을 벗기다','수사는 법대로 간다.','''경찰청은 새벽 다섯 시에 영장을 집행했다. 대상은 청년 애국단 지휘부와 주말 집회를 이끌어 온 주동자들이었다. 검찰은 그들이 지난 몇 달 동안 선거관리위원회 직원들의 집 주소를 돌려 보고, 개표소 앞에서 실력 행사를 하자고 단체 대화방에서 부추겼다고 밝혔다. 수사관들은 압수한 휴대전화에서 지역별 행동 조 편성표를 찾아냈다.

체포 소식이 퍼지자 서울역 광장에는 오후부터 사람들이 모였다. 그들은 탄핵에 이어 이제는 사람까지 잡아간다고 외쳤다. 우리공화당은 긴급 기자회견을 열어 이번 체포를 선거 개입이라고 규정했고, 후보 등록을 마친 몇몇 사람은 유세 일정을 접고 경찰서 앞으로 갔다.

연정 안에서도 목소리가 갈렸다. 헌정회복연대의 보수 의원들은 표현의 자유를 거론하며 불편한 기색을 드러냈다. 인권 단체들은 열린 나라를 내건 정부가 첫 선거를 앞두고 수갑부터 꺼냈다고 비판했다. 법원은 주동자 대부분에 대해 구속 영장을 발부했고, 영장 심사가 열린 날 법원 앞에는 지지자와 반대자가 길 양쪽으로 갈라져 섰다.

한번 잡아들인 사람을 선거 전에 풀어 줄 방법은 없었다. 석방하면 정부가 굴복한 꼴이 되고, 붙잡아 두면 그들은 옥중 후보가 된다. 우원식 대통령은 그날 저녁 국무회의를 열어 수사는 법대로 끝까지 가겠다고 말했고, 대변인에게 그 말을 그대로 발표하라고 지시했다.''')
EV[7898]=('민중연대의 사무실','멈춘 사업장과 협상한다.','''경찰은 목요일 오후 민중연대의 서울 사무실과 지역 거점 열두 곳을 동시에 수색했다. 연대 행동대를 이끌던 사람들이 체포되었다. 검찰은 그들이 미군 기지 앞 시위에서 철조망을 끊는 계획을 세웠고, 선거 기간 중 연정 후보 사무실을 점거하자는 지침을 각 지역에 내려보냈다고 발표했다. 압수물 가운데에는 손으로 그린 기지 출입구 약도와 지역별 연락망이 적힌 공책이 있었다.

노동계 강경파는 체포 소식이 전해진 지 한 시간도 안 되어 반발했다. 몇몇 사업장은 하루 동안 조업을 멈췄고, 대학가에는 체포된 사람들의 이름을 적은 대자보가 붙었다. 민중연대 후보들은 기자들 앞에서 이번 체포를 탄핵 정권의 연장이라고 불렀다. 호남과 울산의 유세장에서는 연정 후보의 연설이 야유에 묻혔다.

연정 안의 진보 쪽 의원들이 가장 곤란해졌다. 그들 가운데 몇몇은 체포된 사람들과 한때 같은 거리에서 구호를 외쳤던 사이였다. 진보 정당 출신 의원 한 명은 비공개 연정 회의에서 체포 범위를 줄여 달라고 요구했다가 받아들여지지 않자 자리를 떴다.

한번 시작한 수사를 거둬들일 길은 없었다. 우원식 대통령은 다음 날 아침 청와대에서 노동계 대표들을 만났다. 그는 사업장 문제와 수사는 따로 다루겠다고 말한 뒤, 노동부 장관에게 멈춘 사업장들과 직접 협상하라고 지시했다.''')
EV[7895]=('양 끝에서 올라온 사람들','시도지사들을 부른다.','''6월 3일, 제9회 전국동시지방선거가 치러졌다. 두 해 사이에 대통령 두 명이 탄핵으로 물러났고, 민주당은 해산되었으며, 국민의힘 사람들은 헌정회복연대로 옮겨 갔다. 유권자 상당수는 어느 정당도 믿지 않았다. 투표율은 지난 지방선거보다 낮았고, 투표장에 나온 사람들은 화가 나 있었다.

거리에서 목소리를 키워 온 후보들이 그 분노를 가져가려 했다. 우리공화당은 두 번의 탄핵을 모두 의회 쿠데타라고 불렀고, 태극기 집회에 나오던 사람들을 영남 곳곳의 후보로 세웠다. 반대편에서는 노동계 강경파의 민중연대가 재벌 해체와 미군 철수를 내걸고 후보를 냈다. 양쪽 모두 헌정회복연대를 기득권 연정이라고 공격했다. [TFRKPHN_woo_le_arr]

헌정회복연대와 민주계 무소속은 막판까지 서로 후보를 양보하며 표를 모았다. 여러 곳에서 마지막 승부는 연정 후보와 한쪽 끝의 후보가 맞붙는 구도가 되었다. 서울과 경기의 개표는 새벽까지 이어졌다.

개표가 끝나자 광역단체장 열일곱 자리의 주인이 정해졌다. 헌정회복연대가 [?TFRKPHN_woo_le_h|0]곳, 민주계 무소속이 [?TFRKPHN_woo_le_d|0]곳을 가져갔다. 우리공화당은 [?TFRKPHN_woo_le_r|0]곳, 민중연대는 [?TFRKPHN_woo_le_l|0]곳, 제3지대는 [?TFRKPHN_woo_le_t|0]곳에서 이겼다. [TFRKPHN_woo_le_out] 기초단체장 선거에서도 당적 없는 당선자가 역대 가장 많이 나왔다.

우원식 대통령은 개표 다음 날 결과를 받아들인다고 밝혔다. 그는 새 시도지사 열일곱 명을 모두 청와대로 불렀고, 탄핵 때 서로 반대편 광장에 섰던 단체장들을 같은 탁자에 앉힌 뒤 첫 안건으로 지방 재정 분권을 올렸다.''')
for k,(t,a,d) in EV.items(): chk(t+a,0); print(k,chk(d))
DT={'arr_both':'선거를 앞두고 양쪽 극단의 지휘부가 모두 체포된 뒤였다. 남은 후보들은 갇힌 동지들의 사진을 들고 유세에 나섰다.',
 'arr_r':'청년 애국단 지휘부가 체포된 뒤 우익 집회는 눈에 띄게 줄었지만, 남은 사람들은 더 날카로워졌다.',
 'arr_l':'민중연대 행동대가 체포된 뒤 좌익 유세장은 조용해졌지만, 멈췄던 사업장마다 분노가 남았다.',
 'arr_none':'정부는 어느 쪽 지휘부에도 손대지 않았고, 광장은 선거 전날까지 주말마다 가득 찼다.',
 'out_hi':'연정은 예상보다 많은 곳을 지켰고, 양 끝의 후보들은 대부분 막판에 밀려났다.',
 'out_mid':'연정은 겨우 과반을 지켰다. 영남과 호남의 몇몇 당선자는 당선 소감에서 연정에 협조하지 않겠다고 밝혔다.',
 'out_lo':'연정은 과반을 잃었다. 양 끝에서 올라온 단체장들이 광역 자치단체의 절반 넘게 차지했다.'}
for v in DT.values(): chk(v,0)
# ---- 사건
P={7895:'GFX_report_event_kor_election_season',7896:'GFX_TFRKPHN_angry_rally',7897:'GFX_TFRKPHN_gwanghwamun_rally',7898:'GFX_report_event_generic_rally_1'}
ev='# [안내] 우원식 정부의 2026 지방선거 (2026-12-15). tools/woo_le26/build.py 가 만든다.\nadd_namespace = tfrkphn\n'
OPT={7896:'',7897:'',7898:'',
7895:'''		if = { limit = { check_variable = { TFRKPHN_woo_le_c > 11 } } add_stability = 0.03 add_political_power = 50 }
		else_if = { limit = { check_variable = { TFRKPHN_woo_le_c > 8 } } add_stability = -0.03 add_political_power = 25 }
		else = { add_stability = -0.08 custom_effect_tooltip = TFRKPHN_woo_col_p10_tt hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = 10 } clamp_variable = { var = TFRKPHN_woo_collapse min = 0 max = 100 } } }
'''}
for k in (7896,7897,7898,7895):
    ev+='''country_event = {
	id = tfrkphn.%d
	title = tfrkphn.%d.t
	desc = tfrkphn.%d.d
	picture = %s
	is_triggered_only = yes
	option = {
		name = tfrkphn.%d.a
%s	}
}
'''%(k,k,k,P[k],k,OPT[k])
open(W+'events/TFRKPHN_woo_le26_events.txt','w',encoding='utf-8',newline='\n').write(ev)
# ---- 계산
SE='''# [안내] 우원식 정부 지방선거 계산. tools/woo_le26/build.py 가 만든다.
TFRKPHN_woo_le_calc = {
	set_variable = { TFRKPHN_woo_le_r = 1 }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 24 } } set_variable = { TFRKPHN_woo_le_r = 2 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 44 } } set_variable = { TFRKPHN_woo_le_r = 3 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 64 } } set_variable = { TFRKPHN_woo_le_r = 4 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 84 } } set_variable = { TFRKPHN_woo_le_r = 5 } }
	set_variable = { TFRKPHN_woo_le_l = 1 }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 34 } } set_variable = { TFRKPHN_woo_le_l = 2 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 54 } } set_variable = { TFRKPHN_woo_le_l = 3 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 74 } } set_variable = { TFRKPHN_woo_le_l = 4 } }
	if = { limit = { has_country_flag = TFRKPHN_woo_arrest_r } subtract_from_variable = { TFRKPHN_woo_le_r = 3 } }
	if = { limit = { has_country_flag = TFRKPHN_woo_arrest_l } subtract_from_variable = { TFRKPHN_woo_le_l = 2 } }
	if = { limit = { has_country_flag = TFRKPHN_woo_le_unite } subtract_from_variable = { TFRKPHN_woo_le_r = 1 } subtract_from_variable = { TFRKPHN_woo_le_l = 1 } }
	clamp_variable = { var = TFRKPHN_woo_le_r min = 0 max = 17 }
	clamp_variable = { var = TFRKPHN_woo_le_l min = 0 max = 17 }
	set_variable = { TFRKPHN_woo_le_t = 1 }
	set_variable = { TFRKPHN_woo_le_c = 17 }
	subtract_from_variable = { TFRKPHN_woo_le_c = TFRKPHN_woo_le_r }
	subtract_from_variable = { TFRKPHN_woo_le_c = TFRKPHN_woo_le_l }
	subtract_from_variable = { TFRKPHN_woo_le_c = TFRKPHN_woo_le_t }
	set_variable = { TFRKPHN_woo_le_h = TFRKPHN_woo_le_c }
	multiply_variable = { TFRKPHN_woo_le_h = 0.56 }
	round_variable = TFRKPHN_woo_le_h
	set_variable = { TFRKPHN_woo_le_d = TFRKPHN_woo_le_c }
	subtract_from_variable = { TFRKPHN_woo_le_d = TFRKPHN_woo_le_h }
}
'''
open(W+'common/scripted_effects/TFRKPHN_woo_le26_scripted_effects.txt','w',encoding='utf-8',newline='\n').write(SE)
# ---- 매일
OA='''# [안내] 우원식 정부의 2026 지방선거. 3월 20일부터 선거전, 6월 3일 개표. tools/woo_le26/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_woo_pres date > 2026.3.19 date < 2026.6.3 NOT = { has_country_flag = TFRKPHN_woo_le_init } NOT = { has_country_flag = TFRKPHN_l6_done } }
				set_country_flag = TFRKPHN_woo_le_init
				set_country_flag = TFRKPHN_l6_started
				set_variable = { TFRKPHN_woo_collapse = 45 }
				set_variable = { TFRKPHN_woo_reform = 20 }
				TFRKPHN_woo_le_calc = yes
				country_event = { id = tfrkphn.7896 }
			}
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_woo_le_init NOT = { has_country_flag = TFRKPHN_woo_le26_done } }
				add_to_variable = { TFRKPHN_woo_collapse = 0.1 }
				add_to_variable = { TFRKPHN_woo_reform = 0.2 }
				clamp_variable = { var = TFRKPHN_woo_collapse min = 0 max = 100 }
				clamp_variable = { var = TFRKPHN_woo_reform min = 0 max = 100 }
				TFRKPHN_woo_le_calc = yes
				if = { limit = { date > 2026.6.2 }
					set_country_flag = TFRKPHN_woo_le26_done
					country_event = { id = tfrkphn.7895 }
				}
			}
		}
	}
}
'''
open(W+'common/on_actions/TFRKPHN_woo_le26_on_actions.txt','w',encoding='utf-8',newline='\n').write(OA)
# ---- 결정 탭
CAT='''# [안내] 우원식 정부의 2026 지방선거 탭. tools/woo_le26/build.py 가 만든다.
TFRKPHN_woo_le_category = {
	icon = generic_political_actions
	priority = 213
	visible_when_empty = yes
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_woo_le_init NOT = { has_country_flag = TFRKPHN_woo_le26_done } }
}
'''
open(W+'common/decisions/categories/TFRKPHN_woo_le26_decision_categories.txt','w',encoding='utf-8',newline='\n').write(CAT)
def dec(k,cost,body,once=True,pp=None,extra=''):
    c=('custom_cost_trigger = { check_variable = { TFRKPHN_woo_reform > %s } } custom_cost_text = TFRKPHN_woo_rf%d_cost\n\t\t'%(cost-0.01,cost)) if cost else ''
    sub=('custom_effect_tooltip = TFRKPHN_woo_rf%d_tt hidden_effect = { subtract_from_variable = { TFRKPHN_woo_reform = %d } }\n\t\t\t'%(cost,cost)) if cost else ''
    return '''	TFRKPHN_woo_le_%s = {
		icon = generic_political_discourse
		%s%s%s
		complete_effect = {
			%s%s
			hidden_effect = { clamp_variable = { var = TFRKPHN_woo_collapse min = 0 max = 100 } TFRKPHN_woo_le_calc = yes }
		}
		ai_will_do = { factor = 1 }
	}
'''%(k,c,('cost = %d '%pp if pp else ''),('fire_only_once = yes' if once else 'days_re_enable = 20')+extra,sub,body)
D='# [안내] 우원식 정부의 2026 지방선거 결정. tools/woo_le26/build.py 가 만든다.\nTFRKPHN_woo_le_category = {\n'
D+=dec('unite',15,'set_country_flag = TFRKPHN_woo_le_unite custom_effect_tooltip = TFRKPHN_woo_le_unite_tt')
D+=dec('market',0,'custom_effect_tooltip = TFRKPHN_woo_col_m5_tt hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = -5 } }',once=False,pp=50)
D+=dec('fiscal',20,'custom_effect_tooltip = TFRKPHN_woo_col_m8_tt hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = -8 } }')
for s,e in (('r',7897),('l',7898)):
    D+=dec('arrest_'+s,35,'''custom_effect_tooltip = TFRKPHN_woo_irrev_tt
			set_country_flag = TFRKPHN_woo_arrest_%s
			add_stability = -0.02
			custom_effect_tooltip = TFRKPHN_woo_col_m12_tt
			custom_effect_tooltip = TFRKPHN_woo_open_m10_tt
			custom_effect_tooltip = TFRKPHN_woo_le_arrest_%s_tt
			hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = -12 } add_to_variable = { TFRKPHN_woo_open = -10 } clamp_variable = { var = TFRKPHN_woo_open min = 0 max = 100 } country_event = { id = tfrkphn.%d } }'''%(s,s,e))
D+='}\n'
open(W+'common/decisions/TFRKPHN_woo_le26_decisions.txt','w',encoding='utf-8',newline='\n').write(D)
# ---- 정의 글
SL='# [안내] 우원식 정부 지방선거 결과 글. tools/woo_le26/build.py 가 만든다.\ndefined_text = {\n\tname = TFRKPHN_woo_le_arr\n'
SL+='\ttext = { trigger = { has_country_flag = TFRKPHN_woo_arrest_r has_country_flag = TFRKPHN_woo_arrest_l } localization_key = TFRKPHN_woo_le_arr_both }\n'
SL+='\ttext = { trigger = { has_country_flag = TFRKPHN_woo_arrest_r } localization_key = TFRKPHN_woo_le_arr_r }\n'
SL+='\ttext = { trigger = { has_country_flag = TFRKPHN_woo_arrest_l } localization_key = TFRKPHN_woo_le_arr_l }\n'
SL+='\ttext = { localization_key = TFRKPHN_woo_le_arr_none }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_out\n'
SL+='\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_c > 11 } } localization_key = TFRKPHN_woo_le_out_hi }\n'
SL+='\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_c > 8 } } localization_key = TFRKPHN_woo_le_out_mid }\n'
SL+='\ttext = { localization_key = TFRKPHN_woo_le_out_lo }\n}\n'
open(W+'common/scripted_localisation/TFRKPHN_woo_le26_scripted_loc.txt','w',encoding='utf-8',newline='\n').write(SL)
# ---- 글
L={}
for k,(t,a,d) in EV.items(): L['tfrkphn.%d.t'%k]=t; L['tfrkphn.%d.d'%k]=d; L['tfrkphn.%d.a'%k]=a
for k,v in DT.items(): L['TFRKPHN_woo_le_'+k]=v
L['TFRKPHN_woo_le_category']='아홉 번째 지방선거'
L['TFRKPHN_woo_le_category_desc']='두 번의 탄핵 뒤 처음 치르는 전국 선거입니다. 광장의 분노가 클수록 양 끝의 후보들이 이깁니다.\\n\\n§R무너짐§!: [?TFRKPHN_woo_collapse|0] / 100 (날마다 조금씩 오릅니다)\\n§G개혁 동력§!: [?TFRKPHN_woo_reform|0] / 100 (날마다 조금씩 모입니다)\\n\\n§Y지금 선거를 치른다면§! (광역단체장 17곳)\\n헌정회복연대 §Y[?TFRKPHN_woo_le_h|0]§!, 민주계 무소속 §Y[?TFRKPHN_woo_le_d|0]§!, 우리공화당 §R[?TFRKPHN_woo_le_r|0]§!, 민중연대 §R[?TFRKPHN_woo_le_l|0]§!, 제3지대 §Y[?TFRKPHN_woo_le_t|0]§!\\n\\n선거일은 §Y6월 3일§!입니다. 연정(헌정회복연대와 민주계 무소속)이 §G12곳§! 이상이면 안정도가 오르고, §R9곳§!보다 적으면 위기가 옵니다.'
for k,n,d in (('unite','연정 후보 단일화','헌정회복연대와 민주계 무소속이 지역마다 한 사람만 내보냅니다. 표가 갈리지 않으면 양 끝의 후보들이 막판에 밀려납니다.'),
              ('market','광장 대신 시장으로','대통령이 직접 전통시장과 공단을 돌며 연정 후보들의 손을 들어 줍니다. 광장의 분노가 조금 가라앉습니다.'),
              ('fiscal','지방 재정 분권 공약','지방 세수의 몫을 늘리겠다고 약속합니다. 버려졌다고 느끼던 지역의 분노가 꽤 가라앉습니다.'),
              ('arrest_r','청년 애국단 체포','선관위 직원 위협과 개표소 실력 행사를 꾸민 청년 애국단 지휘부와 주말 집회 주동자들을 체포합니다.\\n\\n§R이 결정은 되돌릴 수 없습니다.§! 체포된 사람들은 선거 전에 풀려나지 않고, 열린 나라를 내건 정부의 이름에 흠이 남습니다.'),
              ('arrest_l','민중연대 체포','미군 기지 시위와 연정 후보 사무실 점거를 꾸민 민중연대 행동대를 체포합니다.\\n\\n§R이 결정은 되돌릴 수 없습니다.§! 체포된 사람들은 선거 전에 풀려나지 않고, 열린 나라를 내건 정부의 이름에 흠이 남습니다.')):
    L['TFRKPHN_woo_le_'+k]=n; L['TFRKPHN_woo_le_%s_desc'%k]=d
for c in (15,20,35):
    L['TFRKPHN_woo_rf%d_cost'%c]='§G%d§! 개혁 동력'%c
    L['TFRKPHN_woo_rf%d_cost_blocked'%c]='§R%d§! 개혁 동력'%c
    L['TFRKPHN_woo_rf%d_tt'%c]='§G개혁 동력§!: §R-%d§!'%c
for c in (5,8,12): L['TFRKPHN_woo_col_m%d_tt'%c]='§R무너짐§!: §G-%d§!'%c
L['TFRKPHN_woo_col_p10_tt']='§R무너짐§!: §R+10§!'
L['TFRKPHN_woo_open_m10_tt']='§Y개방§!: §R-10§!'
L['TFRKPHN_woo_irrev_tt']='§R되돌릴 수 없습니다.§!'
L['TFRKPHN_woo_le_unite_tt']='우리공화당과 민중연대의 예상 당선이 §G한 곳씩§! 줄어듭니다.'
L['TFRKPHN_woo_le_arrest_r_tt']='우리공화당의 예상 당선이 §G세 곳§! 줄어듭니다.'
L['TFRKPHN_woo_le_arrest_l_tt']='민중연대의 예상 당선이 §G두 곳§! 줄어듭니다.'
for v in L.values(): chk(v,0)
y='l_korean:\n # [안내] 우원식 정부의 2026 지방선거 (tools/woo_le26)\n'+''.join(' %s:0 "%s"\n'%(k,v.replace('\n','\\n')) for k,v in L.items())
open(W+'localisation/korean/TFRKPHN_woo_le26_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
exec(open(W+'tools/woo_le26/_gate.py',encoding='utf-8').read())
