# -*- coding: utf-8 -*-
# [안내] 심상정 루트: 2026 지방선거가 실제로 판을 가르게 (사용자 2026-12-09 15시 32분 "하고 예시 보여줘봐").
#  예전에는 지선(제3지대 3파전, tri_local / gov_jt)이 지역 버프와 여당 지지율만 움직였다.
#  이제 연합이 이긴 광역단체장 수(TFRKPHN_jt_wa, 16곳)로 성적을 매기고 다섯 가지가 갈린다:
#   1) 같은 날 국회의원 재보궐 5석: 정의당이 압승 4 / 선전 2 / 패배 1 / 참패 0석 (나머지는 민주당)
#   2) 국민의당 연합 유지도: +10 / +5 / -5 / -15
#   3) 민주당 협력도: +5 / 0 / -5 / -10
#   4) 정의당 당내 불만(새 값 TFRKPHN_sim_rift, 0~100, 처음 20): -15 / -5 / +15 / +35
#   5) 다음 총선 기반 TFRKPHN_sim_le26_base = 이긴 광역단체장 수 (2028 총선 계산에 쓸 값)
#  당내 불만이 60을 넘으면 7641 「책임론」, 85를 넘으면 7642 「세 장의 탈당계」(정의당 3석이 무소속으로). 불만은 매주 0.25씩 가라앉는다.
#  개혁이 통과할 때마다 당내 불만 -3 (TFRKPHN_sim_rf_pace 에 # sim_le26 줄을 넣는다).
#  글은 Claude가 쓴 해라체. 다시 돌려도 된다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 심상정 루트 2026 지선의 결과. tools/sim_le26/build.py 가 만든다.\n'
CL = ('clamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 } clamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 } '
      'clamp_variable = { var = TFRKPHN_sim_rift min = 0 max = 100 } if = { limit = { has_variable = TFRKPHN_sim_ahn } clamp_variable = { var = TFRKPHN_sim_ahn min = 0 max = 100 } }')
# 성적: (번호, 하한 jt_wa, 이름, 재보궐 정의당 몫, 연합, 민주당, 불만, 안정도)
GR = [(4, 8.5, '압승', 4, 10, 5, -15, 0.05), (3, 5.5, '선전', 2, 5, 0, -5, 0.02), (2, 2.5, '패배', 1, -5, -5, 15, -0.02), (1, -1, '참패', 0, -15, -10, 35, -0.05)]

def effects():
    s = HDR + 'TFRKPHN_sim_le26_grade = {\n'
    for i, (n, lo, *_ ) in enumerate(GR):
        kw = 'if' if i == 0 else 'else_if'
        s += f'\t{kw} = {{ limit = {{ check_variable = {{ TFRKPHN_jt_wa > {lo} }} }} set_variable = {{ TFRKPHN_sim_le26_g = {n} }} }}\n' if lo >= 0 else f'\telse = {{ set_variable = {{ TFRKPHN_sim_le26_g = {n} }} }}\n'
    s += '\tset_variable = { TFRKPHN_sim_le26_base = TFRKPHN_jt_wa }\n}\n'
    s += 'TFRKPHN_sim_le26_apply = {\n\tif = { limit = { NOT = { has_variable = TFRKPHN_sim_rift } } set_variable = { TFRKPHN_sim_rift = 20 } }\n'
    for n, lo, nm, jp, ahn, dem, rift, st in GR:
        s += (f'\tif = {{ limit = {{ check_variable = {{ TFRKPHN_sim_le26_g = {n} }} }}\n'
              f'\t\tadd_to_variable = {{ KOR_NatAsm_JP_seats = {jp} }} add_to_variable = {{ KOR_NatAsm_DP_seats = {5 - jp} }}\n'
              f'\t\tset_temp_variable = {{ le_lost = 5 }} TFRKPHN_sim_le26_take = yes\n'
              f'\t\tif = {{ limit = {{ has_variable = TFRKPHN_sim_ahn NOT = {{ has_country_flag = TFRKPHN_sim_ahn_broken }} }} add_to_variable = {{ TFRKPHN_sim_ahn = {ahn} }} }}\n'
              f'\t\tadd_to_variable = {{ TFRKPHN_sim_dem = {dem} }} add_to_variable = {{ TFRKPHN_sim_rift = {rift} }}\n\t}}\n')
    s += f'\t{CL}\n\tKOR_rerender_NatAsm = yes\n\tTFRKPHN_sim_seats_calc = yes\n}}\n'
    # 재보궐 5석은 원래 국민의힘 3, 민주당 2 자리였다고 보고 거기서 뺀다
    s += ('TFRKPHN_sim_le26_take = {\n\tadd_to_variable = { KOR_NatAsm_PPP_seats = -3 } add_to_variable = { KOR_NatAsm_DP_seats = -2 }\n'
          '\tclamp_variable = { var = KOR_NatAsm_PPP_seats min = 0 max = 300 } clamp_variable = { var = KOR_NatAsm_DP_seats min = 0 max = 300 }\n}\n')
    wr('common/scripted_effects/TFRKPHN_sim_le26_scripted_effects.txt', s)

def on_actions():
    wr('common/on_actions/TFRKPHN_sim_le26_on_actions.txt', HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_focus_tree = TFRKPHN_sim_tree has_country_flag = TFRKPHN_l6_done NOT = { has_country_flag = TFRKPHN_sim_le26_done } }
				set_country_flag = TFRKPHN_sim_le26_done
				TFRKPHN_sim_le26_grade = yes
				country_event = { id = tfrkphn.7640 days = 2 }
			}
			if = { limit = { has_focus_tree = TFRKPHN_sim_tree has_variable = TFRKPHN_sim_rift }
				add_to_variable = { TFRKPHN_sim_rift = -0.25 }
				clamp_variable = { var = TFRKPHN_sim_rift min = 0 max = 100 }
				if = { limit = { check_variable = { TFRKPHN_sim_rift > 59.5 } NOT = { has_country_flag = TFRKPHN_sim_rift_blame } }
					set_country_flag = TFRKPHN_sim_rift_blame
					country_event = { id = tfrkphn.7641 days = 3 }
				}
				if = { limit = { check_variable = { TFRKPHN_sim_rift > 84.5 } NOT = { has_country_flag = TFRKPHN_sim_rift_split } }
					set_country_flag = TFRKPHN_sim_rift_split
					country_event = { id = tfrkphn.7642 days = 5 }
				}
			}
		}
	}
}
''')

D0 = ('지방선거 다음 날 아침, 대통령실 정무수석실 칠판에는 숫자 두 줄이 적혔다. 위 줄은 광역단체장, 아래 줄은 같은 날 치른 국회의원 재보궐선거 다섯 석이었다. 연합이 이긴 광역단체장은 열여섯 곳 가운데 [?TFRKPHN_jt_wa|0]곳이었다.\n\n'
      '[TFRKPHN_sim_le26_dt]\n\n'
      '심상정은 그날 국무회의를 십 분 만에 끝냈다. 장관들이 나간 뒤 그는 칠판 앞에 혼자 남아 아래 줄 숫자를 오래 보았다. 광역단체장은 다음 지선까지 사 년을 가지만, 국회의 다섯 석은 내일 아침 본회의부터 표가 된다.')
G_TXT = {
 4: '압승이었다. 출구조사가 뜨자 국회 정의당 상황실에서는 누군가 의자 위로 올라갔다. 재보궐 다섯 석 가운데 넷을 정의당이 가져갔다. 국민의당 대표는 이튿날 아침 먼저 전화를 걸어 축하한다고 했고, 민주당 원내대표실에서는 개혁 법안 일정을 다시 잡자는 연락이 왔다. 당 안에서 지도부를 흔들던 목소리는 하룻밤 사이에 잦아들었다.',
 3: '선전이었다. 수도권은 내줬지만 충청과 호남에서 버텼다. 재보궐 다섯 석 가운데 둘을 정의당이 가져갔다. 국민의당은 축하 논평을 냈고, 민주당은 아무 논평도 내지 않았다. 당 안에서는 이 정도면 됐다는 말과 이 정도로는 모자라다는 말이 반씩 섞였다.',
 2: '패배였다. 연합의 색이 칠해진 곳은 지도 군데군데뿐이었다. 재보궐에서는 한 석만 건졌다. 국민의당 쪽에서는 연합 방식을 다시 생각해 봐야 한다는 말이 흘러나왔고, 민주당은 개혁의 속도가 표를 깎았다고 논평했다. 정의당 의원총회는 새벽 두 시까지 이어졌다.',
 1: '참패였다. 출구조사 화면에 연합의 색은 거의 없었다. 재보궐 다섯 석도 하나도 건지지 못했다. 국민의당 대표는 연합 협의를 잠시 멈추자는 문자를 보냈다. 민주당은 대통령 탓이라는 논평을 냈다. 정의당 게시판에는 개표가 끝나기도 전에 지도부 사퇴를 요구하는 글이 백 개 넘게 올라왔다.',
}
TT = {4: '재보궐 §G정의당 4석§!, 민주당 1석\\n국민의당 연합 §G+10§!, 민주당 협력도 §G+5§!\\n당내 불만 §G-15§!, 안정도 §G+5%§!',
      3: '재보궐 §G정의당 2석§!, 민주당 3석\\n국민의당 연합 §G+5§!\\n당내 불만 §G-5§!, 안정도 §G+2%§!',
      2: '재보궐 정의당 1석, §R민주당 4석§!\\n국민의당 연합 §R-5§!, 민주당 협력도 §R-5§!\\n당내 불만 §R+15§!, 안정도 §R-2%§!',
      1: '재보궐 §R정의당 0석§!, 민주당 5석\\n국민의당 연합 §R-15§!, 민주당 협력도 §R-10§!\\n당내 불만 §R+35§!, 안정도 §R-5%§!'}

EV = {
 7641: ('책임론',
  '의원총회는 비공개로 시작해 두 시간 만에 공개로 바뀌었다. 문을 열라고 요구한 쪽은 여영국 의원을 비롯한 노동계 출신 의원들이었다. 「개혁 목록에 노동이 맨 뒤로 밀렸습니다. 그래서 공단에서 졌습니다.」\n\n'
  '류호정 의원과 청년 의원들은 다른 말을 했다. 노동만 말하다가 서울과 대학가를 잃었다는 것이었다. 두 쪽 모두 같은 것을 요구했다. 누군가는 책임을 져야 한다. 회의실 벽에는 지선 마지막 주에 내건 현수막이 아직 그대로 걸려 있었다. 지역과 현장에서 다시 시작하겠습니다. 그 아래에서 의원들은 지역도 현장도 아닌 서로를 향해 언성을 높였다.\n\n'
  '대통령실은 그날 저녁 총리 장혜영과 내무부 장관 권영국을 함께 불렀다. 한 사람은 청년 정치의 얼굴이었고, 다른 한 사람은 노동 변호사였다. 심상정은 두 사람에게 같은 질문을 했다. 「지도부를 바꾸면 수습이 됩니까.」 두 사람의 대답은 달랐다.',
  [('a', '지도부를 바꾼다', 'add_stability = -0.03 add_political_power = -50', '당내 불만 §G-30§!', -30, ''),
   ('b', '노동 쪽에 손을 내민다', 'add_political_power = -25', '당내 불만 §G-20§!\\n민중 지지도 §G+5§!\\n국민의당 연합 §R-10§!', -20,
    'add_to_variable = { TFRKPHN_sim_people = 5 } if = { limit = { has_variable = TFRKPHN_sim_ahn NOT = { has_country_flag = TFRKPHN_sim_ahn_broken } } add_to_variable = { TFRKPHN_sim_ahn = -10 } }'),
   ('c', '버틴다', 'add_political_power = 25', '당내 불만 §R+10§!', 10, '')]),
 7642: ('세 장의 탈당계',
  '아침 아홉 시, 국회 의안과 옆 정당 업무 창구에 탈당계 세 장이 한꺼번에 접수되었다. 여영국, 윤소하, 배진교. 셋 다 민주노동당 시절부터 공단과 지역에서 정치를 시작한 사람들이었다.\n\n'
  '셋은 함께 회견을 열지 않았다. 각자 짧은 글을 올렸다. 당이 대통령의 당이 되는 동안 현장의 당이기를 그만두었다는 내용이 비슷하게 들어 있었다. 무소속으로 남아 개혁 법안에는 사안마다 표를 던지겠다고 했다.\n\n'
  '정무수석실 칠판에서 정의당 칸의 숫자가 셋 줄었고, 무소속 칸이 셋 늘었다. 담당 행정관은 무소속 칸 옆에 물음표 세 개를 그렸다.',
  [('a', '물음표 세 개.', 'add_stability = -0.03', '§R여영국, 윤소하, 배진교 의원이 탈당합니다§!: 정의당 -3석, 무소속 +3석\\n당내 불만은 §Y50§!으로', 0,
    'add_to_variable = { KOR_NatAsm_JP_seats = -3 } add_to_variable = { KOR_NatAsm_Ind_seats = 3 } set_variable = { TFRKPHN_sim_rift = 50 } KOR_rerender_NatAsm = yes TFRKPHN_sim_seats_calc = yes')]),
}
PIC = {7640: 'GFX_TFRKPHN_ph_7113', 7641: 'GFX_TFRKPHN_sim_blame', 7642: 'GFX_TFRKPHN_sim_three'}

def events():
    ev = HDR + 'add_namespace = tfrkphn\n'
    ev += ('country_event = {\n\tid = tfrkphn.7640\n\ttitle = tfrkphn.7640.t\n\tdesc = tfrkphn.7640.d\n\tpicture = ' + PIC[7640] +
           '\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7640.a\n')
    for n, lo, nm, jp, ahn, dem, rift, st in GR:
        ev += f'\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_sim_le26_g = {n} }} }} add_stability = {st} custom_effect_tooltip = TFRKPHN_sim_le26_tt{n} }}\n'
    ev += '\t\tcustom_effect_tooltip = TFRKPHN_sim_le26_base_tt\n\t\thidden_effect = { TFRKPHN_sim_le26_apply = yes }\n\t}\n}\n'
    for eid, (t, d, opts) in EV.items():
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {PIC[eid]}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, tt, rift, hid in opts:
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n\t\t{eff}\n\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n'
                   f'\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_sim_rift = {rift} }} {hid} {CL} TFRKPHN_sim_seats_calc = yes }}\n\t}}\n')
        ev += '}\n'
    wr('events/TFRKPHN_sim_le26_events.txt', ev)
    L = ['l_korean:', ' # [안내] tools/sim_le26/build.py 가 만든다. Claude가 쓴 글.',
         ' tfrkphn.7640.t:0 "중간평가"', f' tfrkphn.7640.d:0 "{esc(D0)}"', ' tfrkphn.7640.a:0 "아래 줄을 본다."',
         ' TFRKPHN_sim_le26_base_tt:0 "다음 총선 기반: 이긴 광역단체장 §Y[?TFRKPHN_sim_le26_base|0]곳§!"']
    for n in G_TXT:
        L += [f' TFRKPHN_sim_le26_d{n}:0 "{esc(G_TXT[n])}"', f' TFRKPHN_sim_le26_tt{n}:0 "{TT[n]}"']
    for eid, (t, d, opts) in EV.items():
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
        for k, nm, eff, tt, *_ in opts:
            L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
    wr('localisation/korean/TFRKPHN_sim_le26_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    sl = HDR + 'defined_text = {\n\tname = TFRKPHN_sim_le26_dt\n'
    for n in G_TXT:
        sl += f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_sim_le26_g = {n} }} }} localization_key = TFRKPHN_sim_le26_d{n} }}\n'
    wr('common/scripted_localisation/TFRKPHN_sim_le26_scripted_loc.txt', sl + '}\n')

def rf_hook():
    p = R + 'common/scripted_effects/TFRKPHN_sim_tabs_scripted_effects.txt'
    s = ''.join(l for l in open(p, encoding='utf-8').read().splitlines(True) if '# sim_le26' not in l)
    i = s.index('TFRKPHN_sim_rf_pace = {'); j = s.index('\n', i) + 1
    s = s[:j] + '\tif = { limit = { has_variable = TFRKPHN_sim_rift } add_to_variable = { TFRKPHN_sim_rift = -3 } clamp_variable = { var = TFRKPHN_sim_rift min = 0 max = 100 } }\t# sim_le26 개혁이 통과하면 당내 불만 -3\n' + s[j:]
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


# ---------- 2028 총선 (2026-12-09 15시 37분 사용자 "이렇게하고") ----------
# 2028년 4월 12일 심상정 루트에서 7643 「4월 12일」. 의석을 계산해 국회에 넣는다.
#  정의당 = 6 + 지선 기반(이긴 광역 수) x 2 + (민중 지지도 - 50) x 0.3 + 바위 칸 x 2 - 당내 불만이 40을 넘는 만큼 x 0.2
#           선거제도 개혁(연동형 비례)이 통과했으면 x 1.6. 최대 70석 (사용자 15시 40분).
#           범진보 연합 명부(7644, 깃발 TFRKPHN_sim_pan)를 골랐으면 x 1.3, 최대 90석. 대신 국민의당 연합이 깨지고 민주당 협력도 -15 (사용자 15시 43분 2번). 진보당·기본소득당 몫 = 정의당 x 0.1 (3~10석)은 무소속 칸(국회 그림)에 넣고 확보 의석에 더한다.
#  국민의당 = 연합이 이어지면 20 + (유지도 - 50) x 0.2, 깨졌으면 12. 무소속 4.
#  나머지는 민주당 55%, 국민의힘 45% (민주당 협력도가 60을 넘으면 민주당 쪽으로 넘는 만큼 x 0.2%p).
GE = r"""TFRKPHN_sim_ge28_run = {
	set_country_flag = TFRKPHN_sim_ge28_done
	set_temp_variable = { g_jp = 6 }
	set_temp_variable = { g_t = TFRKPHN_sim_le26_base } multiply_temp_variable = { g_t = 2 } add_to_temp_variable = { g_jp = g_t }
	set_temp_variable = { g_t = TFRKPHN_sim_people } subtract_from_temp_variable = { g_t = 50 } multiply_temp_variable = { g_t = 0.3 } add_to_temp_variable = { g_jp = g_t }
	set_temp_variable = { g_t = TFRKPHN_sim_rock } multiply_temp_variable = { g_t = 2 } add_to_temp_variable = { g_jp = g_t }
	if = { limit = { check_variable = { TFRKPHN_sim_rift > 40 } } set_temp_variable = { g_t = TFRKPHN_sim_rift } subtract_from_temp_variable = { g_t = 40 } multiply_temp_variable = { g_t = 0.2 } subtract_from_temp_variable = { g_jp = g_t } }
	if = { limit = { has_variable = TFRKPHN_nx_adj } add_to_temp_variable = { g_jp = TFRKPHN_nx_adj } }	# le_next 차기 주자
	if = { limit = { has_country_flag = TFRKPHN_sim_ec_passed } multiply_temp_variable = { g_jp = 1.6 } }
	if = { limit = { has_country_flag = TFRKPHN_sim_pan } multiply_temp_variable = { g_jp = 1.3 } clamp_temp_variable = { var = g_jp min = 3 max = 90 } }
	else = { clamp_temp_variable = { var = g_jp min = 3 max = 70 } }
	round_temp_variable = g_jp
	set_temp_variable = { g_pp = 12 }
	if = { limit = { has_variable = TFRKPHN_sim_ahn NOT = { has_country_flag = TFRKPHN_sim_ahn_broken } } set_temp_variable = { g_pp = TFRKPHN_sim_ahn } subtract_from_temp_variable = { g_pp = 50 } multiply_temp_variable = { g_pp = 0.2 } add_to_temp_variable = { g_pp = 20 } }
	round_temp_variable = g_pp
	set_temp_variable = { g_r = 296 } subtract_from_temp_variable = { g_r = g_jp } subtract_from_temp_variable = { g_r = g_pp }
	set_temp_variable = { g_ptn = 0 }
	if = { limit = { has_country_flag = TFRKPHN_sim_pan } set_temp_variable = { g_ptn = g_jp } multiply_temp_variable = { g_ptn = 0.1 } clamp_temp_variable = { var = g_ptn min = 3 max = 10 } round_temp_variable = g_ptn subtract_from_temp_variable = { g_r = g_ptn } }
	set_temp_variable = { g_dsh = 0.55 }
	if = { limit = { check_variable = { TFRKPHN_sim_dem > 60 } } set_temp_variable = { g_t = TFRKPHN_sim_dem } subtract_from_temp_variable = { g_t = 60 } multiply_temp_variable = { g_t = 0.002 } add_to_temp_variable = { g_dsh = g_t } }
	set_temp_variable = { g_dp = g_r } multiply_temp_variable = { g_dp = g_dsh } round_temp_variable = g_dp
	set_temp_variable = { g_ppp = g_r } subtract_from_temp_variable = { g_ppp = g_dp }
	set_variable = { KOR_NatAsm_JP_seats = g_jp } set_variable = { KOR_NatAsm_PP_seats = g_pp } set_variable = { KOR_NatAsm_DP_seats = g_dp }
	set_variable = { KOR_NatAsm_PPP_seats = g_ppp } set_variable = { KOR_NatAsm_Ind_seats = 4 }
	if = { limit = { has_variable = KOR_NatAsm_ORP_seats } set_variable = { KOR_NatAsm_ORP_seats = 0 } }
	set_variable = { TFRKPHN_sim_ge28_ptn = g_ptn }
	add_to_variable = { KOR_NatAsm_Ind_seats = g_ptn }
	KOR_rerender_NatAsm = yes
	TFRKPHN_sim_seats_calc = yes
	set_variable = { TFRKPHN_sim_ge28_jp = g_jp }
}
"""

GE_D = ('2028년 4월 12일 밤, 개표 방송 화면 오른쪽 위에 확보 의석이라는 낯선 칸이 생겼다. 방송사들은 정당별 의석 옆에 연정이 모을 수 있는 숫자를 따로 띄웠다. 정의당 [?TFRKPHN_sim_ge28_jp|0]석, 민주당 [?KOR_NatAsm_DP_seats|0]석, 국민의당 [?KOR_NatAsm_PP_seats|0]석, 국민의힘 [?KOR_NatAsm_PPP_seats|0]석.[TFRKPHN_sim_ge28_pt]\n\n'
        '[TFRKPHN_sim_ge28_dt]\n\n'
        '정무수석실 칠판의 숫자는 그날 밤 세 번 지워졌다가 다시 적혔다. 새벽 네 시에 마지막으로 적힌 확보 의석은 [?TFRKPHN_sim_seats|0]석이었다.')
GE_T = {
 'win': '과반이었다. 지선에서 이긴 곳마다 지역구가 따라왔고, 비례 의석은 선거제도가 바뀐 만큼 늘었다. 정의당 상황실에서는 아무도 의자 위로 올라가지 않았다. 다들 개헌안 조문부터 다시 펴 보았다. 이제 국회가 문을 막는 일은 없다. 남은 것은 국민투표였다.',
 'lose': '과반에 모자랐다. 정의당은 의석을 늘렸지만 연합이 모을 수 있는 숫자는 백오십 선 아래에서 멈췄다. 민주당 원내대표는 축하 전화 끝에 개헌은 다음 국회에서 다시 이야기하자고 했다. 심상정은 그 말을 듣고 한참 아무 말도 하지 않았다.',
}
def ge28():
    p = R + 'common/scripted_effects/TFRKPHN_sim_le26_scripted_effects.txt'
    s = open(p, encoding='utf-8').read()
    if 'TFRKPHN_sim_ge28_run' not in s: s += GE
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'common/on_actions/TFRKPHN_sim_le26_on_actions.txt'
    s = open(p, encoding='utf-8').read()
    hook = ('\t\t\tif = { limit = { has_focus_tree = TFRKPHN_sim_tree date > 2028.4.11 NOT = { has_country_flag = TFRKPHN_sim_ge28_done } }\n'
            '\t\t\t\tif = { limit = { NOT = { has_variable = TFRKPHN_sim_le26_base } } set_variable = { TFRKPHN_sim_le26_base = 0 } }\n'
            '\t\t\t\tif = { limit = { NOT = { has_variable = TFRKPHN_sim_rift } } set_variable = { TFRKPHN_sim_rift = 20 } }\n'
            '\t\t\t\tTFRKPHN_sim_ge28_run = yes\n\t\t\t\tcountry_event = { id = tfrkphn.7643 }\n\t\t\t}\n')
    if 'TFRKPHN_sim_ge28_run' not in s:
        s = s.replace('\t\t}\n\t}\n}\n', hook + '\t\t}\n\t}\n}\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'events/TFRKPHN_sim_le26_events.txt'
    s = open(p, encoding='utf-8').read()
    if 'tfrkphn.7643' not in s:
        s += ('country_event = {\n\tid = tfrkphn.7643\n\ttitle = tfrkphn.7643.t\n\tdesc = tfrkphn.7643.d\n\tpicture = GFX_TFRKPHN_ph_7113\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
              '\toption = {\n\t\tname = tfrkphn.7643.a\n\t\ttrigger = { check_variable = { TFRKPHN_sim_seats > 150.5 } }\n\t\tadd_stability = 0.05 add_political_power = 100\n\t\tset_country_flag = TFRKPHN_sim_ge28_win\n\t\tTFRKPHN_sim_end_go = yes\n\t}\n'
              '\toption = {\n\t\tname = tfrkphn.7643.b\n\t\ttrigger = { check_variable = { TFRKPHN_sim_seats < 150.5 } }\n\t\tadd_stability = -0.03\n\t\tTFRKPHN_sim_end_go = yes\n\t}\n}\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'localisation/korean/TFRKPHN_sim_le26_l_korean.yml'
    s = open(p, encoding='utf-8-sig').read()
    if 'tfrkphn.7643' not in s:
        s += (f' tfrkphn.7643.t:0 "4월 12일"\n tfrkphn.7643.d:0 "{esc(GE_D)}"\n tfrkphn.7643.a:0 "조문부터 다시 편다."\n tfrkphn.7643.b:0 "다음 국회를 기다린다."\n'
              f' TFRKPHN_sim_ge28_pt_y:0 " 범진보 명부로 함께 나선 진보당과 기본소득당은 [?TFRKPHN_sim_ge28_ptn|0]석을 얻었다. 화면에는 무소속 칸에 묶여 잡혔지만, 그 의석도 확보 의석에 들어갔다."\n TFRKPHN_sim_ge28_pt_n:0 ""\n'
              f' TFRKPHN_sim_ge28_win:0 "{esc(GE_T["win"])}"\n TFRKPHN_sim_ge28_lose:0 "{esc(GE_T["lose"])}"\n')
    open(p, 'w', encoding='utf-8-sig', newline='\n').write(s)
    p = R + 'common/scripted_localisation/TFRKPHN_sim_le26_scripted_loc.txt'
    s = open(p, encoding='utf-8').read()
    if 'TFRKPHN_sim_ge28_dt' not in s:
        s += ('defined_text = {\n\tname = TFRKPHN_sim_ge28_dt\n\ttext = { trigger = { check_variable = { TFRKPHN_sim_seats > 150.5 } } localization_key = TFRKPHN_sim_ge28_win }\n'
              '\ttext = { localization_key = TFRKPHN_sim_ge28_lose }\n}\n'
              'defined_text = {\n\tname = TFRKPHN_sim_ge28_pt\n\ttext = { trigger = { has_country_flag = TFRKPHN_sim_pan } localization_key = TFRKPHN_sim_ge28_pt_y }\n\ttext = { localization_key = TFRKPHN_sim_ge28_pt_n }\n}\n'
              'defined_text = {\n\tname = TFRKPHN_sim_rift_state\n'
              '\ttext = { trigger = { check_variable = { TFRKPHN_sim_rift > 84.5 } } localization_key = TFRKPHN_sim_rift_s4 }\n'
              '\ttext = { trigger = { check_variable = { TFRKPHN_sim_rift > 59.5 } } localization_key = TFRKPHN_sim_rift_s3 }\n'
              '\ttext = { trigger = { check_variable = { TFRKPHN_sim_rift > 39.5 } } localization_key = TFRKPHN_sim_rift_s2 }\n'
              '\ttext = { localization_key = TFRKPHN_sim_rift_s1 }\n}\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

# 민중 지지도 탭 설명 맨 끝에 당내 불만 줄을 붙인다 (원래 글은 그대로, 가장 높은 z 파일을 덮음)
def people_desc():
    import glob, re
    fs = sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml'), key=lambda x: (len(os.path.basename(x).split('_')[0]), os.path.basename(x)))
    out = 'zzzzzzzzzzzzzzzzzz_TFRKPHN_sim_le26_l_korean.yml'
    v = None
    for f in fs:
        if f.endswith(out): continue
        m = re.search(r'^ TFRKPHN_sim_people_category_desc:\d? "(.*)"\s*$', open(f, encoding='utf-8-sig', errors='ignore').read(), re.M)
        if m: v = m.group(1)
    v += ('\\n\\n§Y정의당 당내 불만§! [?TFRKPHN_sim_rift|0] / 100  [TFRKPHN_sim_rift_state]\\n'
          '§g지선과 총선 성적, 개혁의 속도로 움직입니다. 60을 넘으면 책임론, 85를 넘으면 탈당이 나옵니다. 개혁이 하나 통과할 때마다 3 줄어듭니다.§!')
    open(R + 'localisation/korean/replace/' + out, 'w', encoding='utf-8-sig', newline='\n').write(
        'l_korean:\n # [안내] tools/sim_le26/build.py 가 만든다. 민중 지지도 탭 설명 끝에 당내 불만 줄.\n'
        f' TFRKPHN_sim_people_category_desc:0 "{v}"\n'
        ' TFRKPHN_sim_rift_s1:0 "§G잠잠§!"\n TFRKPHN_sim_rift_s2:0 "§Y술렁임§!"\n TFRKPHN_sim_rift_s3:0 "§O책임론§!"\n TFRKPHN_sim_rift_s4:0 "§R분열 직전§!"\n')

# 2028년 2월 1일 7644 「비례 명부」: 정의당 단독 명부 / 범진보 연합 명부 (사용자 15시 40분 "범진보진영으로 하면 90석까지 되지만 국민의당과 민주당 협력을 잃는")
PAN_D = ('총선을 일흔 날 앞두고 비례대표 명부를 정하는 날이 왔다. 정의당 당사 회의실 칠판에는 두 가지 안이 적혀 있었다.\n\n'
         '첫째 안은 지금처럼 정의당 이름으로 명부를 내는 것이었다. 국민의당과의 연합도, 민주당과의 협력도 그대로 간다. 다만 정의당 혼자 얻을 수 있는 의석에는 한계가 있었다.\n\n'
         '둘째 안은 진보당, 기본소득당, 노동당과 함께 범진보 연합 명부를 내는 것이었다. 진보당의 강성희와 윤종오, 기본소득당의 용혜인이 이미 회의실 밖에서 기다리고 있었다. 갈라져 있던 표를 한데 모으면 의석은 크게 늘어난다. 그러나 국민의당은 그 명부에 이름을 올린 당과는 함께 갈 수 없다고 이미 말해 두었고, 민주당은 진보 표를 빼앗긴다며 펄쩍 뛸 것이었다.\n\n'
         '심상정은 두 안을 한참 보다가 분필을 내려놓았다. 「어느 쪽이든, 정하는 건 오늘입니다.」')
PAN_OPT = [('a', '정의당 이름으로 간다', '§Y정의당 단독 명부§!: 2028 총선에서 정의당은 §Y최대 70석§!\\n국민의당 연합과 민주당 협력은 그대로입니다.', ''),
           ('b', '범진보 연합 명부를 낸다', '§Y범진보 연합 명부§!: 2028 총선에서 정의당 쪽 의석 §G1.3배§!, §G최대 90석§!\\n§R국민의당과의 연합이 깨집니다§!\\n민주당 협력도 §R-15§!\\n진보당과 기본소득당 의석은 확보 의석에 들어갑니다',
            'set_country_flag = TFRKPHN_sim_pan set_country_flag = TFRKPHN_sim_ahn_warned if = { limit = { has_variable = TFRKPHN_sim_ahn } set_variable = { TFRKPHN_sim_ahn = 0 } } add_to_variable = { TFRKPHN_sim_dem = -15 } clamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 } TFRKPHN_sim_seats_calc = yes')]
def pan():
    p = R + 'events/TFRKPHN_sim_le26_events.txt'; s = open(p, encoding='utf-8').read()
    if 'tfrkphn.7644' not in s:
        s += 'country_event = {\n\tid = tfrkphn.7644\n\ttitle = tfrkphn.7644.t\n\tdesc = tfrkphn.7644.d\n\tpicture = GFX_TFRKPHN_sk_7152\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, tt, eff in PAN_OPT:
            s += f'\toption = {{\n\t\tname = tfrkphn.7644.{k}\n\t\tcustom_effect_tooltip = tfrkphn.7644.{k}_tt\n\t\thidden_effect = {{ {eff} }}\n\t}}\n'
        s += '}\n'
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'localisation/korean/TFRKPHN_sim_le26_l_korean.yml'; s = open(p, encoding='utf-8-sig').read()
    if 'tfrkphn.7644' not in s:
        s += f' tfrkphn.7644.t:0 "비례 명부"\n tfrkphn.7644.d:0 "{esc(PAN_D)}"\n'
        for k, nm, tt, eff in PAN_OPT: s += f' tfrkphn.7644.{k}:0 "{nm}"\n tfrkphn.7644.{k}_tt:0 "{tt}"\n'
    open(p, 'w', encoding='utf-8-sig', newline='\n').write(s)
    p = R + 'common/on_actions/TFRKPHN_sim_le26_on_actions.txt'; s = open(p, encoding='utf-8').read()
    hook = ('\t\t\tif = { limit = { has_focus_tree = TFRKPHN_sim_tree date > 2028.1.31 NOT = { has_country_flag = TFRKPHN_sim_pan_asked } }\n'
            '\t\t\t\tset_country_flag = TFRKPHN_sim_pan_asked\n\t\t\t\tcountry_event = { id = tfrkphn.7644 }\n\t\t\t}\n')
    if 'TFRKPHN_sim_pan_asked' not in s: s = s.replace('\t\t}\n\t}\n}\n', hook + '\t\t}\n\t}\n}\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

# 7641 그림: 사용자가 준 정의당 비대위 사진 tools/sim_le26/src/blame.jpg (580x320), 위에서부터 2:1. 본문에 현수막 문구와 대비되는 줄을 넣음 (16시 27분 "책임론 뒤 문구랑 대비되게").
# 7642 그림: 사용자가 준 진보정당 대회 사진 tools/sim_le26/src/three.jpg (511x336), y 5 부터 2:1, 이벤트 필터 한 번 (2026-12-09 16시 25분 "세 장").
def pics_gfx():
    wr('interface/TFRKPHN_sim_le26_pics.gfx', HDR + 'spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_sim_three" texturefile = "gfx/event_pictures/TFRKPHN_sim_three.png" }\n\tspriteType = { name = "GFX_TFRKPHN_sim_blame" texturefile = "gfx/event_pictures/TFRKPHN_sim_blame.png" }\n}\n')
if __name__ == '__main__':
    effects(); on_actions(); events(); rf_hook(); ge28(); pan(); people_desc(); pics_gfx(); print('ok')
