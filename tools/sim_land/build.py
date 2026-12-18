# 심상정 트리: 국토개발 루트 17칸 + 2026 지선 루트 6칸 (사용자 그림 2026-12-18, 중점 이름은 사용자, 설명·효과는 Claude 임시).
# 설명은 정의당 제8회(2022) 지방선거 공약집(/home/claude/pledges/3ccd1759*)의 시도 공약을 참고해 Claude가 새로 씀.
# 다시 돌려도 된다: 표시 줄 사이를 지우고 다시 넣는다.
import re
R = '/home/claude/work/'
MK0, MK1 = '\t# >>> sim_land (tools/sim_land/build.py)', '\t# <<< sim_land'
PEO = 'add_to_variable = {{ TFRKPHN_sim_people = {v} }}'
CIV = '{s} = {{ add_building_construction = {{ type = industrial_complex level = 1 instant_build = yes }} }}'
INF = '{s} = {{ add_building_construction = {{ type = infrastructure level = 1 instant_build = yes }} }}'
FARM = '{s} = {{ TFRKPHN_sim_jt_farm2 = yes }}'
# (키, 이름, x, y, 앞 중점(AND 목록), cost, 효과, 툴팁 키 내용, 설명)
LAND = [
 ('n0', '대한민국 대전환', 27, 2, ['02'], 5, 'add_political_power = 50 ' + PEO.format(v=3),
  None, '서울과 수도권에 사람과 돈이 몰리는 동안 지방은 비어 갔습니다. 심상정 정부는 시도마다 그 지역이 스스로 고른 미래를 세우려 합니다. 일자리와 돌봄을 지역의 손에 쥐여 주는 것이 대전환의 시작입니다.'),
 ('n1', '돌봄특별시 인천', 23, 3, ['n0'], 3, 'add_stability = 0.02 ' + PEO.format(v=2), None,
  '인천은 돌봄을 일자리로 바꾸는 첫 도시가 됩니다. 돌봄 노동에 정당한 값을 치르는 고용보증수표를 들이고, 영흥화력발전소를 앞당겨 닫습니다.'),
 ('n2', '서울, 전면수정', 25, 3, ['n0'], 3, 'add_political_power = 30 ' + PEO.format(v=3), None,
  '서울시정을 처음부터 다시 씁니다. 친노동, 녹색, 성평등, 세입자, 돌봄의 눈으로 낡은 정책을 고칩니다. 특별시라는 이름이 누리던 몫은 지방과 나눕니다.'),
 ('n3', '같이 살자, 부산', 27, 3, ['n0'], 3, 'add_stability = 0.01 ' + PEO.format(v=2) + ' ' + INF.format(s=1409), None,
  '한 달 3만 원으로 병원비 걱정을 덜어 주는 부산형 건강보험을 들이고, 동부산의료원을 세웁니다. 아프거나 돌봄이 필요해도 혼자 버티지 않는 도시를 만듭니다.'),
 ('n4', '일할 맛 나는 생태대구', 29, 3, ['n0'], 3, PEO.format(v=2) + ' ' + FARM.format(s=1411), None,
  '산업재해와 저임금이 없는 일터를 대구시가 직접 챙깁니다. 시청에 노동국을 새로 두고, 기후위기에 맞서는 녹색 생태도시로 공단을 바꿉니다.'),
 ('n5', '모두의 도시 광주', 31, 3, ['n0'], 3, PEO.format(v=2) + ' ' + CIV.format(s=869), None,
  '광주는 청년이 떠나지 않는 도시가 되어야 합니다. 차별 없는 청년 일자리와 주거를 시가 책임지고, 오월의 도시답게 소외된 이웃을 먼저 챙깁니다.'),
 ('n6', '새로운 대안 그린경기!', 22, 4, ['n1'], 3, PEO.format(v=2) + ' ' + CIV.format(s=1041), None,
  '반의 반값 공공 아파트와 그린 리모델링으로 집값과 탄소를 함께 잡습니다. 출퇴근 길이 짧아지도록 대중교통을 늘리고, 접경지역은 평화와 생태의 땅으로 씁니다.'),
 ('n7', '과학수도 대전', 24, 4, ['n2'], 3, PEO.format(v=1) + ' add_tech_bonus = { name = TFRKPHN_sim_n7 bonus = 1 uses = 1 category = electronics }', None,
  '연구단지의 비정규직 연구원을 정규직으로 바꾸고, 지역 IT 노동자의 권익을 지킬 기구를 세웁니다. 과학자가 마음 놓고 연구하는 도시가 과학수도의 조건입니다.'),
 ('n8', '일하는 사람의 울산', 26, 4, ['n3'], 3, PEO.format(v=3) + ' ' + CIV.format(s=1410), None,
  '조선소와 자동차 공장의 하청 노동자도 원청 노동자와 같은 대우를 받게 합니다. 나눔과 돌봄이 있는 복지 도시를 노동자의 도시에서 먼저 시작합니다.'),
 ('n9', '공존도시 세종', 28, 4, ['n4'], 3, 'add_stability = 0.01 ' + INF.format(s=525), None,
  '모든 생명이 함께 사는 생태도시를 세종에서 시작합니다. 강제수용 방식의 택지개발을 멈추고, 도시와 농촌이 서로 기대어 사는 품앗이 공동체를 꾸립니다.'),
 ('na', '공존지역 강원도', 30, 4, ['n5'], 3, PEO.format(v=2) + ' ' + FARM.format(s=871), None,
  '녹색과 평화가 공존하는 강원을 만듭니다. 도내 버스를 완전 공영제로 바꾸고, 탄광 지역의 탄소중립 전환을 서두릅니다.'),
 ('nb', '민생정치 충청도', 24, 5, ['n7', 'n9'], 4, 'add_stability = 0.02 ' + PEO.format(v=2) + ' ' + CIV.format(s=525), None,
  '충북과 충남, 대전과 세종을 잇는 민생정치를 펼칩니다. 생활임금 조례와 노동안전보건 조례를 세우고, 석탄발전 대신 지역이 함께 소유하는 재생에너지로 갈아탑니다.'),
 ('nc', '노동이 당당한 경상도', 27, 5, ['n8', 'n4'], 4, PEO.format(v=3) + ' ' + CIV.format(s=870) + ' ' + CIV.format(s=1412), None,
  '경상도의 공단 노동자가 일하다 죽지 않도록 지자체가 근로감독 권한을 나눠 받습니다. 지역인재 채용 할당을 늘리고, 지역의 돈이 지역에 다시 돌게 하는 지역재투자법을 세웁니다.'),
 ('nd', '불평등 없는 정의로운 전라도', 30, 5, ['na'], 4, PEO.format(v=3) + ' ' + FARM.format(s=869), None,
  '여수와 대불의 산업단지를 재생에너지로 돌아가는 녹색 산단으로 바꿉니다. 농어민의 삶을 바꾸고, 골목까지 따뜻한 복지를 전라도 전역에 펼칩니다.'),
 ('ne', '지방 격차 해소', 27, 6, ['nb', 'nc', 'nd'], 5,
  'add_stability = 0.03 ' + PEO.format(v=5) + ' ' + ' '.join(INF.format(s=s) for s in (869, 870, 871, 525, 1412)), None,
  '시도마다 세운 계획을 하나로 묶습니다. 공공기관과 대학병원을 지방으로 보내고, 지방에서 태어난 아이가 서울로 떠나지 않아도 되는 나라를 만듭니다.'),
 ('nf', '수도이전', 27, 7, ['ne'], 5, 'set_capital = { state = 525 } add_stability = -0.02 add_political_power = -50 ' + PEO.format(v=5) + ' set_country_flag = TFRKPHN_sim_capital_moved',
  '수도가 §Y충청§!(세종)으로 옮겨집니다.\n안정도 §R-2%§!  정치력 §R-50§!  민중 지지도 §G+5§!', '행정수도를 세종으로 옮깁니다. 2004년 헌법재판소가 관습헌법을 들어 막았던 길을 이번에는 국민의 뜻을 물어 엽니다. 서울은 특별시의 이름을 내려놓고 여러 도시 가운데 하나가 됩니다.'),
]
LT = {'nf': '수도가 §Y충청§!(세종)으로 옮겨집니다.'}
LE = [
 ('l1', '2026 국민의 선택', 34, 2, ['02'], 2, 'add_political_power = 30 add_to_variable = { TFRKPHN_sim_l6_bonus = 2 }',
  '2026 지방선거에서 정의당 후보의 득표 §G+2§!',
  '2026년 6월 3일 지방선거가 정부의 중간 성적표가 됩니다. 정의당은 열일곱 시도 모두에 후보를 내고, 정부가 바꾼 삶을 지역에서 증명하려 합니다.'),
 ('l2', '소수정당의 무덤', 34, 3, ['l1'], 2, PEO.format(v=2) + ' add_to_variable = { TFRKPHN_sim_l6_bonus = 2 }',
  '2026 지방선거에서 정의당 후보의 득표 §G+2§!',
  '지방선거는 늘 소수정당의 무덤이었습니다. 거대 양당의 이름표를 단 후보가 표를 나눠 갖는 동안 진보정당 후보는 한 자릿수에 머물렀습니다. 이번에는 대통령의 당이라는 이름으로 그 무덤을 넘어서야 합니다.'),
 ('l3', '독자출마', 33, 4, ['l2'], 2, PEO.format(v=5) + ' add_to_variable = { TFRKPHN_sim_l6_bonus = 3 } set_country_flag = TFRKPHN_sim_l6_solo',
  '2026 지방선거에서 정의당 후보의 득표 §G+3§!\n민주당의 단일화 제안을 받지 않습니다.',
  '정의당의 이름으로 끝까지 갑니다. 단일화 없이 모든 자리에서 우리 후보가 투표용지에 오릅니다. 지더라도 정의당 표가 몇 표인지 국민 앞에 보여 줍니다.'),
 ('l4', '후보단일화', 35, 4, ['l2'], 2, 'TFRKPHN_sim_dem_plus3 = yes set_country_flag = TFRKPHN_sim_l6_uni',
  '민주당과의 협력 §G+3석§!\n민주당의 단일화 제안이 오면 받아들입니다.',
  '민주당과 후보를 하나로 모읍니다. 국민의힘에 자리를 내주지 않는 것이 먼저입니다. 정의당 후보가 물러나는 자리도 생기지만, 단일 후보가 이기는 자리도 늘어납니다.'),
 ('l5', '요충지 집중', 34, 5, [['l3', 'l4']], 2,
  'set_variable = { TFRKPHN_sim_l6_r7 = 6 } set_variable = { TFRKPHN_sim_l6_r16 = 6 } set_variable = { TFRKPHN_sim_l6_r4 = 6 }',
  '울산, 경남, 인천에서 정의당 후보의 득표 §G+6§!',
  '힘을 고루 나누지 않고 이길 수 있는 곳에 모읍니다. 노동자가 많은 울산과 경남, 정의당 조직이 단단한 인천에 당의 사람과 돈을 몰아줍니다.'),
 ('l6', '다가오는 중간평가', 34, 6, ['l5'], 2, 'add_political_power = 50 ' + PEO.format(v=3), None,
  '개표 날이 다가옵니다. 이 선거가 끝나면 국민은 심상정 정부를 계속 밀어줄지 정합니다. 남은 몇 주 동안 당원들은 골목마다 명함을 돌립니다.'),
]
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
def fblock(k, name, x, y, pre, cost, eff, tt, desc, elect):
    out = ['\tfocus = {', f'\t\tid = TFRKPHN_sim_{k}', '\t\ticon = GFX_goal_generic_construct_civ_factory' if not elect else '\t\ticon = GFX_goal_generic_political_pressure',
           f'\t\tx = {x}', f'\t\ty = {y}', f'\t\tcost = {cost}']
    for p in pre:
        ps = p if isinstance(p, list) else [p]
        out.append('\t\tprerequisite = { ' + ' '.join(f'focus = TFRKPHN_sim_{q}' for q in ps) + ' }')
    if k == 'l3': out.append('\t\tmutually_exclusive = { focus = TFRKPHN_sim_l4 }')
    if k == 'l4': out.append('\t\tmutually_exclusive = { focus = TFRKPHN_sim_l3 }')
    if elect: out.append('\t\tbypass = { has_country_flag = TFRKPHN_l6_done }\t# 선거가 끝났으면 건너뜀')
    out += ['\t\tsearch_filters = { FOCUS_FILTER_POLITICAL }', '\t\tai_will_do = { factor = 1 }', '\t\tcompletion_reward = {']
    if tt: out.append(f'\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt')
    out.append(('\t\t\thidden_effect = { ' + eff + ' }') if tt else ('\t\t\t' + eff))
    out += ['\t\t}', '\t}']
    return '\n'.join(out)
# 1) 중점
p = R + 'common/national_focus/TFRKPHN_sim_focus.txt'
raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); s = raw.decode('utf-8-sig'); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
s = re.sub(re.escape(MK0) + r'.*?' + re.escape(MK1) + r'\n', '', s, flags=re.S)
blk = MK0 + '\n' + '\n'.join(fblock(*r, False) for r in LAND) + '\n' + '\n'.join(fblock(*r, True) for r in LE) + '\n' + MK1 + '\n'
i = s.rstrip().rfind('}'); s = s[:i] + blk + s[i:]
open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.replace('\n', nl).encode('utf-8'))
# 2) 효과
open(R + 'common/scripted_effects/TFRKPHN_sim_land_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(
 '# [안내] tools/sim_land/build.py 가 만든다.\nTFRKPHN_sim_dem_plus3 = {\n'
 '\tif = { limit = { has_variable = KOR_NatAsm_DP_seats check_variable = { KOR_NatAsm_DP_seats > 0 } }\n'
 '\t\tset_temp_variable = { TFRKPHN_sim_t = 300 } divide_temp_variable = { TFRKPHN_sim_t = KOR_NatAsm_DP_seats }\n'
 '\t\tadd_to_variable = { TFRKPHN_sim_dem = TFRKPHN_sim_t }\n\t}\n\telse = { add_to_variable = { TFRKPHN_sim_dem = 3 } }\n'
 '\tclamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 }\n}\n')
# 3) 지선 득표 계산에 더하기 (tri_local 결과 파일에 직접. tri_local.py 를 다시 돌리면 이것도 다시 돌린다)
q = R + 'common/scripted_effects/TFRKPHN_tri_local_scripted_effects.txt'
t = open(q, encoding='utf-8').read()
t = re.sub(r'\t[^\n]*# sim_land\n', '', t)
def addb(m):
    n = m.group(1)
    return m.group(0)
lines = t.split('\n'); out = []; cur = None
for l in lines:
    m = re.search(r'set_temp_variable = \{ jt_p = TFRKPHN_l6_v(\d+) \}', l)
    if m: cur = m.group(1)
    if cur and l.strip().startswith('set_temp_variable = { jt_q = 100 } subtract_from_temp_variable = { jt_q = jt_s }'):
        out.append(f'\tif = {{ limit = {{ has_focus_tree = TFRKPHN_sim_tree }} add_to_temp_variable = {{ jt_s = TFRKPHN_sim_l6_bonus }} add_to_temp_variable = {{ jt_s = TFRKPHN_sim_l6_r{cur} }} }}\t# sim_land')
        cur = None
    out.append(l)
t = '\n'.join(out); open(q, 'w', encoding='utf-8').write(t)
print('jt hooks', t.count('# sim_land'))
# 4) 단일화 제안 사건 7409: 독자출마면 단일화 선택지를, 후보단일화면 거절 선택지를 숨김
e = R + 'events/TFRKPHN_tri_local_events.txt'
u = open(e, encoding='utf-8').read()
u = u.replace('\t\tname = tfrkphn.7409.a\n', '\t\tname = tfrkphn.7409.a\n\t\ttrigger = { NOT = { has_country_flag = TFRKPHN_sim_l6_solo } }\t# sim_land\n') if 'sim_l6_solo' not in u else u
u = u.replace('\t\tname = tfrkphn.7409.c\n', '\t\tname = tfrkphn.7409.c\n\t\ttrigger = { NOT = { has_country_flag = TFRKPHN_sim_l6_uni } }\t# sim_land\n') if 'sim_l6_uni' not in u else u
open(e, 'w', encoding='utf-8').write(u)
# 5) 글
L = ['l_korean:', ' # [안내] tools/sim_land/build.py 가 만든다. 중점 이름은 사용자 그림, 설명은 Claude 글.']
for k, name, *_r, eff, tt, desc in LAND + LE:
    L += [f' TFRKPHN_sim_{k}:0 "{esc(name)}"', f' TFRKPHN_sim_{k}_desc:0 "{esc(desc)}"']
    if tt: L.append(f' TFRKPHN_sim_{k}_tt:0 "{esc(tt)}"')
L.append(' TFRKPHN_sim_n7:0 "과학수도 대전"')
open(R + 'localisation/korean/TFRKPHN_sim_land_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(dict.fromkeys(L)) + '\n')
print('focus', len(LAND) + len(LE))
