# 국가비상위원회 중점 트리 TFRKPHN_nec_tree (사용자 2026-12-05 13시 28분~32분):
#   "대충 대아대전이 28,9로", "위원회 통치기"(를 늘린다), "28중반으로해", "중점은 민노당 주장 참고" -> "민중민주당이야", "통진당쪽도 참고".
# 7470 국가비상위원회 출범 때 이 트리를 불러온다 (tools/ljh_pre/build.py 의 TFRKPHN_ljh_nec_rule).
# 마지막 중점 「두 번째 명단」(2028년 3월부터 고를 수 있음)이 14일 뒤 7471 을 부른다 -> 갈라짐 -> 45일 대치 -> 2028년 중반 대아대전.
# 중점을 늦게 찍어도 2028년 4월 25일이 되면 7471 이 저절로 뜬다 (TFRKPHN_nec_tree_on_actions).
# 참고한 주장 (확인한 것만):
#   민중민주당 (2016.11.5 창당): 생산력을 민중이 소유하는 민중민주주의, 반제국주의, 북과 즉각 평화협정, 외국군 완전 철수, 세계 반제 연대.
#   통합진보당 강령: 진보적 민주주의, 민중주권, 국가기간산업 국공유화, 재벌 해체, 국가보안법 폐지, 주한미군 철수,
#   휴전협정을 평화협정으로, 6.15와 10.4 선언에 따른 자주적 평화통일.
# 기준 (우공 루트와 같은 잣대, 사용자 2026-12-05 1시 2분): 실명 정당(민중민주당)과 이상훈은 국가 강압 조치(헌법 정지, 언론 통제, 명단과 연행)까지 실명으로 쓴다.
# 사람이 죽는 일은 쓰지 않는다 (숙청과 폭발은 가상 집단 유신회 쪽, 이 트리에는 없음). 실존 군인에게 지어낸 죄를 씌우지 않는다.
# 몸글은 해라체, 중점 설명은 합니다체. 글꼴: 한글, ASCII, § 만.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')

# (id, x, y, cost(7일 단위), icon, prereqs(and 묶음 목록), 이름, 설명, 효과, 추가 available)
F = []
def f(i, x, y, cost, icon, pre, name, desc, eff, avail=''):
    F.append((i, x, y, cost, icon, pre, name, desc, eff, avail))

# ── 뿌리 ──
f('root', 10, 0, 1, 'GFX_goal_generic_political_pressure', [], '국가비상위원회',
  '헌법을 대신하는 것은 위원회의 결정문입니다. 민중민주당과 위원회는 이 나라가 민중의 것이 될 때까지 비상 통치를 이어 가겠다고 밝혔습니다.',
  'add_political_power = 50')

# ── 가운데: 권력 ──
f('c1', 10, 1, 10, 'GFX_goal_generic_political_pressure', [['root']], '헌법 효력 정지',
  '위원회는 현행 헌법의 효력을 멈추고 위원회 결정문으로 나라를 다스립니다. 결정문은 국무회의도 국회도 거치지 않습니다.',
  'add_political_power = 100 add_stability = -0.05 add_ideas = TFRKPHN_nec_decree country_event = { id = tfrkphn.7498 days = 25 }')
f('c2', 10, 2, 10, 'GFX_goal_generic_national_unity', [['c1']], '민중주권',
  '시군구마다 민중위원회가 꾸려집니다. 노동조합과 농민회, 지역 단체가 위원을 내고, 구청과 군청의 결재는 이제 위원회 도장을 거쳐야 합니다.',
  'add_stability = 0.05 add_manpower = 20000 country_event = { id = tfrkphn.7503 days = 30 }')
f('c3', 10, 3, 10, 'GFX_goal_generic_propaganda', [['c2']], '방송 감독관',
  '방송사와 신문사마다 위원회 감독관이 앉습니다. 뉴스 원고는 감독관의 서명을 받아야 나갑니다.',
  'add_war_support = 0.05 add_stability = 0.03')
f('c4', 10, 4, 10, 'GFX_goal_generic_secret_police', [['c3']], '첫 번째 명단',
  '참전 결정에 관여한 장관과 고위 관료, 재벌 총수들의 이름이 담긴 명단입니다. 명단에 오른 사람들은 연행되어 위원회 심사를 받습니다.',
  'add_political_power = 75 add_stability = -0.03 country_event = { id = tfrkphn.7494 days = 3 } country_event = { id = tfrkphn.7506 days = 12 } country_event = { id = tfrkphn.7500 days = 40 }')
f('c5', 10, 5, 10, 'GFX_goal_generic_army_doctrines', [['c4'], ['f4']], '청년 장교들',
  '유신회의 청년 장교들이 대대와 연대를 맡습니다. 위원회는 그들의 충성을 믿지만, 그들이 누구에게 충성하는지는 아무도 묻지 않습니다.',
  'army_experience = 30 set_country_flag = TFRKPHN_nec_yusin_up country_event = { id = tfrkphn.7504 days = 20 }')
f('c6', 10, 6, 5, 'GFX_goal_generic_occupy_states_ongoing_war', [['c5']], '두 번째 명단',
  '두 번째 명단에는 군단장과 사단장들의 이름이 들어갑니다. 이 명단이 계룡에 닿는 날, 군은 더 이상 기다리지 않을 것입니다.\n\n§R14일 뒤 장성들이 들고일어나고 나라가 둘로 갈라집니다.§!',
  'set_country_flag = TFRKPHN_nec_list_sent country_event = { id = tfrkphn.7501 days = 5 } country_event = { id = tfrkphn.7471 days = 14 }',
  'date > 2028.3.1')

# ── 왼쪽: 경제 (생산수단은 민중의 것) ──
f('a1', 4, 1, 10, 'GFX_goal_generic_production', [['root']], '생산수단은 민중의 것',
  '위원회는 공장과 땅과 은행이 그 안에서 일하는 사람들의 것이 되어야 한다고 선언합니다. 첫걸음은 가장 큰 것부터입니다.',
  'add_political_power = 50 add_stability = -0.02')
f('a2', 2, 2, 10, 'GFX_goal_generic_scales', [['a1']], '재벌 해체',
  '재벌 그룹의 지주회사 지분을 위원회가 몰수합니다. 계열사는 쪼개져 업종별 공기업 아래로 들어갑니다.',
  'set_temp_variable = { income_var_temp = 30 } add_income_with_inflation = yes add_stability = -0.03 country_event = { id = tfrkphn.7495 days = 2 }')
f('a3', 2, 3, 10, 'GFX_goal_generic_construct_civ_factory', [['a2']], '기간산업 국공유화',
  '전력, 철강, 조선, 통신, 철도가 나라의 것이 됩니다. 민영화되었던 회사들의 간판이 다시 바뀝니다.',
  'random_owned_controlled_state = { limit = { free_building_slots = { building = industrial_complex size > 0 include_locked = yes } } add_extra_state_shared_building_slots = 1 add_building_construction = { type = industrial_complex level = 1 instant_build = yes } } '
  'random_owned_controlled_state = { limit = { free_building_slots = { building = industrial_complex size > 0 include_locked = yes } } add_extra_state_shared_building_slots = 1 add_building_construction = { type = industrial_complex level = 1 instant_build = yes } }')
f('a5', 6, 2, 10, 'GFX_goal_generic_consumer_goods', [['a1']], '가계 부채 탕감',
  '국유화된 은행이 서민 가계의 빚을 탕감합니다. 은행 창구 앞에 줄이 늘어서고, 장부의 숫자는 하룻밤 사이에 지워집니다.',
  'add_stability = 0.05 set_temp_variable = { income_var_temp = -20 } add_income_with_inflation = yes')
f('a6', 6, 3, 10, 'GFX_goal_generic_trade', [['a5']], '가격 통제와 배급',
  '쌀과 연료, 생필품의 값을 위원회가 정합니다. 값이 묶이자 가게 선반이 비고, 위원회는 배급표를 찍습니다.',
  'add_stability = 0.03 add_war_support = 0.03 country_event = { id = tfrkphn.7508 days = 30 }')
f('a4', 4, 4, 10, 'GFX_goal_generic_construct_mil_factory', [['a3'], ['a6']], '노동자 관리위원회',
  '국공유화된 공장마다 노동자 관리위원회가 생깁니다. 사장실에는 이제 작업복을 입은 위원장이 앉습니다.',
  'add_political_power = 50 random_owned_controlled_state = { limit = { free_building_slots = { building = arms_factory size > 0 include_locked = yes } } add_extra_state_shared_building_slots = 1 add_building_construction = { type = arms_factory level = 1 instant_build = yes } }')
f('a7', 4, 5, 10, 'GFX_goal_generic_construct_infrastructure', [['a4']], '민중경제 3개년 계획',
  '위원회가 처음으로 세 해짜리 경제 계획을 내놓습니다. 생산 목표는 공장마다 벽에 붙고, 소비재보다 기계와 철이 먼저입니다.',
  'add_ideas = TFRKPHN_nec_plan')

# ── 왼쪽 가운데: 민중의 삶 ──
f('l1', 7, 4, 10, 'GFX_goal_generic_national_unity', [['a5']], '무상의료와 무상교육',
  '병원비와 대학 등록금이 없어집니다. 위원회는 사립 병원과 사립 학교를 공공 기관으로 바꿉니다.',
  'add_ideas = TFRKPHN_nec_free_care')
f('l2', 7, 5, 10, 'GFX_goal_generic_scales', [['l1']], '비정규직 철폐',
  '모든 비정규 노동자가 정규직이 됩니다. 파견 회사는 문을 닫고, 하청 노동자는 원청의 사원증을 받습니다.',
  'add_stability = 0.05 add_political_power = -25 country_event = { id = tfrkphn.7507 days = 30 }')
f('l3', 7, 6, 10, 'GFX_goal_generic_construction', [['l2']], '집은 사는 곳',
  '두 채 이상의 집은 위원회가 거둬들여 집 없는 사람들에게 나눕니다. 부동산 중개소 문에는 위원회 공고문이 붙습니다.',
  'add_stability = 0.05 add_manpower = 10000')

# ── 오른쪽: 자주 (반제국주의) ──
f('d1', 14, 1, 10, 'GFX_goal_generic_political_reform', [['root']], '국가보안법 폐지',
  '위원회는 국가보안법을 없앱니다. 갇혀 있던 사람들이 풀려나고, 북쪽 방송과 책이 금서 목록에서 빠집니다.',
  'add_political_power = 50 add_stability = -0.02')
f('d2', 12, 2, 10, 'GFX_goal_generic_military_sphere', [['d1']], '외국군은 나가라',
  '위원회는 이 땅의 모든 외국군에게 철수를 요구하고, 남아 있던 군사 협정을 모두 끝낸다고 통보합니다.',
  'add_war_support = 0.05 country_event = { id = tfrkphn.7496 days = 2 }')
f('d3', 16, 2, 10, 'GFX_goal_generic_handshake', [['d1']], '휴전협정을 평화협정으로',
  '위원회는 북쪽에 즉각 평화협정을 맺자고 제안합니다. 6.15와 10.4 선언을 이어받아 자주적으로 통일을 이루겠다고 밝힙니다.',
  'add_stability = 0.03 add_political_power = 25')
f('d4', 14, 3, 10, 'GFX_goal_generic_major_alliance', [['d2'], ['d3']], '반제국주의 국제 연대',
  '위원회는 세계의 반제국주의 정당과 정부들과 연대를 선언합니다. 첫 손님은 베이징에서 옵니다.',
  'add_political_power = 50 set_country_flag = TFRKPHN_nec_anti_imp')
f('d5', 12, 4, 10, 'GFX_goal_generic_intelligence_exchange', [['d4']], '베이징 특사',
  '위원회 특사가 베이징에 갑니다. 무기와 차관, 그리고 동아시아 국제주의 진영에 들어갈 길을 묻습니다.',
  'set_country_flag = TFRKPHN_nec_prc add_equipment_to_stockpile = { type = infantry_equipment amount = 2000 producer = PRC }')
f('d6', 16, 4, 10, 'GFX_goal_generic_positive_trade_relations', [['d4']], '판문점의 탁자',
  '판문점에서 남북 대표가 마주 앉습니다. 위원회는 평화협정 초안과 함께 군사 고문단을 받는 문제를 꺼냅니다.',
  'set_global_flag = TFRKPHN_nk_talk set_country_flag = TFRKPHN_nec_pmj country_event = { id = tfrkphn.7497 days = 2 }')

# ── 맨 오른쪽: 군대 ──
f('f1', 19, 1, 10, 'GFX_goal_generic_allies_build_infantry', [['root']], '적위대',
  '예비군이 적위대로 바뀝니다. 동네마다 노동자와 학생들로 꾸린 적위대가 무기고 열쇠를 넘겨받습니다.',
  'add_ideas = TFRKPHN_nec_redguard add_manpower = 30000')
f('f2', 18, 2, 10, 'GFX_goal_generic_political_pressure', [['f1']], '정치위원',
  '연대마다 위원회가 보낸 정치위원이 붙습니다. 지휘관의 명령은 정치위원의 서명이 있어야 효력을 가집니다.',
  'add_political_power = 50 army_experience = 15')
f('f3', 20, 2, 10, 'GFX_goal_generic_police_action', [['f1']], '장성 재심사',
  '군단장 이상 장성들은 위원회 심사위원회 앞에서 지난 행적을 설명해야 합니다. 심사를 넘지 못한 장성은 보직에서 물러납니다.',
  'add_stability = -0.05 army_experience = 20 country_event = { id = tfrkphn.7499 days = 15 }')
f('f4', 19, 3, 10, 'GFX_goal_generic_army_doctrines', [['f2'], ['f3']], '위관에서 영관으로',
  '유신회 청년 장교들이 한꺼번에 진급합니다. 서른 살 소령과 서른다섯 살 중령이 생깁니다.',
  'army_experience = 20 set_country_flag = TFRKPHN_nec_officers country_event = { id = tfrkphn.7505 days = 25 }')

# ── 절망편 (사용자 2026-12-06 14시 25분 "본편이 좌익집권 희망편이라면 여기선 절망편으로") ──
# 본편 좌익정권은 개혁이 이루어지는 이야기. 여기서는 같은 개혁이 선언된 다음 날부터 어떻게 상해 가는지를 쓴다.
# 효과(숫자)는 그대로 두고 이름과 설명만 바꾼다. 사람이 죽는 일은 여전히 쓰지 않는다.
DESPAIR = {
 'root': ('국가비상위원회', '헌법을 대신하는 것은 위원회의 결정문입니다. 민중민주당과 위원회는 이 나라가 민중의 것이 될 때까지 비상 통치를 이어 가겠다고 밝혔습니다. 그날이 언제인지는 결정문 어디에도 적혀 있지 않습니다.'),
 'c1': ('멈춘 헌법', '위원회는 현행 헌법의 효력을 잠시 멈춘다고 발표합니다. 결정문에는 잠시가 얼마인지 적혀 있지 않고, 결정문은 국무회의도 국회도 거치지 않습니다.'),
 'c2': ('도장 세 개', '시군구마다 민중위원회가 꾸려집니다. 구청의 결재에는 이제 과장의 도장과 위원회의 도장, 당 지부의 도장이 필요합니다. 출생 신고 한 장이 나오는 데 아흐레가 걸립니다.'),
 'c3': ('감독관의 서명', '방송사와 신문사마다 위원회 감독관이 앉습니다. 서명을 받지 못한 원고는 다음 날에도 나가지 않습니다. 사람들은 저녁 뉴스 대신 시장에서 들은 말을 믿기 시작합니다.'),
 'c4': ('첫 번째 명단', '참전 결정에 관여한 장관과 고위 관료, 재벌 총수들의 이름이 담긴 명단입니다. 명단에 오른 사람들은 연행되어 위원회 심사를 받습니다. 심사가 끝났다는 소식은 아직 한 번도 나오지 않았습니다.'),
 'a1': ('주인이 사라진 공장', '위원회는 공장과 땅과 은행이 그 안에서 일하는 사람들의 것이라고 선언합니다. 선언이 나간 주에 사장들은 공항으로 갔고, 남은 사람들은 이제 누구에게 결재를 받아야 하는지 모릅니다.'),
 'a2': ('쪼개진 그룹', '재벌 그룹의 지주회사 지분을 위원회가 몰수합니다. 계열사는 쪼개져 업종별 공기업 아래로 들어갑니다. 해외 거래처들은 새 공기업의 이름을 몰라 주문서를 보내지 않습니다.'),
 'a3': ('간판만 바뀐 회사', '전력, 철강, 조선, 통신, 철도가 나라의 것이 됩니다. 간판은 하룻밤 사이에 바뀌었지만 부품을 들여오던 길은 다시 열리지 않습니다.'),
 'a5': ('지워진 장부', '국유화된 은행이 서민 가계의 빚을 탕감합니다. 장부의 숫자는 하룻밤 사이에 지워졌습니다. 그다음 주에 은행은 예금 인출을 한 달에 오십만 원으로 묶습니다.'),
 'a6': ('배급표', '쌀과 연료, 생필품의 값을 위원회가 정합니다. 값이 묶이자 가게 선반이 비고, 위원회는 배급표를 찍습니다. 새벽 다섯 시의 줄은 이제 동네마다 있습니다.'),
 'a4': ('작업복 입은 사장', '국공유화된 공장마다 노동자 관리위원회가 생깁니다. 사장실에는 작업복을 입은 위원장이 앉고, 생산 회의는 하루에 세 번 열립니다. 기계가 서 있는 시간은 회의 시간만큼 늘어납니다.'),
 'a7': ('벽에 붙은 숫자', '위원회가 처음으로 세 해짜리 경제 계획을 내놓습니다. 생산 목표는 공장마다 벽에 붙습니다. 첫해 보고서에서 모든 공장이 목표를 넘겼고, 시장의 선반은 여전히 비어 있습니다.'),
 'l1': ('공짜 병원의 대기표', '병원비와 대학 등록금이 없어집니다. 대학 병원 접수창구에서는 석 달 뒤 날짜가 찍힌 대기표가 나옵니다. 의사들 가운데 몇은 일본으로 가는 배를 탑니다.'),
 'l2': ('정규직의 나라', '모든 비정규 노동자가 정규직이 되고, 하청 노동자는 원청의 사원증을 받습니다. 그해 처음으로 사원증을 받은 청년은 한 명도 없습니다. 어느 회사도 사람을 새로 뽑지 않았습니다.'),
 'l3': ('두 번째 집의 열쇠', '두 채 이상의 집은 위원회가 거둬들여 집 없는 사람들에게 나눕니다. 추첨 명단의 맨 앞에는 민중위원회 위원들의 이름이 먼저 올라 있습니다.'),
 'd1': ('비워진 감방', '위원회는 국가보안법을 없앱니다. 갇혀 있던 사람들이 풀려나고 북쪽 방송과 책이 금서 목록에서 빠집니다. 비워진 감방은 오래 비어 있지 않을 것입니다.'),
 'd2': ('마지막 수송기', '위원회는 이 땅의 모든 외국군에게 철수를 요구하고 군사 협정을 모두 끝낸다고 통보합니다. 마지막 수송기가 뜬 날, 바다 건너에서 이 나라를 지켜 줄 약속도 함께 떠납니다.'),
 'd3': ('답장 없는 제안', '위원회는 북쪽에 즉각 평화협정을 맺자고 제안합니다. 평양의 답은 석 주 뒤에 옵니다. 협정 이야기는 없고, 쌀과 비료를 얼마나 보낼 수 있느냐는 물음뿐입니다.'),
 'd4': ('연대의 청구서', '위원회는 세계의 반제국주의 정당과 정부들과 연대를 선언합니다. 첫 손님은 베이징에서 옵니다. 손님은 축하 인사와 함께 항구 사용 계약서를 가져옵니다.'),
 'd5': ('차관의 조건', '위원회 특사가 베이징에 갑니다. 무기와 차관은 약속받았습니다. 조건은 부록에 있었고, 부록은 본문보다 두꺼웠습니다.'),
 'd6': ('판문점의 탁자', '판문점에서 남북 대표가 마주 앉습니다. 위원회는 평화협정 초안을 내밀고, 북쪽은 군사 고문단을 받으라는 답을 내밉니다.'),
 'f1': ('무기고 열쇠', '예비군이 적위대로 바뀝니다. 동네마다 노동자와 학생들로 꾸린 적위대가 무기고 열쇠를 넘겨받습니다. 그 주부터 이웃이 이웃의 이름을 적어 내기 시작합니다.'),
 'f2': ('두 개의 서명', '연대마다 위원회가 보낸 정치위원이 붙습니다. 지휘관의 명령은 정치위원의 서명이 있어야 효력을 가집니다. 훈련 계획서 한 장이 두 사람의 책상을 오가며 한 달을 보냅니다.'),
 'f4': ('서른 살 소령', '유신회 청년 장교들이 한꺼번에 진급합니다. 서른 살 소령과 서른다섯 살 중령이 생깁니다. 사단 작전 참모의 절반이 실전을 한 번도 겪어 보지 못했습니다.'),
}
F = [(i, x, y, c, ic, pre, DESPAIR.get(i, (n, d))[0], DESPAIR.get(i, (n, d))[1], e, av) for (i, x, y, c, ic, pre, n, d, e, av) in F]

# ── 중점 파일 ──
o = ['# [안내] 국가비상위원회 중점 트리. tools/nec_tree/build.py 가 만든다. 7470 이 불러온다.',
     'focus_tree = {', '\tid = TFRKPHN_nec_tree', '\tcountry = { factor = 0 }', '\tdefault = no',
     '\tcontinuous_focus_position = { x = 50 y = 1170 }']
for i, x, y, cost, icon, pre, name, desc, eff, avail in F:
    o.append('\tfocus = {')
    o.append(f'\t\tid = TFRKPHN_nec_{i}')
    o.append(f'\t\ticon = {icon}')
    o.append(f'\t\tx = {x}\n\t\ty = {y}\n\t\tcost = {cost}')
    for grp in pre:
        o.append('\t\tprerequisite = { ' + ' '.join(f'focus = TFRKPHN_nec_{p}' for p in grp) + ' }')
    o.append('\t\tavailable = { has_country_flag = TFRKPHN_ljh_nec_rule ' + avail + ' }')
    o.append('\t\tai_will_do = { factor = 1 }')
    o.append('\t\tcompletion_reward = { ' + eff + ' }')
    o.append('\t}')
o.append('}')
open(R + 'common/national_focus/TFRKPHN_nec_focus.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')

# ── 국민정신 ──
IDEAS = '''# [안내] 국가비상위원회 국민정신. tools/nec_tree/build.py 가 만든다.
ideas = {
	country = {
		TFRKPHN_nec_decree = {
			picture = generic_communism_drift_bonus
			allowed = { original_tag = KOR }
			modifier = { political_power_gain = 0.15 stability_factor = -0.05 }
		}
		TFRKPHN_nec_plan = {
			picture = generic_production_bonus
			allowed = { original_tag = KOR }
			modifier = { production_speed_buildings_factor = 0.1 industrial_capacity_factory = 0.05 consumer_goods_factor = 0.03 }
		}
		TFRKPHN_nec_free_care = {
			picture = generic_pp_unity_bonus
			allowed = { original_tag = KOR }
			modifier = { stability_factor = 0.05 monthly_population = 0.05 }
		}
		TFRKPHN_nec_redguard = {
			picture = generic_manpower_bonus
			allowed = { original_tag = KOR }
			modifier = { conscription = 0.01 army_org_factor = -0.03 }
		}
	}
}
'''
open(R + 'common/ideas/TFRKPHN_nec_ideas.txt', 'w', encoding='utf-8', newline='\n').write(IDEAS)

# ── 사건 4개 (해라체) ──
EV = {
 7494: ('첫 번째 명단', 'GFX_TFRKPHN_imp_gavel',
  '명단은 쉰두 장짜리 서류철이었다. 위원회 사무처 직원들은 밤새 이름 옆에 주소와 직함을 옮겨 적었다. 참전 결정 회의에 들어갔던 장관과 차관, 국가안보실 사람들, 그리고 전쟁 국채를 사들인 그룹의 회장들이었다.\n\n'
  '연행은 새벽 다섯 시에 시작되었다. 민중위원회 위원 둘과 경찰관 셋이 한 조였다. 문을 열어 준 가사도우미에게 위원회 결정문을 보여 주고, 서재에서 서류를 상자에 담았다. 어떤 집에서는 변호사가 먼저 와 있었다. 위원회 결정문에는 변호사의 자리가 적혀 있지 않았다.\n\n'
  '아침 아홉 시 방송은 연행된 사람의 수만 알렸다. 이름은 감독관이 지웠다.',
  '명단은 위원회 사무처에 보관된다.'),
 7495: ('비어 있는 회장실', 'GFX_TFRKPHN_angry_rally',
  '그룹 본사 꼭대기 층의 회장실은 생각보다 작았다. 위원회 재산조사단은 금고를 열기 전에 사진부터 찍었다. 벽에 걸린 그림, 책상 위의 만년필, 창밖으로 보이는 한강까지.\n\n'
  '지주회사 지분은 하루 만에 위원회 명의로 넘어갔다. 계열사 사장들은 업종별로 불려 가 새 공기업 이사회 명단을 받았다. 대부분은 자리를 지켰다. 공장을 돌릴 줄 아는 사람이 그들뿐이었다.\n\n'
  '노동조합 위원장은 본사 로비에서 기자들에게 말했다. 오늘부터 이 건물은 여기서 일하는 사람들의 것이라고. 엘리베이터 앞의 보안 요원은 그날도 출입증을 확인했다.',
  '공장은 내일도 돌아간다.'),
 7496: ('철수 통보', 'GFX_TFRKPHN_imp_gavel',
  '외교부 청사의 회의실은 오래 비어 있었다. 위원회가 보낸 통보문은 두 쪽이었다. 이 땅에 남아 있는 모든 외국 군대는 9일 안에 떠나야 하고, 지난 정부들이 맺은 군사 협정은 오늘부로 끝난다.\n\n'
  '통보문을 받아 든 무관들은 질문을 하지 않았다. 본국에서는 이미 연락이 끊긴 지 오래였다. 평택의 기지에 남은 사람은 몇백 명뿐이었고, 그들도 떠날 배를 기다리고 있었다.\n\n'
  '광화문에서는 민중민주당 청년위원회가 집회를 열었다. 연단의 현수막은 외국군은 나가라였다. 집회가 끝날 무렵, 평택에서 마지막 수송기가 떴다는 소식이 들어왔다.',
  '이 땅은 이제 우리 손에 있다.'),
 # ── 계룡 쪽 (사용자 13시 38분 "구국군쪽 내용도 추가해줘, 남영신이 왜 쿠데타를 했는가 이런거"). 남영신은 실존 인물: 지어낸 죄 없음, 지어낸 말은 따옴표 없이.
 # 들고일어난 까닭을 넷으로 쌓는다: 헌법(7498), 군이 한 당의 것이 되어 감(7499), 돌아오지 않는 사람들(7500), 살아야 한다(7501). 7502는 갈라진 뒤.
 7498: ('전화를 받지 않는 사람', 'GFX_TFRKPHN_hmpp_gyeryong',
  '헌법 효력이 멈춘 다음 날부터 남영신의 관사에 전화가 이어졌다. 예비역 선배들이었고, 군단장 둘이었고, 이름을 밝히지 않은 영관 장교도 있었다. 말은 달라도 묻는 것은 같았다. 언제 움직이느냐는 것이었다.\n\n'
  '그는 같은 대답을 했다. 군이 누가 나라를 다스릴지 정하기 시작하면 그다음부터는 군이 다스리게 된다. 그는 사관학교에 들어간 날 헌법에 충성을 맹세했고, 그 헌법은 지금 멈춰 있을 뿐 사라지지 않았다고 했다. 멈춘 것을 다시 돌리는 일은 총으로 하는 일이 아니라고 했다.\n\n'
  '그날 밤 그는 서재에서 헌법 책을 꺼냈다. 효력이 멈춘 조항들에 연필로 줄을 그었다. 줄은 생각보다 길었다.',
  '아직은 군이 움직일 때가 아니다.'),
 7499: ('심사위원회의 의자', 'GFX_TFRKPHN_hmpp_gyeryong',
  '심사위원회는 옛 국방부 대회의실에서 열렸다. 위원 일곱 가운데 군복을 입은 사람은 없었다. 다만 맨 끝자리 뒤에 계급장을 뗀 젊은 장교 하나가 서서 기록을 했다.\n\n'
  '남영신이 받은 질문은 참전 결정 회의에서 무엇을 말했느냐였다. 그는 회의록에 적힌 대로 답했다. 위원들은 고개를 끄덕였고, 그는 그날 저녁 계룡으로 돌아왔다. 같은 날 심사를 받은 군단장 셋 가운데 둘은 돌아오지 못했다. 보직 해임 통보는 팩스로 왔다.\n\n'
  '빈 군단장 자리에는 이튿날 유신회 출신 대령이 직무대리로 앉았다. 남영신은 그 대령의 인사 기록을 찾아보았다. 서른여섯 살이었다. 그는 기록철을 덮고 창밖의 연병장을 오래 보았다. 군이 한 정당의 것이 되는 데 필요한 것은 총이 아니라 인사 명령이었다.',
  '기록철을 서랍에 넣는다.'),
 7500: ('돌아오지 않는 사람들', 'GFX_TFRKPHN_angry_rally',
  '일요일 오후에 관사 초인종이 울렸다. 첫 번째 명단에 올라 연행된 전 국방부 차관의 아내였다. 그녀는 남편이 어디 있는지 아느냐고 물었다. 위원회에 세 번 편지를 보냈고, 세 번 모두 조사 중이라는 답장이 왔다고 했다.\n\n'
  '남영신은 알아보겠다고 했다. 다음 날 그는 아는 사람을 모두 찾았다. 위원회 사무처도, 경찰청도, 구치소도 그 이름을 갖고 있지 않았다. 연행된 날의 기록만 있었고, 그 뒤의 기록이 없었다.\n\n'
  '그 주에 그는 비슷한 방문을 두 번 더 받았다. 세 번째로 온 사람은 그의 사관학교 동기의 딸이었다. 그녀는 아무것도 묻지 않고 아버지의 사진만 탁자에 두고 갔다.\n\n'
  '남영신은 그날 처음으로 윤의철이 몇 주 전에 놓고 간 서류 봉투를 열었다.',
  '봉투를 다시 닫지 않는다.'),
 7501: ('명단의 맨 위', 'GFX_TFRKPHN_hmpp_gyeryong',
  '두 번째 명단이 만들어지고 있다는 소식은 명단보다 먼저 계룡에 닿았다. 위원회 사무처에서 일하는 예비역 하사가 공중전화로 알려 왔다. 맨 위에 누구의 이름이 있는지도 알려 주었다.\n\n'
  '남영신은 그날 밤 윤의철과 단둘이 앉았다. 윤의철은 지금 움직이지 않으면 명단에 오른 열일곱 명이 첫 명단의 사람들처럼 사라진다고 했다. 남영신은 그것만으로는 부족하다고 했다. 살려고 움직이는 군대는 살고 나면 멈추지 않는다고 했다.\n\n'
  '그래서 그는 종이에 조건을 적었다. 헌법을 되돌린다. 전쟁이 끝나면 선거를 치르고 군은 막사로 돌아간다. 연행된 사람들을 찾는다. 그리고 그 종이 맨 아래에 그는 한 줄을 더 적었다. 우리도 살아야 한다.\n\n'
  '그는 그 줄을 지우지 않았다. 거짓말로 시작하는 것보다는 나았다.',
  '종이를 윤의철에게 건넨다.'),
 7502: ('부산의 연단', 'GFX_TFRKPHN_angry_rally',
  '부산으로 옮긴 임시 정부의 첫 방송은 시청 앞 계단에서 찍었다. 남영신은 군복을 입고 나왔지만 계급장은 떼었다. 원고는 석 장이었다.\n\n'
  '그는 자신이 영웅이 아니라고 했다. 계룡의 장군들이 들고일어난 까닭 가운데 하나는 명단에 자기들의 이름이 있었기 때문이라고 했다. 그 사실을 숨기지 않겠다고 했다. 그리고 남은 까닭들을 하나씩 말했다. 멈춘 헌법, 돌아오지 않는 사람들, 한 정당의 군대가 되어 가던 군.\n\n'
  '약속은 셋이었다. 전쟁이 끝나는 날 헌법을 되돌린다. 그로부터 여섯 달 안에 선거를 치른다. 그 선거에 군인은 나가지 않는다.\n\n'
  '방송이 끝나고 기자 하나가 물었다. 약속을 지키지 않으면 어떻게 되느냐고. 남영신은 그때는 지금 위원회에게 하는 일을 자기에게 하면 된다고 답했다. 그 대답은 저녁 뉴스에 나가지 않았다. 부산의 감독관이 지운 것이 아니었다. 그가 직접 지우라고 했다.',
  '약속은 기록으로 남긴다.'),
 # ── 서사 점검 뒤 덧붙임 (사용자 14시 17분 "다 고쳐봐"): 국회(7503), 당과 장교들(7504, 7505), 이낙연(7506), 사람들의 삶(7507, 7508).
 # 이낙연과 이상훈은 실존 인물: 지어낸 죄 없음, 지어낸 말은 따옴표 없이. 국가 강압 조치(연금, 휴회)까지만.
 7503: ('휴회', 'GFX_TFRKPHN_imp_gavel',
  '위원회 결정문 제11호는 한 문장이었다. 국회는 위원회가 다시 부를 때까지 휴회한다.\n\n'
  '의원회관의 불은 꺼지지 않았다. 보좌관들은 그대로 출근했고, 의원들은 빈 회의실에 모여 회의록 없는 회의를 했다. 위원회는 막지 않았다. 다만 본회의장 문에는 사무처 직원 둘이 의자를 놓고 앉았다.\n\n'
  '한 달쯤 지나 영등포의 한 교회 지하 강당에서 의원 마흔 몇 명이 모였다. 그들은 스스로를 국회라고 부르지 않았다. 의원 간담회라고 불렀다. 결의문을 하나 냈지만 어느 방송도 읽지 않았다. 교회 앞에는 그날부터 사복 차림의 젊은 남자 둘이 서 있었다.\n\n'
  '여의도의 돔은 그 뒤로 스무 달 동안 비어 있었다. 사람들은 그 건물을 가리켜 아직 국회라고 불렀다. 달리 부를 말이 없었다.',
  '돔은 비어 있다.'),
 7504: ('결재판', 'GFX_TFRKPHN_imp_gavel',
  '위원장실의 결재판은 아침마다 두툼했다. 이상훈은 서류를 한 장씩 넘겼다. 그는 읽지 않은 종이에 이름을 쓰지 않았다.\n\n'
  '그날 넘긴 서류 가운데 연행 명단이 하나 있었다. 이름이 아홉 개였고, 그 가운데 둘은 그가 아는 사람이었다. 한 사람은 오래전 같은 집회 연단에 섰던 사람이었다. 그는 사무처장을 불러 누가 이 명단을 올렸느냐고 물었다. 사무처장은 군사 담당 부서라고 했다. 그 부서는 유신회 장교들이 맡고 있었다.\n\n'
  '이상훈은 두 이름에 줄을 긋고 서명했다. 이튿날 그 두 사람은 연행되었다. 줄을 그은 서류는 사무처 어디에서도 나오지 않았다. 대신 같은 명단이 다른 결재 번호로 처리되어 있었다. 결재란에는 위원장 직무대리라는 도장이 찍혀 있었다.',
  '줄을 그은 서류를 다시 찾는다.'),
 7505: ('군사위원회', 'GFX_TFRKPHN_angry_rally',
  '위원회 안에 군사위원회가 생긴 것은 공고 없이였다. 회의는 옛 국방부 지하 상황실에서 열렸고, 위원은 모두 영관 장교였다. 당 위원들에게는 회의 날짜가 알려지지 않았다.\n\n'
  '당 사무총장이 한 번 그 회의에 들어가려 했다. 문 앞의 하사는 명단에 없는 분이라고 했다. 사무총장은 이 위원회를 만든 것이 당이라고 했다. 하사는 다시 한 번 명단을 보았다.\n\n'
  '그 무렵 군사위원회의 서류에는 서명이 하나씩 늘었다. 갓 진급한 소령의 서명이었다. 그는 몇 해 전까지 계룡에서 참모 장교로 일했다. 계룡의 장성들이 어떤 순서로 결재하는지, 누가 누구와 사관학교 동기인지 그는 다 알고 있었다.\n\n'
  '당의 신문은 그 달에도 위원회가 민중의 것이라고 썼다. 신문사 편집국장은 그 기사를 쓰고 나서 오래 담배를 피웠다.',
  '당은 아직 위원회를 쥐고 있다고 믿는다.'),
 7506: ('서재의 불', 'GFX_TFRKPHN_imp_gavel',
  '첫 번째 명단이 나온 날, 위원회는 전직 대통령의 집에도 사람을 보냈다. 연행하지는 않았다. 대문 앞에 경찰 둘을 세우고 전화선을 하나만 남겼다. 위원회는 이것을 신변 보호라고 불렀다.\n\n'
  '이낙연은 그 뒤로 집 밖에 나가지 않았다. 서재의 불은 밤늦게까지 켜져 있었다. 위원회 조사관이 세 번 찾아와 참전 결정 회의에서 누가 무슨 말을 했는지 물었다. 그는 회의록을 보면 된다고 했다. 결정은 대통령이 했고, 책임도 대통령에게 있다고 했다. 다른 이름은 하나도 대지 않았다.\n\n'
  '조사관은 네 번째에는 오지 않았다. 대신 대문 앞의 경찰이 넷으로 늘었다.\n\n'
  '그의 서재에서 무엇이 쓰이고 있는지는 아무도 몰랐다. 기자 시절부터 그는 쓰고 나서야 말을 하는 사람이었다.',
  '불은 꺼지지 않는다.'),
 7507: ('사원증', 'GFX_TFRKPHN_angry_rally',
  '울산의 자동차 공장 하청 업체에서 열한 해를 일한 용접공은 그날 원청의 사원증을 받았다. 목에 걸고 거울을 보았다. 사진은 십 년 전 것이었다. 인사과에 그 사진밖에 없었다.\n\n'
  '월급은 넉 달 뒤에 처음으로 원청 직원과 같은 날 들어왔다. 액수도 같았다. 그는 그날 저녁 아내와 고깃집에 갔다. 결혼하고 처음으로 메뉴판 오른쪽 숫자를 먼저 보지 않았다.\n\n'
  '같은 달 공장의 생산 라인 하나가 멈췄다. 부품을 대던 일본 회사가 거래를 끊었다. 라인이 멈춘 날에도 월급은 나왔다. 노동자 관리위원회는 그 돈이 어디서 나오는지 회의에서 묻지 않았다.\n\n'
  '용접공은 사원증을 서랍에 넣지 않고 늘 목에 걸고 다녔다. 언제 다시 빼앗길지 모른다고 생각했다.',
  '사원증은 목에 건다.'),
 7508: ('쌀집', 'GFX_TFRKPHN_angry_rally',
  '망원동의 쌀집은 삼대째였다. 위원회가 쌀값을 묶은 첫 주에 가게 앞에 줄이 섰다. 둘째 주에는 쌀이 떨어졌다. 정해진 값으로는 도매상에서 쌀을 받아 올 수 없었다.\n\n'
  '셋째 주에 민중위원회가 배급표를 나눠 주었다. 쌀은 동네 주민센터에서 나왔다. 쌀집 주인은 가게 문을 닫고 주민센터 배급 창구에 일자리를 얻었다. 이제 그는 예전 손님들에게 쌀을 내주고 표에 도장을 찍었다.\n\n'
  '반지하에 사는 노인은 이 겨울 처음으로 쌀을 사려고 돈을 세지 않았다. 표를 내밀면 쌀이 나왔다. 노인은 창구의 쌀집 주인에게 고맙다고 했다. 쌀집 주인은 대답 대신 도장을 한 번 더 세게 찍었다.\n\n'
  '가게 셔터에는 할아버지가 써 붙인 간판이 그대로 남아 있었다.',
  '도장을 찍는다.'),
 # 여의도 폭발 뒤 국회는 사실상 해산, 새로 꾸린 중앙민중위원회는 박수 치는 기계 (사용자 14시 20분). 여의도의 밤(7473) 8일 뒤, 대한민국과 위원회 양쪽에 뜬다.
 7509: ('박수', 'GFX_TFRKPHN_angry_rally',
  '여의도의 잔해가 다 치워지기도 전에 위원회는 결정문 제40호를 냈다. 국회의 기능은 새로 꾸리는 중앙민중위원회가 넘겨받는다. 해산이라는 말은 결정문 어디에도 없었다. 그 말을 쓸 필요가 없었다. 국회에는 남은 사람이 없었다.\n\n'
  '중앙민중위원 오백 명은 시군구 민중위원회가 올린 명단에서 뽑혔다. 명단은 하나였고, 투표는 손을 드는 것이었다. 잠실 체육관에서 열린 첫 회의는 네 시간 걸렸다. 안건은 서른두 개였고, 반대표는 하나도 없었다.\n\n'
  '이상훈이 연단에 올라 위원회의 지난 이 년을 보고했다. 연설은 십구 분이었다. 박수는 연설이 끝난 뒤에도 칠 분 동안 이어졌다. 맨 앞줄의 위원들은 손바닥이 붉어질 때까지 쳤다. 누가 먼저 멈추는지 보는 사람들이 체육관 이층 난간에 서 있었기 때문이다. 계급장을 뗀 젊은 장교들이었다.\n\n'
  '회의록에는 만장일치라는 말이 서른두 번 적혔다. 박수가 몇 분이었는지는 적히지 않았다. 그건 이층 난간의 장교들이 따로 적었다.',
  '박수는 결의보다 길었다.'),
 # 내전 중 이낙연은 사실상 세상을 떠났다는 것을 제3자 문재인의 말로 (사용자 14시 24분). 누가 어떻게 했는지는 쓰지 않는다 (우공 루트와 같은 잣대).
 # 문재인과 이낙연은 실존 인물: 지어낸 말은 따옴표 없이, 지어낸 죄 없음. 전쟁이 시작되고 60일 뒤 대한민국 쪽에.
 # 본편 korea.88 「운명」처럼 문재인의 속말로 (사용자 14시 25분 "KP 원본 문재인 노무현 운명이다 이벤트 식으로"). 그림도 korea.88 것.
 7510: ('운명', 'GFX_TFRKPHN_nec_fate',	# 사용자 사진 (문재인과 이낙연, 2026-12-05 19시 26분), tools/nec_tree/src/fate.jpg
  '양산의 사저로 서울에서 옛 비서관이 내려왔다. 그는 마당의 감나무 아래에서 오래 망설이다 말을 꺼냈다. 이낙연의 집 대문을 지키던 경찰들이 전쟁이 터진 날 사라졌고, 사흘 뒤 이웃이 들어가 보았을 때 집은 비어 있었다고 했다. 서재 책상 위에는 원고 뭉치가 가지런히 놓여 있었고, 불은 켜져 있었다고 했다.\n\n'
  '찾을 필요 없다고 했다. 그 사람은 돌아오지 않는다.\n\n'
  '비서관이 돌아간 뒤, 그는 서랍 깊숙한 곳에서 사진 두 장을 꺼냈다. 한 장 속의 사내는 바보처럼 환히 웃고 있었고, 다른 한 장 속의 사내는 원고를 든 채 굳은 얼굴로 카메라를 보고 있었다.\n\n'
  '나는 그를 총리로 불렀고, 그는 내 뒤를 이어 그 자리에 앉았다. 전쟁도, 패배도, 광장의 붉은 깃발도 그가 고른 것만은 아니었다. 그가 짊어진 짐의 절반은 내가 넘겨준 것이었다. 그는 끝까지 다른 사람의 이름을 대지 않았다고 했다. 그런 사람이었다.\n\n'
  '한 번이면 충분하다고 생각했다. 그날 이후로 다시는 친구를 그렇게 보내지 않겠다고 다짐했다. 그런데 나는 또 아무것도 하지 못했다. 나의 무능이 노무현에 이어 또 한 사람을 보냈다.\n\n'
  '가슴이 아파온다.\n부족한 선배라 미안한 감정뿐이다.',
  '운명이다.'),
 7497: ('판문점의 탁자', 'GFX_TFRKPHN_imp_gavel',
  '탁자는 그대로였다. 군사분계선이 탁자 한가운데를 지나는 그 파란 건물 안의 탁자. 위원회 대표단은 그 위에 평화협정 초안 서른두 쪽을 내려놓았다.\n\n'
  '북쪽 대표단장은 초안을 넘겨 보지 않았다. 그는 위원회가 정말로 서울을 쥐고 있는지, 군이 위원회의 말을 듣는지부터 물었다. 위원회 대표는 정치위원 제도와 적위대를 설명했다. 북쪽 대표는 고개를 끄덕였지만 펜을 들지 않았다.\n\n'
  '두 번째 회담에서 북쪽은 조건을 하나 내놓았다. 군사 고문단을 서울에 보내겠다는 것이었다. 위원회 대표는 답을 미루고 서울로 돌아왔다.',
  '고문단 문제는 위원회가 정한다.'),
}
ev = ['# [안내] 국가비상위원회 중점 사건 7494~7497. tools/nec_tree/build.py 가 만든다.', 'add_namespace = tfrkphn', '']
L = ['l_korean:', ' # [안내] 국가비상위원회 중점 트리와 사건. tools/nec_tree/build.py 가 만든다. 설명은 Claude가 쓴 글.']
for k, (t, pic, d, a) in EV.items():
    ev.append(f'country_event = {{\n\tid = tfrkphn.{k}\n\ttitle = tfrkphn.{k}.t\n\tdesc = tfrkphn.{k}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{k}.a }}\n}}\n')
    L += [f' tfrkphn.{k}.t:0 "{t}"', f' tfrkphn.{k}.d:0 "{esc(d)}"', f' tfrkphn.{k}.a:0 "{a}"']
open(R + 'events/TFRKPHN_nec_tree_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(ev))
for i, x, y, cost, icon, pre, name, desc, eff, avail in F:
    L += [f' TFRKPHN_nec_{i}:0 "{name}"', f' TFRKPHN_nec_{i}_desc:0 "{esc(desc)}"']
L += [' TFRKPHN_nec_decree:0 "위원회 결정문 통치"', ' TFRKPHN_nec_plan:0 "벽에 붙은 계획"',
      ' TFRKPHN_nec_free_care:0 "무상의료와 무상교육"', ' TFRKPHN_nec_redguard:0 "적위대"',
      ' TFRKPHN_nec_decree_desc:0 "헌법 대신 위원회 결정문이 나라를 다스립니다."',
      ' TFRKPHN_nec_plan_desc:0 "생산 목표는 위원회가 정하고, 공장은 보고서의 숫자를 맞춥니다. 선반의 물건은 그 숫자를 따라오지 않습니다."',
      ' TFRKPHN_nec_free_care_desc:0 "병원비와 등록금이 사라졌습니다. 대기표는 사라지지 않았습니다."',
      ' TFRKPHN_nec_redguard_desc:0 "예비군은 적위대가 되었습니다. 동네마다 무기고 열쇠를 쥔 사람이 바뀌었습니다."']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§' for ch in s), s
open(R + 'localisation/korean/TFRKPHN_nec_tree_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')

# ── 늦어도 2028년 4월 25일에는 갈라진다 ──
ON = '''# [안내] 위원회 통치기의 끝. 「두 번째 명단」을 찍지 않아도 2028년 4월 25일에 7471 이 뜬다 (대아대전 2028년 중반). tools/nec_tree/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = {
				limit = { has_country_flag = TFRKPHN_ljh_nec_rule date > 2028.4.25 NOT = { has_country_flag = TFRKPHN_nec_list_sent } }
				set_country_flag = TFRKPHN_nec_list_sent
				country_event = { id = tfrkphn.7501 }
				country_event = { id = tfrkphn.7471 days = 7 }
			}
			# 전쟁이 시작되고 60일 뒤 대한민국 쪽에 7510 양산의 국화 (사용자 14시 24분)
			if = {
				limit = { has_country_flag = TFRKPHN_ljh_cw country_exists = ROK has_war_with = ROK NOT = { has_country_flag = TFRKPHN_nec_lny_seen } }
				set_country_flag = TFRKPHN_nec_lny_seen
				set_global_flag = TFRKPHN_lny_gone
				country_event = { id = tfrkphn.7510 days = 60 }
			}
			# 갈라진 뒤 구국군 쪽 대한민국에 7502 부산의 연단 (위원회를 고른 판에서도 대한민국 쪽에 뜬다)
			if = {
				limit = { has_country_flag = TFRKPHN_ljh_standoff NOT = { has_country_flag = TFRKPHN_nec_busan_seen } }
				set_country_flag = TFRKPHN_nec_busan_seen
				country_event = { id = tfrkphn.7502 days = 6 }
			}
		}
	}
}
'''
open(R + 'common/on_actions/TFRKPHN_nec_tree_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(ON)
print('ok', len(F), 'focuses')

# 사건 그림 등록 (7510 운명: 사용자 사진을 500x250 으로 자르고 tools/event_filter.py 를 얹은 것)
open(R + 'interface/TFRKPHN_nec_tree.gfx', 'w', encoding='utf-8', newline='\n').write(
    'spriteTypes = {\n\tspriteType = {\n\t\tname = "GFX_TFRKPHN_nec_fate"\n\t\ttexturefile = "gfx/event_pictures/TFRKPHN_nec_fate.png"\n\t}\n}\n')
