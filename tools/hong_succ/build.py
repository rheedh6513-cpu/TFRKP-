# -*- coding: utf-8 -*-
# [안내] 홍준표 정부 2027 후계를 결과로 가르기 (사용자 2026-12-09 17시 42분 "일단 1번부터 해보자").
#  예전: 전당대회(tfrkphn.89)에서 정부 지지율이 문턱(50 - (총리 관계 - 50)/5, 실세 총리면 -3)을 넘으면 이인제, 아니면 오세훈.
#  이제: 후계 사건(tfrkphn.74) 뒤 45일 경선을 연다. 경선은 2026년 12월 1일 전에는 열지 않고 기다린다(지선·차기 주자가 판세에 들어가게),
#   2027년 1월 10일이 지나 74 가 나오면 대선(3월 3일)에 늦으므로 경선 없이 바로 89. (19시 32분 "1번해줘")
#   7660 「경선 공고」 -> 15일 뒤 7661 「세 번째 후보」(이준석) -> 30일 뒤 7662 「대통령의 한마디」 -> 45일 뒤 전당대회 89.
#   판세 TFRKPHN_conv_m (양수면 이인제, 음수면 오세훈) =
#     정부 지지율 - 예전 문턱
#     + 2026 지선: 압승 +3 / 선전 0 / 패배 -2 / 참패 -5 (수도권을 지킬 사람을 찾는다)
#     - 국민의힘 수도권 불만 40 초과분 x 0.2, 탈당이 있었으면 -3
#     - 「차기 주자」에서 야당이 쥔 큰 광역 하나마다 -2
#     + 경선 중 선택 TFRKPHN_conv_adj (이준석 -3 / +2, 대통령의 한마디 +4 / -4 / 0)
#   판세 그림: 이인제 = 50 + 판세 (10~90), 오세훈 = 100 - 이인제.
#  개헌 부결(무조건 오세훈)과 총리 사표(홍문표 갈래)는 예전 그대로 경선 없이 89로 간다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 홍준표 정부 2027 후계 경선. tools/hong_succ/build.py 가 만든다.\n'

EFF = HDR + '''TFRKPHN_conv_calc = {
	set_variable = { TFRKPHN_conv_need = 50 }
	if = { limit = { has_variable = TFRKPHN_pq_rel } set_temp_variable = { TFRKPHN_conv_t = TFRKPHN_pq_rel } subtract_from_temp_variable = { TFRKPHN_conv_t = 50 } divide_temp_variable = { TFRKPHN_conv_t = 5 } subtract_from_variable = { TFRKPHN_conv_need = TFRKPHN_conv_t } }
	if = { limit = { has_country_flag = TFRKPHN_pq_lee_heir } subtract_from_variable = { TFRKPHN_conv_need = 3 } }
	set_variable = { TFRKPHN_conv_m = 0 }
	if = { limit = { has_variable = TFRKPHN_support_avg } set_variable = { TFRKPHN_conv_m = TFRKPHN_support_avg } }
	subtract_from_variable = { TFRKPHN_conv_m = 50 }
	multiply_variable = { TFRKPHN_conv_m = 0.4 }	# 정부 지지율은 50에서 벗어난 만큼의 40%만 반영하고 ±6으로 묶는다 (2026-12-13: 지지율이 높으면 무조건 이인제가 이기던 문제)
	clamp_variable = { var = TFRKPHN_conv_m min = -6 max = 6 }
	add_to_variable = { TFRKPHN_conv_m = 50 }
	subtract_from_variable = { TFRKPHN_conv_m = TFRKPHN_conv_need }
	if = { limit = { check_variable = { TFRKPHN_hg_g = 4 } } add_to_variable = { TFRKPHN_conv_m = 3 } }
	if = { limit = { check_variable = { TFRKPHN_hg_g = 2 } } add_to_variable = { TFRKPHN_conv_m = -2 } }
	if = { limit = { check_variable = { TFRKPHN_hg_g = 1 } } add_to_variable = { TFRKPHN_conv_m = -5 } }
	if = { limit = { has_variable = TFRKPHN_hg_rift check_variable = { TFRKPHN_hg_rift > 40 } }
		set_temp_variable = { TFRKPHN_conv_t = TFRKPHN_hg_rift } subtract_from_temp_variable = { TFRKPHN_conv_t = 40 } multiply_temp_variable = { TFRKPHN_conv_t = 0.2 } subtract_from_variable = { TFRKPHN_conv_m = TFRKPHN_conv_t }
	}
	if = { limit = { has_country_flag = TFRKPHN_hg_split } add_to_variable = { TFRKPHN_conv_m = -3 } }
	if = { limit = { has_country_flag = TFRKPHN_nx_fam_hong has_variable = TFRKPHN_nx_k } set_temp_variable = { TFRKPHN_conv_t = TFRKPHN_nx_k } multiply_temp_variable = { TFRKPHN_conv_t = 2 } subtract_from_variable = { TFRKPHN_conv_m = TFRKPHN_conv_t } }
	if = { limit = { has_variable = TFRKPHN_conv_adj } add_to_variable = { TFRKPHN_conv_m = TFRKPHN_conv_adj } }
	set_variable = { TFRKPHN_conv_lee = TFRKPHN_conv_m }
	add_to_variable = { TFRKPHN_conv_lee = 50 }
	clamp_variable = { var = TFRKPHN_conv_lee min = 10 max = 90 }
	round_variable = TFRKPHN_conv_lee
	set_variable = { TFRKPHN_conv_oh = 100 }
	subtract_from_variable = { TFRKPHN_conv_oh = TFRKPHN_conv_lee }
}
'''

EV = {
 7660: ('경선 공고', 'GFX_TFRKPHN_successors',
  '국민의힘 선거관리위원회는 전당대회 날짜를 마흔닷새 뒤로 잡았다. 공고문은 한 장이었고, 후보 등록 마감은 열흘 뒤였다. 등록을 마친 사람은 두 사람이었다. 전쟁 국채를 갚을 계획표를 들고 나온 국무총리 이인제, 그리고 서울시청 집무실에서 출마 회견을 한 서울시장 오세훈.\n\n'
  '이인제는 승전 정부를 잇겠다고 했다. 시작한 일을 끝내는 사람이 필요하다고 했다. 오세훈은 승전 정부를 넘어서겠다고 했다. 이긴 전쟁의 청구서를 서울과 수도권이 가장 많이 내고 있다고 했다. 두 사람 모두 대통령의 이름을 연설에 세 번씩 넣었다.\n\n'
  '청와대 정무수석실 칠판에는 첫 여론조사가 적혔다. 이인제 [?TFRKPHN_conv_lee|0], 오세훈 [?TFRKPHN_conv_oh|0]. 그 아래에 행정관이 작은 글씨로 한 줄을 더 적었다. 당 대표 이준석, 출마 저울질 중. 대통령은 칠판을 한 번 보고 지나갔다. 당 대회에 대통령이 손을 대면 안 된다는 것이 이 당의 오래된 불문율이었다. 다만 불문율은 불문율일 뿐이었다.',
  '마흔닷새.'),
 7661: ('세 번째 후보',
  'GFX_TFRKPHN_hp_7661',
  '등록 마감 사흘 전, 이준석이 당 대표직을 내려놓고 경선에 뛰어들었다. 출마 회견은 국회가 아니라 서울 대학가의 작은 강당에서 했다. 그는 화면에 그래프 하나를 띄웠다. 지난 지방선거에서 이십 대와 삼십 대가 어느 쪽에 표를 줬는지 그린 선이었다.\n\n'
  '「저는 이길 생각으로 나왔습니다. 그런데 지더라도 이 선을 바꾸고 지겠습니다.」\n\n'
  '이인제 쪽은 웃었고 오세훈 쪽은 웃지 않았다. 이준석이 가져갈 표는 대부분 수도권 청년 표였다. 오세훈이 가져가야 할 표와 거의 같은 곳에 있었다. 정무수석은 대통령에게 두 가지 길을 올렸다. 이준석을 불러 수도권 공약을 오세훈 쪽과 맞추게 하는 길, 그리고 아무것도 하지 않는 길. 앞의 길은 오세훈을 돕고, 뒤의 길은 이인제를 돕는다. 대통령은 두 장을 번갈아 보다가 한 장을 집었다. 집무실 텔레비전에서는 이준석의 회견이 세 번째로 다시 나오고 있었다. 화면 아래 자막에는 그의 나이와 함께 출마 자격을 얻은 지 이 년이라는 말이 붙어 있었다.',
  [('a', '이준석을 만난다', 'add_political_power = -25', '이준석이 수도권 청년 공약을 오세훈과 맞춥니다\\n경선 판세 §Y오세훈 쪽으로 3§!', -3),
   ('b', '그대로 둔다', '', '이준석이 수도권 표를 나눠 갑니다\\n경선 판세 §Y이인제 쪽으로 2§!', 2)]),
 7662: ('대통령의 한마디', 'GFX_TFRKPHN_hp_7662',
  '전당대회를 보름 앞두고 청와대 대변인실에 질문지가 쌓였다. 대통령은 누구를 밀고 있느냐는 질문이었다. 대변인은 사흘 동안 같은 대답을 했다. 당의 일은 당이 정한다. 나흘째 아침, 대통령이 직접 기자실에 내려왔다.\n\n'
  '정무수석은 원고를 세 장 준비했다. 첫 장은 전쟁 국채 상환 일정을 앞당겨 발표하는 원고였다. 국채를 짜 온 사람이 누구인지 모르는 기자는 없었다. 둘째 장은 수도권 재건 예산을 먼저 풀겠다는 원고였다. 그 예산을 가장 먼저 요구한 사람이 누구인지도 모르는 기자는 없었다. 셋째 장은 백지였다.\n\n'
  '대통령은 연단에 서서 세 장을 차례로 넘겼다. 기자들은 그가 어느 장에서 손을 멈추는지 보려고 카메라를 들었다. 전당대회 판세는 이인제 [?TFRKPHN_conv_lee|0], 오세훈 [?TFRKPHN_conv_oh|0]이었다. 정무수석은 연단 옆에서 숨을 죽였다. 어느 장을 읽든 내일 아침 신문 일면은 이미 정해져 있었다. 대통령이 침묵하더라도 그 침묵 역시 하나의 대답으로 읽힐 것이었다.',
  [('a', '국채 상환 일정을 발표한다', 'add_political_power = -50', '경선 판세 §Y이인제 쪽으로 4§!', 4),
   ('b', '수도권 재건 예산을 먼저 푼다', 'add_political_power = -50', '경선 판세 §Y오세훈 쪽으로 4§!', -4),
   ('c', '백지를 읽는다', 'add_stability = 0.02', '대통령은 경선에 손대지 않습니다\\n안정도 §G+2%§!', 0)]),
}

def on_actions():
    wr('common/on_actions/TFRKPHN_hong_succ_on_actions.txt', HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_conv_wait date > 2026.11.30 NOT = { has_country_flag = TFRKPHN_conv_race } }
				clr_country_flag = TFRKPHN_conv_wait
				country_event = { id = tfrkphn.7660 }
			}
		}
	}
}
''')
def build():
    wr('common/scripted_effects/TFRKPHN_hong_succ_scripted_effects.txt', EFF)
    ev = HDR + 'add_namespace = tfrkphn\n'
    ev += ('country_event = {\n\tid = tfrkphn.7660\n\ttitle = tfrkphn.7660.t\n\tdesc = tfrkphn.7660.d\n\tpicture = GFX_TFRKPHN_hp_7660\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
           '\timmediate = { hidden_effect = { TFRKPHN_hong_update_support_display = yes set_variable = { TFRKPHN_conv_adj = 0 } TFRKPHN_conv_calc = yes } }\n'
           '\toption = {\n\t\tname = tfrkphn.7660.a\n\t\tcustom_effect_tooltip = TFRKPHN_conv_race_tt\n'
           '\t\thidden_effect = { set_country_flag = TFRKPHN_conv_race country_event = { id = tfrkphn.7661 days = 15 } country_event = { id = tfrkphn.7662 days = 30 } country_event = { id = tfrkphn.89 days = 45 } }\n\t}\n}\n')
    for eid in (7661, 7662):
        t, pic, d, opts = EV[eid]
        ev += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
               '\timmediate = { hidden_effect = { TFRKPHN_hong_update_support_display = yes TFRKPHN_conv_calc = yes } }\n')
        for k, nm, eff, tt, adj in opts:
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n' + (f'\t\t{eff}\n' if eff else '') +
                   f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_conv_adj = {adj} }} TFRKPHN_conv_calc = yes }}\n\t}}\n')
        ev += '}\n'
    wr('events/TFRKPHN_hong_succ_events.txt', ev)
    L = ['l_korean:', ' # [안내] tools/hong_succ/build.py 가 만든다. Claude가 쓴 글.']
    for eid, v in EV.items():
        t, pic, d = v[0], v[1], v[2]
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
        if eid == 7660: L.append(f' tfrkphn.7660.a:0 "{esc(v[3])}"')
        else:
            for k, nm, eff, tt, adj in v[3]:
                L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
    RULE = ('경선 판세는 §Y이인제 [?TFRKPHN_conv_lee|0] 대 오세훈 [?TFRKPHN_conv_oh|0]§!입니다. 45일 뒤 전당대회에서 앞선 사람이 후보가 됩니다.\\n'
            '판세를 움직이는 것: 정부 지지율과 총리와의 관계, 2026 지선 성적(압승이면 이인제, 지면 오세훈), 국민의힘 수도권 불만과 탈당(오세훈), '
            '야당이 쥔 큰 광역(오세훈), 경선 중 대통령의 선택.')
    L += [f' TFRKPHN_conv_race_tt:0 "{RULE}"', ' TFRKPHN_conv_wait_tt:0 "§Y후계 경선§!은 2026년 지방선거와 차기 주자 여론조사가 끝난 뒤, §Y2026년 12월§!에 열립니다."']
    for eid in (7660, 7661, 7662):
        d = EV[eid][2]
        assert len(d) >= 450, (eid, len(d))
    wr('localisation/korean/TFRKPHN_hong_succ_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('localisation/korean/replace/zzzzzzzzzzzzzzzzzz_TFRKPHN_hong_succ_l_korean.yml',
       'l_korean:\n # [안내] tools/hong_succ/build.py 가 만든다. 전당대회 풍선말을 경선 판세로.\n'
       ' TFRKPHN_conv_tt:0 "§Y경선 판세 이인제 [?TFRKPHN_conv_lee|0] 대 오세훈 [?TFRKPHN_conv_oh|0]§!. 앞선 사람이 후보가 됩니다."\n', bom=True)

def patch():
    p = R + 'events/TFRKP_HN_events.txt'; s = open(p, encoding='utf-8').read()
    # 74: 경선을 연다 (개헌 부결, 총리 사표면 예전처럼 바로 89)
    a = '\toption = {\n\t\tname = tfrkphn.74.story_a\n\t\tcountry_event = { id = tfrkphn.89 }\n\t}\n'
    b = ('\toption = {\n\t\tname = tfrkphn.74.story_a\n'
         '\t\tif = { limit = { OR = { has_country_flag = TFRKPHN_amend_rejected has_country_flag = TFRKPHN_pq_lee_out } } country_event = { id = tfrkphn.89 } }\n'
         '\t\telse_if = { limit = { date > 2027.1.10 } country_event = { id = tfrkphn.89 } }\t# hong_succ 대선(2027.3.3)에 늦으면 경선 없이\n'
         '\t\telse_if = { limit = { date < 2026.12.1 } custom_effect_tooltip = TFRKPHN_conv_wait_tt hidden_effect = { set_country_flag = TFRKPHN_conv_wait } }\t# hong_succ 지선과 차기 주자 뒤로 미룸\n'
         '\t\telse = { country_event = { id = tfrkphn.7660 } }\t# hong_succ 45일 경선 (tools/hong_succ/build.py)\n\t}\n')
    old = '\t\telse = { country_event = { id = tfrkphn.7660 } }\t# hong_succ 45일 경선 (tools/hong_succ/build.py)\n\t}\n'
    if 'hong_succ 대선(2027.3.3)에 늦으면' not in s and old in s:
        i = s.index(old); j = s.rindex('\toption = {\n\t\tname = tfrkphn.74.story_a\n', 0, i); s = s[:j] + b + s[i + len(old):]
    elif 'hong_succ 45일 경선' not in s:
        assert s.count(a) == 1; s = s.replace(a, b)
    # 89: 판세로 가른다
    a = '\timmediate = { hidden_effect = { TFRKPHN_hong_update_support_display = yes } }\n\n\toption = {\n\t\tname = tfrkphn.89.story_a\n'
    b = '\timmediate = { hidden_effect = { TFRKPHN_hong_update_support_display = yes TFRKPHN_conv_calc = yes } }\t# hong_succ\n\n\toption = {\n\t\tname = tfrkphn.89.story_a\n'
    if 'TFRKPHN_conv_calc = yes } }\t# hong_succ' not in s:
        assert s.count(a) == 1; s = s.replace(a, b)
    m = re.search(r'\t\telse_if = \{\t# 이인제의 문턱[^\n]*\n\t\t\tlimit = \{\n(?:\t\t\t\t[^\n]*\n)+?\t\t\t\}\n', s)
    if m:
        s = s[:m.start()] + '\t\telse_if = {\t# hong_succ 경선 판세가 양수면 이인제 (예전 문턱은 TFRKPHN_conv_calc 안에 들어 있다)\n\t\t\tlimit = { check_variable = { TFRKPHN_conv_m > 0 } }\n' + s[m.end():]
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    build(); patch(); on_actions(); print('ok')
