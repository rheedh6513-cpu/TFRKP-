# 안철수 트리: 떠오른 방안 아래 초지능 루트 23칸 (사용자 그림 2026-12-18, 중점 이름·순서·자아주입 조건·특이점 뒤 최후통첩과 대아대전은 사용자 원안).
# 설명, 효과, 최후통첩 사건 글은 Claude 임시. 다시 돌려도 된다 (표시 줄 사이를 지우고 다시 넣는다).
import re
R = '/home/claude/work/'
MK0, MK1 = '\t# >>> ahn_ai (tools/ahn_ai/build.py)', '\t# <<< ahn_ai'
P = 'TFRKPHN_ahn_cheol_soo_'
def V(k, v): return f'add_to_variable = {{ TFRKPHN_ahn_{k} = {v} }}'
REF = 'TFRKPHN_ahn_sec_refresh = yes'
TB = 'add_tech_bonus = {{ name = {n} bonus = {b} uses = {u} category = {c} }}'
# (키, 이름, x, y, 앞, 효과, 툴팁, 설명)
F = [
 ('ai01', '기초를 쌓아라', 4, 5, ['t08'], 'add_political_power = 50 add_stability = 0.01', None,
  '떠오른 방안을 실행하려면 땅부터 다져야 합니다. 정치와 연산과 군의 바탕을 한꺼번에 손보는 세 갈래 작업이 청와대에서 시작됩니다.'),
 ('ai02', '정의당과 타협', 3, 6, ['ai01'], V('net', 10) + ' ' + REF + ' add_stability = 0.01', '정의당과의 연합 유지도 §G+10§!',
  '연산망에 들어갈 돈을 국회에서 통과시키려면 정의당의 표가 필요합니다. 청와대는 정의당이 오래 요구해 온 경제 개혁안을 받아들이기로 합니다.'),
 ('ai03', '재벌개혁', 3, 7, ['ai02'], V('v3', -5) + ' ' + REF + ' add_stability = -0.01 add_political_power = 25', '정치 취약점 §G-5§!',
  '순환출자와 일감 몰아주기를 끊습니다. 재벌이 쥐고 있던 데이터센터와 반도체 공장의 의결권도 이 과정에서 시장에 풀립니다.'),
 ('ai04', '상법개정', 3, 8, ['ai03'], 'add_political_power = 50 ' + V('v3', -3) + ' ' + REF, '정치 취약점 §G-3§!',
  '이사의 충실 의무를 회사에서 주주 전체로 넓히고 집중투표제를 들입니다. 소액주주가 된 국민연금이 대기업 이사회에 자리를 얻습니다.'),
 ('ai05', '암흑의 시간', 3, 9, ['ai04'], 'add_political_power = 100 add_stability = -0.03 ' + V('v3', 8) + ' ' + REF, '정치 취약점 §R+8§!',
  '개혁이 끝난 자리에 남은 것은 지친 국회와 흩어진 연합입니다. 언론은 청와대의 연구 계획을 묻기 시작하고, 정부는 대답 대신 보안 등급을 올립니다.'),
 ('ai06', 'AI 위원회', 4, 6, ['ai01'], TB.format(n=P + 'ai06', b=1, u=1, c='electronics'), None,
  '대통령 직속으로 AI 위원회를 둡니다. 부처마다 흩어져 있던 연산 예산과 데이터 권한이 이 위원회 한 곳으로 모입니다.'),
 ('ai07', 'GPU 전매제', 4, 7, ['ai06'], 'add_stability = -0.01 ' + TB.format(n=P + 'ai07', b=1, u=2, c='electronics'), None,
  '고성능 연산 장치의 수입과 판매를 국가가 독점합니다. 기업과 대학은 위원회의 배정표를 받아야 장비를 쓸 수 있습니다.'),
 ('ai08', '인체실험 허가', 4, 8, ['ai07'], 'add_stability = -0.03 ' + V('v2', 10) + ' ' + REF + ' ' + TB.format(n=P + 'ai08', b=1, u=2, c='artificial_intelligence'), '인재 취약점 §R+10§!',
  '뇌와 기계를 잇는 임상시험의 문을 엽니다. 동의서는 열두 쪽이고, 보상금은 지원자의 한 해 연봉보다 많습니다. 의사협회와 시민단체가 함께 반대 성명을 냅니다.'),
 ('ai09', '재귀적 자기개선 준비', 4, 9, ['ai08'], 'add_research_slot = 1', None,
  '모델이 스스로 다음 모델을 설계하도록 연구소의 규칙을 바꿉니다. 사람의 검토는 단계마다 한 번에서 열 단계마다 한 번으로 줄어듭니다.'),
 ('ai10', '대양해군 포기', 5, 6, ['ai01'], 'add_political_power = 50 army_experience = 25 ' + V('v1', 5) + ' ' + REF, '국군 취약점 §R+5§!',
  '항공모함과 원양 함대 계획을 접고 그 예산을 연산망과 무인 체계로 돌립니다. 해군 장성들은 국회 국방위원회에서 반대 의견을 냅니다.'),
 ('ai11', '장병복지 "축소"', 5, 7, ['ai10'], 'add_political_power = 75 add_stability = -0.02 ' + V('v1', 8) + ' ' + REF, '국군 취약점 §R+8§!',
  '정부 문서에는 효율화라고 적혀 있습니다. 병사 월급 인상 계획이 미뤄지고 생활관 개선 예산이 연구비로 옮겨 갑니다.'),
 ('ai12', '"무궁화계획"', 5, 8, ['ai11'], 'add_war_support = 0.05 ' + TB.format(n=P + 'ai12', b=1, u=1, c='nuclear'), None,
  '국방과학연구소의 한 층이 통째로 비공개 구역이 됩니다. 계획의 이름은 무궁화이고, 무엇을 만드는지 아는 사람은 열 명이 넘지 않습니다.'),
 ('ai13', '양자암호', 5, 9, ['ai12'], V('v1', -10) + ' ' + V('v3', -5) + ' ' + REF, '국군 취약점 §G-10§!\n정치 취약점 §G-5§!',
  '군과 정부의 통신망을 양자암호로 바꿉니다. 어떤 연산 장치로도 엿들을 수 없는 선이 청와대와 각 군 사령부를 잇습니다.'),
 ('ai14', '"자아주입"', 4, 10, ['ai05', 'ai09', 'ai13'], 'set_country_flag = TFRKPHN_ahn_ego ' + TB.format(n=P + 'ai14', b=2, u=1, c='artificial_intelligence'), None,
  '초지능 모델에 하나의 목표와 하나의 이름을 줍니다. 연구진은 이것을 자아주입이라 부르고, 보고서에는 따옴표를 붙여 적습니다.'),
 ('ai15', '초지능의 결실', 4, 11, ['ai14'], 'add_research_slot = 1 add_political_power = 100', None,
  '모델이 내놓은 설계도가 쏟아집니다. 신약 후보와 반도체 공정과 전력망 배치가 몇 주 만에 연구소 책상에 쌓입니다.'),
 ('ai16', '국정백신센터', 4, 12, ['ai15'], V('v1', -10) + ' ' + V('v2', -10) + ' ' + V('v3', -10) + ' ' + REF, '국군, 인재, 정치 취약점 모두 §G-10§!',
  '국정 백신 센터의 검사 엔진을 초지능 모델에 맡깁니다. 나라의 약점을 찾고 고치는 일을 이제 사람보다 빠른 손이 합니다.'),
 ('ai17', '희소성의 끝', 3, 13, ['ai16'], 'random_owned_controlled_state = { add_building_construction = { type = industrial_complex level = 1 instant_build = yes } } random_owned_controlled_state = { add_building_construction = { type = industrial_complex level = 1 instant_build = yes } }', None,
  '자동화된 공장이 사람 없이 밤새 돌아갑니다. 물건값이 떨어지고, 일자리의 뜻이 흔들리기 시작합니다.'),
 ('ai18', '보편소득실시', 3, 14, ['ai17'], 'add_stability = 0.05 add_political_power = -50', None,
  '자동화가 만든 이익을 모든 국민에게 나눕니다. 매달 같은 날 같은 금액이 모든 계좌에 들어옵니다.'),
 ('ai19', '자기개선 가속화', 4, 13, ['ai16'], TB.format(n=P + 'ai19', b=1, u=3, c='artificial_intelligence') + ' ' + V('v2', 5) + ' ' + REF, '인재 취약점 §R+5§!',
  '사람의 검토 단계를 더 줄입니다. 모델의 세대가 바뀌는 주기가 달에서 주로 짧아집니다.'),
 ('ai20', '특이점이 다가온다', 4, 14, ['ai19'], 'add_political_power = 100 add_stability = -0.02', None,
  '연구소의 보고서가 사람이 읽을 수 있는 속도를 넘어섭니다. 위원회는 요약본의 요약본을 대통령에게 올립니다.'),
 ('ai21', '신형장비 실험', 5, 13, ['ai16'], TB.format(n=P + 'ai21', b=1, u=2, c='land_doctrine') + ' army_experience = 25', None,
  '모델이 설계한 무인 장비가 시험장에 들어섭니다. 시제품은 첫 시험에서 사람이 조종하는 전차를 모두 이깁니다.'),
 ('ai22', '전군 무인화', 5, 14, ['ai21'], 'army_experience = 50 add_war_support = 0.05 ' + V('v1', -5) + ' ' + REF, '국군 취약점 §G-5§!',
  '전방 초소와 해안 경계를 무인 체계로 바꿉니다. 징집 인원은 줄고, 남은 병사는 화면 앞에 앉습니다.'),
 ('ai23', '특이점', 4, 15, ['ai18', 'ai20', 'ai22'], 'set_country_flag = TFRKPHN_ahn_singularity country_event = { id = tfrkphn.7912 days = 15 }',
  '15일 뒤 중국이 최후통첩을 보냅니다.\n§g(대아대전이 이미 시작되었거나 끝났으면 오지 않습니다.)§!',
  '모델이 스스로를 고치는 속도가 사람의 이해를 앞지릅니다. 대한민국은 그 누구도 가 본 적 없는 문턱을 넘습니다.'),
]
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
def fb(k, name, x, y, pre, eff, tt, desc):
    o = ['\tfocus = {', f'\t\tid = {P}{k}', '\t\ticon = GFX_goal_generic_scientific_exchange', f'\t\tx = {x}', f'\t\ty = {y}', '\t\tcost = 5',
         '\t\tprerequisite = { ' + ' '.join(f'focus = {P}{q}' for q in pre[:1]) + ' }' if len(pre) == 1 else None]
    o = [l for l in o if l]
    if len(pre) > 1:
        o += [f'\t\tprerequisite = {{ focus = {P}{q} }}' for q in pre]
    if k == 'ai14':
        o.append('\t\tavailable = { has_country_flag = TFRKPHN_ahn_babel_done }\t# 바벨탑 5단계 (사용자 원안)')
    o += ['\t\tsearch_filters = { FOCUS_FILTER_RESEARCH }', '\t\tai_will_do = { factor = 1 }', '\t\tcompletion_reward = {']
    if tt: o += [f'\t\t\tcustom_effect_tooltip = {P}{k}_tt', '\t\t\thidden_effect = { ' + eff + ' }']
    else: o.append('\t\t\t' + eff)
    o += ['\t\t}', '\t}']
    return '\n'.join(o)
p = R + 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); s = raw.decode('utf-8-sig'); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
s = re.sub(re.escape(MK0) + r'.*?' + re.escape(MK1) + r'\n', '', s, flags=re.S)
blk = MK0 + '\n' + '\n'.join(fb(*r) for r in F) + '\n' + MK1 + '\n'
i = s.rstrip().rfind('}'); s = s[:i] + blk + s[i:]
open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.replace('\n', nl).encode('utf-8'))
# 최후통첩 사건 (사용자 원안: 특이점 15일 뒤 중국이 재귀적 자기개선 중단 요구, 한국이 거절하며 대아대전)
ULT = '''베이징 시각 오전 9시, 중국 외교부의 공문이 주중 대사관에 도착했다. 같은 시각 서울 명동의 중국 대사관에서도 같은 문서가 외교부로 넘어왔다. 문서는 넉 장이었고 첫 장의 제목은 한 줄이었다.

대한민국 정부는 재귀적 자기개선 연구를 즉시 중단하라.

둘째 장에는 요구가 적혀 있었다. 연구소의 연산 장치를 봉인하고 모델의 가중치를 국제 감시단에 넘기라는 것이었다. 기한은 72시간이었다. 셋째 장은 경고였다. 답이 없거나 거부하면 중국은 이 연구를 지역 안보에 대한 직접 위협으로 보고 필요한 모든 조치를 취하겠다고 했다. 넷째 장에는 외교부장의 서명만 있었다.

청와대 지하 회의실에 국가안전보장회의가 모였다. 국방부 장관은 서해의 중국 함대가 밤사이 움직였고 북한군 전방 사단의 통신량도 평소의 세 배로 늘었다고 보고했다. 외교부 장관은 미국이 무너진 지금 태평양방위조약기구 말고는 기댈 곳이 없다고 했다. AI 위원장은 노트북을 열었다가 닫았다. 연구소의 모델은 지금 이 순간에도 스스로를 고치고 있었고, 멈추는 방법을 아는 사람은 이 방에 없었다.

안철수 대통령은 문서를 끝까지 읽었다. 그는 한참 동안 넷째 장의 서명을 보았다. 그리고 국방부 장관에게 전군 경계 태세를 올리라고 지시한 뒤, 외교부 장관을 불러 답신의 첫 문장을 불러 주었다.'''
EV = f'''# [안내] 안철수 초지능 루트 최후통첩. tools/ahn_ai/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7912
	title = tfrkphn.7912.t
	desc = tfrkphn.7912.d
	picture = GFX_TFRKPHN_ph_7030
	is_triggered_only = yes
	fire_only_once = yes
	trigger = {{
		NOT = {{ has_global_flag = TFRKP_GAW_is_started_flag }}
		NOT = {{ has_global_flag = PRC_japanese_gaw_victory_global }}
		NOT = {{ has_global_flag = PRC_chinese_gaw_victory_global }}
		country_exists = PRC
	}}
	option = {{
		name = tfrkphn.7912.a
		custom_effect_tooltip = tfrkphn.7912.a_tt
		set_country_flag = TFRKPHN_ahn_gaw_ultimatum
		set_global_flag = TFRKP_GAW_is_started_flag
		set_country_flag = KOR_great_asia_war
		news_event = {{ id = tfrkphn.253 }}
		mark_focus_tree_layout_dirty = yes
		PRC = {{
			unlock_national_focus = PRC_support_the_korean_way
			unlock_national_focus = PRC_finilize_korean_revolution
			if = {{ limit = {{ has_active_mission = PRC_korean_war_joining }} remove_mission = PRC_korean_war_joining }}
			country_event = {{ id = china.1008 hours = 6 }}
			if = {{ limit = {{ country_exists = JAP NOT = {{ has_war_with = JAP }} }} declare_war_on = {{ target = JAP type = annex_everything }} }}
			if = {{ limit = {{ NOT = {{ has_war_with = KOR }} }} declare_war_on = {{ target = KOR type = annex_everything }} }}
			PRC_gaw_start = yes
		}}
	}}
}}
'''
open(R + 'events/TFRKPHN_ahn_ai_events.txt', 'w', encoding='utf-8', newline='\n').write(EV)
L = ['l_korean:', ' # [안내] tools/ahn_ai/build.py 가 만든다. 중점 이름은 사용자 그림, 설명과 사건 글은 Claude 글.']
for k, name, x, y, pre, eff, tt, desc in F:
    L += [f' {P}{k}:0 "{esc(name)}"', f' {P}{k}_desc:0 "{esc(desc)}"']
    if tt: L.append(f' {P}{k}_tt:0 "{esc(tt)}"')
L += [' tfrkphn.7912.t:0 "최후통첩"', f' tfrkphn.7912.d:0 "{esc(ULT)}"', ' tfrkphn.7912.a:0 "대한민국은 연구를 멈추지 않는다."',
      ' tfrkphn.7912.a_tt:0 "§R중국이 대한민국과 일본에 선전포고합니다. 대아대전이 시작됩니다.§!"']
open(R + 'localisation/korean/TFRKPHN_ahn_ai_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print(len(F), len(ULT.replace('\n', '')))
