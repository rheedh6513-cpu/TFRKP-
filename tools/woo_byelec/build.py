# [안내] 우원식 정부 초기의 보궐선거 (2026-12-15 사용자 "그렇게해"). 민주당 해산으로 빈 궐석(TFRKPHN_dpk_vac)을 채운다.
# 취임 45일 뒤 사건 7884. 궐석의 7할은 민주계 무소속(1번 칸), 2할은 헌정회복연대(2번 칸), 나머지는 우리공화당.
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
T='보궐선거'
A='당선증을 나눠 준다.'
D='''우원식 정부가 들어선 지 한 달 반 만에 전국 곳곳에서 국회의원 보궐선거가 치러졌다. 민주당이 강제로 해산되면서 의원직을 잃은 자리들이었다. 한꺼번에 이렇게 많은 보궐선거가 열린 것은 헌정 사상 처음이었다. 선거관리위원회는 투표용지를 인쇄하느라 주말에도 불을 켰다.

옛 민주당 사람들은 돌아갈 당이 없었다. 해산된 당의 이름과 강령은 다시 쓸 수 없었기 때문이다. 그들은 당적 없이 무소속으로 나왔다. 선거 벽보에는 당 마크 대신 후보의 얼굴과 이름만 크게 박혔다. 몇몇 후보는 벽보 한쪽에 해산 전의 지역구 의정 활동을 적어 넣었다.

헌정회복연대는 연정 안에서 후보를 조율했다. 수도권 몇 곳에서는 연대 후보와 옛 민주당 출신 무소속 후보가 맞붙었다. 우리공화당은 포격 뒤 흩어진 지지층을 다시 모으겠다며 대구와 경북에 후보를 냈다. 유세장에는 태극기를 든 사람들이 여전히 모였지만 예전만큼 많지는 않았다.

개표가 끝나자 궐석의 대부분은 옛 민주당 출신 무소속 당선자들이 되찾았다. 그들은 국회에서 민주계 무소속 모임을 꾸려 함께 움직이기로 했다. 헌정회복연대와 우리공화당도 몇 자리씩 가져갔다. 국회 본회의장의 빈 의석은 몇 년 만에 대부분 채워졌다.

우원식 대통령은 당선자들을 청와대로 불러 당적을 묻지 않고 한 사람씩 악수했다. 그는 국회가 다시 다 찼으니 헌법을 되살리는 일을 국회와 함께 하겠다고 말했다.'''
for b in BAN: assert b not in D+T+A,b
n=len(D.replace('\n','')); assert n>=630,n; print(n)
EV='''# [안내] 우원식 정부 초기 보궐선거 (2026-12-15). tools/woo_byelec/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7884
	title = tfrkphn.7884.t
	desc = tfrkphn.7884.d
	picture = GFX_TFRKPHN_assembly_vote
	is_triggered_only = yes
	fire_only_once = yes
	trigger = { has_country_flag = TFRKPHN_dpk_dissolved NOT = { has_country_flag = TFRKPHN_woo_ge28_done } }
	option = {
		name = tfrkphn.7884.a
		custom_effect_tooltip = TFRKPHN_woo_byelec_tt
		hidden_effect = {
			if = { limit = { NOT = { has_variable = TFRKPHN_dpk_vac } } set_variable = { TFRKPHN_dpk_vac = 0 } }
			if = { limit = { NOT = { has_variable = KOR_NatAsm_ORP_seats } } set_variable = { KOR_NatAsm_ORP_seats = 0 } }
			set_temp_variable = { by_dp = TFRKPHN_dpk_vac }
			multiply_temp_variable = { by_dp = 0.7 }
			round_temp_variable = by_dp
			set_temp_variable = { by_ppp = TFRKPHN_dpk_vac }
			multiply_temp_variable = { by_ppp = 0.2 }
			round_temp_variable = by_ppp
			set_temp_variable = { by_orp = TFRKPHN_dpk_vac }
			subtract_from_temp_variable = { by_orp = by_dp }
			subtract_from_temp_variable = { by_orp = by_ppp }
			add_to_variable = { KOR_NatAsm_DP_seats = by_dp }
			add_to_variable = { KOR_NatAsm_PPP_seats = by_ppp }
			add_to_variable = { KOR_NatAsm_ORP_seats = by_orp }
			set_variable = { TFRKPHN_dpk_vac = 0 }
			if = { limit = { check_variable = { KOR_NatAsm_DP_seats > 0 } NOT = { has_country_flag = TFRKPHN_snd_formed } }
				set_country_flag = TFRKPHN_dpk_indbloc
				set_party_name = { ideology = social_liberal long_name = TFRKPHN_dpk_indbloc_party_long name = TFRKPHN_dpk_indbloc_party }
			}
			KOR_rerender_NatAsm = yes
		}
		add_political_power = 25
	}
}
'''
open(W+'events/TFRKPHN_woo_byelec_events.txt','w',encoding='utf-8',newline='\n').write(EV)
L='l_korean:\n # [안내] 우원식 정부 초기 보궐선거 (tools/woo_byelec)\n'
L+=' tfrkphn.7884.t:0 "%s"\n tfrkphn.7884.d:0 "%s"\n tfrkphn.7884.a:0 "%s"\n'%(T,D.replace('\n','\\n'),A)
L+=' TFRKPHN_woo_byelec_tt:0 "민주당 해산으로 빈 §Y궐석§!이 채워집니다. 7할은 §Y민주계 무소속§!, 2할은 §Y헌정회복연대§!, 나머지는 §Y우리공화당§!이 가져갑니다."\n'
open(W+'localisation/korean/TFRKPHN_woo_byelec_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(L)
p=W+'events/TFRKPHN_impeach_events.txt'; raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig')
a='hidden_effect = { country_event = { id = tfrkphn.7055 days = 10 }'
if 'tfrkphn.7884' not in s:
    assert s.count(a)==1; s=s.replace(a,'hidden_effect = { country_event = { id = tfrkphn.7884 days = 45 } country_event = { id = tfrkphn.7055 days = 10 }')
    open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s.encode())
