# 조원진 트리: 63일짜리 중점을 모두 35일로 줄이고, 줄어든 시간만큼 중점 18개를 더한다 (2026-12-03 사용자
# "조원진 전부 63일임 전부 35일로하고 중점을늘려", 세 시기 고르게 18개, 절반만 사건).
#   조원진 시기 j1~j6 (x 20, 22 / y 7~9, 새 헌법 뒤), 김진태 시기 t1~t6 (x 4, 6 / y 13~15, 대통령 선거 뒤),
#   김문수 시기 m1~m6 (x 26, 28 / y 13~15, 압승 뒤). 사건 7410~7418. 글은 Claude 가 씀.
# 다시 돌려도 된다: 표시(# cho_more)가 붙은 중점 덩어리를 지우고 다시 넣는다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# cho_more'
FOCUS = 'common/national_focus/TFRKPHN_cho_focus.txt'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

JO_AV = 'available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }'
KP = 'if = { limit = { has_country_flag = TFRKPHN_kp_init NOT = { has_country_flag = TFRKPHN_kp_closed } } custom_effect_tooltip = TFRKPHN_more_kp_tt hidden_effect = { add_to_variable = { TFRKPHN_kp_real = 2 } add_to_variable = { TFRKPHN_kp_show = 4 } TFRKPHN_kp_refresh = yes } }'
FACTORY = '''random_owned_controlled_state = {
				limit = { is_core_of = ROOT free_building_slots = { building = industrial_complex size > 0 include_locked = yes } }
				add_building_construction = { type = industrial_complex level = 1 instant_build = yes }
			}'''
INFRA = '''random_owned_controlled_state = {
				limit = { is_core_of = ROOT free_building_slots = { building = infrastructure size > 0 } }
				add_building_construction = { type = infrastructure level = 1 instant_build = yes }
			}'''

# (id, 이름, 설명, x, y, 앞 중점, 그림 아이콘, 보상, 사건 번호 또는 None, 갈래)
F = [
    ('j1', '참전 용사의 날', '해협에서 돌아온 군인들을 처음으로 광장에 부릅니다.', 20, 7, 'TFRKPHN_cho_12', 'GFX_goal_generic_military_sphere', '', 7410, 'jo'),
    ('j2', '향토예비군 재건', '전쟁 뒤 흩어진 예비군을 다시 묶습니다.', 20, 8, 'j1', 'GFX_goal_generic_army_doctrines', 'army_experience = 15\n\t\t\tadd_manpower = 20000', None, 'jo'),
    ('j3', '새 교과서', '국정 한국사 교과서가 교실에 배달됩니다.', 20, 9, 'j2', 'GFX_goal_generic_propaganda', '', 7411, 'jo'),
    ('j4', '돌아온 공장', '중국에 나가 있던 공장들을 불러들입니다.', 22, 7, 'TFRKPHN_cho_12', 'GFX_goal_generic_production', FACTORY, None, 'jo'),
    ('j5', '태극기 마을', '국기를 단 마을에 길을 먼저 깝니다.', 22, 8, 'j4', 'GFX_goal_generic_national_unity', '', 7412, 'jo'),
    ('j6', '국방 성금', '전쟁 빚을 갚고 군을 다시 세울 성금을 모읍니다.', 22, 9, 'j5', 'GFX_goal_generic_more_war_support', 'add_war_support = 0.03\n\t\t\tadd_political_power = 50', None, 'jo'),
    ('t1', '검찰총장의 의자', '새 검찰총장에게 서류철 세 개를 건넵니다.', 4, 13, 'TFRKPHN_cho_21', 'GFX_goal_generic_political_pressure', '', 7413, 'kjt'),
    ('t2', '재벌 세무조사', '재벌 계열사의 밀린 세금을 받아 냅니다.', 4, 14, 't1', 'GFX_goal_generic_consumer_goods', 'add_political_power = 40\n\t\t\tadd_stability = -0.01', None, 'kjt'),
    ('t3', '밤길 안심', '밤마다 골목에 순찰차를 두 번씩 보냅니다.', 4, 15, 't2', 'GFX_goal_generic_secret_police', '', 7414, 'kjt'),
    ('t4', '강원의 사람들', '춘천 시절부터 함께한 사람들을 정부에 들입니다.', 6, 13, 'TFRKPHN_cho_21', 'GFX_goal_generic_political_reform', 'add_political_power = 50', None, 'kjt'),
    ('t5', '국민 체력장', '고등학생들이 군장을 메고 운동장을 걷습니다.', 6, 14, 't4', 'GFX_goal_generic_allies_build_infantry', '', 7415, 'kjt'),
    ('t6', '동계 체전', '강원에서 전국 동계 체전을 크게 엽니다.', 6, 15, 't5', 'GFX_goal_generic_national_unity', 'add_stability = 0.02\n\t\t\tadd_political_power = 30', None, 'kjt'),
    ('m1', '공장 밥', '하청 노동자에게도 원청의 식당 문을 엽니다.', 26, 13, 'TFRKPHN_cho_k21', 'GFX_goal_generic_consumer_goods', '', 7416, 'kmu'),
    ('m2', '노사정 대타협', '노동계, 경영계, 정부가 한 탁자에 앉습니다.', 26, 14, 'm1', 'GFX_goal_generic_construct_civ_factory', FACTORY, None, 'kmu'),
    ('m3', '반값 아파트', '땅은 나라가 갖고 집만 절반 값에 팝니다.', 26, 15, 'm2', 'GFX_goal_generic_construction', '', 7417, 'kmu'),
    ('m4', '야학의 부활', '공단의 밤에 다시 야학이 열립니다.', 28, 13, 'TFRKPHN_cho_k21', 'GFX_goal_generic_scientific_exchange', 'add_stability = 0.01\n\t\t\tadd_political_power = 40', None, 'kmu'),
    ('m5', '경기의 길', '도지사 시절 미뤄 둔 도로를 마저 깝니다.', 28, 14, 'm4', 'GFX_goal_generic_construct_infrastructure', INFRA + '\n\t\t\t' + INFRA, None, 'kmu'),
    ('m6', '청년 전역병', '전역병을 먼저 뽑는 회사에 월급의 삼분의 일을 대 줍니다.', 28, 15, 'm5', 'GFX_goal_generic_more_war_support', '', 7418, 'kmu'),
]

def fid(k): return k if k.startswith('TFRKPHN_') else f'TFRKPHN_cho_{k}'

KJT_SHOW = 'OR = { has_country_flag = TFRKPHN_kjt_route AND = { has_country_flag = TFRKPHN_cho_heir_named NOT = { has_country_flag = TFRKPHN_kmu_route } } }'
def focus_block(k, nm, ds, x, y, pre, icon, rew, ev, era):
    L = [f'\tfocus = {{\t{MARK} {nm}', f'\t\tid = {fid(k)}']
    if era == 'jo': L.append('\t\tallow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }')
    if era == 'kjt': L.append(f'\t\tallow_branch = {{ {KJT_SHOW} }}')
    if era == 'kmu': L.append('\t\tallow_branch = { has_country_flag = TFRKPHN_kmu_route }')
    L += [f'\t\ticon = {icon}', f'\t\tx = {x}', f'\t\ty = {y}', '\t\tcost = 5\t# 35일', f'\t\tprerequisite = {{ focus = {fid(pre)} }}']
    if era == 'jo': L.append('\t\t' + JO_AV)
    L += ['\t\tai_will_do = { factor = 1 }', '\t\tcompletion_reward = {']
    if rew: L.append('\t\t\t' + rew)
    if ev: L.append(f'\t\t\tcustom_effect_tooltip = TFRKPHN_more_ev_tt\n\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.{ev} days = 3 }} }}')
    L += ['\t\t}', '\t}']
    return '\n'.join(L) + '\n'

# 사건 선택지 효과
OPT = {
    7410: 'add_war_support = 0.05\n\t\tadd_stability = 0.02',
    7411: 'add_political_power = 40\n\t\tadd_war_support = 0.03\n\t\tadd_stability = -0.01',
    7412: 'add_stability = 0.03',
    7413: 'add_political_power = 60\n\t\t' + KP,
    7414: 'add_stability = 0.04',
    7415: 'add_war_support = 0.04\n\t\tadd_manpower = 10000',
    7416: 'add_stability = 0.03',
    7417: 'add_stability = 0.04\n\t\tadd_political_power = -30',
    7418: 'add_war_support = 0.03\n\t\tadd_manpower = 15000',
}
PIC = {7410: 'GFX_TFRKPHN_ph_7076', 7411: 'GFX_TFRKPHN_chop_7203', 7412: 'GFX_TFRKPHN_ph_7277', 7413: 'GFX_TFRKPHN_ph_7287',
       7414: 'GFX_TFRKPHN_ph_7263', 7415: 'GFX_TFRKPHN_ph_7294', 7416: 'GFX_TFRKPHN_ph_7300', 7417: 'GFX_TFRKPHN_ph_7275', 7418: 'GFX_TFRKPHN_ph_7290'}

E = {}
E[7410] = ('돌아온 사람들', '이긴 전쟁만 기억하는 나라는 다음 전쟁에서 진다.', """유월 첫 토요일, 서울 시청 앞 광장에 접이식 의자 삼천 개가 깔렸다. 해협 전쟁에서 돌아온 참전 군인들을 위한 첫 기념식이었다. 패전 뒤 두 해 동안 정부는 이런 자리를 만들지 않았다. 진 전쟁의 군인을 불러 모으면 진 것을 다시 떠올리게 된다는 이유였다.

조원진은 그 이유를 받아들이지 않았다. 그는 국가보훈처 차장을 불러 참전 군인 명부를 가져오라고 했다. 명부에는 이름이 사만 이천 개 있었고, 그 가운데 연금을 받는 사람은 열에 하나도 되지 않았다. 다친 몸으로 전역한 사람들은 심사를 기다리다 지쳐 서류를 내지 않았다.

기념식에서 대통령은 연설 대신 이름을 불렀다. 각 군에서 한 사람씩, 의족을 한 해병 하사와 화상 자국이 남은 공군 정비사와 함정에서 귀를 다친 수병이 단상으로 올라왔다. 대통령은 그들에게 훈장 대신 보훈 연금 증서를 건넸다. 그날부터 참전 군인은 심사 없이 연금을 받게 되었고, 다친 사람에게는 치료비가 따로 나왔다.

박수는 길지 않았다. 의자에 앉은 사람 대부분이 군복 대신 작업복이나 낡은 양복을 입고 왔고, 서로 아는 얼굴을 찾느라 고개를 돌리고 있었다. 식이 끝난 뒤에도 그들은 한참 동안 광장을 떠나지 않았다. 같은 배를 탔던 사람들이 처음으로 한자리에 모인 것이었다.

그날 밤 한 방송사는 기념식 장면 뒤에 연금 예산이 한 해 칠천억 원이 넘는다는 기획재정부의 추산을 붙였다. 다음 날 아침 그 방송사의 시청자 게시판에는 그 숫자보다 긴 글이 수백 개 올라왔다.""")
E[7411] = ('새 교과서', '아이들은 진 전쟁부터 배운다.', """삼월 개학 날, 전국 고등학교 교실에 새 한국사 교과서가 배달되었다. 국정으로 바뀐 첫 교과서였다. 표지는 짙은 남색이었고, 맨 뒤의 백오십 쪽은 해협 전쟁과 그 앞의 수십 년을 다루었다.

교육부는 집필진 명단을 끝내 밝히지 않았다. 대신 감수 위원 명단에는 퇴역 장성 셋과 탈북자 출신 연구원 둘의 이름이 올랐다. 새 교과서는 중국을 처음으로 적국이라 불렀다. 지난 교과서가 이웃 나라라고 적었던 자리였다. 전쟁 단원에는 해협에서 가라앉은 배들의 이름이 한 쪽 가득 실렸다.

교사들의 반응은 갈렸다. 서울의 한 고등학교 역사 교사 모임은 국정 교과서로는 수업을 하지 않겠다는 성명을 냈고, 교육청은 성명에 이름을 올린 교사 열네 명을 다른 학교로 보냈다. 지방의 한 교사는 기자에게 새 교과서의 전쟁 단원이 지난 것보다 정확한 부분도 있다고 말했다. 그 교사는 다음 날 같은 기자에게 다시 전화해 자기 이름을 빼 달라고 했다.

학생들은 생각보다 조용했다. 수능에 나오느냐가 먼저였고, 학원 강사들은 개학 첫 주에 새 교과서 요약집을 찍어 냈다. 요약집 표지에는 적국이라는 낱말이 붉은 글씨로 크게 박혀 있었다.

학기 말 교육부가 발표한 설문에서 고등학생의 칠십일 퍼센트가 중국을 가장 위협적인 나라로 꼽았다. 두 해 전 같은 설문에서는 삼십사 퍼센트였다. 발표 자료에는 설문을 학교 수업 시간에 했다는 사실이 각주로 적혀 있었다. 그 각주를 기사에 옮긴 신문은 두 곳뿐이었다.""")
E[7412] = ('태극기 마을', '깃대 하나에 길 하나.', """경북의 한 산골 마을 이장은 군청에서 온 공문을 두 번 읽었다. 대문에 태극기를 단 집이 열에 일곱을 넘으면 그 마을에 농로 포장비와 마을 회관 수리비를 먼저 내준다는 내용이었다. 정부는 이 사업을 태극기 마을이라 불렀다.

이장은 그날 저녁 마을 방송으로 공문을 읽었다. 다음 날 아침 읍내 철물점의 깃대가 동났다. 서른두 가구 가운데 스물아홉 가구가 대문에 국기를 달았고, 남은 세 가구 가운데 둘은 집주인이 도시의 자식 집에 가 있었다. 마지막 한 집은 교회 장로의 집이었는데, 그는 국기는 이미 마음에 걸려 있다며 깃대를 사지 않았다.

석 달 뒤 마을 앞 흙길에 아스팔트가 깔렸다. 경운기가 진흙에 빠지던 길이었다. 포장 공사를 하던 날 마을 노인들은 길가에 돗자리를 펴고 막걸리를 돌렸고, 군수가 와서 테이프를 잘랐다. 그 사진은 도청 소식지 표지에 실렸다.

전국에서 태극기 마을로 지정된 곳은 그해에만 육천 곳을 넘었다. 국기 공장들은 야간 작업을 시작했고, 한 공장은 중국산 원단을 쓰지 않는다는 문구를 깃대 포장지에 새로 찍었다. 야당 의원 한 명은 국회에서 이 사업이 국기를 돈으로 사는 일이라고 비판했지만, 그 의원의 지역구에도 태극기 마을이 열한 곳 생겼다.

다음 해 광복절 아침, 그 마을에서는 깃대를 사지 않았던 장로의 집 대문에도 국기가 걸려 있었다. 누가 달았는지는 아무도 묻지 않았다. 장로도 그 국기를 내리지 않았다.""")
E[7413] = ('검찰총장의 의자', '법 앞에서는 모두 같다.', """새 검찰총장의 취임식은 대검찰청 대강당이 아니라 작은 회의실에서 열렸다. 의자는 열두 개였고, 대통령은 그 가운데 하나에 앉았다. 검사 출신 대통령이 총장 취임식에 직접 온 것은 처음이었다.

김진태는 축사를 읽지 않았다. 그는 회의실 탁자 위에 서류철 세 개를 올려놓았다. 하나는 지난 정부 때 수사가 멈춘 사건 목록이었고, 하나는 재벌 계열사의 세금 체납 목록이었고, 마지막 하나는 비어 있었다. 대통령은 앞의 둘은 끝까지 하라고 했고, 마지막 것은 총장이 채우라고 했다. 거기에는 여당 사람의 이름이 들어가도 된다고 덧붙였다.

석 달 동안 기소된 사람은 백열 명이었다. 그 가운데 여당 지방 의원이 아홉 명, 전직 차관이 한 명 있었다. 신문들은 성역 없는 수사라고 썼고, 대통령 지지율은 다섯 포인트 올랐다. 시장 상인들은 저녁 뉴스에서 수갑을 찬 공무원을 볼 때마다 혀를 찼다.

빈 서류철에 어떤 이름이 들어가고 어떤 이름이 빠지는지는 총장만 알았다. 야당 대표의 보좌관 둘이 정치 자금 사건으로 불려 갔을 때, 그것이 성역 없는 수사인지 다른 무엇인지를 두고 신문들의 말이 처음으로 갈렸다. 기소된 백열 명 가운데 대통령과 오래 일한 사람은 한 명도 없었다. 그것을 따진 기사는 지방지 한 곳에만 실렸다.

총장실의 새 의자는 등받이가 낮았다. 총장은 기자들에게 오래 앉아 있을 생각이 없어서 고른 의자라고 했다. 그는 임기를 다 채웠고, 빈 서류철은 다음 총장에게 그대로 넘어갔다.""")
E[7414] = ('밤길 안심', '밤이 조용하면 낮도 조용하다.', """그해 봄 경찰청은 전국 지구대에 순찰을 두 배로 늘리라는 지시를 내렸다. 밤 열 시부터 새벽 네 시까지, 골목마다 순찰차가 두 번씩 지나가야 했다. 경찰관 일만 명이 새로 뽑혔고, 그 가운데 절반은 해협 전쟁에서 돌아온 전역병이었다.

여름이 되자 숫자가 나왔다. 강도는 사십 퍼센트, 빈집털이는 삼십 퍼센트 줄었다. 대통령은 숫자를 발표하는 자리에 경찰청장 대신 서울 관악구의 한 편의점 점주를 불렀다. 밤마다 혼자 가게를 지키던 그녀는 요즘은 새벽 두 시에 순찰차가 문 앞에 서서 커피를 사 간다고 했다. 객석에서 웃음이 났다.

밤거리는 정말로 조용해졌다. 대학가 술집은 자정이 넘으면 문을 닫았고, 공원의 거리 공연은 허가증을 받아야 했다. 허가 없는 집회는 사람이 셋만 모여도 해산되었다. 경찰은 이것을 생활 질서라고 불렀고, 대부분의 사람은 그 둘을 따로 구분하지 않았다.

한 시민 단체는 순찰이 늘어난 뒤 불심 검문이 세 배로 늘었다는 자료를 냈다. 자료는 인터넷 게시판에 잠깐 돌다가 사라졌다. 같은 주에 한 여성 단체는 밤길이 안전해졌다며 정부에 감사패를 보냈고, 그 소식은 아홉 시 뉴스에 나왔다.

가을에 나온 여론조사에서 밤길이 안전하다고 답한 사람은 일흔여덟 퍼센트였다. 조사가 시작된 뒤 가장 높은 숫자였다. 관악구의 그 편의점 유리문에는 순찰차가 지나가는 시간표가 붙었다. 점주는 그 시간에 맞춰 커피를 미리 내려 두었다. 같은 동네의 한 대학생은 그 시간표를 보고 집에 가는 길을 바꾸었다.""")
E[7415] = ('국민 체력장', '튼튼한 아이가 나라를 지킨다.', """교육부와 국방부가 함께 낸 공문은 짧았다. 올해부터 고등학교 이 학년은 국민 체력장을 치른다. 오래달리기, 턱걸이, 던지기, 그리고 새로 들어간 종목 하나, 군장을 메고 이 킬로미터 걷기였다. 점수는 대학 입시에 들어가지 않았지만 군에 갈 때 보직을 정하는 데 쓰였다.

첫 시험 날, 강원 춘천의 한 고등학교 운동장에는 학부모 수십 명이 나와 철망 너머로 아이들을 지켜보았다. 군장은 근처 부대에서 빌려 온 것이었고, 무게는 십 킬로그램이었다. 한 학생은 결승선 앞에서 주저앉았다가 친구 둘의 부축을 받고 다시 일어섰다. 그 장면을 찍은 영상은 하루 만에 조회 수 이백만을 넘었다.

대통령은 그 영상을 국무회의에서 틀었다. 그는 전쟁에 진 나라의 아이들은 더 튼튼해야 한다고 말했다. 국무위원들은 고개를 끄덕였고, 교육부 장관은 내년부터 일 학년도 시험을 보게 하겠다고 했다.

모두가 반기지는 않았다. 몸이 약한 아이를 둔 부모들은 병원 진단서를 떼러 갔고, 진단서를 내는 학생이 한 학급에 서넛씩 나왔다. 교육부는 이듬해 진단서 양식을 바꾸어 군의관의 확인을 받게 했다. 한 교원 단체는 학교가 훈련소가 되어 간다는 성명을 냈지만, 성명보다 영상이 더 많이 퍼졌다.

해가 바뀌자 동네 운동 시설마다 고등학생 회원이 늘었다. 학원가에는 체력장 대비반이 생겼고, 첫 달 수강료는 수학 학원과 같았다. 춘천의 그 학생은 이듬해 같은 운동장에서 결승선을 혼자 넘었고, 그 영상은 아무도 찍지 않았다.""")
E[7416] = ('공장 밥', '같은 밥을 먹어야 같은 편이 된다.', """김문수 대통령의 첫 지방 일정은 경남 창원의 한 조선 기자재 공장이었다. 대통령은 사장실이 아니라 공장 식당으로 곧장 갔다. 점심 차림은 돼지고기 김치찌개와 콩나물무침이었다. 그는 식판을 들고 줄 맨 뒤에 섰다.

식탁에서 그는 노동자들에게 임금을 묻지 않았다. 대신 하청 노동자와 정규직이 같은 식당에서 밥을 먹는지를 물었다. 아니었다. 하청 노동자들은 공장 밖 함바집에서 따로 먹었다. 대통령은 그 자리에서 사장에게 다음 주부터 같은 식당을 쓰게 할 수 있겠느냐고 물었다. 사장은 고개를 끄덕였고, 식당 아주머니는 밥을 더 지어야겠다며 웃었다.

한 달 뒤 고용노동부는 원청 기업의 식당과 휴게실과 샤워실을 하청 노동자에게도 열도록 하는 지침을 냈다. 법이 아니라 지침이었지만, 지침을 따르지 않는 회사는 정부 발주 사업에서 감점을 받았다. 석 달 사이 대기업 공장 이백여 곳이 식당 문을 열었다.

노동계의 반응은 엇갈렸다. 한 금속 노조 지부장은 밥 한 끼로 임금 격차를 덮으려 한다고 비판했다. 다른 지부의 하청 노동자들은 처음으로 정규직과 같은 반찬을 먹었다며 식판 사진을 찍어 올렸다. 그 사진은 대통령이 나온 사진보다 많이 퍼졌다.

창원 공장의 식당 벽에는 대통령이 다녀간 날의 사진이 걸렸다. 사진 아래에는 그날의 차림이 적혀 있었다. 식당 아주머니는 그 차림을 매주 목요일마다 냈다. 하청 노동자들은 그날을 대통령 밥 먹는 날이라고 불렀다.""")
E[7417] = ('반값 아파트', '집은 사는 것이 아니라 사는 곳이다.', """국토교통부가 발표한 계획의 이름은 길었지만 사람들은 그것을 반값 아파트라고 불렀다. 땅은 나라가 가지고 건물만 판다. 분양가는 주변 시세의 절반, 대신 되팔 때는 나라에 판다. 첫 단지는 경기 시흥의 옛 군부대 터에 들어서기로 했다.

청약 첫날 신청자는 칠십이만 명이었다. 공급 물량은 삼천 가구였다. 신청 누리집이 세 시간 동안 멈췄고, 정부는 접수를 이틀 더 늘렸다. 신청자의 절반 넘게 삼십 대였고, 열에 셋은 해협 전쟁에 다녀온 전역병이었다. 정부는 전역병에게 가점을 주었다.

야당과 경제학자들은 계산을 들이밀었다. 땅값을 나라가 떠안으면 그 돈은 결국 세금이라는 것이었다. 건설 업계는 민간 분양이 줄어든다며 반발했다. 대통령은 기자 회견에서 계산은 맞다고 인정했다. 그는 그 계산을 다 하고도 집이 필요한 사람이 있으면 나라가 지어야 한다고 했다.

당첨자 발표 날, 시흥 견본 주택 앞에는 아침부터 줄이 섰다. 당첨된 한 부부는 결혼한 지 육 년 만에 처음으로 이사 걱정 없는 집을 얻었다고 말했다. 떨어진 사람들은 다음 단지가 어디에 서는지를 물었다. 정부는 다음 해까지 열두 곳을 더 짓겠다고 발표했다.

그해 말 수도권 아파트값 상승률은 한 해 전의 절반으로 줄었다. 반값 아파트 때문인지 금리 때문인지는 경제학자마다 말이 달랐다. 시흥의 첫 단지 공사장 가림막에는 입주 예정일이 커다랗게 적혀 있었다. 당첨된 부부는 주말마다 그 앞을 지나가며 날짜를 사진으로 찍었다.""")
E[7418] = ('청년 전역병', '싸운 사람에게 먼저 일자리를.', """해협 전쟁이 끝나고 세 해가 지났지만 전역병의 실업률은 또래보다 두 배 높았다. 회사들은 이력서에 적힌 복무 기간을 공백으로 읽었다. 전쟁에서 다친 사람들은 면접장 계단 앞에서 돌아서기도 했다.

정부는 전역병 고용법을 만들었다. 공공 기관과 대기업은 신입 사원의 일정 비율을 전역병으로 뽑아야 했고, 그것을 채운 중소기업에는 한 사람 월급의 삼분의 일을 두 해 동안 나라가 대 주었다. 직업 훈련 학교 열두 곳이 옛 부대 막사에 문을 열었다. 용접, 전기, 중장비, 그리고 무인기 정비 과정이 있었다.

첫 수료식은 경기 연천의 옛 포병 부대에서 열렸다. 대통령은 수료생들에게 젊은 시절 학력을 숨기고 공장에 들어가 기술 자격증을 하나씩 땄던 이야기를 했다. 앞줄에는 해협에서 손가락 두 개를 잃은 해병이 앉아 있었다. 그는 그날 중장비 면허증을 받았다.

모든 회사가 반긴 것은 아니었다. 몇몇 대기업은 전역병을 뽑는 대신 부담금을 내는 쪽을 골랐고, 그 명단이 신문에 실리자 불매 운동이 일었다. 부담금을 낸 회사 가운데 한 곳은 한 달 만에 방침을 바꾸었다. 다른 한 곳은 광고를 늘렸다.

한 해 뒤 전역병 실업률은 또래와 비슷해졌다. 연천의 훈련 학교 정문에는 아직 부대 이름이 새겨진 돌이 서 있었다. 학교는 그 돌을 치우지 않았다. 수료생들은 졸업 사진을 찍을 때마다 그 돌 앞에 섰다. 사진 속 사람들 가운데 군복을 입은 사람은 없었지만, 줄을 서는 모양은 모두 같았다.""")

def y(s): return '\\n\\n'.join(p.strip().replace('\n', ' ') for p in s.strip().split('\n\n')).replace('"', '\\"')

if __name__ == '__main__':
    t = rd(FOCUS)
    # 1) 63일(cost 9)을 모두 35일(cost 5)로
    t, n9 = re.subn(r'\n\t\tcost = 9(\t[^\n]*)?\n', '\n\t\tcost = 5\t# 35일 (cho_more.py)\n', t)
    # 2) 새 중점 18개
    t = re.sub(r'\tfocus = \{\t' + re.escape(MARK) + r'.*?\n\t\}\n', '', t, flags=re.S)
    a = '\t# Korea Plus 원본의 국방개혁 가지'
    assert t.count(a) == 1
    t = t.replace(a, ''.join(focus_block(*f) for f in F) + a)
    # 3) 김진태 가지는 김진태를 고른 뒤에만 보인다 (사용자 "김진태 중점 숨기고 후보자에따라 중점계통도 달라지게")
    old = '\t\tallow_branch = { NOT = { has_country_flag = TFRKPHN_kmu_route } }\t# 김문수를 고르면 숨는다 (kmu_build.py)\n'
    new = f'\t\tallow_branch = {{ {KJT_SHOW} }}\t# 김진태를 고른 뒤에만 보인다 (cho_more.py)\n'
    if old in t: t = t.replace(old, new)
    assert new in t
    wr(FOCUS, t)
    p = 'events/TFRKPHN_cho2_events.txt'; e = rd(p)
    a = '\t\tcustom_effect_tooltip = TFRKPHN_kjt_route_tt\n'
    if MARK not in e:
        assert e.count(a) == 1
        e = e.replace(a, a + f'\t\tset_country_flag = TFRKPHN_kjt_route\t{MARK} 김진태 가지를 연다\n\t\tmark_focus_tree_layout_dirty = yes\n')
        b = '\t\t\tset_country_flag = TFRKPHN_cho_heir_named\t# cho_succ'
        assert e.count(b) == 1
        e = e.replace(b, f'\t\t\tset_country_flag = TFRKPHN_kjt_route\t{MARK}\n\t\t\tmark_focus_tree_layout_dirty = yes\n' + b)
        wr(p, e)
    ev = ['# [안내] 조원진 트리에 더한 중점의 사건 (7410~7418). tools/cho_more.py 가 만든다. 글은 Claude 가 씀.', 'add_namespace = tfrkphn']
    for n, (tt, a_, d) in E.items():
        ev.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = {PIC[n]}\n\tis_triggered_only = yes\n\toption = {{\n\t\tname = tfrkphn.{n}.a\n\t\t{OPT[n]}\n\t}}\n}}')
    wr('events/TFRKPHN_cho_more_events.txt', '\n'.join(ev) + '\n')
    L = ['l_korean:', ' # [안내] 조원진 트리에 더한 중점 18개와 사건 7410~7418 (2026-12-03). Claude 가 쓴 글. tools/cho_more.py 가 만든다.']
    for k, nm, ds, *_ in F:
        L.append(f' {fid(k)}:0 "{nm}"'); L.append(f' {fid(k)}_desc:0 "{ds}"')
    for n, (tt, a_, d) in E.items():
        L += [f' tfrkphn.{n}.t:0 "{tt}"', f' tfrkphn.{n}.d:0 "{y(d)}"', f' tfrkphn.{n}.a:0 "{a_}"']
    L.append(' TFRKPHN_more_ev_tt:0 "사흘 뒤 이 일에 관한 사건이 일어납니다."')
    L.append(' TFRKPHN_more_kp_tt:0 "실제 민심 §G+2§!, 발표 지지율 §G+4§!"')
    wr('localisation/korean/TFRKPHN_cho_more_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    print('ok cost9->5:', n9, 'focus', len(F), 'events', len(E), [len(y(E[n][2]).replace('\\n', '')) for n in E])
