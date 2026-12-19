# 합당 반대파의 작은 당 (사용자 2026-12-19 "1,2로"): 1) 자라는 당 TFRKPHN_sk_reb (5에서 시작) 2) 대선 직전 킹메이커 「젊은 당의 조건」.
# 7924 작은 당의 지방선거(2030) / 7925 합당의 균열(25 이상) / 7926 젊은 당의 조건(3김 임기 끝, 다음 대선 계산 전).
# 이름 없는 초선 의원이 대표. 박지현·김용태·천하람은 행동만 (말은 쓰지 않음).
import re
R = '/home/claude/work/'
T = {}
T[7924] = ('작은 당의 지방선거', '''개표 방송 화면 오른쪽 아래, 정당 득표율 그래프의 맨 끝에 작은 막대 하나가 올라왔다. 의원회관 사무실 한 칸에서 시작한 그 당의 막대였다. 앵커는 막대의 숫자를 한 번 읽고 다음 화면으로 넘어갔다. 그 몇 초 동안 마포의 한 상가 건물 4층에서는 박수가 터졌다.

당사는 마포의 한 상가 4층에 있었다. 엘리베이터가 없어서 기자들은 계단을 걸어 올라왔다. 사무실 벽에는 합당 결의 대회 날 찍힌 사진이 걸려 있었다. 끌려 나가며 손을 뻗는 초선 의원의 사진이었다. 그는 이제 그 당의 대표였다.

선거운동은 돈 대신 발로 했다. 박지현은 수도권의 대학가와 지하철역을 돌았다. 김용태는 영남의 시장 골목을, 천하람은 호남의 농협 창고 앞을 맡았다. 세 사람은 매일 밤 단체방에 그날 만난 사람 수를 적었다. 숫자는 처음에는 두 자리였다가 선거 마지막 주에는 네 자리가 되었다.

개표가 끝나 갈 무렵 광역의원 당선자 명단에 그 당의 이름이 몇 줄 올라왔다. 당사의 당원들은 소리를 지르지 않았다. 몇은 울었고, 몇은 다음 날 아침 출근 때문에 먼저 계단을 내려갔다.

대표는 마지막 개표 결과를 확인한 뒤 화이트보드 앞으로 갔다. 정강 첫 줄 아래에는 그동안 당원들이 적은 이름이 빽빽하게 차 있었다. 그는 빈자리를 찾아 오늘 당선된 사람들의 이름을 하나씩 적었다.''',
 [('a', '작은 막대가 자란다.', 'if = { limit = { check_variable = { TFRKPHN_sk_reb > 9.5 } } add_to_variable = { TFRKPHN_sk_reb = 3 } add_stability = -0.02 } else = { add_to_variable = { TFRKPHN_sk_reb = -2 } }',
   '새 당 지지율이 10% 이상이면 §R+3§!, 여당 안정도 §R-2%§!\n10% 아래면 새 당 지지율 §G-2§!')])
T[7925] = ('합당의 균열', '''월요일 오전 9시, 여당 원내대표실 앞 복도에 의원 열다섯이 줄을 섰다. 그들은 손에 든 봉투를 원내행정실 직원에게 차례로 건넸다. 봉투 겉면에는 탈당계라고 적혀 있었다. 직원은 접수 도장을 찍다가 잉크가 모자라 옆 책상의 도장을 빌려 왔다.

열다섯 명 가운데 아홉은 합당 때 다른 당에서 넘어온 사람들이었다. 남은 여섯은 원래 여당에 있던 의원들이었다. 여섯 명은 지역구 여론조사를 들고 다녔다. 새 당의 지지율이 여당 후보를 앞선 동네가 그들의 지역구에 걸쳐 있었다.

탈당 기자회견은 마포의 상가 4층 당사에서 열렸다. 좁은 사무실에 의원 열다섯이 다 들어서지 못해 절반은 계단에 서서 회견을 지켜보았다. 대표가 된 초선 의원은 그들 앞에서 고개를 숙이지도 웃지도 않았다. 그는 새로 들어온 사람들에게 정강이 적힌 화이트보드를 말없이 가리켰다. 의원들은 한 사람씩 그 앞으로 가서 첫 줄을 읽었다.

천하람은 회견장 뒤편에서 새 의원들의 이름표를 하나씩 붙였다. 박지현과 김용태는 쏟아지는 전화를 나눠 받았다. 전화 가운데 절반은 다음 탈당을 저울질하는 여당 의원 보좌관들이었다.

청와대에서 대통령은 탈당 의원 명단을 받았다. 그는 명단을 끝까지 읽고 비서실장에게 원내대표를 부르라고 했다. 그리고 합당 축하연 날 신문 1면 사진이 담긴 액자를 벽에서 내리게 했다.''',
 [('a', '열다섯 장의 탈당계', 'add_stability = -0.03 add_to_variable = { TFRKPHN_sk_reb = 3 } TFRKPHN_sk_reb_split = yes', '여당 의원 §R15명§!이 떠납니다. 안정도 §R-3%§!, 새 당 지지율 §R+3§!')])
T[7926] = ('젊은 당의 조건', '''대선을 석 달 앞둔 화요일, 마포 상가 4층 당사에서 기자회견이 열렸다. 대표가 된 초선 의원이 단상에 섰고, 그 뒤에 박지현과 김용태와 천하람이 한 줄로 섰다. 회견문은 한 장이었다.

새 당은 이번 대선에 독자 후보를 내지 않을 수도 있다고 했다. 조건은 둘이었다. 여당 후보가 다음 총선 전에 선거구제를 바꿔 작은 당도 득표만큼 의석을 얻게 하겠다고 약속할 것. 합당 결의 대회에서 끌려 나간 그날의 일을 공개적으로 사과할 것.

기자 하나가 조건을 거절하면 어떻게 하느냐고 물었다. 대표는 그럼 우리도 우리 이름으로 나간다고만 했다. 여론조사는 새 당이 후보를 내면 여당 후보의 표가 가장 많이 빠진다고 말하고 있었다. 회견이 끝나자 세 사람은 말없이 단상에서 내려왔다. 계단 아래에서 기다리던 당원들은 박수 대신 회견문 사본을 나눠 들고 흩어졌다.

그날 오후 청와대 회의실에서 정무수석이 여론조사 표를 돌렸다. 여당 후보 캠프의 전략통은 선거구제 약속은 해 줄 수 있지만 사과는 안 된다고 했다. 합당을 함께 이끌었던 당 대표 하나는 사과하는 순간 합당 자체가 잘못이었다고 인정하는 셈이라고 했다.

대통령은 회의 내내 말이 없었다. 회의가 끝난 뒤 그는 혼자 남아 그날 결의 대회 영상을 다시 틀었다. 끌려 나가며 손을 뻗는 초선 의원의 모습에서 화면을 멈추고, 수화기를 들었다.''',
 [('a', '두 조건을 받는다', 'add_political_power = -75 add_stability = -0.01 set_country_flag = TFRKPHN_sk_reb_pact', '다음 대선 점수 §G+1§!\n선거구제 개편과 공개 사과를 약속합니다.'),
  ('b', '조건을 거절한다', 'add_political_power = 25 set_country_flag = TFRKPHN_sk_reb_refused', '새 당이 독자 후보를 냅니다. 다음 대선 점수 §R-1§!\n새 당 지지율이 15% 이상이면 §R-1§! 더')])
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
ev = ['# [안내] 합당 반대파의 작은 당. tools/sk_reb/build.py 가 만든다.', 'add_namespace = tfrkphn']
L = ['l_korean:', ' # [안내] tools/sk_reb/build.py 가 만든다. Claude 글.']
for eid, (title, body, opts) in T.items():
    DESC = [f'\tdesc = tfrkphn.{eid}.d'] if eid != 7924 else ['\tdesc = { text = tfrkphn.7924.d_g trigger = { check_variable = { TFRKPHN_sk_reb_gov > 0.5 } } }', '\tdesc = { text = tfrkphn.7924.d trigger = { NOT = { check_variable = { TFRKPHN_sk_reb_gov > 0.5 } } } }']
    ev += ['country_event = {', f'\tid = tfrkphn.{eid}', f'\ttitle = tfrkphn.{eid}.t'] + DESC + [ '\tpicture = GFX_TFRKPHN_ph_7922', '\tis_triggered_only = yes', '\tfire_only_once = yes']
    for k, n, eff, tt in opts:
        ev += ['\toption = {', f'\t\tname = tfrkphn.{eid}.{k}', f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt', '\t\thidden_effect = { ' + eff + ' clamp_variable = { var = TFRKPHN_sk_reb min = 0 max = 40 } }' if 'sk_reb' in eff else '\t\t' + eff, '\t}']
        if 'add_stability' in eff and 'hidden_effect' in ev[-2]:
            pass
        L.append(f' tfrkphn.{eid}.{k}_tt:0 "{esc(tt)}"')
    ev.append('}')
    L += [f' tfrkphn.{eid}.t:0 "{esc(title)}"', f' tfrkphn.{eid}.d:0 "{esc(body)}"'] + [f' tfrkphn.{eid}.{k}:0 "{esc(n)}"' for k, n, *_ in opts]
G = T[7924][1].replace('개표가 끝나 갈 무렵 광역의원 당선자 명단에 그 당의 이름이 몇 줄 올라왔다.', '개표가 끝나 갈 무렵 광역의원 당선자 명단에 그 당의 이름이 몇 줄 올라왔다. 새벽 2시에는 광역단체장 당선 확정 자막에 그 당의 이름이 처음으로 떴다. 의원회관 사무실 한 칸에서 시작한 지 몇 해 만에 얻은 광역단체장 자리가 §Y[?TFRKPHN_sk_reb_gov|0]§!곳이었다.')
L.append(f' tfrkphn.7924.d_g:0 "{esc(G)}"')
open(R + 'events/TFRKPHN_sk_reb_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(ev) + '\n')
L.append(' TFRKPHN_sk_reb_start_tt:0 "의원회관에서 작은 당이 생깁니다. 새 당 지지율 §Y5%§!에서 시작 (김무성 정부라면 §Y10%§!). 안정도가 낮으면 자라고, 2030 지방선거와 다음 대선에 영향을 줍니다."')
open(R + 'localisation/korean/TFRKPHN_sk_reb_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
SK = 'OR = { has_focus_tree = TFRKPHN_kbg_tree has_focus_tree = TFRKPHN_kdy_tree has_focus_tree = TFRKPHN_kms_tree }'
open(R + 'common/scripted_effects/TFRKPHN_sk_reb_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] tools/sk_reb/build.py 가 만든다.
TFRKPHN_sk_reb_start = {
	set_variable = { TFRKPHN_sk_reb = 5 }
	if = { limit = { has_focus_tree = TFRKPHN_kms_tree } set_variable = { TFRKPHN_sk_reb = 10 } }
}
TFRKPHN_sk_reb_split = {
	if = { limit = { has_focus_tree = TFRKPHN_kms_tree } subtract_from_variable = { KOR_NatAsm_PPP_seats = 15 } }
	else = { subtract_from_variable = { KOR_NatAsm_DP_seats = 15 } }
	add_to_variable = { KOR_NatAsm_Ind_seats = 15 }
}
''')
open(R + 'common/on_actions/TFRKPHN_sk_reb_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 작은 당 자라기. tools/sk_reb/build.py 가 만든다.
on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ has_country_flag = TFRKPHN_sk_rebels {SK} }}
				if = {{ limit = {{ has_stability < 0.45 }} add_to_variable = {{ TFRKPHN_sk_reb = 0.15 }} }}
				if = {{ limit = {{ has_stability > 0.6 }} add_to_variable = {{ TFRKPHN_sk_reb = -0.05 }} }}
				clamp_variable = {{ var = TFRKPHN_sk_reb min = 0 max = 40 }}
				if = {{ limit = {{ check_variable = {{ TFRKPHN_sk_reb > 24.5 }} NOT = {{ has_country_flag = TFRKPHN_sk_reb_s25 }} }} set_country_flag = TFRKPHN_sk_reb_s25 country_event = {{ id = tfrkphn.7925 days = 3 }} }}
				if = {{ limit = {{ has_country_flag = TFRKPHN_sk_le_done NOT = {{ has_country_flag = TFRKPHN_sk_reb_le }} }} set_country_flag = TFRKPHN_sk_reb_le country_event = {{ id = tfrkphn.7924 days = 7 }} }}
			}}
			if = {{ limit = {{ has_country_flag = TFRKPHN_sk_rebels has_country_flag = TFRKPHN_samkim_end NOT = {{ has_country_flag = TFRKPHN_sk_reb_cond }} }}
				set_country_flag = TFRKPHN_sk_reb_cond country_event = {{ id = tfrkphn.7926 days = 10 }}
			}}
		}}
	}}
}}
''')
# 7923 에서 시작값
p = R + 'events/TFRKPHN_sk_merge_events.txt'; s = open(p, encoding='utf-8').read()
if 'TFRKPHN_sk_reb_start' not in s:
    s = s.replace('\t\tset_country_flag = TFRKPHN_sk_rebels\n', '\t\tset_country_flag = TFRKPHN_sk_rebels\n\t\tcustom_effect_tooltip = TFRKPHN_sk_reb_start_tt\n\t\tTFRKPHN_sk_reb_start = yes\n')
open(p, 'w', encoding='utf-8').write(s)
q = R + 'tools/sk_merge/build.py'; t = open(q, encoding='utf-8').read()
if 'TFRKPHN_sk_reb_start' not in t:
    t = t.replace('\\t\\tset_country_flag = TFRKPHN_sk_rebels\\n', '\\t\\tset_country_flag = TFRKPHN_sk_rebels\\n\\t\\tcustom_effect_tooltip = TFRKPHN_sk_reb_start_tt\\n\\t\\tTFRKPHN_sk_reb_start = yes\\n')
open(q, 'w', encoding='utf-8').write(t)
# 다음 대선 점수 (7138, 7139)
n = R + 'events/TFRKPHN_nx_events.txt'; u = open(n, encoding='utf-8').read()
u = re.sub(r'\t\t\tif = \{ limit = \{ has_country_flag = TFRKPHN_sk_re[^\n]*# sk_reb\n', '', u)
add = ('\t\t\tif = { limit = { has_country_flag = TFRKPHN_sk_reb_pact } add_to_temp_variable = { TFRKPHN_nx_sc = 1 } }\t# sk_reb\n'
       '\t\t\tif = { limit = { has_country_flag = TFRKPHN_sk_reb_refused } add_to_temp_variable = { TFRKPHN_nx_sc = -1 } if = { limit = { check_variable = { TFRKPHN_sk_reb > 14.5 } } add_to_temp_variable = { TFRKPHN_nx_sc = -1 } } }\t# sk_reb\n')
u = u.replace('add_to_temp_variable = { TFRKPHN_nx_sc = -1 } }\t# rival 대결 저울\n', 'add_to_temp_variable = { TFRKPHN_nx_sc = -1 } }\t# rival 대결 저울\n' + add)
open(n, 'w', encoding='utf-8').write(u)
print(u.count('# sk_reb'))
for e, (a, b, c) in T.items(): print(e, len(b.replace('\n', '')))
