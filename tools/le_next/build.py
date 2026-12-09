# -*- coding: utf-8 -*-
# [안내] 2번 묶음 나머지 (사용자 2026-12-09 16시 49분 "둘다하고 알려줘").
#  A) 7658 「차기 주자」: 2026년 12월 초 (19시 32분 후계 경선 안에 들어가도록 2027.1.15 에서 당김), 2026 지선 결과로 큰 광역(서울, 경기, 부산)을 누가 쥐었는지 보고 2028 총선 의석을 움직인다.
#     홍준표 계열(TFRKPHN_l6_hong_link): 경기(g6_9_d 추미애), 부산(g6_2_d 전재수)을 야당이 쥔 수 k. 서울은 이 계열에서 늘 국민의힘.
#       k=0 +4석(여권 주자 양향자, 박형준), k=1 -2, k=2 -6. TFRKPHN_hg_ge_calc 에 더한다.
#     제3지대(안철수·심상정, TFRKPHN_gov_jt_done): 서울(w1), 경기(w9), 부산(w2) 가운데 연합이 못 이긴 수 k.
#       k=0 +3석, 그 밖에는 -2 x k. 안철수는 국민의당 의석, 심상정은 정의당 의석에 더한다.
#     값은 TFRKPHN_nx_adj. 각 루트의 2028 총선 계산(hong_le26, ahn_le26, sim_le26)이 읽는다.
#  B) 7659 「삼김의 지방선거」: 삼김 정부(김부겸·김동연·김무성 트리) 임기 안의 첫 지방선거(2030/2034/2038년 6월 3일).
#     상황실 없이 정부 성적으로 여당이 이긴 광역 수(1~16)를 정한다:
#       8 + (안정도 - 50%) x 20 (±4) + 고유 장치(김부겸 개혁 저항 60 아래 +2 / 80 이상 -2, 김동연 빚 30 아래나 다 갚음 +2 / 70 이상 -2,
#       김무성 개헌 찬성 200 이상 +2 / 160 아래 -2) + 판 승 +1 / 패 -1 + 약속을 깼으면 -2.
#     압승 10+ / 선전 7~9 / 패배 4~6 / 참패 3 이하: 안정도 +5/+2/-2/-5%, 다음 대선 점수(김부겸·김동연) +1/0/0/-1, 김무성 개헌 찬성 +10/+5/-5/-10.
#     야당 단체장 9곳 이상이면 「지방 권력의 반대」(tools/local_opp, TFRKPHN_sk_le_wins 를 읽음).
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 차기 주자와 삼김의 지방선거. tools/le_next/build.py 가 만든다.\n'
SK = 'OR = { has_focus_tree = TFRKPHN_kbg_tree has_focus_tree = TFRKPHN_kdy_tree has_focus_tree = TFRKPHN_kms_tree }'
WIN = 'OR = { AND = { date > 2030.6.2 date < 2030.7.1 } AND = { date > 2034.6.2 date < 2034.7.1 } AND = { date > 2038.6.2 date < 2038.7.1 } }'

def effects():
    s = HDR + '''TFRKPHN_nx_star_calc = {
	set_variable = { TFRKPHN_nx_k = 0 }
	if = { limit = { has_country_flag = TFRKPHN_l6_hong_link }
		set_country_flag = TFRKPHN_nx_fam_hong
		if = { limit = { has_country_flag = TFRKPHN_g6_9_d } add_to_variable = { TFRKPHN_nx_k = 1 } }
		if = { limit = { has_country_flag = TFRKPHN_g6_2_d } add_to_variable = { TFRKPHN_nx_k = 1 } }
		if = { limit = { check_variable = { TFRKPHN_nx_k = 0 } } set_variable = { TFRKPHN_nx_adj = 4 } }
		else_if = { limit = { check_variable = { TFRKPHN_nx_k = 1 } } set_variable = { TFRKPHN_nx_adj = -2 } }
		else = { set_variable = { TFRKPHN_nx_adj = -6 } }
	}
	else_if = { limit = { has_country_flag = TFRKPHN_gov_jt_done }
		set_country_flag = TFRKPHN_nx_fam_jt
		if = { limit = { NOT = { has_country_flag = TFRKPHN_jt_w1_a } } add_to_variable = { TFRKPHN_nx_k = 1 } }
		if = { limit = { NOT = { has_country_flag = TFRKPHN_jt_w9_a } } add_to_variable = { TFRKPHN_nx_k = 1 } }
		if = { limit = { NOT = { has_country_flag = TFRKPHN_jt_w2_a } } add_to_variable = { TFRKPHN_nx_k = 1 } }
		if = { limit = { check_variable = { TFRKPHN_nx_k = 0 } } set_variable = { TFRKPHN_nx_adj = 3 } }
		else = { set_variable = { TFRKPHN_nx_adj = TFRKPHN_nx_k } multiply_variable = { TFRKPHN_nx_adj = -2 } }
	}
}
TFRKPHN_sk_le_calc = {
	set_variable = { TFRKPHN_sk_le_wins = 8 }
	set_temp_variable = { sk_t = 0 }
	if = { limit = { has_stability > 0.7 } set_temp_variable = { sk_t = 4 } }
	else_if = { limit = { has_stability > 0.6 } set_temp_variable = { sk_t = 2 } }
	else_if = { limit = { has_stability < 0.3 } set_temp_variable = { sk_t = -4 } }
	else_if = { limit = { has_stability < 0.4 } set_temp_variable = { sk_t = -2 } }
	add_to_variable = { TFRKPHN_sk_le_wins = sk_t }
	if = { limit = { has_focus_tree = TFRKPHN_kbg_tree has_variable = TFRKPHN_kbg_resist }
		if = { limit = { check_variable = { TFRKPHN_kbg_resist < 59.5 } } add_to_variable = { TFRKPHN_sk_le_wins = 2 } }
		if = { limit = { check_variable = { TFRKPHN_kbg_resist > 79.5 } } add_to_variable = { TFRKPHN_sk_le_wins = -2 } }
		if = { limit = { check_variable = { TFRKPHN_brd_kbg_res = 1 } } add_to_variable = { TFRKPHN_sk_le_wins = 1 } }
		if = { limit = { check_variable = { TFRKPHN_brd_kbg_res = 3 } } add_to_variable = { TFRKPHN_sk_le_wins = -1 } }
	}
	if = { limit = { has_focus_tree = TFRKPHN_kdy_tree }
		if = { limit = { OR = { has_country_flag = TFRKPHN_kdy_debtfree AND = { has_variable = TFRKPHN_kdy_debt check_variable = { TFRKPHN_kdy_debt < 30 } } } } add_to_variable = { TFRKPHN_sk_le_wins = 2 } }
		if = { limit = { has_variable = TFRKPHN_kdy_debt check_variable = { TFRKPHN_kdy_debt > 70 } NOT = { has_country_flag = TFRKPHN_kdy_debtfree } } add_to_variable = { TFRKPHN_sk_le_wins = -2 } }
		if = { limit = { check_variable = { TFRKPHN_brd_kdy_res = 1 } } add_to_variable = { TFRKPHN_sk_le_wins = 1 } }
		if = { limit = { check_variable = { TFRKPHN_brd_kdy_res = 3 } } add_to_variable = { TFRKPHN_sk_le_wins = -1 } }
	}
	if = { limit = { has_focus_tree = TFRKPHN_kms_tree }
		if = { limit = { OR = { has_country_flag = TFRKPHN_kms_parliamentary AND = { has_variable = TFRKPHN_kms_votes check_variable = { TFRKPHN_kms_votes > 199.5 } } } } add_to_variable = { TFRKPHN_sk_le_wins = 2 } }
		if = { limit = { has_variable = TFRKPHN_kms_votes check_variable = { TFRKPHN_kms_votes < 160 } } add_to_variable = { TFRKPHN_sk_le_wins = -2 } }
		if = { limit = { check_variable = { TFRKPHN_brd_kms_res = 1 } } add_to_variable = { TFRKPHN_sk_le_wins = 1 } }
		if = { limit = { check_variable = { TFRKPHN_brd_kms_res = 3 } } add_to_variable = { TFRKPHN_sk_le_wins = -1 } }
	}
	if = { limit = { has_country_flag = TFRKPHN_promise_broken } add_to_variable = { TFRKPHN_sk_le_wins = -2 } }
	clamp_variable = { var = TFRKPHN_sk_le_wins min = 1 max = 16 }
	round_variable = TFRKPHN_sk_le_wins
	if = { limit = { check_variable = { TFRKPHN_sk_le_wins > 9.5 } } set_variable = { TFRKPHN_sk_le_g = 4 } }
	else_if = { limit = { check_variable = { TFRKPHN_sk_le_wins > 6.5 } } set_variable = { TFRKPHN_sk_le_g = 3 } }
	else_if = { limit = { check_variable = { TFRKPHN_sk_le_wins > 3.5 } } set_variable = { TFRKPHN_sk_le_g = 2 } }
	else = { set_variable = { TFRKPHN_sk_le_g = 1 } }
}
'''
    wr('common/scripted_effects/TFRKPHN_le_next_scripted_effects.txt', s)

def on_actions():
    wr('common/on_actions/TFRKPHN_le_next_on_actions.txt', HDR + f'''on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ date > 2026.11.30 date < 2028.4.1 has_country_flag = TFRKPHN_l6_done NOT = {{ has_country_flag = TFRKPHN_nx_star_done }} OR = {{ has_country_flag = TFRKPHN_l6_hong_link has_country_flag = TFRKPHN_gov_jt_done }} }}
				set_country_flag = TFRKPHN_nx_star_done
				TFRKPHN_nx_star_calc = yes
				country_event = {{ id = tfrkphn.7658 }}
			}}
			if = {{ limit = {{ {SK} {WIN} NOT = {{ has_country_flag = TFRKPHN_sk_le_done }} }}
				set_country_flag = TFRKPHN_sk_le_done
				TFRKPHN_sk_le_calc = yes
				country_event = {{ id = tfrkphn.7659 }}
			}}
		}}
	}}
}}
''')

D_STAR = ('십이월 첫째 주, 여론조사 회사 세 곳이 같은 날 차기 대통령 적합도 조사를 내놓았다. 정당 지지율 표 아래에 처음으로 이름 열 개가 줄지어 섰다. 국회의원보다 시장과 도지사의 이름이 더 위에 있었다.\n\n'
          '[TFRKPHN_nx_dt]\n\n'
          '정무수석실 행정관은 조사표 세 장을 나란히 붙여 놓고 형광펜을 들었다. 지난 지방선거에서 누가 어느 자리를 가져갔는지가 그대로 이 표의 순서가 되어 있었다. 광역단체장은 매일 아침 지역 방송에 나오고, 공약을 직접 집행하고, 사진을 찍을 현장이 있었다. 국회의원 백 명이 하루 종일 떠들어도 도지사 한 사람의 착공식 사진 한 장을 이기기 어려웠다. 행정관은 형광펜 뚜껑을 닫고 보고서 맨 위에 한 줄을 적었다. 내년 총선은 이 이름들 아래에서 치러진다.\n\n그 보고서는 점심 전에 대통령 책상에 올라갔다. 오후 회의에서 누군가 총선 공천표를 꺼냈고, 회의 내내 아무도 그 표에 손을 대지 않았다.')
NX = {
 'h0': '1위와 2위는 여권의 몫이었다. 경기지사 양향자와 부산시장 박형준이 나란히 표 위쪽에 섰다. 야당은 광역 자리 대부분을 내주고 국회의원 이름만 남았다. 청와대 정무수석은 이 표를 그대로 대통령에게 올렸다. 대통령은 표를 오래 보지 않았다. 「이 사람들 총선 때 전부 유세차 태워라.」',
 'h1': '표 맨 위 한 자리는 야당 단체장의 몫이었다. 지난 지방선거에서 경기나 부산을 가져간 민주당 단체장이 출근길마다 정부 정책을 비판하는 기자회견을 열었고, 그 영상은 매일 아침 뉴스의 첫 꼭지가 되었다. 여권에는 그만한 얼굴이 없었다.',
 'h2': '표 맨 위 두 자리를 모두 야당 단체장이 차지했다. 경기지사 추미애와 부산시장 전재수였다. 두 사람은 한 주 걸러 한 번씩 서로의 지역을 찾아가 공동 기자회견을 열었다. 언론은 두 사람을 야권의 쌍두마차라고 불렀다. 여권 쪽 이름은 표 아래쪽에서 겨우 찾을 수 있었다.',
 'j0': '표 위쪽은 연합의 몫이었다. 서울과 경기와 부산을 모두 연합 후보가 가져간 뒤였다. 경기지사 김동연의 이름이 맨 위에 있었다. 거대 양당은 국회의원 이름으로 표를 채웠지만, 매일 아침 현장에 서는 얼굴을 이기지 못했다.',
 'j1': '표 위쪽 한 자리는 연합 밖 단체장의 몫이었다. 서울, 경기, 부산 가운데 한 곳을 거대 양당 후보가 가져간 뒤였다. 그 단체장은 연합 정부의 정책마다 지역 예산을 이유로 제동을 걸었고, 그때마다 이름이 올라갔다.',
 'j2': '표 위쪽 두 자리를 연합 밖 단체장들이 차지했다. 서울, 경기, 부산 가운데 두 곳을 거대 양당이 가져간 뒤였다. 두 단체장은 같은 날 같은 시각에 연합 정부를 비판하는 회견을 열었다. 언론은 그것을 양당의 반격이라고 불렀다.',
 'j3': '표 위쪽 세 자리를 모두 연합 밖 단체장들이 차지했다. 서울, 경기, 부산을 다 내준 뒤였다. 연합 쪽 이름은 표 가운데쯤에서 찾아야 했다. 연합 사무총장은 그 표를 회의 탁자에 엎어 놓았다.',
}
TT_STAR = {'h0': '2028 총선에서 여당 §G+4석§!', 'h1': '2028 총선에서 여당 §R-2석§!', 'h2': '2028 총선에서 여당 §R-6석§!',
           'j0': '2028 총선에서 우리 당 §G+3석§!', 'j1': '2028 총선에서 우리 당 §R-2석§!', 'j2': '2028 총선에서 우리 당 §R-4석§!', 'j3': '2028 총선에서 우리 당 §R-6석§!'}

D_SK = ('지방선거 다음 날 아침, 청와대 정무수석실 칠판에는 숫자 한 줄이 적혔다. 광역단체장 열여섯 자리 가운데 [TFRKPHN_sk_party] 후보가 이긴 곳은 [?TFRKPHN_sk_le_wins|0]곳이었다.\n\n'
        '[TFRKPHN_sk_le_dt]\n\n'
        '대통령은 그날 아침 국무회의를 미루고 칠판 앞에 섰다. 이긴 곳과 진 곳을 하나씩 짚어 가며 지난 사 년 동안 그 지역에 무엇을 약속했는지 물었다. 정무수석은 수첩을 넘기며 대답했다. 지킨 약속이 많은 곳은 이겼고, 미룬 약속이 많은 곳은 졌다. 대통령은 칠판의 숫자를 지우지 말라고 했다. 다음 대선까지 그 숫자는 거기 남았다.\n\n오후에는 시도지사 당선인 명단이 대통령실로 올라왔다. 여당 당선인 이름 옆에는 지난 선거 때 대통령이 찾아간 날짜가, 야당 당선인 이름 옆에는 그 지역에서 미뤄진 사업의 이름이 적혀 있었다. 대통령은 두 번째 줄을 더 오래 읽었다.')
SK_G = {
 4: '압승이었다. 세 사람의 저녁을 함께했던 두 김씨가 그날 밤 축하 전화를 걸었다. 야당은 지도부 사퇴를 놓고 밤새 회의를 했다. 지방 정부와 중앙 정부의 손발이 맞는 사 년이 시작되었다.',
 3: '선전이었다. 수도권은 반쯤 내줬지만 나머지에서 버텼다. 대통령실은 이겼다고 했고, 야당은 덜 졌다고 했다. 두 말 모두 틀리지 않았다.',
 2: '패배였다. 지도에 여당 색은 군데군데에만 남았다. 야당 시도지사들은 당선 다음 날 공동 성명을 내고 정부 핵심 사업의 지방비 분담을 다시 논의하자고 했다.',
 1: '참패였다. 출구조사 화면에서 여당 색은 거의 보이지 않았다. 야당 시도지사 협의회는 취임식도 하기 전에 정부 정책 전면 재검토를 요구했다. 여의도에서는 다음 대선이 벌써 끝났다는 말이 돌았다.',
}
TT_SK = {4: '안정도 §G+5%§!\\n다음 대선 점수 §G+1§! (김무성 정부는 개헌 찬성 §G+10§!)',
         3: '안정도 §G+2%§!\\n(김무성 정부는 개헌 찬성 §G+5§!)',
         2: '안정도 §R-2%§!\\n(김무성 정부는 개헌 찬성 §R-5§!)',
         1: '안정도 §R-5%§!\\n다음 대선 점수 §R-1§! (김무성 정부는 개헌 찬성 §R-10§!)'}
SK_EFF = {4: (0.05, 1, 10), 3: (0.02, 0, 5), 2: (-0.02, 0, -5), 1: (-0.05, -1, -10)}

def events():
    ev = HDR + 'add_namespace = tfrkphn\n'
    ev += ('country_event = {\n\tid = tfrkphn.7658\n\ttitle = tfrkphn.7658.t\n\tdesc = tfrkphn.7658.d\n\tpicture = GFX_TFRKPHN_hp_7658\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
           '\toption = {\n\t\tname = tfrkphn.7658.a\n')
    for k in TT_STAR:
        fam = 'TFRKPHN_nx_fam_hong' if k[0] == 'h' else 'TFRKPHN_nx_fam_jt'
        ev += f'\t\tif = {{ limit = {{ has_country_flag = {fam} check_variable = {{ TFRKPHN_nx_k = {k[1]} }} }} custom_effect_tooltip = TFRKPHN_nx_tt_{k} }}\n'
    ev += '\t}\n}\n'
    ev += ('country_event = {\n\tid = tfrkphn.7659\n\ttitle = tfrkphn.7659.t\n\tdesc = tfrkphn.7659.d\n\tpicture = GFX_TFRKPHN_ph_7113\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
           '\toption = {\n\t\tname = tfrkphn.7659.a\n')
    for g, (st, pt, kv) in SK_EFF.items():
        ev += (f'\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_sk_le_g = {g} }} }} add_stability = {st} custom_effect_tooltip = TFRKPHN_sk_le_tt{g}\n'
               f'\t\t\thidden_effect = {{ set_variable = {{ TFRKPHN_sk_le_pt = {pt} }} if = {{ limit = {{ has_variable = TFRKPHN_kms_votes }} add_to_variable = {{ TFRKPHN_kms_votes = {kv} }} }} }}\n\t\t}}\n')
    ev += '\t}\n}\n'
    wr('events/TFRKPHN_le_next_events.txt', ev)
    L = ['l_korean:', ' # [안내] tools/le_next/build.py 가 만든다. Claude가 쓴 글.',
         ' tfrkphn.7658.t:0 "차기 주자"', f' tfrkphn.7658.d:0 "{esc(D_STAR)}"', ' tfrkphn.7658.a:0 "이 이름들 아래에서."',
         ' tfrkphn.7659.t:0 "지방선거"', f' tfrkphn.7659.d:0 "{esc(D_SK)}"', ' tfrkphn.7659.a:0 "숫자를 지우지 마라."',
         ' TFRKPHN_sk_party_new:0 "신민당"', ' TFRKPHN_sk_party_hjr:0 "헌정회복연대"']
    for k, v in NX.items():
        L += [f' TFRKPHN_nx_d_{k}:0 "{esc(v)}"', f' TFRKPHN_nx_tt_{k}:0 "{TT_STAR[k]}"']
    for g, v in SK_G.items():
        L += [f' TFRKPHN_sk_le_d{g}:0 "{esc(v)}"', f' TFRKPHN_sk_le_tt{g}:0 "{TT_SK[g]}"']
    wr('localisation/korean/TFRKPHN_le_next_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    sl = HDR + 'defined_text = {\n\tname = TFRKPHN_nx_dt\n'
    for k in NX:
        fam = 'TFRKPHN_nx_fam_hong' if k[0] == 'h' else 'TFRKPHN_nx_fam_jt'
        sl += f'\ttext = {{ trigger = {{ has_country_flag = {fam} check_variable = {{ TFRKPHN_nx_k = {k[1]} }} }} localization_key = TFRKPHN_nx_d_{k} }}\n'
    sl += '}\ndefined_text = {\n\tname = TFRKPHN_sk_le_dt\n'
    for g in SK_G:
        sl += f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_sk_le_g = {g} }} }} localization_key = TFRKPHN_sk_le_d{g} }}\n'
    sl += ('}\ndefined_text = {\n\tname = TFRKPHN_sk_party\n\ttext = { trigger = { has_focus_tree = TFRKPHN_kms_tree } localization_key = TFRKPHN_sk_party_hjr }\n'
           '\ttext = { localization_key = TFRKPHN_sk_party_new }\n}\n')
    wr('common/scripted_localisation/TFRKPHN_le_next_scripted_loc.txt', sl)
    for d, n in [(D_STAR, 7658), (D_SK, 7659)]:
        assert len(d) > 330, n

# 다른 도구가 만든 계산에 한 줄씩 (그 도구의 원본에도 넣어 다시 돌려도 남게)
HOOKS = [
 ('tools/hong_le26/build.py', '\tround_variable = {V}ge\n',
  '\tif = {{ limit = {{ has_variable = TFRKPHN_nx_adj }} add_to_variable = {{ {V}ge = TFRKPHN_nx_adj }} }}\t# le_next 차기 주자\n'),
 ('tools/ahn_le26/build.py', '\tif = {{ limit = {{ has_country_flag = TFRKPHN_ahn_split }} subtract_from_temp_variable = {{ g_pp = 6 }} }}\n',
  '\tif = {{ limit = {{ has_variable = TFRKPHN_nx_adj }} add_to_temp_variable = {{ g_pp = TFRKPHN_nx_adj }} }}\t# le_next 차기 주자\n'),
 ('tools/sim_le26/build.py', '\tif = { limit = { has_country_flag = TFRKPHN_sim_ec_passed } multiply_temp_variable = { g_jp = 1.6 } }\n',
  '\tif = { limit = { has_variable = TFRKPHN_nx_adj } add_to_temp_variable = { g_jp = TFRKPHN_nx_adj } }\t# le_next 차기 주자\n'),
]
def hooks():
    for p, a, b in HOOKS:
        s = open(R + p, encoding='utf-8').read()
        if 'le_next 차기 주자' in s: continue
        assert s.count(a) == 1, p
        s = s.replace(a, b + a)
        open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
    # 다음 대선 점수 (nx_build.py 가 저장소에 없어 사건 파일을 직접 고친다)
    p = R + 'events/TFRKPHN_nx_events.txt'; s = open(p, encoding='utf-8').read()
    a = '\t\t\tif = { limit = { NOT = { has_country_flag = TFRKPHN_promise_broken } } add_to_temp_variable = { TFRKPHN_nx_sc = 1 } }\n'
    if 'le_next' not in s:
        assert s.count(a) == 2
        s = s.replace(a, a + '\t\t\tif = { limit = { has_variable = TFRKPHN_sk_le_pt } add_to_temp_variable = { TFRKPHN_nx_sc = TFRKPHN_sk_le_pt } }\t# le_next 삼김의 지방선거\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    # 야당 단체장: 삼김 정부는 지방선거 결과 수로 「지방 권력의 반대」만
    p = R + 'tools/local_opp/build.py'; s = open(p, encoding='utf-8').read()
    a = "    s += '\\telse = {\\n'\n"
    if 'le_next 삼김의 지방선거' not in s:
        assert s.count(a) == 1
        s = s.replace(a, '''    s += ('\\telse_if = { limit = { has_variable = TFRKPHN_sk_le_wins } # le_next 삼김의 지방선거: 16 - 여당 승리 수\\n'
          '\\t\\tset_variable = { TFRKPHN_opp_total = 16 } subtract_from_variable = { TFRKPHN_opp_total = TFRKPHN_sk_le_wins }\\n'
          '\\t\\tset_variable = { TFRKPHN_opp_nat = TFRKPHN_opp_total } subtract_from_variable = { TFRKPHN_opp_nat = 8 }\\n'
          '\\t\\tclamp_variable = { var = TFRKPHN_opp_nat min = 0 max = 17 } multiply_variable = { TFRKPHN_opp_nat = -0.03 }\\n'
          '\\t\\tif = { limit = { check_variable = { TFRKPHN_opp_total > 8.5 } NOT = { has_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } } } add_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } }\\n'
          '\\t\\tif = { limit = { check_variable = { TFRKPHN_opp_total < 8.5 } has_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } } remove_dynamic_modifier = { modifier = TFRKPHN_local_opp_nat } }\\n\\t}\\n')
''' + a)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    effects(); on_actions(); events(); hooks(); print('ok')
