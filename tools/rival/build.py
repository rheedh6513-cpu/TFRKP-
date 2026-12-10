# -*- coding: utf-8 -*-
# [안내] 맞상대 줄기 (사용자 2026-12-10 19시 27분 "일단 맞상대가 좋을듯 / 이건 실존인물 해도돼", 고른 것: 이인제·오세훈 = 이재명, 삼김도 같이)
#  - 대결 저울 TFRKPHN_riv (0~100, 50에서 시작, 높을수록 정부가 여론을 쥠).
#  - 이인제 정부 7784~7788, 오세훈 정부 7789~7792 (맞상대: 더불어민주당 대표 이재명. hong_opp 7671~7674 에 이어짐)
#  - 삼김 정부 7793~7796 (맞상대: 황교안. 탄핵 갈래에서는 이재명이 7545 뒤 빠지고 민주당이 해산되었으므로)
#  - 저울이 결과를 가른다: 2028 총선 의석 (hong_le26 의 TFRKPHN_hg_ge_calc, ±10석), 삼김 다음 대선 점수 (nx_events 의 TFRKPHN_nx_sc, ±1), 마지막 사건의 안정도와 정치력.
#  - 실존 인물은 실제 발언과 행적(2021.5 안심소득·기본소득 논쟁, 2021.8 기본주택, 억강부약, 2023 횡재세 법안, 2025 황교안의 부정선거 주장)을 바탕으로 정치적으로만 맞선다. 지어낸 범죄는 넣지 않는다.
#  - 그림은 임시로 기존 사진을 빌려 쓴다 (PIC).
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 맞상대 줄기. tools/rival/build.py 가 만든다.\n'
WIN = 'OR = { has_country_flag = KOR_lee_taiwan_war_victory has_country_flag = KOR_lee_taiwan_war_victory_supported }'
LEE = f'has_country_flag = TFRKPHN_successor_lee_in_je NOT = {{ has_country_flag = TFRKPHN_hmp_pres }} NOT = {{ has_country_flag = TFRKPHN_lij_dead }} NOT = {{ has_country_flag = TFRKPHN_lij_bad_end }} {WIN}'
OH = f'has_country_flag = TFRKPHN_successor_oh_se_hoon {WIN}'
SK = 'has_country_flag = TFRKPHN_woo_ended'

def riv(n):
    return f'add_to_variable = {{ TFRKPHN_riv = {n} }} clamp_variable = {{ var = TFRKPHN_riv min = 0 max = 100 }}'
def rtt(n):
    c = 'G' if n > 0 else 'R'
    return f'대결 저울 §{c}{n:+d}§!'

EV = {}
# ---------------- 이인제 정부 ----------------
EV[7784] = ('억강부약', 'GFX_TFRKPHN_hp_7672',
'새 정부의 첫 교섭단체 대표 연설은 야당 차례로 시작했다. 더불어민주당 대표 이재명은 연단에 올라 지난 정부의 승전을 축하한다는 말로 짧게 운을 뗀 뒤 곧바로 숫자로 넘어갔다. 전쟁 국채의 한 해 이자, 전시 특수로 늘어난 대기업 영업이익, 같은 기간에 문을 닫은 자영업자 수였다.\n\n'
'「센 쪽은 누르고 약한 쪽은 붙들어야 합니다. 억강부약입니다. 재벌 개혁은 이번 정부가 처음 꺼낸 말이 아닙니다. 민주당이 먼저 했고, 민주당이 끝까지 할 겁니다.」\n\n'
'대통령 이인제는 집무실에서 중계를 보았다. 그는 노동부 장관 시절 울산 분규 현장에 직접 내려갔던 사람이고, 재벌 개혁을 정부의 첫째 과제로 올려 둔 참이었다. 성남시장과 경기지사를 지낸 야당 대표가 그 과제를 자기 것이라고 선언한 셈이었다.\n\n'
'연설이 끝나자 정무수석이 안 두 개를 들고 들어왔다. 민주당이 낸 재벌 개혁 법안 세 건을 정부안과 묶어 함께 발의하는 안과, 정부안만 따로 밀어붙이는 안이었다. 함께 가면 법안은 빨리 통과되지만 공은 반으로 나뉜다. 따로 가면 공은 온전히 정부 몫이지만 국회에서 몇 달을 더 싸워야 한다.\n\n'
'「먼저 했다는 말은 틀린 말이 아니에요. 그런데 마무리는 정부가 합니다.」 이인제는 정무수석에게 오늘 안에 어느 쪽으로 갈지 정하자고 했다.',
 [('a', '법안을 함께 발의한다', 'add_stability = 0.03 add_political_power = -25', riv(-2), rtt(-2) + ' (야당도 공을 나눠 가짐)\\n재벌 개혁 법안이 빨리 통과됩니다'),
  ('b', '정부안으로 밀어붙인다', 'add_political_power = -75 add_stability = -0.01', riv(4), rtt(4) + ' (개혁의 얼굴은 정부)')])

EV[7785] = ('초과이윤세', 'GFX_TFRKPHN_hp_7674',
'민주당은 정기국회 첫 주에 전쟁 특수 초과이윤세 법안을 냈다. 전쟁 기간에 평년보다 크게 늘어난 이익을 낸 정유, 조선, 방산 기업에 한시적으로 세금을 더 물려 전쟁 국채를 갚자는 법안이었다. 민주당은 전쟁 전에도 정유사 횡재세 법안을 낸 적이 있었고, 이재명 대표는 그때의 법안 번호까지 기자회견에서 다시 읽었다.\n\n'
'「이긴 전쟁의 빚을 월급쟁이 세금으로 갚으면 그건 이긴 게 아닙니다. 번 사람이 먼저 내야죠.」\n\n'
'재계는 곧바로 반발했다. 전경련과 상공회의소는 공동 성명을 내고 소급 과세라고 주장했다. 여당 안에서도 영남 의원들은 공장 지역의 표를 걱정했고, 수도권 초선들은 법안을 막으면 총선에서 재벌 편으로 몰린다고 걱정했다. 기획재정부는 세율을 절반으로 낮추고 기간을 두 해로 줄이면 받아들일 수 있다는 검토 의견을 올렸다.\n\n'
'이인제가 국무회의에서 물었다. 「이재명 대표 안을 고쳐서 받으면, 이건 누구 법입니까.」 아무도 대답하지 않았다. 경제부총리는 세수 추계표를 다시 넘겼고, 정무수석은 이 법이 통과되면 민주당이 총선 내내 자기 법이라고 말할 것이라고 보고했다.\n\n'
'표결은 다음 달 본회의로 잡혔다. 정부가 수정안을 내지 않으면 법안은 민주당 원안대로 표결에 부쳐진다.',
 [('a', '세율을 낮춘 수정안으로 받는다', 'add_stability = 0.02 add_political_power = 25', riv(-2), rtt(-2) + '\\n전쟁 국채 상환에 숨통이 트입니다'),
  ('b', '법안을 막는다', 'add_stability = -0.02 add_political_power = 50', riv(3), rtt(3) + ' (재계와 영남은 정부 편, 수도권은 흔들림)')])

EV[7786] = ('물러나지 않는 대표', 'GFX_TFRKPHN_hp_7671',
'총선은 여당의 큰 승리로 끝났다. 개표 다음 날 아침 민주당 최고위원회 회의장에는 기자들이 평소의 세 배쯤 몰렸다. 대표가 사퇴를 발표할 것이라는 말이 전날 밤부터 돌았기 때문이다.\n\n'
'이재명은 사퇴하지 않았다. 그는 지역구에서 이긴 후보들의 이름을 하나씩 부른 뒤 패배의 책임은 자기에게 있다고 말했다. 그리고 바로 다음 문장을 이었다.\n\n'
'「지금 물러나면 남는 건 거대 여당 하나입니다. 져도 맞서는 사람이 있어야 그게 민주주의입니다. 다음 지방선거까지 제가 책임지고 맞서겠습니다.」\n\n'
'회의장 뒤쪽에서 정청래 최고위원이 손을 들었다. 그는 대표가 패배의 책임을 말로만 져서는 안 된다는 말을 그동안 아꼈다가, 이날 처음 공개 회의에서 했다. 당원 게시판은 두 사람 지지자들로 하루 종일 갈라졌다.\n\n'
'청와대 정무수석실은 이 장면을 두 갈래로 읽었다. 야당이 흔들리는 지금 정부 법안을 한꺼번에 처리하자는 쪽과, 대통령이 먼저 야당 대표에게 국정 협의체를 제안해 패자를 상대로 세워 주자는 쪽이었다. 이인제는 지난 총선 결과표 위에 민주당 의석수를 적어 보았다. 과반의 절반에도 못 미치는 숫자였다.',
 [('a', '이재명 대표에게 국정 협의체를 제안한다', 'add_stability = 0.03 add_political_power = -50', riv(-1), rtt(-1) + '\\n야당이 흩어지지 않고 상대로 남습니다'),
  ('b', '야당이 흔들릴 때 법안을 처리한다', 'add_political_power = 75 add_stability = -0.02', riv(4), rtt(4) + '\\n민주당 안 갈등이 커집니다')])

EV[7787] = ('두 번째 지방선거', 'GFX_TFRKPHN_hp_7673',
'2030년 지방선거를 한 달 앞두고 방송 3사가 여야 대표 토론을 열었다. 여당 대표가 정부의 통일 준비와 재벌 개혁 성과를 차례로 읊는 동안, 이재명은 메모 한 장만 들고 있었다. 첫 질문을 받자 그는 메모를 내려놓았다.\n\n'
'「대통령님 임기 절반 동안 전쟁 빚은 줄었습니다. 그런데 그 빚을 갚은 돈이 어디서 나왔는지 국민들은 압니다. 지방에서 나왔습니다. 지방 교부금이 세 해째 깎였습니다.」\n\n'
'토론 다음 날 여론조사에서 광역단체장 접전 지역이 일곱 곳으로 늘었다. 민주당은 충청과 강원, 경남 서부에 대표 일정을 몰아넣었다. 대표가 직접 시장 바닥을 걸으며 교부금 삭감 고지서를 들어 보이는 사진이 매일 아침 신문에 실렸다.\n\n'
'청와대는 대통령이 선거에 직접 나서지 않는다는 원칙을 지켜 왔다. 그러나 여당 선대위원장은 대통령이 충청을 한 번만 찾아 주면 두 곳은 건진다고 했다. 이인제의 고향 논산이 있는 곳이었다. 선관위는 대통령의 지역 방문이 선거 중립 논란을 부를 수 있다는 의견을 이미 냈다.\n\n'
'정무수석은 일정표 두 장을 만들었다. 한 장에는 충청 방문이, 다른 한 장에는 지방 교부금 회복 예산 발표가 들어 있었다.',
 [('a', '지방 교부금을 되살리는 예산을 발표한다', 'add_political_power = -50', riv(3), rtt(3) + ' (이재명의 공격 지점을 막음)'),
  ('b', '충청을 찾는다', 'add_stability = -0.02', riv(1) + ' if = { limit = { has_stability > 0.5 } ' + riv(3) + ' } else = { ' + riv(-4) + ' }', '안정도 50% 넘으면 ' + rtt(4) + ', 아니면 ' + rtt(-3) + ' (중립 논란)')])

EV[7788] = ('다음 이름', 'GFX_TFRKPHN_hp_7672',
'임기 마지막 정기국회 시정연설 날, 이인제는 연단에서 내려와 야당 의석 쪽으로 걸어갔다. 맨 앞줄의 이재명 대표가 자리에서 일어났다. 두 사람이 악수하는 동안 본회의장의 사진기자들이 한꺼번에 셔터를 눌렀다. 이재명은 그 주 초 다음 대선 출마를 공식 선언한 참이었다.\n\n'
'「대표님, 다음에 이 자리에 서시면 그때는 제가 박수 쳐 드리지요.」\n'
'「대통령님, 그때도 지금처럼 숫자는 따지겠습니다.」\n\n'
'다섯 해 동안 두 사람은 같은 법안을 두고 서로 자기 것이라고 다퉜고, 총선과 지방선거에서 한 번씩 이기고 졌다. 언론은 이 다섯 해를 거대 여당과 끈질긴 야당의 시절이라고 불렀다. 정부가 재벌 개혁과 전쟁 빚을 마무리했다는 평가와, 그 숙제의 목록을 처음 적은 쪽은 야당이었다는 평가가 신문마다 엇갈렸다.\n\n'
'청와대 여론 담당 비서관은 연설 다음 날 아침 마지막 국정 지지도 보고서를 올렸다. 보고서 첫 장에는 대결 저울의 마지막 값과, 그 값으로 본 여당 후보의 출발선이 적혀 있었다.',
 [('a', '다섯 해를 정리한다', 'if = { limit = { check_variable = { TFRKPHN_riv > 59.5 } } add_stability = 0.05 add_political_power = 100 set_country_flag = TFRKPHN_riv_won } else_if = { limit = { check_variable = { TFRKPHN_riv < 40.5 } } add_stability = -0.05 set_country_flag = TFRKPHN_riv_lost }', '', '대결 저울 60 이상: 안정도 §G+5%§!, 정치력 §G+100§!\\n40 이하: 안정도 §R-5%§!')])

# ---------------- 오세훈 정부 ----------------
EV[7789] = ('차별급식 시즌2', 'GFX_TFRKPHN_hp_7671',
'정부가 안심소득을 전국으로 넓히는 계획을 발표한 날 오후, 이재명 민주당 대표가 페이스북에 글을 올렸다. 제목은 차별급식 시즌2였다. 그는 2021년 5월 경기지사 시절 서울시장 오세훈의 안심소득 실험을 두고 같은 이름을 붙인 적이 있었다. 그때 오세훈은 기본소득을 선심성 현금 살포의 포장지라고 맞받았고, 두 사람은 사흘 동안 글을 주고받았다.\n\n'
'「세금 내는 사람과 받는 사람을 갈라서 낙인을 찍는 제도입니다. 전국으로 넓히면 재원이 얼마나 드는지부터 밝히십시오.」\n\n'
'다음 날 아침 수석비서관 회의에서 오세훈은 그 글을 출력해 왔다. 그는 서울 시범사업에서 일하는 가구가 오히려 늘었다는 숫자를 여러 번 말한 사람이었다. 정무수석은 숫자로 짧게 답하자고 했고, 홍보수석은 이참에 공개 토론을 제안하자고 했다. 대통령과 야당 대표가 생방송으로 맞붙으면 시청률은 보장되지만, 지는 쪽은 다섯 해 동안 그 장면을 안고 가야 한다.\n\n'
'「다섯 해 전에 페이스북으로 하던 걸 이번엔 얼굴 보고 하자는 거죠.」 오세훈은 출력한 글을 덮지 않은 채 수석들의 얼굴을 차례로 보았다.',
 [('a', '생방송 토론을 제안한다', 'add_political_power = -25', 'if = { limit = { has_stability > 0.5 } ' + riv(6) + ' } else = { ' + riv(-4) + ' }', '안정도 50% 넘으면 ' + rtt(6) + ', 아니면 ' + rtt(-4)),
  ('b', '시범사업 숫자로 답한다', 'add_political_power = -10', riv(2), rtt(2))])

EV[7790] = ('기본주택', 'GFX_TFRKPHN_hp_7674',
'정부의 스피드 주택공급 법안이 국토교통위원회에 올라오자 민주당은 대안 법안을 함께 냈다. 이재명 대표가 2021년 8월 대선 경선 때 내놓았던 기본주택을 다듬은 안이었다. 누구나 소득과 상관없이 건설 원가 수준의 임대료로 30년 넘게 살 수 있는 공공주택을 해마다 20만 호씩 짓자는 내용이었다.\n\n'
'「빨리 짓는 것도 중요합니다. 그런데 누구를 위해 짓느냐가 먼저입니다. 재건축 조합 좋은 일만 시키지 말고, 집 없는 사람이 평생 쫓겨나지 않는 집을 지읍시다.」\n\n'
'두 법안은 같은 날 같은 위원회에 올라왔다. 여당은 서울시장 시절 오세훈이 시작한 장기전세 시프트가 이미 같은 일을 했다고 주장했고, 민주당은 시프트는 물량이 작았다고 맞섰다. 건설업계는 정부안을 반겼고, 세입자 단체는 민주당안 지지 서명을 국회에 냈다.\n\n'
'국토교통부 장관은 두 안을 섞는 절충안을 올렸다. 정부의 인허가 단축은 그대로 두고, 새로 짓는 공공택지 물량의 일부를 장기 공공임대로 돌리자는 안이었다. 오세훈은 절충안을 읽고 물었다. 「이걸 받으면, 신문은 누구 집이라고 쓰겠습니까.」',
 [('a', '절충안을 낸다', 'add_stability = 0.02', riv(-1), rtt(-1) + '\\n공급 속도와 임대 물량을 함께 얻습니다'),
  ('b', '정부안으로 표결한다', 'add_political_power = 25', riv(3), rtt(3) + ' (세입자 단체 반발)')])

EV[7791] = ('서울의 표', 'GFX_TFRKPHN_hp_7673',
'2030년 지방선거를 한 달 앞두고 서울시장 선거가 전국 선거의 중심이 됐다. 여당 후보는 오세훈 정부의 서울 정책을 이어받겠다고 했고, 민주당 후보는 이재명 대표가 직접 고른 사람이었다. 이재명은 서울 스물다섯 개 구를 모두 도는 일정을 짰다.\n\n'
'첫 유세에서 이재명은 오세훈이 2011년 무상급식 주민투표에 시장직을 걸었다가 물러난 일을 꺼냈다.\n\n'
'「그때도 아이들 밥을 골라서 주자고 했습니다. 지금은 국민 소득을 골라서 주자고 합니다. 서울 시민께서 한 번 더 판단해 주십시오.」\n\n'
'청와대는 이 말이 서울의 중도층을 흔든다는 여론조사를 받았다. 정무수석은 두 가지를 제안했다. 대통령이 주민투표 때 일을 직접 언급하고 그때의 판단을 사과하는 방법과, 지금 정부의 안심소득 성적표를 발표해 숫자로 맞서는 방법이었다. 사과하면 서울 중도층은 돌아오겠지만 보수 지지층은 실망할 수 있었다. 성적표를 내면 지지층은 단단해지지만 무상급식 이야기는 선거 끝까지 따라다닐 것이었다.\n\n'
'오세훈은 2011년 8월 26일 사퇴 회견 때의 원고를 떠올렸다. 그는 그때 책임을 지겠다고 했고, 실제로 물러났다.',
 [('a', '그때의 판단을 사과한다', 'add_political_power = -50', riv(4), rtt(4) + ' (서울 중도층)\\n보수 지지층의 실망'),
  ('b', '안심소득 성적표를 발표한다', 'add_political_power = -25', riv(1), rtt(1))])

EV[7792] = ('다음 이름', 'GFX_TFRKPHN_hp_7672',
'임기 마지막 해 가을, 이재명은 다음 대선 출마를 선언하면서 오세훈 정부 다섯 해의 성적표를 직접 매겼다. 주택은 많이 지었지만 비쌌고, 복지는 골라서 주었으며, 서울은 커졌지만 지방은 작아졌다는 내용이었다. 그는 회견 끝에 한마디를 덧붙였다.\n\n'
'「오세훈 대통령은 좋은 맞수였습니다. 그래서 더 이겨 보고 싶었습니다.」\n\n'
'다음 날 아침 출근길 기자들이 오세훈에게 그 말에 답해 달라고 했다. 오세훈은 걸음을 멈추고 짧게 말했다.\n\n'
'「경기지사 시절부터 십 년 넘게 맞서 온 분입니다. 기본소득이 맞는지 안심소득이 맞는지는 이제 다음 정부에서 숫자로 판가름 나겠지요.」\n\n'
'두 사람은 2021년 5월 페이스북에서 사흘 동안 소득 논쟁을 벌인 뒤로 한 번도 같은 정책에 찬성한 적이 없었다. 다섯 해 동안 국회에서 기본주택과 스피드 공급이, 안심소득과 기본소득이 맞붙었다. 청와대 여론 담당 비서관은 마지막 국정 지지도 보고서 첫 장에 대결 저울의 마지막 값을 적었다.',
 [('a', '다섯 해를 정리한다', 'if = { limit = { check_variable = { TFRKPHN_riv > 59.5 } } add_stability = 0.05 add_political_power = 100 set_country_flag = TFRKPHN_riv_won } else_if = { limit = { check_variable = { TFRKPHN_riv < 40.5 } } add_stability = -0.05 set_country_flag = TFRKPHN_riv_lost }', '', '대결 저울 60 이상: 안정도 §G+5%§!, 정치력 §G+100§!\\n40 이하: 안정도 §R-5%§!')])

# ---------------- 삼김 정부 ----------------
EV[7793] = ('선거가 아니라 사기', 'GFX_TFRKPHN_hp_7679',
'세 김씨가 정부를 꾸린 지 두 달째 되는 토요일, 광화문 세종대왕 동상 앞에서 첫 집회가 열렸다. 무대 위에는 황교안 전 국무총리가 섰다. 그는 박근혜 정부의 마지막 총리였고, 조원진 정부에서는 법무부 장관을 지냈다. 조원진이 파면된 뒤 치러진 대선에서 그는 후계자를 자처하며 출마했다가 우원식에게 크게 졌다.\n\n'
'그는 사전투표 용지 사진을 크게 띄운 화면 앞에서 말했다.\n\n'
'「지난 대선은 선거가 아니라 사기였습니다. 사전투표와 전산 개표가 있는 한 이 나라의 선거는 믿을 수 없습니다. 지금 정부는 사기로 세운 국회가 만든 정부입니다.」\n\n'
'집회에는 조원진 정부 시절의 애국단 깃발이 다시 나왔다. 참가자는 주최 측 추산 십만, 경찰 추산 이만이었다. 선관위는 다음 날 그의 주장이 사실이 아니라는 해명 자료를 냈지만, 자료를 읽은 사람보다 집회 영상을 본 사람이 훨씬 많았다.\n\n'
'세 김씨는 그날 저녁 총리 공관에서 만났다. 김무성은 무대에 오른 사람들 가운데 옛 동료가 여럿이라며 대응을 서두르자고 했다. 김부겸은 대응할수록 판이 커진다고 했다. 김동연은 선관위가 개표 과정을 처음부터 끝까지 공개 검증받게 하자는 안을 냈다.',
 [('a', '공개 검증을 연다', 'add_political_power = -50', riv(3), rtt(3) + '\\n선관위 신뢰가 오릅니다'),
  ('b', '무대에 올리지 않는다', 'add_political_power = 25', riv(-3), rtt(-3) + ' (광장이 커집니다)')])

EV[7794] = ('수개표', 'GFX_TFRKPHN_hp_7775',
'황교안 쪽은 광장 대신 국회로 방향을 틀었다. 사전투표를 없애고 모든 표를 손으로 세자는 국민 청원이 오십만 명을 넘기자, 헌정회복연대 안의 강경파 의원 열한 명이 같은 내용의 법안을 냈다. 법안 이름에는 공정선거라는 말이 들어갔다.\n\n'
'황교안은 국회 정론관 회견에서 말했다.\n\n'
'「반대하는 사람은 무엇이 두려운지 국민 앞에 설명해야 합니다. 떳떳한 선거라면 손으로 세지 못할 이유가 없습니다.」\n\n'
'법안은 연정 안을 갈랐다. 헌정회복연대 지도부는 법안을 막으면 강경 지지층이 떠난다고 걱정했고, 신민당 의원들은 법안을 받으면 부정선거론을 국회가 인정하는 셈이라고 맞섰다. 선관위는 전국을 손으로 세면 개표가 사흘 넘게 걸리고, 그동안 결과를 둘러싼 소문이 더 커질 것이라는 의견서를 냈다.\n\n'
'세 김씨 정부의 정무 라인은 절충안 하나를 만들었다. 사전투표는 그대로 두고, 개표소마다 여야와 시민 참관인이 표를 함께 세어 보는 표본 수작업 검증을 법에 넣는 안이었다. 받으면 강경파 일부가 돌아오지만, 황교안은 절반의 승리라고 선전할 것이었다.',
 [('a', '표본 수작업 검증을 법에 넣는다', 'add_stability = 0.02', riv(2), rtt(2) + '\\n연정이 갈라지지 않습니다'),
  ('b', '표결로 법안을 부결시킨다', 'add_political_power = 50 add_stability = -0.02', riv(-2), rtt(-2) + ' (강경파 이탈 걱정)')])

EV[7795] = ('불복', 'GFX_TFRKPHN_hp_7673',
'2030년 지방선거 개표가 끝난 밤, 황교안은 유튜브 생방송을 켰다. 그는 접전 끝에 여당 후보가 이긴 광역단체 세 곳의 사전투표 득표율 표를 띄웠다. 당일 투표와 사전투표의 득표율 차이가 다른 지역보다 크다는 것이 그의 근거였다.\n\n'
'「또 똑같은 일이 벌어졌습니다. 이번에는 국민이 직접 지키겠습니다. 이 세 곳의 결과를 저희는 인정하지 않습니다.」\n\n'
'다음 날 세 곳의 선관위 앞에 지지자들이 모였다. 선관위는 증거보전 신청이 들어오면 법원 절차에 따라 재검표를 하겠다고 밝혔다. 낙선한 후보 가운데 한 사람은 황교안의 방송에 출연해 재검표 소송을 내겠다고 했고, 다른 두 사람은 결과를 받아들인다고 했다.\n\n'
'세 김씨 정부에는 두 가지 길이 있었다. 법원의 재검표를 빨리 끝내도록 선관위 인력을 지원하고 그 과정을 생중계하는 길과, 선관위와 법원에 맡겨 두고 정부는 말을 아끼는 길이었다. 생중계는 소문을 빨리 잠재울 수 있지만, 재검표 결과가 한 표라도 달라지면 그 장면이 황교안의 증거가 될 수 있었다.',
 [('a', '재검표를 생중계한다', 'add_political_power = -50', 'if = { limit = { has_stability > 0.45 } ' + riv(5) + ' } else = { ' + riv(-3) + ' }', '안정도 45% 넘으면 ' + rtt(5) + ', 아니면 ' + rtt(-3)),
  ('b', '법원에 맡긴다', '', riv(-1), rtt(-1))])

EV[7796] = ('마지막 광장', 'GFX_TFRKPHN_hp_7679',
'다음 대선을 반년 앞두고 황교안은 출마를 선언했다. 출마 회견은 광화문 무대에서 열렸다. 그는 당선되면 선관위를 해체하고 새 선거 관리 기구를 만들겠다고 약속했다. 참가자 수는 첫 집회 때의 절반쯤이었다. 세 해 동안 공개 검증과 재검표가 이어지면서 그의 주장을 믿는 사람은 줄었지만, 남은 사람들은 더 단단해졌다.\n\n'
'「저는 지지 않았습니다. 국민의 표를 도둑맞았을 뿐입니다.」\n\n'
'세 김씨는 대선을 앞두고 마지막으로 함께 기자회견을 열었다. 김부겸은 선거를 믿지 않는 사람들도 투표소에 나와 달라고 했고, 김동연은 개표 전 과정을 처음부터 끝까지 공개하겠다고 했다. 김무성은 옛 동료의 이름을 부르지 않고, 광장에서 떠난 사람들이 돌아올 자리를 당이 만들겠다고 했다.\n\n'
'정부 여론 담당은 마지막 보고서에 대결 저울의 값을 적었다. 그 값은 광장이 세 해 동안 얼마나 커졌는지, 또는 줄었는지를 보여 주었고, 다음 대선에서 세 김씨가 내세울 후보의 출발선이 되었다.',
 [('a', '세 해를 정리한다', 'if = { limit = { check_variable = { TFRKPHN_riv > 59.5 } } add_stability = 0.05 add_political_power = 100 set_country_flag = TFRKPHN_riv_won } else_if = { limit = { check_variable = { TFRKPHN_riv < 40.5 } } add_stability = -0.05 set_country_flag = TFRKPHN_riv_lost }', '', '대결 저울 60 이상: 안정도 §G+5%§!, 정치력 §G+100§!, 다음 대선 점수 §G+1§!\\n40 이하: 안정도 §R-5%§!, 다음 대선 점수 §R-1§!')])

ON = f'''on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			# 이인제 정부
			if = {{ limit = {{ {LEE} NOT = {{ has_country_flag = TFRKPHN_rv_l0 }} }}
				set_country_flag = TFRKPHN_rv_l0
				if = {{ limit = {{ NOT = {{ has_variable = TFRKPHN_riv }} }} set_variable = {{ TFRKPHN_riv = 50 }} }}
				country_event = {{ id = tfrkphn.7784 days = 60 }}
				country_event = {{ id = tfrkphn.7785 days = 300 }}
			}}
			if = {{ limit = {{ {LEE} has_country_flag = TFRKPHN_lge28_done NOT = {{ has_country_flag = TFRKPHN_rv_l3 }} }}
				set_country_flag = TFRKPHN_rv_l3 country_event = {{ id = tfrkphn.7786 days = 3 }}
			}}
			if = {{ limit = {{ {LEE} date > 2030.4.30 date < 2030.6.1 NOT = {{ has_country_flag = TFRKPHN_rv_l4 }} }}
				set_country_flag = TFRKPHN_rv_l4 country_event = {{ id = tfrkphn.7787 }}
			}}
			if = {{ limit = {{ {LEE} date > 2031.9.30 NOT = {{ has_country_flag = TFRKPHN_rv_l5 }} }}
				set_country_flag = TFRKPHN_rv_l5 country_event = {{ id = tfrkphn.7788 }}
			}}
			# 오세훈 정부
			if = {{ limit = {{ {OH} NOT = {{ has_country_flag = TFRKPHN_rv_o0 }} }}
				set_country_flag = TFRKPHN_rv_o0
				if = {{ limit = {{ NOT = {{ has_variable = TFRKPHN_riv }} }} set_variable = {{ TFRKPHN_riv = 50 }} }}
				country_event = {{ id = tfrkphn.7789 days = 45 }}
				country_event = {{ id = tfrkphn.7790 days = 260 }}
			}}
			if = {{ limit = {{ {OH} date > 2030.4.30 date < 2030.6.1 NOT = {{ has_country_flag = TFRKPHN_rv_o3 }} }}
				set_country_flag = TFRKPHN_rv_o3 country_event = {{ id = tfrkphn.7791 }}
			}}
			if = {{ limit = {{ {OH} date > 2031.9.30 NOT = {{ has_country_flag = TFRKPHN_rv_o4 }} }}
				set_country_flag = TFRKPHN_rv_o4 country_event = {{ id = tfrkphn.7792 }}
			}}
			# 삼김 정부
			if = {{ limit = {{ {SK} NOT = {{ has_country_flag = TFRKPHN_rv_s0 }} }}
				set_country_flag = TFRKPHN_rv_s0
				set_variable = {{ TFRKPHN_riv = 50 }}
				country_event = {{ id = tfrkphn.7793 days = 60 }}
				country_event = {{ id = tfrkphn.7794 days = 330 }}
				country_event = {{ id = tfrkphn.7796 days = 1000 }}
			}}
			if = {{ limit = {{ {SK} date > 2030.6.3 date < 2030.7.15 NOT = {{ has_country_flag = TFRKPHN_rv_s3 }} }}
				set_country_flag = TFRKPHN_rv_s3 country_event = {{ id = tfrkphn.7795 days = 2 }}
			}}
		}}
	}}
}}
'''

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/rival/build.py 가 만든다. Claude가 쓴 글. 맞상대: 이재명(이인제·오세훈 정부), 황교안(삼김 정부).']
    for eid, (t, pic, d, opts) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, hid, tt in opts:
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n' + (f'\t\t{eff}\n' if eff else '')
                   + f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n' + (f'\t\thidden_effect = {{ {hid} }}\n' if hid else '') + '\t}\n')
            L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
        ev += '}\n'
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
    wr('events/TFRKPHN_rival_events.txt', ev)
    wr('localisation/korean/TFRKPHN_rival_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('common/on_actions/TFRKPHN_rival_on_actions.txt', HDR + ON)
    # 2028 총선 의석: 대결 저울 (값-50) x 0.2 석 (hong_le26 의 hg_ge_calc, 생성 파일과 원본 도구 둘 다)
    line = '\tif = { limit = { has_variable = TFRKPHN_riv } set_temp_variable = { rv_t = TFRKPHN_riv } subtract_from_temp_variable = { rv_t = 50 } multiply_temp_variable = { rv_t = 0.2 } add_to_variable = { TFRKPHN_hg_ge = rv_t } }\t# rival 대결 저울\n'
    for p, a in (('common/scripted_effects/TFRKPHN_hong_le26_scripted_effects.txt', '\tround_variable = TFRKPHN_hg_ge\n'),
                 ('tools/hong_le26/build.py', '\tround_variable = {V}ge\n')):
        s = open(R + p, encoding='utf-8').read()
        if 'rival 대결 저울' not in s:
            assert s.count(a) == 1, p
            ln = line if p.endswith('.txt') else line.replace('{', '{{').replace('}', '}}').replace('TFRKPHN_hg_ge', '{V}ge')
            s = s.replace(a, ln + a)
            open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
    # 삼김 다음 대선 점수: 저울 60 이상 +1, 40 이하 -1 (nx_events)
    p = 'events/TFRKPHN_nx_events.txt'; s = open(R + p, encoding='utf-8').read()
    a = '\t\t\tif = { limit = { check_variable = { TFRKPHN_nx_sc > 3.5 } } country_event = { id = tfrkphn.7140 days = 20 } }\n'
    b = ('\t\t\tif = { limit = { has_country_flag = TFRKPHN_riv_won } add_to_temp_variable = { TFRKPHN_nx_sc = 1 } }\t# rival 대결 저울\n'
         '\t\t\tif = { limit = { has_country_flag = TFRKPHN_riv_lost } add_to_temp_variable = { TFRKPHN_nx_sc = -1 } }\t# rival 대결 저울\n')
    if 'rival 대결 저울' not in s:
        n = s.count(a); assert n >= 1
        s = s.replace(a, b + a)
        open(R + p, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    build(); print('ok')
