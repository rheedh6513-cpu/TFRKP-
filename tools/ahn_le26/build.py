# -*- coding: utf-8 -*-
# [안내] 안철수 루트(제3지대): 2026 지선과 2028 총선을 심상정 루트처럼 (사용자 2026-12-09 15시 54분 "3지대도 비슷하게").
#  1) 2026 지선 뒤 7645 「중간평가」: 연합이 이긴 광역 수(TFRKPHN_jt_wa)로 성적. 압승 9곳 이상 / 선전 6~8 / 패배 3~5 / 참패 2 이하.
#     재보궐 5석 국민의당 4/2/1/0, 연합 유지도 +8/+4/-4/-12 (센터가 열려 있을 때), 정치 위험도 -6/-3/+3/+8,
#     국민의당 당내 불만(호남계, TFRKPHN_ahn_rift, 처음 20) -15/-5/+15/+35, 안정도 +5/+2/-2/-5%, 총선 기반 TFRKPHN_ahn_le26_base.
#  2) 당내 불만: 매주 -0.25. 60 넘으면 7646 「호남 의원총회」, 85 넘으면 7647 「네 장의 탈당계」(총선 때 국민의당 -6석).
#  3) 2028 총선 전(c4 또는 u4 를 마친 뒤) 7648 「비례 명부」: 국민의당 단독(최대 70석) / 중도 빅텐트(개혁신당·국민의힘 온건파와 함께,
#     1.3배·최대 90석, 연대 몫 3~10석도 과반 저지에 셈). 빅텐트 대가: 호남계 불만 +25, 정의당 연합 끝, 이기면 결말은 「또 하나의 여당」.
#  4) f1 「2028 총선」: 예전 점수(ahn_ge28)는 그대로 계산하고, 이제 의석으로 바꾼다.
#     국민의당 = 점수 x 0.6 - 17 + 지선 기반 x 0.5 - (불만 40 초과분) x 0.2 - (탈당이면 6). 단독 3~70, 빅텐트 x1.3 3~90.
#     나머지(296 - 국민의당 - 연대 몫)의 56%는 민주당, 나머지는 국민의힘, 무소속 4. 거대 양당 모두 151 미만이면 승리.
#  ahn_y2.py 의 ELECT 와 7576 분기는 이 도구가 고친 모양으로 ahn_y2.py 안에도 넣어 두었다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 안철수 루트 2026 지선과 2028 총선. tools/ahn_le26/build.py 가 만든다.\n'
T = 'has_focus_tree = TFRKPHN_ahn_cheol_soo_tree'
V = 'TFRKPHN_ahn_'
SEC = 'has_country_flag = TFRKPHN_ahn_sec_open'
CL = f'clamp_variable = {{ var = {V}rift min = 0 max = 100 }} if = {{ limit = {{ {SEC} }} clamp_variable = {{ var = {V}net min = 0 max = 100 }} clamp_variable = {{ var = {V}v3 min = 0 max = 100 }} TFRKPHN_ahn_sec_refresh = yes }}'
# (번호, 하한, 이름, 재보궐 국민의당 몫, 연합, 정치 위험도, 불만, 안정도)
GR = [(4, 8.5, '압승', 4, 8, -6, -15, 0.05), (3, 5.5, '선전', 2, 4, -3, -5, 0.02), (2, 2.5, '패배', 1, -4, 3, 15, -0.02), (1, -1, '참패', 0, -12, 8, 35, -0.05)]

def effects():
    s = HDR + 'TFRKPHN_ahn_le26_grade = {\n'
    for i, (n, lo, *_) in enumerate(GR):
        kw = 'if' if i == 0 else 'else_if'
        s += f'\t{kw} = {{ limit = {{ check_variable = {{ TFRKPHN_jt_wa > {lo} }} }} set_variable = {{ {V}le26_g = {n} }} }}\n' if lo >= 0 else f'\telse = {{ set_variable = {{ {V}le26_g = {n} }} }}\n'
    s += f'\tset_variable = {{ {V}le26_base = TFRKPHN_jt_wa }}\n}}\n'
    s += f'TFRKPHN_ahn_le26_apply = {{\n\tif = {{ limit = {{ NOT = {{ has_variable = {V}rift }} }} set_variable = {{ {V}rift = 20 }} }}\n'
    s += '\tif = { limit = { NOT = { has_variable = KOR_NatAsm_PP_seats } } set_variable = { KOR_NatAsm_PP_seats = 0 } }\n'
    for n, lo, nm, pp, net, v3, rift, st in GR:
        s += (f'\tif = {{ limit = {{ check_variable = {{ {V}le26_g = {n} }} }}\n'
              f'\t\tadd_to_variable = {{ KOR_NatAsm_PP_seats = {pp} }} add_to_variable = {{ KOR_NatAsm_DP_seats = {2 - min(pp, 2)} }} add_to_variable = {{ KOR_NatAsm_PPP_seats = {3 - max(pp - 2, 0)} }}\n'
              f'\t\tadd_to_variable = {{ KOR_NatAsm_PPP_seats = -3 }} add_to_variable = {{ KOR_NatAsm_DP_seats = -2 }}\n'
              f'\t\tadd_to_variable = {{ {V}rift = {rift} }}\n'
              f'\t\tif = {{ limit = {{ {SEC} }} add_to_variable = {{ {V}v3 = {v3} }} if = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_ahn_coal_ended }} NOT = {{ has_country_flag = TFRKPHN_ahn_jp_left }} }} add_to_variable = {{ {V}net = {net} }} }} }}\n\t}}\n')
    s += ('\tclamp_variable = { var = KOR_NatAsm_PPP_seats min = 0 max = 300 } clamp_variable = { var = KOR_NatAsm_DP_seats min = 0 max = 300 }\n'
          f'\t{CL}\n\tKOR_rerender_NatAsm = yes\n}}\n')
    # 2028 총선: 점수는 예전 그대로, 그다음 의석
    s += f'''TFRKPHN_ahn_ge28_run = {{
	set_temp_variable = {{ ahn_s = {V}v1 }}
	add_to_temp_variable = {{ ahn_s = {V}v2 }}
	add_to_temp_variable = {{ ahn_s = {V}v3 }}
	divide_temp_variable = {{ ahn_s = 3 }}
	multiply_temp_variable = {{ ahn_s = -1 }}
	add_to_temp_variable = {{ ahn_s = 100 }}
	if = {{ limit = {{ has_stability > 0.6 }} add_to_temp_variable = {{ ahn_s = 15 }} }}
	else_if = {{ limit = {{ has_stability > 0.45 }} add_to_temp_variable = {{ ahn_s = 8 }} }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_line_coal }} set_temp_variable = {{ ahn_n = {V}net }} divide_temp_variable = {{ ahn_n = 4 }} add_to_temp_variable = {{ ahn_s = ahn_n }} }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_line_unity }} add_to_temp_variable = {{ ahn_s = 12 }} }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_amend_bill }} add_to_temp_variable = {{ ahn_s = 5 }} }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_g5 }} add_to_temp_variable = {{ ahn_s = 5 }} }}
	set_variable = {{ {V}ge28 = ahn_s }}
	set_temp_variable = {{ g_pp = ahn_s }} multiply_temp_variable = {{ g_pp = 0.6 }} subtract_from_temp_variable = {{ g_pp = 17 }}
	if = {{ limit = {{ has_variable = {V}le26_base }} set_temp_variable = {{ g_t = {V}le26_base }} multiply_temp_variable = {{ g_t = 0.5 }} add_to_temp_variable = {{ g_pp = g_t }} }}
	if = {{ limit = {{ check_variable = {{ {V}rift > 40 }} }} set_temp_variable = {{ g_t = {V}rift }} subtract_from_temp_variable = {{ g_t = 40 }} multiply_temp_variable = {{ g_t = 0.2 }} subtract_from_temp_variable = {{ g_pp = g_t }} }}
	if = {{ limit = {{ has_variable = TFRKPHN_nx_adj }} add_to_temp_variable = {{ g_pp = TFRKPHN_nx_adj }} }}	# le_next 차기 주자
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_split }} subtract_from_temp_variable = {{ g_pp = 6 }} }}
	set_temp_variable = {{ g_ptn = 0 }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_big }}
		multiply_temp_variable = {{ g_pp = 1.3 }} clamp_temp_variable = {{ var = g_pp min = 3 max = 90 }}
		set_temp_variable = {{ g_ptn = g_pp }} multiply_temp_variable = {{ g_ptn = 0.1 }} clamp_temp_variable = {{ var = g_ptn min = 3 max = 10 }} round_temp_variable = g_ptn
	}}
	else = {{ clamp_temp_variable = {{ var = g_pp min = 3 max = 70 }} }}
	round_temp_variable = g_pp
	set_temp_variable = {{ g_r = 296 }} subtract_from_temp_variable = {{ g_r = g_pp }} subtract_from_temp_variable = {{ g_r = g_ptn }}
	set_temp_variable = {{ g_dp = g_r }} multiply_temp_variable = {{ g_dp = 0.56 }} round_temp_variable = g_dp
	set_temp_variable = {{ g_ppp = g_r }} subtract_from_temp_variable = {{ g_ppp = g_dp }}
	set_variable = {{ KOR_NatAsm_PP_seats = g_pp }} set_variable = {{ KOR_NatAsm_DP_seats = g_dp }} set_variable = {{ KOR_NatAsm_PPP_seats = g_ppp }}
	set_variable = {{ KOR_NatAsm_Ind_seats = 4 }} add_to_variable = {{ KOR_NatAsm_Ind_seats = g_ptn }}
	if = {{ limit = {{ has_variable = KOR_NatAsm_JP_seats }} set_variable = {{ KOR_NatAsm_JP_seats = 0 }} }}
	if = {{ limit = {{ has_variable = KOR_NatAsm_ORP_seats }} set_variable = {{ KOR_NatAsm_ORP_seats = 0 }} }}
	set_variable = {{ {V}ge28_pp = g_pp }} set_variable = {{ {V}ge28_ptn = g_ptn }}
	KOR_rerender_NatAsm = yes
	if = {{ limit = {{ check_variable = {{ g_dp < 150.5 }} check_variable = {{ g_ppp < 150.5 }} }} set_country_flag = TFRKPHN_ahn_ge28_win country_event = {{ id = tfrkphn.7572 days = 1 }} }}
	else = {{ country_event = {{ id = tfrkphn.7577 days = 1 }} }}
}}
'''
    wr('common/scripted_effects/TFRKPHN_ahn_le26_scripted_effects.txt', s)

def on_actions():
    wr('common/on_actions/TFRKPHN_ahn_le26_on_actions.txt', HDR + f'''on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ {T} has_country_flag = TFRKPHN_l6_done NOT = {{ has_country_flag = TFRKPHN_ahn_le26_done }} }}
				set_country_flag = TFRKPHN_ahn_le26_done
				TFRKPHN_ahn_le26_grade = yes
				country_event = {{ id = tfrkphn.7645 days = 2 }}
			}}
			if = {{ limit = {{ {T} has_variable = {V}rift }}
				add_to_variable = {{ {V}rift = -0.25 }}
				clamp_variable = {{ var = {V}rift min = 0 max = 100 }}
				if = {{ limit = {{ check_variable = {{ {V}rift > 59.5 }} NOT = {{ has_country_flag = TFRKPHN_ahn_rift_blame }} }}
					set_country_flag = TFRKPHN_ahn_rift_blame
					country_event = {{ id = tfrkphn.7646 days = 3 }}
				}}
				if = {{ limit = {{ check_variable = {{ {V}rift > 84.5 }} NOT = {{ has_country_flag = TFRKPHN_ahn_split }} }}
					country_event = {{ id = tfrkphn.7647 days = 5 }}
					set_country_flag = TFRKPHN_ahn_split
				}}
			}}
			if = {{ limit = {{ {T} NOT = {{ has_country_flag = TFRKPHN_ahn_list_asked }} OR = {{ has_completed_focus = TFRKPHN_ahn_cheol_soo_c4 has_completed_focus = TFRKPHN_ahn_cheol_soo_u4 }} }}
				set_country_flag = TFRKPHN_ahn_list_asked
				country_event = {{ id = tfrkphn.7648 days = 7 }}
			}}
		}}
	}}
}}
''')

D0 = ('지방선거 다음 날 아침, 국민의당 중앙당사 4층 상황실 벽에는 종이 두 장이 붙었다. 하나는 열여섯 칸짜리 광역단체장 표였고, 다른 하나는 같은 날 치른 국회의원 재보궐선거 다섯 석의 표였다. 조직국 당직자 정은 광역 표에서 연합 색이 칠해진 칸을 세었다. [?TFRKPHN_jt_wa|0]곳이었다.\n\n'
      '[TFRKPHN_ahn_le26_dt]\n\n'
      '대통령은 그날 아침 국정 백신 센터 화면을 먼저 열었다. 정치 위험도 막대가 밤사이 움직여 있었다. 그는 막대를 한참 보다가 비서실장 이태규에게 말했다. 「지선은 사 년짜리고, 재보궐 다섯 석은 내일부터 표입니다.」')
G_TXT = {
 4: '압승이었다. 재보궐 다섯 석 가운데 넷을 국민의당이 가져갔다. 지난 총선에서 국민의당을 찍지 않았던 동네에서도 표가 나왔다. 정의당 대표는 이튿날 아침 먼저 축하 전화를 걸었다. 호남 중진들이 모이던 의원회관 방에서는 그날 저녁 아무도 지도부 이야기를 꺼내지 않았다.',
 3: '선전이었다. 수도권에서는 거대 양당에 밀렸지만 충청과 호남에서 버텼다. 재보궐에서는 두 석을 건졌다. 당 안에서는 제3지대가 살아 있다는 말과 이 정도로는 다음 총선이 어렵다는 말이 반씩 섞였다.',
 2: '패배였다. 연합의 색은 지도 군데군데에만 남았다. 재보궐에서는 한 석만 건졌다. 호남 의원들 사이에서 대통령이 서울과 대전만 본다는 말이 처음으로 기자들 앞에서 나왔다. 정의당 쪽에서는 연합 공천 방식을 다시 짜자는 연락이 왔다.',
 1: '참패였다. 출구조사 화면에 연합의 색은 거의 없었다. 재보궐 다섯 석도 하나도 건지지 못했다. 거대 양당은 제3지대 실험이 끝났다는 논평을 나란히 냈다. 호남 의원 몇이 그날 밤 따로 저녁을 먹었다는 기사가 다음 날 아침 나왔다. 기사에는 누가 그 자리에 있었는지 이름이 없었다.',
}
TT = {4: '재보궐 §G국민의당 4석§!\\n연합 유지도 §G+8§!, 정치 위험도 §G-6§!\\n국민의당 당내 불만 §G-15§!, 안정도 §G+5%§!',
      3: '재보궐 §G국민의당 2석§!\\n연합 유지도 §G+4§!, 정치 위험도 §G-3§!\\n국민의당 당내 불만 §G-5§!, 안정도 §G+2%§!',
      2: '재보궐 국민의당 1석\\n연합 유지도 §R-4§!, 정치 위험도 §R+3§!\\n국민의당 당내 불만 §R+15§!, 안정도 §R-2%§!',
      1: '재보궐 §R국민의당 0석§!\\n연합 유지도 §R-12§!, 정치 위험도 §R+8§!\\n국민의당 당내 불만 §R+35§!, 안정도 §R-5%§!'}

EV = {
 7646: ('호남 의원총회',
  '의원총회는 비공개로 시작해 한 시간 만에 고성이 문밖으로 새어 나왔다. 목소리를 높인 쪽은 정동영 의원을 비롯한 호남 의원들이었다. 「대통령은 대전과 판교만 봅니다. 우리 지역구는 공약표에 한 줄도 없습니다.」\n\n'
  '원내대표 권은희가 마이크를 잡았지만 소리는 가라앉지 않았다. 몇몇은 2018년의 일을 꺼냈다. 그해에도 국민의당은 호남과 수도권으로 갈라졌다. 그때 떠난 사람들은 끝내 돌아오지 않았다.\n\n'
  '대통령실은 그날 저녁 총리 천정배와 국가정보원장 박지원을 불렀다. 두 사람 모두 호남에서 오래 정치를 한 사람이었다. 대통령은 두 사람에게 같은 질문을 했다. 「무엇을 내주면 남습니까.」 두 사람의 대답은 달랐다.',
  [('a', '호남 몫을 공약표에 올린다', 'add_political_power = -30', '국민의당 당내 불만 §G-25§!\\n정치 위험도 §R+4§!', -25,
    f'if = {{ limit = {{ {SEC} }} add_to_variable = {{ {V}v3 = 4 }} }}'),
   ('b', '지도부를 바꾼다', 'add_stability = -0.03 add_political_power = -50', '국민의당 당내 불만 §G-30§!', -30, ''),
   ('c', '버틴다', 'add_political_power = 25', '국민의당 당내 불만 §R+10§!', 10, '')]),
 7647: ('네 장의 탈당계',
  '아침 아홉 시, 국회 정당 업무 창구에 탈당계 네 장이 한꺼번에 접수되었다. 정동영, 조배숙, 유성엽, 장병완. 모두 호남에 지역구를 둔 사람들이었다. 십 년 전에도 넷은 같은 까닭으로 국민의당을 나가 따로 당을 꾸린 적이 있었다.\n\n'
  '넷은 광주에서 함께 회견을 열었다. 국민의당이 대통령의 당이 되는 동안 지역의 당이기를 그만두었다고 했다. 새 당을 만들지는 않겠다고 했다. 다음 총선에는 무소속으로 나가겠다고 했다.\n\n'
  '조직국 당직자 정은 상황실 벽의 2028 총선 지역구 표에서 네 칸을 지웠다. 지운 자리에 새로 적을 이름은 아직 없었다.',
  [('a', '네 칸이 비었다.', 'add_stability = -0.03', '§R정동영, 조배숙, 유성엽, 장병완 의원이 탈당합니다§!\\n2028 총선에서 국민의당 §R-6석§!\\n당내 불만은 §Y50§!으로', 0,
    f'set_variable = {{ {V}rift = 50 }}')]),
 7648: ('비례 명부',
  '총선을 앞두고 비례대표 명부를 정하는 날이 왔다. 국민의당 중앙당사 회의실 칠판에는 두 가지 안이 적혀 있었다.\n\n'
  '첫째 안은 국민의당 이름으로만 명부를 내는 것이었다. 사 년 동안 내건 제3지대라는 이름을 그대로 지킨다. 다만 국민의당 혼자 얻을 수 있는 의석에는 한계가 있었다.\n\n'
  '둘째 안은 개혁신당, 국민의힘을 떠난 온건파 의원들과 함께 중도 빅텐트 명부를 내는 것이었다. 개혁신당 대표 이준석은 이미 조건을 적은 문서를 보내왔다. 흩어진 중도 표를 한데 모으면 의석은 크게 는다. 그러나 호남 의원들은 보수와 한 명부에 이름을 올릴 수 없다고 했다. 2018년에 그들이 당을 떠난 이유도 같은 것이었다. 정의당은 그 명부가 나오는 날 연합은 끝이라고 미리 말해 두었다.\n\n'
  '대통령은 칠판 앞에서 두 안을 한참 보았다. 비서실장 이태규가 시계를 보았다. 명부 마감은 내일 정오였다.',
  [('a', '국민의당 이름으로 간다', '', '§Y국민의당 단독 명부§!: 2028 총선에서 국민의당 §Y최대 70석§!\\n제3지대라는 이름을 지킵니다.', 0, ''),
   ('b', '중도 빅텐트 명부를 낸다', '', '§Y중도 빅텐트 명부§!: 2028 총선에서 국민의당 쪽 의석 §G1.3배§!, §G최대 90석§!\\n개혁신당과 온건파 몫 의석도 거대 양당의 과반을 막는 데 셉니다\\n국민의당 당내 불만 §R+25§!\\n§R정의당과의 연합은 끝납니다§!\\n§R총선에서 이기면 결말은 \\"또 하나의 여당\\", 지면 \\"흡수\\"§!입니다', 25,
    f'set_country_flag = TFRKPHN_ahn_big set_country_flag = TFRKPHN_ahn_coal_ended if = {{ limit = {{ {SEC} }} set_variable = {{ {V}net = 0 }} }}')]),
}
PIC = {7645: 'GFX_TFRKPHN_ph_7113', 7646: 'GFX_TFRKPHN_ahn_cdy', 7647: 'GFX_TFRKPHN_ahn_mpp', 7648: 'GFX_TFRKPHN_sk_7152'}

def events():
    ev = HDR + 'add_namespace = tfrkphn\n'
    ev += ('country_event = {\n\tid = tfrkphn.7645\n\ttitle = tfrkphn.7645.t\n\tdesc = tfrkphn.7645.d\n\tpicture = ' + PIC[7645] +
           '\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7645.a\n')
    for n, lo, nm, pp, net, v3, rift, st in GR:
        ev += f'\t\tif = {{ limit = {{ check_variable = {{ {V}le26_g = {n} }} }} add_stability = {st} custom_effect_tooltip = TFRKPHN_ahn_le26_tt{n} }}\n'
    ev += '\t\tcustom_effect_tooltip = TFRKPHN_ahn_le26_base_tt\n\t\thidden_effect = { TFRKPHN_ahn_le26_apply = yes }\n\t}\n}\n'
    for eid, (t, d, opts) in EV.items():
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {PIC[eid]}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, tt, rift, hid in opts:
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n' + (f'\t\t{eff}\n' if eff else '') + f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n'
                   f'\t\thidden_effect = {{ if = {{ limit = {{ NOT = {{ has_variable = {V}rift }} }} set_variable = {{ {V}rift = 20 }} }} add_to_variable = {{ {V}rift = {rift} }} {hid} {CL} }}\n\t}}\n')
        ev += '}\n'
    wr('events/TFRKPHN_ahn_le26_events.txt', ev)
    L = ['l_korean:', ' # [안내] tools/ahn_le26/build.py 가 만든다. Claude가 쓴 글.',
         ' tfrkphn.7645.t:0 "중간평가"', f' tfrkphn.7645.d:0 "{esc(D0)}"', ' tfrkphn.7645.a:0 "막대를 본다."',
         ' TFRKPHN_ahn_le26_base_tt:0 "다음 총선 기반: 이긴 광역단체장 §Y[?TFRKPHN_ahn_le26_base|0]곳§!"']
    for n in G_TXT:
        L += [f' TFRKPHN_ahn_le26_d{n}:0 "{esc(G_TXT[n])}"', f' TFRKPHN_ahn_le26_tt{n}:0 "{TT[n]}"']
    for eid, (t, d, opts) in EV.items():
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
        for k, nm, eff, tt, *_ in opts:
            L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
    wr('localisation/korean/TFRKPHN_ahn_le26_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    sl = HDR + 'defined_text = {\n\tname = TFRKPHN_ahn_le26_dt\n'
    for n in G_TXT:
        sl += f'\ttext = {{ trigger = {{ check_variable = {{ {V}le26_g = {n} }} }} localization_key = TFRKPHN_ahn_le26_d{n} }}\n'
    wr('common/scripted_localisation/TFRKPHN_ahn_le26_scripted_loc.txt', sl + '}\n')
    # ahn_y2 가 만든 총선 풍선말을 의석으로 바꿔 덮는다
    seats = '국민의당 [?TFRKPHN_ahn_ge28_pp|0]석, 민주당 [?KOR_NatAsm_DP_seats|0]석, 국민의힘 [?KOR_NatAsm_PPP_seats|0]석, 무소속과 연대 [?KOR_NatAsm_Ind_seats|0]석 (점수 [?TFRKPHN_ahn_ge28|0])'
    O = ['l_korean:', ' # [안내] tools/ahn_le26/build.py 가 만든다. ahn_y2 의 총선 풍선말을 의석으로 덮는다.',
         f' tfrkphn.7572.a_tt:0 "§G2028년 총선: 거대 양당 모두 과반을 넘지 못했습니다.§!\\n{seats}"',
         f' tfrkphn.7577.a_tt:0 "§R2028년 총선: 거대 양당 가운데 한 곳이 과반을 되찾았습니다.§!\\n{seats}"',
         ' tfrkphn.7576.a_tt:0 "한 달 뒤 §Y2029년 대통령 선거§! 결과가 나옵니다.\\n단독 명부 + 승리: §G제3의 길§! / 빅텐트 + 승리: §Y또 하나의 여당§!\\n단독 명부 + 패배: §R원점§! / 빅텐트 + 패배: §R흡수§!"',
         ' TFRKPHN_ahn_f1_tt:0 "§Y2028년 총선§!을 치릅니다. 거대 양당이 모두 151석에 못 미치면 승리합니다.\\n점수 = 100 - 위험도 셋의 평균 + 안정도(60% 넘으면 +15, 45% 넘으면 +8) + 연합 계통: 연합 유지도의 4분의 1 / 통합 계통: +12 / 개헌안 +5 / 초격차 다섯 칸 +5\\n국민의당 의석 = 점수 x 0.6 - 17 + 지선 기반 x 0.5 - 당내 불만(40 초과분) x 0.2, 단독 최대 70석 / 빅텐트 1.3배 최대 90석\\n지금 국민의당 당내 불만 §Y[?TFRKPHN_ahn_rift|0]§! / 100"']
    wr('localisation/korean/replace/zzzzzzzzzzzzzzzzzz_TFRKPHN_ahn_le26_l_korean.yml', '\n'.join(O) + '\n', bom=True)

# ahn_y2 가 만든 중점 f1 과 7576 분기를 고친다 (ahn_y2.py 원문도 같이)
OLD_COAL_END = 'has_country_flag = TFRKPHN_ahn_ge28_win has_country_flag = TFRKPHN_ahn_line_coal }}'
NEW_COAL_END = 'has_country_flag = TFRKPHN_ahn_ge28_win has_country_flag = TFRKPHN_ahn_line_coal NOT = {{ has_country_flag = TFRKPHN_ahn_big }} }}'
def patch():
    import re
    p = R + 'tools/ahn_y2.py'; s = open(p, encoding='utf-8').read()
    if 'TFRKPHN_ahn_ge28_run' not in s:
        i = s.index("ELECT = f'''"); j = s.index("'''", i + 12) + 3
        s = s[:i] + "ELECT = 'custom_effect_tooltip = TFRKPHN_ahn_f1_tt\\nhidden_effect = { TFRKPHN_ahn_ge28_run = yes }\\t# 계산은 tools/ahn_le26/build.py'" + s[j:]
    if 'TFRKPHN_ahn_big' not in s:
        assert s.count(OLD_COAL_END) == 1; s = s.replace(OLD_COAL_END, NEW_COAL_END)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'; s = open(p, encoding='utf-8').read()
    if 'TFRKPHN_ahn_ge28_run' not in s:
        i = s.index('id = TFRKPHN_ahn_cheol_soo_f1'); a = s.index('hidden_effect = {', i)
        # 짝 맞는 닫는 괄호 찾기
        d = 0; k = a + len('hidden_effect = ')
        while True:
            if s[k] == '{': d += 1
            elif s[k] == '}':
                d -= 1
                if d == 0: break
            k += 1
        s = s[:a] + 'hidden_effect = { TFRKPHN_ahn_ge28_run = yes }\t# 계산은 tools/ahn_le26/build.py' + s[k + 1:]
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    for p in [R + 'events/' + f for f in os.listdir(R + 'events')]:
        s = open(p, encoding='utf-8', errors='ignore').read()
        o = OLD_COAL_END.replace('{{', '{').replace('}}', '}'); n = NEW_COAL_END.replace('{{', '{').replace('}}', '}')
        if o in s and 'TFRKPHN_ahn_big' not in s:
            open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(o, n))

if __name__ == '__main__':
    effects(); on_actions(); events(); patch(); print('ok')

# ---------- 결말을 심상정 루트와 맞춤 (사용자 2026-12-09 16시 11분 "안철수는 히든을 제외한 4개로 해서 정의당과 맞추자", "히든 포함하면 5개") ----------
#  단독 성공 7573 제3의 길(권은희) / 빅텐트 성공 7574 또 하나의 여당(유승민) / 단독 실패 7575 원점(정청래) / 빅텐트 실패 7654 흡수(정청래, 국민의당 합당) / 히든 7259.
#  계통(연합/통합)은 이제 결말을 가르지 않는다. 7573, 7574 본문을 두 계통 모두에 맞게 고쳤다 (ahn_y2.py 원문도 같이).
T7573_OLD = '그 연합은 2028년 총선을 앞두고 악수로 끝났습니다. 그러나'
T7573_NEW = '그 연합은 2028년 총선을 앞두고 끝났고, 국민의당은 자기 이름 하나로 총선을 치렀습니다. 그러나'
T7574 = [('통합내각의 총리였던 그는 국민의당과 국민의힘 온건파가 함께 민 단일 후보로 나섰습니다.',
          '그는 국민의당과 개혁신당, 국민의힘을 떠난 온건파가 함께 민 중도 빅텐트의 단일 후보로 나섰습니다.'),
         ('정의당은 이미 연합을 떠났습니다. 통합내각은 국회 과반을 얻는 대신 제3지대라는 이름을 내주었습니다.',
          '정의당은 빅텐트 명부가 나온 날 연합을 떠났습니다. 국민의당은 거대 양당의 과반을 막는 대신 제3지대라는 이름을 내주었습니다.')]
YOO_OLD = '안철수 정부의 통합내각 총리였던 그는 2029년 대통령 선거에서 이겼습니다.'
YOO_NEW = '안철수 정부 시절 중도 빅텐트의 얼굴이 된 그는 2029년 대통령 선거에서 이겼습니다.'
BR_OLD = ['if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_ge28_win has_country_flag = TFRKPHN_ahn_line_coal NOT = {{ has_country_flag = TFRKPHN_ahn_big }} }} country_event = {{ id = tfrkphn.7573 days = 30 }} }}',
          'else_if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_ge28_win }} country_event = {{ id = tfrkphn.7574 days = 30 }} }}']
BR_NEW = ['if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_ge28_win NOT = {{ has_country_flag = TFRKPHN_ahn_big }} }} country_event = {{ id = tfrkphn.7573 days = 30 }} }}',
          'else_if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_ge28_win }} country_event = {{ id = tfrkphn.7574 days = 30 }} }}\n\t\t\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_big }} country_event = {{ id = tfrkphn.7654 days = 30 }} }}']
D7654 = ('2028년 총선에서 중도 빅텐트는 거대 양당의 과반을 막지 못했습니다. 더불어민주당이 과반을 되찾았고, 이듬해 대통령 선거에서는 정청래가 당선되었습니다.\n\n'
 '빅텐트 명부에 함께 이름을 올렸던 의원들은 총선이 끝나자 하나둘 국민의힘으로 돌아갔습니다. 개혁신당은 독자 노선을 지키겠다고 했지만 의석은 셋으로 줄었습니다. 국민의당에 남은 의원들은 여름이 지나기 전에 국민의힘과의 합당을 결의했습니다. 결의하던 날 권은희 원내대표는 반대표를 던지고 회의장을 나왔습니다. 새 당의 이름은 국민의힘으로 정해졌고, 국민의당이라는 이름은 당헌 부칙의 한 줄로만 남았습니다.\n\n'
 '호남 의원들 가운데 여럿은 빅텐트 명부에 이름을 올리지 않았습니다. 그들 가운데 몇은 무소속으로 당선된 뒤 민주당에 들어갔습니다. 제3지대를 받치던 두 기둥, 호남의 표와 수도권 중도의 표가 그렇게 양쪽으로 나뉘어 돌아갔습니다.\n\n'
 '안철수 대통령은 퇴임하는 날 기자들의 질문에 짧게 답했습니다. 합치면 커질 줄 알았는데, 합치는 순간 우리가 누구인지 설명할 수 없게 되었다는 말이었습니다.\n\n'
 '국정 백신 센터의 로그 맨 아래에는 마지막 줄이 찍혔습니다. 다른 프로그램에 통합되었습니다.')
E7654 = '''country_event = {
	id = tfrkphn.7654
	title = tfrkphn.7654.t
	desc = tfrkphn.7654.d
	picture = GFX_TFRKPHN_ph_7030
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7654.a
		hidden_effect = { set_country_flag = TFRKPHN_ahn_end_absorb }
		add_stability = -0.05
		TFRKPHN_ahn_cabinet_clear = yes
		set_politics = { ruling_party = social_liberal elections_allowed = yes last_election = "[CURRENT_DATE]" election_frequency = 60 }
		if = { limit = { NOT = { has_character = KOR_jeong_chung_rae_char } } recruit_character = KOR_jeong_chung_rae_char }
		KOR_jeong_chung_rae_char = {
			add_country_leader_role = {
				country_leader = { desc = KOR_jeong_chung_rae_char_desc traits = { } ideology = korean_social_liberal }
				promote_leader = yes
			}
		}
	}
}
'''
def endings():
    def sub(p, pairs, enc='utf-8'):
        s = open(R + p, encoding=enc).read()
        for a, b in pairs:
            if b in s: continue
            assert s.count(a) == 1, (p, a[:30]); s = s.replace(a, b)
        open(R + p, 'w', encoding=enc, newline='\n').write(s)
    txt = [(T7573_OLD, T7573_NEW)] + T7574 + [(YOO_OLD, YOO_NEW)]
    sub('tools/ahn_y2.py', txt + list(zip(BR_OLD, BR_NEW)))
    sub('localisation/korean/TFRKPHN_ahn_y2_l_korean.yml', txt, 'utf-8-sig')
    sub('events/TFRKPHN_ahn_y2_events.txt', [(a.replace('{{', '{').replace('}}', '}'), b.replace('{{', '{').replace('}}', '}')) for a, b in zip(BR_OLD, BR_NEW)])
    p = 'events/TFRKPHN_ahn_le26_events.txt'; s = open(R + p, encoding='utf-8').read()
    if 'tfrkphn.7654' not in s: s += E7654
    open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
    p = 'localisation/korean/TFRKPHN_ahn_le26_l_korean.yml'; s = open(R + p, encoding='utf-8-sig').read()
    if 'tfrkphn.7654' not in s:
        assert len(D7654) >= 450
        s += f' tfrkphn.7654.t:0 "흡수"\n tfrkphn.7654.d:0 "{esc(D7654)}"\n tfrkphn.7654.a:0 "다른 프로그램에 통합되었습니다."\n'
    open(R + p, 'w', encoding='utf-8-sig', newline='\n').write(s)

if __name__ == '__main__':
    endings(); print('endings ok')

# ---------- 국정 백신 센터 화면에 호남계 당내 불만 (사용자 2026-12-09 16시 20분 "2번해") ----------
#  판 아래쪽 바닥줄(엔진 버전 줄) 왼쪽에 한 줄. ahn_sec.py 의 gui() 에도 같은 줄을 넣어 다시 돌려도 남게 한다.
RIFT_TB = "\t\t\tinstantTextBoxType = { name = \"TFRKPHN_ahn_sec_rift\" position = { x = 14 y = 326 } text = \"TFRKPHN_ahn_sec_rift\" font = \"hoi_16mbs\" format = left maxWidth = 260 maxHeight = 20 fixedsize = yes alwaystransparent = yes }\n"
def rift_gui():
    p = R + 'interface/TFRKPHN_ahn_sec.gui'; s = open(p, encoding='utf-8').read()
    if 'TFRKPHN_ahn_sec_rift' not in s:
        a = s.index('\t\t\tinstantTextBoxType = { name = "TFRKPHN_ahn_sec_foot"'); s = s[:a] + RIFT_TB + s[a:]
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'tools/ahn_sec.py'; s = open(p, encoding='utf-8').read()
    a = "    s += tb('TFRKPHN_ahn_sec_foot', 10, 326, 480, fmt='right')\n"
    if 'TFRKPHN_ahn_sec_rift' not in s:
        assert s.count(a) == 1
        s = s.replace(a, "    s += tb('TFRKPHN_ahn_sec_rift', 14, 326, 260)\t# 호남계 당내 불만 (tools/ahn_le26/build.py 가 글을 채움)\n" + a)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'common/scripted_localisation/TFRKPHN_ahn_le26_scripted_loc.txt'; s = open(p, encoding='utf-8').read()
    if 'TFRKPHN_ahn_rift_line' not in s:
        s += ('defined_text = {\n\tname = TFRKPHN_ahn_rift_line\n'
              f'\ttext = {{ trigger = {{ NOT = {{ has_variable = {V}rift }} }} localization_key = TFRKPHN_ahn_rift_l0 }}\n'
              f'\ttext = {{ trigger = {{ check_variable = {{ {V}rift > 84.5 }} }} localization_key = TFRKPHN_ahn_rift_l4 }}\n'
              f'\ttext = {{ trigger = {{ check_variable = {{ {V}rift > 59.5 }} }} localization_key = TFRKPHN_ahn_rift_l3 }}\n'
              f'\ttext = {{ trigger = {{ check_variable = {{ {V}rift > 39.5 }} }} localization_key = TFRKPHN_ahn_rift_l2 }}\n'
              '\ttext = { localization_key = TFRKPHN_ahn_rift_l1 }\n}\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'localisation/korean/TFRKPHN_ahn_le26_l_korean.yml'; s = open(p, encoding='utf-8-sig').read()
    if 'TFRKPHN_ahn_sec_rift' not in s:
        n = '§g호남계 불만§! [?TFRKPHN_ahn_rift|0]  '
        s += (' TFRKPHN_ahn_sec_rift:0 "[TFRKPHN_ahn_rift_line]"\n TFRKPHN_ahn_rift_l0:0 ""\n'
              f' TFRKPHN_ahn_rift_l1:0 "{n}§G잠잠§!"\n TFRKPHN_ahn_rift_l2:0 "{n}§Y술렁임§!"\n'
              f' TFRKPHN_ahn_rift_l3:0 "{n}§O책임론§!"\n TFRKPHN_ahn_rift_l4:0 "{n}§R분열 직전§!"\n')
    open(p, 'w', encoding='utf-8-sig', newline='\n').write(s)

if __name__ == '__main__':
    rift_gui(); print('rift gui ok')

# ---------- 7647 그림: 사용자가 준 민주평화당 전국당원대표자대회 사진 (2026-12-09 16시 24분 "민주평화당") ----------
#  원본 tools/ahn_le26/src/mpp.jpg (706x434) 를 y 30 부터 2:1 로 잘라 500x250, 이벤트 필터는 tools/event_filter.py 로 한 번만 얹었다.
#  7646 그림: 사용자가 준 정동영 의원 사진 tools/ahn_le26/src/cdy.jpg (739x415), 자막을 빼려고 x 115, 폭 510, 위에서부터 2:1 로 잘랐다 (16시 24분).
#  그림을 다시 만들 때: 자른 뒤 python3 tools/event_filter.py --force gfx/event_pictures/TFRKPHN_ahn_mpp.png
def pics_gfx():
    open(R + 'interface/TFRKPHN_ahn_le26.gfx', 'w', encoding='utf-8', newline='\n').write(
        '# [안내] tools/ahn_le26/build.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_ahn_mpp" texturefile = "gfx/event_pictures/TFRKPHN_ahn_mpp.png" }\n\tspriteType = { name = "GFX_TFRKPHN_ahn_cdy" texturefile = "gfx/event_pictures/TFRKPHN_ahn_cdy.png" }\n}\n')

if __name__ == '__main__':
    pics_gfx(); print('gfx ok')
