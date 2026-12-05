# 국가비상위원회 중점 트리 TFRKPHN_nec_tree (사용자 2026-12-05 13시 28분~32분):
#   "대충 대아대전이 28,9로", "위원회 통치기"(를 늘린다), "28중반으로해", "중점은 민노당 주장 참고" -> "민중민주당이야", "통진당쪽도 참고".
# 7470 국가비상위원회 출범 때 이 트리를 불러온다 (tools/ljh_pre/build.py 의 TFRKPHN_ljh_nec_rule).
# 마지막 중점 「두 번째 명단」(2028년 3월부터 고를 수 있음)이 14일 뒤 7471 을 부른다 -> 갈라짐 -> 45일 대치 -> 2028년 중반 대아대전.
# 중점을 늦게 찍어도 2028년 4월 25일이 되면 7471 이 저절로 뜬다 (TFRKPHN_nec_tree_on_actions).
# 참고한 주장 (확인한 것만):
#   민중민주당 (2016.11.5 창당): 생산력을 민중이 소유하는 민중민주주의, 반제국주의, 북과 즉각 평화협정, 외국군 완전 철수, 세계 반제 연대.
#   통합진보당 강령: 진보적 민주주의, 민중주권, 국가기간산업 국공유화, 재벌 해체, 국가보안법 폐지, 주한미군 철수,
#   휴전협정을 평화협정으로, 6.15와 10.4 선언에 따른 자주적 평화통일.
# 기준 (우공 루트와 같은 잣대, 사용자 2026-12-05 1시 2분): 실명 정당(민중민주당)과 권영길은 국가 강압 조치(헌법 정지, 언론 통제, 명단과 연행)까지 실명으로 쓴다.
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
  'add_stability = 0.05 add_manpower = 20000')
f('c3', 10, 3, 10, 'GFX_goal_generic_propaganda', [['c2']], '방송 감독관',
  '방송사와 신문사마다 위원회 감독관이 앉습니다. 뉴스 원고는 감독관의 서명을 받아야 나갑니다.',
  'add_war_support = 0.05 add_stability = 0.03')
f('c4', 10, 4, 10, 'GFX_goal_generic_secret_police', [['c3']], '첫 번째 명단',
  '참전 결정에 관여한 장관과 고위 관료, 재벌 총수들의 이름이 담긴 명단입니다. 명단에 오른 사람들은 연행되어 위원회 심사를 받습니다.',
  'add_political_power = 75 add_stability = -0.03 country_event = { id = tfrkphn.7494 days = 3 } country_event = { id = tfrkphn.7500 days = 40 }')
f('c5', 10, 5, 10, 'GFX_goal_generic_army_doctrines', [['c4'], ['f4']], '청년 장교들',
  '유신회의 청년 장교들이 대대와 연대를 맡습니다. 위원회는 그들의 충성을 믿지만, 그들이 누구에게 충성하는지는 아무도 묻지 않습니다.',
  'army_experience = 30 set_country_flag = TFRKPHN_nec_yusin_up')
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
  'add_stability = 0.03 add_war_support = 0.03')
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
  'add_stability = 0.05 add_political_power = -25')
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
  'army_experience = 20 set_country_flag = TFRKPHN_nec_officers')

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
  '외교부 청사의 회의실은 오래 비어 있었다. 위원회가 보낸 통보문은 두 쪽이었다. 이 땅에 남아 있는 모든 외국 군대는 아흐레 안에 떠나야 하고, 지난 정부들이 맺은 군사 협정은 오늘부로 끝난다.\n\n'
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
L += [' TFRKPHN_nec_decree:0 "위원회 결정문 통치"', ' TFRKPHN_nec_plan:0 "민중경제 3개년 계획"',
      ' TFRKPHN_nec_free_care:0 "무상의료와 무상교육"', ' TFRKPHN_nec_redguard:0 "적위대"',
      ' TFRKPHN_nec_decree_desc:0 "헌법 대신 위원회 결정문이 나라를 다스립니다."',
      ' TFRKPHN_nec_plan_desc:0 "생산 목표는 위원회가 정하고, 공장은 그 숫자를 따라갑니다."',
      ' TFRKPHN_nec_free_care_desc:0 "병원비와 등록금이 사라졌습니다."',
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
