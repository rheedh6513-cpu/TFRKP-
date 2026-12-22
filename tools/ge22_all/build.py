# [안내] 홍준표 정부의 22대 총선(2024.4.10)이 길에 따라 빠지던 것을 채운다 (2026-12-15 사용자 "22대 총선은없음?").
# 지금까지: 참전 승전이면 tfrkphn.151, 참전 패전이면 KOR_election_of_NA_2024 깃발을 아무도 세우지 않아 총선이 없었고, 불참이나 전쟁 중이면 총선이 없었다.
# 이제 2024.4.10에: 승전 → 151 (그대로), 패전 → KOR_election_of_NA_2024 를 세워 패전 총선(ge22_orp70, 7319)이 돌게, 불참이나 전쟁 중 → 새 사건 7883.
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
D_PEACE='''2024년 4월 10일, 제22대 국회의원 총선거가 치러졌습니다. 대한민국이 대만해협의 전쟁에 군대를 보내지 않기로 한 뒤 처음 치르는 전국 선거였습니다. 투표율은 육십칠 퍼센트를 넘었고, 개표 방송은 새벽까지 이어졌습니다.

선거의 쟁점은 불참 결정이었습니다. 국민의힘은 전쟁에 휘말리지 않고 경제를 지켰다고 내세웠고, 수출 회복과 물가 안정을 성과로 앞세웠습니다. 더불어민주당은 정부가 동맹의 요청을 뿌리쳐 외교적으로 고립됐다고 비판했고, 대통령의 국정 운영 방식을 심판해 달라고 호소했습니다. 접경 지역과 수도권 외곽에서는 안보 불안을 걱정하는 목소리가 컸습니다. 대만 교민 단체들이 정부를 비판하는 성명을 낸 것도 막판 변수가 됐습니다.

개표 결과 더불어민주당이 146석, 국민의힘이 138석을 얻었습니다. 제3지대 정당이 8석, 진보 정당이 6석, 무소속이 2석을 가져갔습니다. 어느 당도 과반을 넘지 못했습니다. 여당은 원내 1당을 내줬지만 대통령 거부권을 지킬 수 있는 의석은 남겼습니다. 국회의장 자리는 다수당이 된 민주당에 돌아갈 것으로 보입니다.

홍준표 대통령은 이튿날 아침 결과를 겸허히 받아들인다는 짧은 입장을 냈습니다. 그는 여야 대표를 청와대로 초청해 남은 임기 동안 경제 법안부터 함께 처리하자고 제안했고, 국무총리에게 개각 준비를 지시했습니다.'''
D_WAR='''2024년 4월 10일, 전쟁 중에 제22대 국회의원 총선거가 치러졌습니다. 대만해협에서는 여전히 포성이 이어지고 있었고, 투표소 몇 곳에는 파병 장병의 가족들이 군복 사진을 들고 나왔습니다. 선거를 미루자는 말도 있었지만 정부와 선거관리위원회는 헌법이 정한 날짜를 지켰습니다.

국민의힘은 전시에 국정을 흔들 수 없다며 안정을 호소했습니다. 더불어민주당은 참전 결정의 책임과 전쟁의 출구를 따져 묻겠다고 했지만, 전선의 소식이 날마다 바뀌는 가운데 표심은 정부 쪽으로 기울었습니다. 전시에 여당으로 표가 모이는 일은 여러 나라에서 되풀이된 모습이었습니다. 사전 투표율은 역대 가장 높았습니다.

개표 결과 국민의힘이 164석, 더불어민주당이 122석을 얻었습니다. 제3지대 정당이 8석, 진보 정당이 4석, 무소속이 2석이었습니다. 여당은 단독 과반을 넘겼지만 개헌선에는 미치지 못했습니다. 접경 지역과 군 도시에서는 여당 후보들이 큰 차이로 이겼습니다. 대도시의 젊은 유권자 사이에서는 반전 구호를 내건 진보 정당 후보들이 예상보다 많은 표를 얻었습니다.

홍준표 대통령은 개표가 끝난 새벽 국민이 전쟁을 끝까지 책임지라는 명령을 내렸다고 말했습니다. 그는 같은 날 오전 국가안전보장회의를 열고 전시 추가 경정 예산안을 국회에 내라고 지시했습니다.'''
D_PRE='''2024년 4월 10일, 제22대 국회의원 총선거가 치러졌습니다. 대만해협의 긴장이 날마다 뉴스 첫머리를 차지했지만 아직 전쟁은 터지지 않았습니다. 투표율은 육십칠 퍼센트를 넘었고, 개표 방송은 새벽까지 이어졌습니다.

선거의 쟁점은 홍준표 정부 두 해의 성적표였습니다. 국민의힘은 수출 회복과 강한 안보를 앞세웠고, 대만해협에서 무슨 일이 생기면 정부가 단호하게 대처하겠다고 했습니다. 더불어민주당은 대통령의 독단적인 국정 운영과 물가를 심판해 달라고 호소했고, 한반도를 남의 전쟁에 끌어들여서는 안 된다고 경고했습니다. 접경 지역과 수도권 외곽에서는 안보 걱정이, 대도시에서는 생활비 걱정이 표심을 갈랐습니다. 사전 투표 첫날 대만 총통부가 비상 회의를 열었다는 속보가 나오자 투표소 줄이 한동안 길어졌습니다.

개표 결과 더불어민주당이 146석, 국민의힘이 138석을 얻었습니다. 제3지대 정당이 8석, 진보 정당이 6석, 무소속이 2석을 가져갔습니다. 어느 당도 과반을 넘지 못했습니다. 여당은 원내 1당을 내줬지만 대통령 거부권을 지킬 수 있는 의석은 남겼습니다.

홍준표 대통령은 이튿날 아침 결과를 겸허히 받아들인다는 짧은 입장을 냈습니다. 그는 여야 대표를 청와대로 초청해 남은 임기 동안 경제 법안부터 함께 처리하자고 제안했고, 대만해협 상황에 대비한 초당적 안보 협의체를 만들자고 했습니다.'''
for d in (D_PEACE,D_WAR,D_PRE):
    for b in BAN: assert b not in d,b
    n=len(d.replace('\n','')); assert n>=630,n; print(n)
EV='''# [안내] 홍준표 정부 22대 총선: 불참했거나 전쟁 중일 때 (2026-12-15). tools/ge22_all/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7883
	title = tfrkphn.7319.t
	desc = { text = tfrkphn.7883.d_war trigger = { has_completed_focus = TFRKPHN_hong_b02_02 } }
	desc = { text = tfrkphn.7883.d_peace trigger = { NOT = { has_completed_focus = TFRKPHN_hong_b02_02 } has_completed_focus = TFRKPHN_hong_b02_01 } }
	desc = { text = tfrkphn.7883.d_pre trigger = { NOT = { has_completed_focus = TFRKPHN_hong_b02_01 } } }	# 아직 전쟁 전
	picture = GFX_TFRKPHN_assembly_vote
	is_triggered_only = yes
	fire_only_once = yes
	immediate = {
		hidden_effect = {
			set_country_flag = TFRKPHN_ge2024_done
			set_country_flag = KOR_election_of_NA_2024
			set_country_flag = TFRKPHN_ge22_orp_done	# 뒤에 패전이 나도 패전 총선 의석으로 다시 바꾸지 않는다
		}
	}
	option = {
		name = tfrkphn.7883.a
		if = { limit = { has_completed_focus = TFRKPHN_hong_b02_02 }
			set_variable = { KOR_NatAsm_PPP_seats = 164 } set_variable = { KOR_NatAsm_DP_seats = 122 } set_variable = { KOR_NatAsm_PP_seats = 8 } set_variable = { KOR_NatAsm_JP_seats = 4 } set_variable = { KOR_NatAsm_Ind_seats = 2 }
			add_stability = 0.03
			set_country_flag = TFRKPHN_ge22_war	# 전시 총선 (tools/orp_wave2)
		}
		else = {
			set_variable = { KOR_NatAsm_PPP_seats = 138 } set_variable = { KOR_NatAsm_DP_seats = 146 } set_variable = { KOR_NatAsm_PP_seats = 8 } set_variable = { KOR_NatAsm_JP_seats = 6 } set_variable = { KOR_NatAsm_Ind_seats = 2 }
			add_political_power = -30
		}
		if = { limit = { has_variable = KOR_NatAsm_ORP_seats } set_variable = { KOR_NatAsm_ORP_seats = 0 } }
		KOR_rerender_NatAsm = yes
		hidden_effect = { TFRKPHN_ge22_tv_start = yes }
		custom_effect_tooltip = KOR_NatAsm_changed_tt
	}
}
'''
open(W+'events/TFRKPHN_ge22_all_events.txt','w',encoding='utf-8',newline='\n').write(EV)
OA='''# [안내] 홍준표 정부 22대 총선이 길마다 꼭 한 번 치러지게 (2026-12-15). tools/ge22_all/build.py 가 만든다.
# 승전 151은 TFRKPHN_on_actions.txt 에 그대로 있다. 여기서는 패전과 불참, 전쟁 중을 맡는다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { tag = KOR NOT = { date < 2024.4.10 } has_country_flag = TFRKP_HN_hong_president NOT = { has_country_flag = TFRKPHN_ge2024_done } NOT = { has_country_flag = KOR_election_of_NA_2024 } NOT = { has_country_flag = TFRKPHN_ge22_all_sent } }
				if = { limit = { has_completed_focus = TFRKPHN_hong_b02_02 has_global_flag = PRC_taiwan_war_lost }
					# 승전: tfrkphn.151 이 맡는다
				}
				else_if = { limit = { has_completed_focus = TFRKPHN_hong_b02_02 has_global_flag = PRC_taiwan_war_won }
					set_country_flag = TFRKPHN_ge22_all_sent
					set_country_flag = KOR_election_of_NA_2024	# 패전 총선 (ge22_orp70, 7319) 이 돈다
				}
				else = {
					set_country_flag = TFRKPHN_ge22_all_sent
					country_event = { id = tfrkphn.7883 }
				}
			}
		}
	}
}
'''
open(W+'common/on_actions/TFRKPHN_ge22_all_on_actions.txt','w',encoding='utf-8',newline='\n').write(OA)
L='l_korean:\n # [안내] 홍준표 정부 22대 총선 (불참, 전쟁 중) (tools/ge22_all)\n'
L+=' tfrkphn.7883.d_peace:0 "%s"\n'%D_PEACE.replace('\n','\\n')
L+=' tfrkphn.7883.d_war:0 "%s"\n'%D_WAR.replace('\n','\\n')
L+=' tfrkphn.7883.d_pre:0 "%s"\n'%D_PRE.replace('\n','\\n')
L+=' tfrkphn.7883.a:0 "새 국회가 열린다."\n'
open(W+'localisation/korean/TFRKPHN_ge22_all_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(L)
