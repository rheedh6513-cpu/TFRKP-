# -*- coding: utf-8 -*-
# 안철수 루트: 초기 트리 중점 설명(t02~t08)과 정책 중점(공약 기반), 사건 7579, 7580.
#  사용자 2026-12-08 19시 13분 "안부터하자" -> 중점 설명 채우기, 정책 중점 늘리기, 국민의당 공약 참고.
#  공약 자료 (2026-12-08 검색, 한국 언론):
#   - 2016 국민의당 공정성장: 중소기업 공약(1000억 벤처 1000개, 납품단가 연동제, 갑질방지, 이익공유제).
#   - 2017 대선: 재벌 지배구조 개혁, 청년 임대주택, 정치개혁(국민발안제, 결선투표제).
#   - 2022 대선: 과학기술 중심국가, 세계 5대 경제강국, 교육, 노동, 연금 개혁, 연금개혁 강조,
#     병사 월급 200만 원 비판, 전문부사관 확대, 전역 청년 사회진출지원금 1000만 원, 모병제 비판(군 구조, 군 사법 개혁).
#   - 2025 대선 10대 공약: 5대 초격차 산업, 연금개혁 등 5대 개혁, 치매 국가책임제, 아동수당, 남성 육아휴직.
# 다시 돌려도 된다 (# ahn_pol 표시 줄을 지우고 다시 쓴다). ahn_y2.py 를 다시 돌려도 이 줄들은 남는다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
V = 'TFRKPHN_ahn_'
MARK = '# ahn_pol'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

# ------------------------------------------------------------ 초기 트리 설명 (제목은 사용자가 정한 그대로)
TDESC = {
 't02': '탄핵과 패전이 휩쓸고 간 자리에서 새 정부가 출범했습니다. 국회는 갈라져 있고, 군은 지쳐 있으며, 젊은 인재들은 나라를 떠날 궁리를 합니다.\n\n대통령은 이 나라를 감염된 컴퓨터 한 대처럼 보기로 합니다. 어디가 뚫렸는지부터 찾아야 고칠 수 있습니다.\n\n§Y국정 백신 센터§!가 열립니다.',
 't03': '패전의 기억은 아직 병영에 남아 있습니다. 간부는 모자라고, 병사들은 무엇을 위해 싸워야 하는지 묻습니다.\n\n병사 월급을 올려 주겠다는 약속은 쉽습니다. 그러나 군의 구조와 군 사법을 고치지 않고서는 강한 군대가 되지 않습니다. 국군의 취약점부터 들여다봅니다.',
 't04': '성적이 좋은 학생은 의대로 가고, 공대 연구실은 비어 갑니다. 박사 학위를 받은 연구자들은 더 나은 대우를 찾아 바다를 건넙니다.\n\n과학기술로 먹고사는 나라에서 이공계가 비면 미래도 빕니다. 인재의 취약점부터 들여다봅니다.',
 't05': '탄핵을 거치며 정치에 대한 믿음은 바닥에 떨어졌습니다. 국민은 어느 쪽이 권력을 잡든 다를 것이 없다고 말합니다.\n\n대통령은 편 가르기 정치를 끝내겠다고 약속하고 당선되었습니다. 그 약속을 지키려면 정치의 취약점부터 고쳐야 합니다.',
 't06': '세계의 AI 경쟁은 몇몇 나라와 몇몇 기업의 싸움이 되었습니다. 한국이 남의 모델을 빌려 쓰는 손님으로 남을지, 스스로 모델을 세우는 나라가 될지는 지금 정해집니다.\n\n정부는 공개된 AI 기술과 연구 성과를 국가의 자산으로 모으기로 합니다.\n\n§Y초격차 5-5-5§! 계획이 열립니다.',
 't07': '청와대 한쪽의 작은 시험 서버에서 시험용 모델 하나가 돌고 있습니다. 연구진은 그 모델에 아리스라는 이름을 붙였습니다. 아직은 보고서를 요약하고 법안의 빈틈을 찾는 정도입니다.\n\n대통령은 밤늦게 그 화면을 들여다보며, 정부의 취약점을 고치는 일에 이 모델을 쓸 수 있을지 묻습니다.',
 't08': '아리스는 정부의 취약점을 사람보다 먼저 찾아냅니다. 문제가 터진 뒤에 고치는 것이 아니라 터지기 전에 막을 수 있다면 어떨까요.\n\n대통령은 국정 백신 센터를 실시간 감시 체계로 바꾸는 방안을 내놓습니다.',
}

def tdesc():
    p = 'localisation/korean/replace/zzzz_TFRKPHN_ahn_l_korean.yml'
    s = rd(p)
    for k, v in TDESC.items():
        v = v.replace('"', '\\"').replace('\n', '\\n')
        s, n = re.subn(rf'^( TFRKPHN_ahn_cheol_soo_{k}_desc:0 )".*"$', lambda m: m.group(1) + f'"{v}"', s, flags=re.M)
        assert n == 1, k
    s = s.replace('# [안내] 안철수 초기 트리 중점 이름 (사용자가 정한 이름). ahn_tree2.py가 만든다.',
                  '# [안내] 안철수 초기 트리 중점 이름 (사용자가 정한 이름). 설명은 tools/ahn_pol.py 가 채운다 (2026-12-08).')
    wr(p, s, bom=True)

# ------------------------------------------------------------ 정책 중점
sec = lambda body: f'hidden_effect = {{ if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_sec_open }} {body} TFRKPHN_ahn_sec_refresh = yes }} }}'
av = lambda d: ' '.join(f'add_to_variable = {{ {V}{k} = {n} }}' for k, n in d.items())
F = 'focus = TFRKPHN_ahn_cheol_soo_'
NAME = {'v1': '국군', 'v2': '인재', 'v3': '정치', 'net': '연합 유지도'}

# (id, x, y, 선행들, 아이콘, 바로 효과, 위험도 변화, 이름, 설명)
POL = [
 ('p0', 12, 1, [F + 'b01_01'], 'GFX_goal_generic_political_reform', 'add_political_power = 50', {'v3': -3},
  '진짜 개혁',
  '돈을 쓰겠다는 후보는 많았지만 돈을 벌어 오겠다는 후보는 드물었습니다. 대통령은 교육, 노동, 연금의 개혁을 미루지 않겠다고 약속했습니다.\n\n표가 되지 않는 개혁부터 꺼냅니다.'),
 ('p1', 10, 2, [F + 'p0'], 'GFX_goal_generic_production', 'add_offsite_building = { type = industrial_complex level = 1 }', {'v2': -2},
  '공정성장',
  '성장의 사다리를 다시 놓습니다. 중소기업이 중견기업으로, 중견기업이 대기업으로 클 수 있어야 일자리도 생기고 임금 격차도 줄어듭니다.\n\n정부는 기초와 원천 기술 연구를 맡고, 그 결과를 중소기업이 상품으로 만들게 돕습니다.'),
 ('p2', 10, 3, [F + 'p1'], 'GFX_goal_generic_scales', 'add_stability = 0.02\ncountry_event = { id = tfrkphn.7580 days = 1 }', {'v3': -3},
  '제값받기와 갑질방지',
  '원자재 값이 올라도 납품 값은 그대로이고, 하청업체의 기술은 헐값에 넘어갑니다. 정부는 납품단가 연동제와 하도급 불공정거래 근절을 꺼내 듭니다.'),
 ('p3', 10, 4, [F + 'p2'], 'GFX_goal_generic_construct_civ_factory', 'add_offsite_building = { type = industrial_complex level = 1 }\nadd_political_power = 25', {'v2': -4},
  '천억 벤처 천 개',
  '매출 천억 원이 넘는 벤처 기업 천 개를 키운다는 목표입니다. 실패한 창업자가 다시 도전할 수 있게 패자부활의 길도 엽니다.'),
 ('p4', 12, 2, [F + 'p0'], 'GFX_goal_generic_consumer_goods', 'country_event = { id = tfrkphn.7579 days = 1 }', {},
  '연금개혁',
  '지금처럼 걷고 지금처럼 주면 연금 기금은 바닥납니다. 후보 시절 토론회마다 꺼냈던 이야기를 이제 국정의 첫머리에 올립니다.'),
 ('p5', 12, 3, [F + 'p4'], 'GFX_goal_generic_national_unity', 'add_stability = 0.03', {'v3': -2},
  '치매 국가책임제',
  '치매 환자를 돌보는 일을 가족에게만 맡겨 두지 않습니다. 장애인과 노인의 돌봄을 국가가 함께 지고, 복지 사각지대는 정부가 먼저 찾아갑니다.'),
 ('p6', 12, 4, [F + 'p5'], 'GFX_goal_generic_propaganda', 'add_stability = 0.02\nadd_political_power = 25', {'v2': -3},
  '아이 키우기 좋은 나라',
  '아동수당을 늘리고 남성 육아휴직을 넓힙니다. 육아는 나라를 키우는 일의 시작입니다.'),
 ('p7', 14, 2, [F + 'p0'], 'GFX_goal_generic_army_doctrines', 'army_experience = 10', {'v1': -4},
  '전문부사관 확대',
  '모든 병사를 직업군인으로 바꾼다고 강군이 되지는 않습니다. 병 중심의 군을 간부 중심으로 바꾸고, 숙련된 전문부사관을 늘려 첨단 장비를 맡깁니다.'),
 ('p8', 14, 3, [F + 'p7'], 'GFX_goal_generic_police_action', 'add_stability = 0.02', {'v1': -4},
  '군 사법체계 개혁',
  '병영 안에서 일어난 일이 병영 안에서 덮이지 않게 합니다. 군 사법을 고치고 군 인권 보호 장치를 세웁니다.'),
 ('p9', 14, 4, [F + 'p8'], 'GFX_goal_generic_more_war_support', 'add_war_support = 0.03', {'v1': -3},
  '전역 청년 사회진출지원금',
  '병사 월급을 한꺼번에 올리는 대신, 병역을 마친 청년에게 사회에 나설 밑천을 줍니다. 복무 중 범죄를 저지른 사람은 받지 못합니다.'),
 ('p10', 12, 5, [F + 'p3', F + 'p6', F + 'p9'], 'GFX_goal_generic_trade', 'add_political_power = 100\nadd_stability = 0.03\nset_country_flag = TFRKPHN_ahn_pol_done', {'v1': -3, 'v2': -3, 'v3': -3},
  '세계 5대 경제 강국',
  '과학기술 중심 국가로 제2의 한강의 기적을 일으켜, 대한민국을 세계 5대 경제 강국으로 만든다는 목표입니다. 공정성장과 복지, 국방의 개혁이 한자리에서 만납니다.'),
 ('q1', 16, 2, [F + 'p0'], 'GFX_goal_generic_political_reform', 'add_stability = 0.02', {'v3': -3},
  '국민발안제',
  '국민이 직접 법안과 헌법 개정안을 낼 수 있게 합니다. 헌법을 만들어 내는 힘의 원천은 국민이라는 생각에서 출발합니다.'),
 ('q2', 16, 3, [F + 'q1'], 'GFX_goal_generic_political_rally', 'add_political_power = 25', {'v3': -3},
  '결선투표제',
  '과반을 얻은 후보가 없으면 상위 두 후보가 다시 겨룹니다. 사표를 줄이고, 선거 뒤의 연합을 선거 안에서 미리 만들게 합니다.'),
 ('q3', 16, 4, [F + 'q2'], 'GFX_goal_generic_handshake', 'add_political_power = 25', {'v3': -2, 'net': 5},
  '교섭단체 요건 완화',
  '의원 스무 명이라는 문턱은 거대 정당의 기득권을 지키고, 의원들의 이합집산을 부추깁니다. 국고보조금을 의원 수가 아니라 정당 득표율에 따라 나누는 방안을 추진합니다.'),
 ('q4', 18, 2, [F + 'p0'], 'GFX_goal_generic_scientific_exchange', 'add_political_power = 25', {'v2': -4},
  '대전 과학수도',
  '대덕의 연구단지와 대학, 출연연을 하나로 묶어 대전을 과학수도로 키웁니다. 수도권에 몰린 연구 인력을 대전으로 불러옵니다.'),
 ('q5', 18, 3, [F + 'q4'], 'GFX_goal_generic_political_pressure', 'add_political_power = 25', {'v2': -4},
  '과학기술부총리',
  '과학기술 정책이 부처마다 흩어져 있으면 아무도 책임지지 않습니다. 과학기술을 총괄하는 부총리 자리를 만들어 예산과 인사를 한곳에서 다룹니다.'),
 ('q6', 18, 4, [F + 'q5'], 'GFX_goal_generic_construct_civ_factory', 'add_stability = 0.01', {'v2': -3},
  '4차산업 특목고',
  '인공지능과 소프트웨어, 바이오를 가르치는 특수목적고등학교를 전국에 세웁니다. 의대 대신 연구실을 꿈꾸는 학생들을 일찍부터 길러 냅니다.'),
 ('q7', 18, 5, [F + 'q6'], 'GFX_goal_generic_secret_weapon', 'add_political_power = 25', {'v2': -4, 'v1': 2},
  '핵심 인재 병역 대체',
  '첨단 분야의 핵심 연구 인력이 군 복무로 연구를 끊지 않도록 병역 대체 복무를 넓힙니다. 형평성 논란은 피할 수 없습니다.'),
 ('q8', 2, 6, [F + 'e1'], 'GFX_goal_generic_scales', 'add_stability = -0.02', {'v2': -5, 'v3': 2},
  '교육부 폐지',
  '중앙 정부가 학교 하나하나를 손에 쥐고 흔드는 시대를 끝냅니다. 교육부를 없애고, 정권이 바뀌어도 흔들리지 않는 국가교육위원회에 장기 계획을 맡깁니다.'),
 ('q9', 10, 5, [F + 'p3'], 'GFX_goal_generic_construct_infrastructure', 'add_stability = 0.02\nadd_political_power = 25', {'v3': -2},
  '외국인 투기세',
  '외국인의 주택 투기에 세금을 매기고, 한 채만 가진 사람의 세금 부담은 덜어 줍니다. 청년과 신혼부부에게 주택을 먼저 공급합니다.'),
 ('q10', 14, 5, [F + 'p9'], 'GFX_goal_generic_production', 'add_offsite_building = { type = industrial_complex level = 1 }', {'v3': -2},
  '에너지 주권',
  '에너지를 남의 나라에 기대면 위기 때마다 흔들립니다. 원전과 재생에너지를 함께 쓰는 현실적인 에너지 계획으로 에너지 주권을 지킵니다.'),
]

def fz(id_, x, y, pre, icon, reward):
    s = f'\tfocus = {{\t{MARK}\n\t\tid = TFRKPHN_ahn_cheol_soo_{id_}\t{MARK}\n\t\ticon = {icon}\t{MARK}\n\t\tx = {x}\t{MARK}\n\t\ty = {y}\t{MARK}\n\t\tcost = 5\t{MARK}\n'
    for p in pre: s += f'\t\tprerequisite = {{ {p} }}\t{MARK}\n'
    s += f'\t\tai_will_do = {{ factor = 1 }}\t{MARK}\n\t\tcompletion_reward = {{\t{MARK}\n'
    for line in reward.strip('\n').split('\n'): s += f'\t\t\t{line}\t{MARK}\n'
    return s + f'\t\t}}\t{MARK}\n\t}}\t{MARK}\n'

def focus_patch():
    p = 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
    s = open(R + p, encoding='utf-8').read()
    s = '\n'.join(l for l in s.split('\n') if MARK not in l).rstrip()
    assert s.endswith('}')
    out = ''
    for id_, x, y, pre, icon, eff, dv, *_ in POL:
        r = eff
        if dv: r += f'\ncustom_effect_tooltip = TFRKPHN_ahn_{id_}_tt\n' + sec(av(dv))
        out += fz(id_, x, y, pre, icon, r)
    s = s[:-1].rstrip('\n') + '\n' + out + '}\n'
    open(R + p, 'w', encoding='utf-8', newline='\n').write(s)

# ------------------------------------------------------------ 사건
EV = {
 7579: ('연금의 산수',
  '국민연금 재정 추계 보고서가 대통령 책상에 올라왔다. 지금처럼 걷고 지금처럼 주면, 기금은 지금 스무 살인 사람들이 연금을 받을 나이가 되기 전에 바닥난다. 보고서 마지막 장에는 숫자 두 개만 남아 있었다. 얼마나 더 낼 것인가, 그리고 얼마나 덜 받을 것인가.\n\n후보 시절 그는 토론회마다 연금 이야기를 꺼냈다. 표가 되지 않는 이야기라고 참모들이 말렸지만 그는 멈추지 않았다. 다른 후보들은 그 질문을 피하거나, 다음 정부의 일로 넘겼다. 이제 그 숫자를 국민 앞에 내놓을 사람은 그 자신이었다.\n\n경제부총리는 국민연금만 손보아서는 안 된다고 보고했다. 공무원과 군인, 교원의 연금을 그대로 두면 젊은 세대는 개혁을 믿지 않을 것이라고 했다. 그 보고의 내용이 여의도에 퍼지는 데는 하루도 걸리지 않았다. 공무원 노조는 성명을 냈고, 야당은 노후를 깎는 정부라는 현수막을 내걸었다.\n\n관저로 돌아가는 차 안에서 대통령은 보고서를 다시 펼쳤다. 숫자는 바뀌지 않았다.',
  [('a', '연금개혁위원회에 맡긴다.', 'add_political_power = -25\nadd_stability = 0.02', {'v3': -3},
    '정치력 §R-25§!, 안정도 §G+2%§!\n§Y국정 백신 센터§!: 정치 위험도 §G-3§!'),
   ('b', '특수직역연금까지 한꺼번에 고친다.', 'add_political_power = -50\nadd_stability = -0.03\nset_country_flag = TFRKPHN_ahn_pension_all', {'v2': -5, 'v3': 4},
    '정치력 §R-50§!, 안정도 §R-3%§!\n§Y국정 백신 센터§!: 인재 위험도 §G-5§!, 정치 위험도 §R+4§!')]),
 7580: ('납품단가',
  '창원의 한 부품 공장 사장이 청와대 간담회 자리에서 종이 한 장을 내밀었다. 지난 삼 년 동안 오른 원자재 값을 적은 표였다. 옆 칸에는 같은 기간 원청이 올려 준 납품 값이 적혀 있었다. 옆 칸의 숫자는 삼 년 내내 같았다.\n\n그는 공장을 닫을 생각이라고 했다. 물건을 만들수록 손해가 나는데, 원청에 값을 올려 달라고 하면 다음 계약이 없을 것이라고 했다. 자리에 있던 다른 사장들은 고개를 끄덕이기만 했다. 누구도 원청의 이름을 입에 올리지 않았다.\n\n정부가 꺼낸 답은 납품단가 연동제였다. 원자재 값이 일정 이상 오르면 납품 값도 따라 오르도록 계약서에 적게 하는 것이다. 대기업 단체는 곧바로 반대 의견서를 냈다. 시장에서 정할 값을 정부가 정하려 한다는 것이었다.\n\n대통령은 간담회가 끝난 뒤에도 그 종이를 접어 주머니에 넣어 두었다. 작은 회사를 꾸리던 시절, 그도 같은 표를 만들어 본 적이 있었다.',
  [('a', '법으로 정한다.', 'add_political_power = -25\nadd_stability = -0.01\nadd_offsite_building = { type = industrial_complex level = 1 }', {'v3': -3},
    '정치력 §R-25§!, 안정도 §R-1%§!, 민간 공장 §G+1§!\n§Y국정 백신 센터§!: 정치 위험도 §G-3§!'),
   ('b', '상생 협약으로 권한다.', 'add_political_power = 25', {'v3': 2},
    '정치력 §G+25§!\n§Y국정 백신 센터§!: 정치 위험도 §R+2§!')]),
}

def events():
    E = ['# [안내] 안철수 루트 정책 사건 (7579, 7580). tools/ahn_pol.py 가 만든다.', 'add_namespace = tfrkphn']
    for eid, (t, d, opts) in EV.items():
        s = f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = GFX_TFRKPHN_ph_7030\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, dv, tt in opts:
            s += f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n'
            for line in eff.split('\n'): s += f'\t\t{line}\n'
            s += f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n'
            if dv: s += f'\t\t{sec(av(dv))}\n'
            s += '\t}\n'
        E.append(s + '}')
    wr('events/TFRKPHN_ahn_pol_events.txt', '\n'.join(E) + '\n')

def loc():
    L = {}
    for id_, x, y, pre, icon, eff, dv, nm, ds in POL:
        L[f'TFRKPHN_ahn_cheol_soo_{id_}'] = nm
        L[f'TFRKPHN_ahn_cheol_soo_{id_}_desc'] = ds
        if dv:
            L[f'TFRKPHN_ahn_{id_}_tt'] = '§Y국정 백신 센터§!: ' + ', '.join(
                (f'{NAME[k]} §G+{n}§!' if k == 'net' else f'{NAME[k]} 위험도 ' + (f'§G{n}§!' if n < 0 else f'§R+{n}§!')) for k, n in dv.items())
    for eid, (t, d, opts) in EV.items():
        L[f'tfrkphn.{eid}.t'] = t; L[f'tfrkphn.{eid}.d'] = d
        for k, nm, eff, dv, tt in opts:
            L[f'tfrkphn.{eid}.{k}'] = nm; L[f'tfrkphn.{eid}.{k}_tt'] = tt
    out = ['l_korean:', ' # [안내] 안철수 루트 정책 중점과 사건. tools/ahn_pol.py 가 만든다.']
    for k, v in L.items(): out.append(f' {k}:0 "{v.replace(chr(34), chr(92) + chr(34)).replace(chr(10), chr(92) + "n")}"')
    wr('localisation/korean/TFRKPHN_ahn_pol_l_korean.yml', '\n'.join(out) + '\n', bom=True)

# 중점 기간 (사용자 2026-12-08 19시 28분 "중점수를 늘려 일수는 35일로"): 모두 cost 5 (35일).
#  한 판에 찍는 중점 37개 x 35일 = 1295일, 약 3년 반. q1~q10 이 늘린 중점.
COST_DEFAULT = 5
COST5 = set()
def cost_pass():
    p = 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
    lines = open(R + p, encoding='utf-8').read().split('\n'); cur = None; n = 0
    for i, l in enumerate(lines):
        m = re.search(r'id = TFRKPHN_ahn_cheol_soo_(\w+)', l)
        if m: cur = m.group(1)
        m = re.match(r'(\s*cost = )[\d.]+(.*)$', l)
        if m and cur:
            lines[i] = m.group(1) + str(5 if cur in COST5 else COST_DEFAULT) + m.group(2); n += 1; cur = None
    open(R + p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    return n

# 총선으로 모으기 (사용자 2026-12-08 19시 30분 "저 중점이 모두 하나의 2028총선으로 이어지게"):
#  갈래마다 끝 중점을 모두 마쳐야 f1 「2028 총선」이 열린다 (선행 조건 블록 하나에 하나씩 = 모두 필요).
#  연합/통합 계통 끝(c4, u4)만 둘 중 하나. f1, f2 를 가운데 아래로 옮긴다.
F1_PRE = ['c4 ' + F + 'u4', 'q8 ' + F + 'q9 ' + F + 'q10', 'e2', 'p10', 'q3', 'q7']  # 2026-12-09 "좀만 여유줘": q8, q9, q10 은 셋 가운데 하나만
F1_POS, F2_POS = (9, 7), (9, 8)
def converge():
    p = 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
    lines = open(R + p, encoding='utf-8').read().split('\n'); out = []; cur = None
    for l in lines:
        m = re.search(r'id = TFRKPHN_ahn_cheol_soo_(\w+)', l)
        if m: cur = m.group(1)
        if cur in ('f1', 'f2'):
            pos = F1_POS if cur == 'f1' else F2_POS
            m = re.match(r'(\s*)([xy]) = \d+(.*)$', l)
            if m: l = f'{m.group(1)}{m.group(2)} = {pos[0] if m.group(2) == "x" else pos[1]}{m.group(3)}'
            if cur == 'f1' and re.match(r'\s*prerequisite = ', l):
                continue
            if cur == 'f1' and re.match(r'\s*cost = ', l):
                out.append(l)
                for q in F1_PRE: out.append(f'\t\tprerequisite = {{ {F}{q} }}\t{MARK}')
                continue
        out.append(l)
        if l.startswith('\t}'): cur = None
    open(R + p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))

if __name__ == '__main__':
    tdesc(); focus_patch(); events(); loc(); print('ok', cost_pass()); converge()
