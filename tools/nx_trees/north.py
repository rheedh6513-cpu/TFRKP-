# -*- coding: utf-8 -*-
# 북쪽의 목소리 (사용자 2026-12-10 13시 52분: "군정 길어질수록 정면으로 받거나 법으로 막기, 아니면 자신도 국회포격처럼 무력으로 진압").
#  다음 대통령 다섯 정부 공통. build.py, mech.py 뒤에 돌린다. 다시 돌려도 된다.
#  값 TFRKPHN_n2_nk (0~100): 취임 때 25 (권영세 30). 군정이 이어지는 동안 매주 +0.45.
#   북쪽을 다루는 중점을 마칠 때마다 -8 (김동연 04, 임종석 02 03 04, 김부겸 07, 홍남기 05, 권영세 07 08).
#  40: 7777 「대동강의 촛불」(경고). 70, 또는 결말 가지 첫 중점(g0)을 찍을 때 55 이상이면: 7778 「주민투표」 세 갈래.
#   정면으로 받는다 -> 7779 (결말 점수 +1, 안정도 -3%)
#   법으로 막는다   -> 7780 (결말 점수 +0, 안정도 +2%)
#   군을 보낸다     -> 7781 (결말 점수 -3, 안정도 +5%, 깃발 TFRKPHN_n2_crush) -> 결말이 7782 「같은 자리」로 바뀐다.
import os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import P
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
CUT = {'kdy': ['04'], 'ijs': ['02', '03', '04'], 'kbg': ['07'], 'hng': ['05'], 'kys': ['07', '08']}
NM = {'kdy': '김동연', 'ijs': '임종석', 'kbg': '김부겸', 'hng': '홍남기', 'kys': '권영세'}

T = {
 7777: ('대동강의 촛불', '보고서를 덮는다',
  '평양 대동강변에서 처음 촛불이 켜진 것은 금요일 저녁이었다. 모인 사람은 이백 명 남짓이었고, 손에 든 종이에는 같은 글자가 적혀 있었다. 우리 시장은 우리가 뽑는다는 글자였다. 군정 사령부는 집회를 막지 않았다. 해산 명령을 내릴 법적 근거를 두고 서울의 법무부와 평양의 사령부가 아직 답을 주고받는 중이었다.\n\n'
  '다음 금요일에는 천 명이 모였고, 그다음에는 함흥과 청진에서도 촛불이 켜졌다. 집회를 이끄는 사람들 가운데는 전쟁 전 공장 기사도 있었고, 군정 아래에서 동사무소 일을 하던 사람도 있었다. 그들이 바라는 것은 통일을 되돌리는 것이 아니었다. 남쪽 사람이 정한 시장과 군수 밑에서 몇 해를 더 사는 대신, 자기들 손으로 뽑자는 것이었다.\n\n'
  '정무수석실 보고서는 집회 사진 석 장과 함께 대통령 책상에 올라왔다. 마지막 장에는 서울의 집회 기록과 나란히 놓인 표가 있었다. 몇 해 전 여의도 국회 앞을 메운 시민들의 숫자였다. 보고서를 쓴 행정관은 그 표를 넣을지 한참 망설였다고 했다. 대통령은 그 표를 오래 보았다.'),
 7778: ('주민투표', None,
  '평양, 함흥, 청진, 신의주의 시민 대표들이 서울로 같은 문서를 보냈다. 북쪽 열한 개 도에서 군정을 끝낼 날짜를 주민투표로 정하겠다는 통보였다. 서명한 사람은 이백만 명을 넘었다. 문서 끝에는 투표일이 적혀 있었고, 그날까지 서울이 답하지 않으면 스스로 투표함을 놓겠다고 했다.\n\n'
  '법무부는 헌법에 없는 투표라고 했다. 국방부는 군정 사령부가 투표장을 막을 준비가 되어 있다고 보고했다. 그 보고서의 첨부 문서는 여의도의 사흘을 다룬 진실 위원회 기록에서 몇 쪽을 그대로 옮겨 온 것이었다. 그때 명령을 받고도 움직이지 않은 장군들의 이름이 거기 있었다. 지금 군정 사령관은 그 장군들 가운데 한 사람이었다.\n\n'
  '[TFRKPHN_n2_nk_p]\n\n'
  '국무회의실에는 세 장의 문서가 놓였다. 하나는 북쪽 대표들과 자치법을 협상하자는 안이었고, 하나는 헌법재판소에 투표 금지를 청구하자는 안이었고, 마지막 하나는 투표일 전날 북쪽 전역에 계엄을 선포하자는 안이었다. 세 번째 문서에는 아직 서명란이 비어 있었다.'),
 7779: ('평양 자치 정부', '투표함 옆에 선다',
  '대통령은 북쪽 대표들을 서울로 불렀다. 협상은 일곱 주가 걸렸다. 군정을 끝낼 날짜는 대표들이 원한 것보다 한 해 늦춰졌고, 대신 그해 가을 북쪽 열한 개 도에서 도지사와 도의원을 먼저 뽑기로 했다. 국회는 북쪽 자치법을 통과시켰다. 반대표는 대부분 여당에서 나왔다. 북쪽에 너무 많이 내주었다는 이유였다.\n\n'
  '가을 선거날 평양 투표소 앞에는 새벽부터 줄이 섰다. 투표율은 남쪽의 어느 선거보다 높았다. 당선된 평안남도지사는 전쟁 전 평양의 방직 공장에서 기사로 일하던 사람이었고, 취임 첫마디로 서울에 고맙다는 말 대신 늦었다는 말을 했다. 남쪽 신문들은 그 말을 두고 배은망덕이라고도, 정당한 불만이라고도 썼다.\n\n'
  '대통령은 그 말을 국무회의에서 그대로 읽었다. 그리고 군정 사령부의 마지막 현판을 내리는 날짜를 그 자리에서 정했다. 대동강변의 촛불은 그 주 금요일에 다시 켜졌다. 이번에는 투표함을 둘러싸고 있었다.'),
 7780: ('결정문', '판결문을 북쪽 신문에 싣는다',
  '헌법재판소는 석 달 뒤 결정을 내렸다. 북쪽만의 주민투표는 헌법이 정한 국민투표가 아니므로 효력이 없다는 결정이었다. 재판관 아홉 가운데 셋은 소수 의견을 냈다. 통일된 나라의 절반이 아직 자기 손으로 아무것도 뽑지 못하고 있다면, 그것이야말로 헌법이 바로잡아야 할 일이라는 의견이었다.\n\n'
  '투표일에 평양의 투표소는 열리지 않았다. 대표들은 투표함 대신 결정문을 광장에 쌓아 두고 불을 붙이지 않은 채 하루를 앉아 있었다. 군정 사령부는 그들을 해산시키지 않았다. 남쪽 여론은 대체로 결정을 반겼다. 혼란을 피했다는 것이었다.\n\n'
  '그해 겨울 군정 사령부는 도지사 선거 일정을 두 해 뒤로 발표했다. 북쪽에서 그 발표를 반긴 사람은 거의 없었다. 대동강변의 촛불은 금요일마다 계속 켜졌지만, 모이는 사람의 수는 조금씩 줄었다. 정무수석실은 그것을 안정의 신호라고 보고했다. 북쪽에서 온 행정관 하나는 같은 숫자를 보고 체념이라고 적었다.'),
 7781: ('대동강의 밤', '명령서를 금고에 넣는다',
  '계엄은 투표일 전날 밤 열 시에 선포되었다. 군정 사령부는 북쪽 열한 개 도의 투표소 예정지를 봉쇄했고, 평양 대동강 다리 셋에 장갑차를 세웠다. 시민 대표 마흔두 명이 그날 밤 체포되었다. 통신은 자정부터 아침까지 끊겼다.\n\n'
  '아침이 되자 투표는 열리지 않았고 다리 위에는 장갑차만 남았다. 밤사이 다리를 건너려던 시민들과 병력이 부딪쳤다. 군정 사령부는 사상자 수를 발표하지 않았다. 남쪽 방송은 질서가 회복되었다는 화면을 내보냈고, 북쪽에서 몰래 찍어 보낸 영상은 이틀 뒤에야 외신에 실렸다.\n\n'
  '군정 사령관은 그 주에 사표를 냈다. 여의도의 사흘에 명령을 받고도 움직이지 않았던 그 장군이었다. 그는 사표에 이유를 적지 않았고, 기자들의 전화도 받지 않았다. 국회 본회의장 천장에는 그날의 총탄 자국이 아직 메워지지 않은 채 남아 있었다. 다음 날 아침 한 신문의 일 면에는 그 천장 사진과 대동강 다리 사진이 나란히 실렸다.'),
 7782: ('같은 자리', '아무 말도 하지 않는다',
  '[TFRKPHN_n2_who] 대통령의 임기 마지막 날, 국회 본회의장에서는 퇴임 연설이 열리지 않았습니다. 여야가 함께 초청을 거절했기 때문입니다. 대동강의 밤 이후 국회는 계엄 해제를 요구하는 결의안을 두 번 통과시켰고, 대통령은 두 번 모두 북쪽의 질서가 먼저라고 답했습니다. 계엄은 넉 달 뒤에야 풀렸습니다.\n\n'
  '그는 여의도의 사흘 동안 국회 편에 섰던 사람들 가운데 하나였습니다. 그때 그는 전차 앞에 앉은 시민들과 같은 쪽에 있었고, 헌법에 없는 명령은 따르지 말라는 국회의장의 말을 옳다고 했습니다. 대동강 다리에 장갑차를 세운 명령서에도 같은 헌법의 조문이 인용되어 있었습니다. 질서 유지를 위한 불가피한 조치라는 문장이었습니다. 몇 해 전 국회 해산 명령문에 있던 것과 거의 같은 문장이었습니다.\n\n'
  '퇴임식이 끝난 뒤 그는 청사 계단을 내려가다 멈춰 섰습니다. 계단 아래에서 북쪽에서 온 사람들이 촛불을 들고 서 있었습니다. 경호관들이 길을 텄지만, 그는 한동안 움직이지 않았습니다. 사람들은 아무 구호도 외치지 않았습니다. 그가 차에 오를 때까지 촛불만 들고 있었습니다.'),
}
PARA = {
 'kdy': '김동연 대통령은 경기도지사 시절 경기 북부를 따로 떼어 내 스스로 꾸리게 하자는 특별자치도를 밀었던 사람이었다. 기자들은 그 일을 대통령에게 되돌려 물었다. 북쪽이 지금 원하는 것도 그때 경기 북부가 원했던 것과 무엇이 다르냐는 물음이었다.',
 'ijs': '임종석 대통령은 한때 통일을 봉인하고 두 국가로 살자고 말한 사람이었다. 이제 북쪽 사람들이 바로 그 말을 그에게 돌려주고 있었다. 우리가 따로 결정하게 해 달라는 요구는, 듣기에 따라 그가 했던 말과 다르지 않았다.',
 'kbg': '김부겸 대통령은 대구에서 두 번 떨어지면서 남이 정해 준 사람을 거부하는 마음을 누구보다 오래 보아 온 사람이었다. 측근들은 북쪽의 요구가 지역주의라고 했다. 대통령은 그 낱말을 듣고 한참 말이 없었다.',
 'hng': '홍남기 대통령의 책상에는 북쪽 복구비 계산서가 늘 맨 위에 있었다. 북쪽이 자치를 얻으면 그 돈을 누가 어떻게 쓰는지부터 다시 따져야 했다. 기획재정부는 투표가 열리면 복구 예산 집행을 멈추겠다는 보고서를 미리 올려 두었다.',
 'kys': '권영세 대통령은 통일부 장관 시절부터 북쪽에도 남쪽의 법을 똑같이 적용해야 한다고 말해 온 사람이었다. 그 원칙대로라면 헌법에 없는 투표는 막아야 했다. 같은 원칙대로라면 북쪽 사람들에게도 남쪽 사람들과 같은 날 같은 선거가 있어야 했다.',
}

def build():
    ws = list(P)
    trees = ' '.join(f'has_focus_tree = TFRKPHN_n2{w}_tree' for w in ws)
    # 효과
    e = ['# [안내] tools/nx_trees/north.py 가 만든다. 북쪽의 목소리.',
         'TFRKPHN_n2_nk_start = {', '\tset_variable = { TFRKPHN_n2_nk = 25 }', '\tif = { limit = { has_country_flag = TFRKPHN_n2_kys } set_variable = { TFRKPHN_n2_nk = 30 } }', '}',
         'TFRKPHN_n2_nk_crisis = {', '\tif = { limit = { NOT = { has_country_flag = TFRKPHN_n2_nk_crisis } } set_country_flag = TFRKPHN_n2_nk_crisis country_event = { id = tfrkphn.7778 days = 3 } }', '}']
    open(R + 'common/scripted_effects/TFRKPHN_n2_north_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(e) + '\n')
    oa = ['# [안내] tools/nx_trees/north.py 가 만든다.', 'on_actions = {', '\ton_weekly_KOR = {', '\t\teffect = {',
          f'\t\t\tif = {{ limit = {{ OR = {{ {trees} }} has_variable = TFRKPHN_n2_nk NOT = {{ has_country_flag = TFRKPHN_n2_nk_crisis }} }}',
          '\t\t\t\tadd_to_variable = { TFRKPHN_n2_nk = 0.45 }']
    for w, cs in CUT.items():
        for c in cs:
            oa.append(f'\t\t\t\tif = {{ limit = {{ has_completed_focus = TFRKPHN_n2{w}_{c} NOT = {{ has_country_flag = TFRKPHN_n2_nkc_{w}{c} }} }} set_country_flag = TFRKPHN_n2_nkc_{w}{c} add_to_variable = {{ TFRKPHN_n2_nk = -8 }} }}')
    oa += ['\t\t\t\tclamp_variable = { var = TFRKPHN_n2_nk min = 0 max = 100 }',
           '\t\t\t\tif = { limit = { check_variable = { TFRKPHN_n2_nk > 39.5 } NOT = { has_country_flag = TFRKPHN_n2_nk_warn } } set_country_flag = TFRKPHN_n2_nk_warn country_event = { id = tfrkphn.7777 } }',
           '\t\t\t\tif = { limit = { check_variable = { TFRKPHN_n2_nk > 69.5 } } TFRKPHN_n2_nk_crisis = yes }',
           '\t\t\t}', '\t\t}', '\t}', '}']
    open(R + 'common/on_actions/TFRKPHN_n2_north_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(oa) + '\n')
    # 사건
    o = ['add_namespace = tfrkphn', '# [안내] tools/nx_trees/north.py 가 만든다. 북쪽의 목소리.']
    pic = {7777: 'GFX_TFRKPHN_hp_7765', 7778: 'GFX_TFRKPHN_hp_7765', 7779: 'GFX_TFRKPHN_hp_7749', 7780: 'GFX_TFRKPHN_hp_7764', 7781: 'GFX_TFRKPHN_hp_7701', 7782: 'GFX_TFRKPHN_hp_7767'}
    def ev(n, opts):
        s = f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = {pic[n]}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, body in opts: s += f'\toption = {{\n\t\tname = tfrkphn.{n}.{k}\n{body}\t}}\n'
        return s + '}'
    o.append(ev(7777, [('a', '\t\tadd_political_power = -25\n')]))
    o.append(ev(7778, [
        ('a', '\t\tcustom_effect_tooltip = tfrkphn.7778.a_tt\n\t\tadd_stability = -0.03\n\t\thidden_effect = { set_country_flag = TFRKPHN_n2_nk_accept add_to_variable = { TFRKPHN_n2_sc = 1 } country_event = { id = tfrkphn.7779 days = 50 } }\n'),
        ('b', '\t\tcustom_effect_tooltip = tfrkphn.7778.b_tt\n\t\tadd_stability = 0.02\n\t\thidden_effect = { set_country_flag = TFRKPHN_n2_nk_law country_event = { id = tfrkphn.7780 days = 90 } }\n'),
        ('c', '\t\tcustom_effect_tooltip = tfrkphn.7778.c_tt\n\t\tadd_stability = 0.05\n\t\thidden_effect = { set_country_flag = TFRKPHN_n2_crush add_to_variable = { TFRKPHN_n2_sc = -3 } country_event = { id = tfrkphn.7781 days = 1 } }\n')]))
    o.append(ev(7779, [('a', '\t\tadd_political_power = 50\n')]))
    o.append(ev(7780, [('a', '\t\tadd_political_power = 25\n')]))
    o.append(ev(7781, [('a', '\t\tadd_war_support = 0.05\n')]))
    o.append(ev(7782, [('a', '\t\tadd_stability = -0.05\n\t\tset_country_flag = TFRKPHN_n2_bad\n\t\tset_global_flag = TFRKPHN_n2_ended\n')]))
    open(R + 'events/TFRKPHN_n2_north_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
    sl = ['# [안내] tools/nx_trees/north.py 가 만든다.', 'defined_text = {', '\tname = TFRKPHN_n2_nk_p'] + \
         [f'\ttext = {{ trigger = {{ has_country_flag = TFRKPHN_n2_{w} }} localization_key = TFRKPHN_n2_nk_p_{w} }}' for w in ws] + ['}',
         'defined_text = {', '\tname = TFRKPHN_n2_who'] + [f'\ttext = {{ trigger = {{ has_country_flag = TFRKPHN_n2_{w} }} localization_key = TFRKPHN_n2_nm_{w} }}' for w in ws] + ['}']
    open(R + 'common/scripted_localisation/TFRKPHN_n2_north_scripted_loc.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(sl) + '\n')
    L = ['l_korean:', ' # [안내] tools/nx_trees/north.py 가 만든다.']
    for n, (t, a, d) in T.items():
        assert len(re.sub(r'\[\w+\]', '', d).replace('\n', '')) >= 450, (n, len(d))
        L += [f' tfrkphn.{n}.t:0 "{t}"', f' tfrkphn.{n}.d:0 "{esc(d)}"']
        if a: L.append(f' tfrkphn.{n}.a:0 "{a}"')
    L += [' tfrkphn.7778.a:0 "정면으로 받는다"', ' tfrkphn.7778.b:0 "법으로 막는다"', ' tfrkphn.7778.c:0 "서명란에 이름을 쓴다"',
          ' tfrkphn.7778.a_tt:0 "북쪽 대표들과 자치법을 협상합니다.\\n안정도 §R-3%§!\\n결말 점수 §G+1§!"',
          ' tfrkphn.7778.b_tt:0 "헌법재판소에 투표 금지를 청구합니다.\\n안정도 §G+2%§!\\n결말 점수 §Y+0§!"',
          ' tfrkphn.7778.c_tt:0 "§R북쪽 전역에 계엄을 선포하고 군을 보냅니다.§!\\n안정도 §G+5%§!\\n결말 점수 §R-3§!\\n§R임기의 끝이 달라집니다.§!"']
    for w in ws: L += [f' TFRKPHN_n2_nk_p_{w}:0 "{esc(PARA[w])}"', f' TFRKPHN_n2_nm_{w}:0 "{NM[w]}"']
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    open(R + 'localisation/korean/TFRKPHN_n2_north_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(txt)
    # 연결: 취임 때 시작값, 결말 가지 첫 중점에서 55 넘으면 위기, 결말에서 진압했으면 7782
    for w in ws:
        fp = R + f'common/national_focus/TFRKPHN_n2{w}_focus.txt'
        s = open(fp, encoding='utf-8').read()
        a = '\t\t\tadd_political_power = 100\n\t\t\tcountry_event = { id = tfrkphn.'
        assert s.count(a) == 1, w
        s = s.replace(a, '\t\t\tadd_political_power = 100\n\t\t\thidden_effect = { TFRKPHN_n2_nk_start = yes }\t# north\n\t\t\tcountry_event = { id = tfrkphn.', 1)
        a = '\t# mech: 임기 안에 지선이 없었으면 여기서'
        assert s.count(a) == 1, w
        s = s.replace(a, a + '\n\t\t\thidden_effect = { if = { limit = { check_variable = { TFRKPHN_n2_nk > 54.5 } } TFRKPHN_n2_nk_crisis = yes } }\t# north', 1)
        a = '\t\t\t\tset_temp_variable = { n2_total = TFRKPHN_n2_sc }'
        assert s.count(a) == 1, w
        s = s.replace(a, '\t\t\t\tif = { limit = { has_country_flag = TFRKPHN_n2_crush } country_event = { id = tfrkphn.7782 days = 1 } }\t# north\n\t\t\t\telse = {\n' + a, 1)
        a = '\t\t\t\telse = { country_event = { id = tfrkphn.'
        i = s.index(a); j = s.index('\n', i)
        s = s[:j] + '\n\t\t\t\t}\t# north' + s[j:]
        open(fp, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    build(); print('ok')
