# 김진태 정부, 김문수 정부 내각 (2026-12-04 사용자 "김진태 김문수 내각이 조원진내각 그대로임", "지도자도 조원진 그대로임").
# 대통령 선거 사건(김진태 7174, 김문수 7285)에서 조원진 내각을 내리고 새 내각 여섯 명을 앉힌다.
# 지도자: 탄핵을 거치지 않은 루트(2027 대선으로 조원진이 집권)에는 지도자 지킴이가 없어서, 여기서 따로 지킨다.
# 그림은 본편(Korea Plus) 장관 그림과 이 모드의 그림만 쓴다. 다시 돌려도 된다 (# kjt_kmu_cab 표시).
# 주의: 다시 돌린 뒤에는 tools/kjt_leader_fix.py 를 이어서 돌린다 (지도자 지킴이 대체 생성이 덮어써지므로).
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# kjt_kmu_cab'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

SLOT = {'HM': 'head_minister', 'FM': 'foreign_minister', 'EM': 'economic_minister', 'IM': 'interior_minister', 'IntelM': 'intelligence_minister', 'TM': 'theorist_minister'}
# (내각, 자리, 아이디 줄기, 이름, 그림, 특성 키, 특성 이름, 특성 효과)
CAB = [
    ('kjt', 'HM', 'kim_tae_heum', '김태흠', 'TFRKPHN_kim_tae_heum', 'kjt_hm', '충청의 맏형', 'political_power_factor = 0.05\n\t\tstability_factor = 0.02'),
    ('kjt', 'FM', 'lee_yong_joon', '이용준', 'TFRKPHN_lee_yong_joon', 'kjt_fm', '북핵 협상 회의론자', 'opinion_gain_monthly_factor = 0.05\n\t\twar_support_factor = 0.02'),	# 2026-12-09 사용자: 박진 -> 이용준 (사용자 사진)
    ('kjt', 'EM', 'choo_kyung_ho', '추경호', 'KOR_choo_kyung_hoo', 'kjt_em', '기획재정부 관료', 'consumer_goods_factor = -0.03'),
    ('kjt', 'IM', 'jeong_jeom_sig', '정점식', 'TFRKPHN_jeong_jeom_sig', 'kjt_im', '공안 검사 출신', 'stability_factor = 0.03\n\t\tpolitical_power_factor = -0.02'),
    ('kjt', 'IntelM', 'min_kyung_wook', '민경욱', 'TFRKPHN_min_kyung_wook', 'kjt_intel', '앵커 출신 대변인', 'stability_factor = 0.03\n\t\tdecryption_factor = 0.03'),	# 2026-12-09 사용자: 김규현 -> 민경욱 (사용자 사진)
    ('kjt', 'TM', 'roh_sang_won', '노상원', 'KOR_roh_sang_won', 'kjt_tm', '정보사령관 출신', 'army_intel_factor = 0.05\n\t\twar_support_factor = 0.03'),	# 2026-12-09 사용자: 신원식 -> 노상원 (본편 장관 그림)
    ('kmu', 'HM', 'hwang_kyo_ahn', '황교안', 'TFRKPHN_hwang_kyo_ahn', 'kmu_hm', '공안 검사 출신 총리', 'political_power_factor = 0.05\n\t\tstability_factor = 0.03'),	# 2026-12-09: 원희룡 -> 황교안 (본편 초상화로 카드)
    ('kmu', 'FM', 'kim_sung_han', '김성한', 'KOR_kim_sung_han', 'kmu_fm', '안보 전략가', 'opinion_gain_monthly_factor = 0.10'),
    ('kmu', 'EM', 'choi_sang_mok', '최상목', 'KOR_choi_sang_mok', 'kmu_em', '거시 경제 관료', 'consumer_goods_factor = -0.02\n\t\tproduction_speed_buildings_factor = 0.03'),
    ('kmu', 'IM', 'lee_sang_min', '이상민', 'KOR_lee_sang_min', 'kmu_im', '판사 출신 행정가', 'stability_factor = 0.03'),
    ('kmu', 'IntelM', 'kim_tae_hyo', '김태효', 'KOR_kim_tae_hyo', 'kmu_intel', '대북 강경파', 'decryption_factor = 0.05\n\t\twar_support_factor = 0.02'),
    ('kmu', 'TM', 'han_ki_ho', '한기호', 'KOR_han_ki_ho', 'kmu_tm', '육군 중장 출신', 'army_defence_factor = 0.05\n\t\twar_support_factor = 0.02'),
]
def iid(c): return f'TFRKPHN_{c[0]}c_{c[2]}_{c[1]}'
def tid(c): return f'TFRKPHN_trait_{c[5]}'

def ideas():
    s = '# [안내] 김진태 정부, 김문수 정부 내각. tools/kjt_kmu_cab.py 가 만든다.\nideas = {\n'
    for slot, cat in SLOT.items():
        s += f'\t{cat} = {{\n'
        for c in CAB:
            if c[1] != slot: continue
            s += f'\t\t{iid(c)} = {{\n\t\t\tpicture = {c[4]}\n\t\t\tallowed = {{ original_tag = KOR }}\n'
            if slot == 'HM': s += '\t\t\tallowed_to_remove = { head_minister_trigger = yes }\n'
            s += f'\t\t\tavailable = {{ }}\n\t\t\tvisible = {{ has_country_flag = TFRKPHN_{c[0]}_cabinet_set }}\n'
            s += f'\t\t\ttraits = {{\n\t\t\t\tTFRKPHN_faction_ORP\n\t\t\t\t{tid(c)}\n\t\t\t}}\n\t\t}}\n'
        s += '\t}\n'
    return s + '}\n'

def traits():
    s = '# [안내] 김진태 정부, 김문수 정부 장관 특성. tools/kjt_kmu_cab.py 가 만든다.\nleader_traits = {\n'
    for c in CAB: s += f'\t# {c[3]}\n\t{tid(c)} = {{\n\t\trandom = no\n\t\t{c[7]}\n\t}}\n'
    return s + '}\n'

CHO_CLEAR = '\t\tTFRKPHN_cho_cabinet_clear = yes\n'
def effects():
    s = '# [안내] 김진태 정부, 김문수 정부 내각 임명. tools/kjt_kmu_cab.py 가 만든다.\n'
    for who in ('kjt', 'kmu'):
        s += f'TFRKPHN_{who}_cabinet_appoint = {{\n\tTFRKPHN_cho_cabinet_clear = yes\n\tTFRKPHN_clear_all_ministers = yes\n\thidden_effect = {{\n\t\tset_country_flag = TFRKPHN_{who}_cabinet_set\n'
        for c in CAB:
            if c[0] == who: s += f'\t\tif = {{ limit = {{ NOT = {{ has_idea = {iid(c)} }} }} add_ideas = {iid(c)} }}\n'
        s += '\t}\n}\n'
        s += f'TFRKPHN_{who}_cabinet_clear = {{\n\thidden_effect = {{\n'
        for c in CAB:
            if c[0] == who: s += f'\t\tif = {{ limit = {{ has_idea = {iid(c)} }} remove_ideas = {iid(c)} }}\n'
        s += f'\t\tclr_country_flag = TFRKPHN_{who}_cabinet_set\n\t}}\n}}\n'
    return s

ON = '''# [안내] 김진태, 김문수 대통령 지도자 지킴이 (탄핵을 거치지 않은 루트 포함)와 내각 늦게 세우기. tools/kjt_kmu_cab.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_kjt_pres NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } NOT = { has_country_flag = TFRKPHN_imp_done } NOT = { has_country_leader = { character = KOR_TFRKPHN_kim_jin_tae_char ruling_only = yes } } }
				if = { limit = { NOT = { has_character = KOR_TFRKPHN_kim_jin_tae_char } } recruit_character = KOR_TFRKPHN_kim_jin_tae_char }
				KOR_TFRKPHN_kim_jin_tae_char = { promote_character = korean_ilminism }
			}
			if = { limit = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } NOT = { has_country_flag = TFRKPHN_imp_done } has_character = KOR_kim_moon_soo_char NOT = { has_country_leader = { character = KOR_kim_moon_soo_char ruling_only = yes } } }
				KOR_kim_moon_soo_char = { promote_character = korean_conservative_democracy }
			}
			# 예전 저장: 이미 대통령이 바뀌었는데 조원진 내각이 남아 있으면
			if = { limit = { has_country_flag = TFRKPHN_kjt_pres NOT = { has_country_flag = TFRKPHN_kjt_cabinet_set } NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } } TFRKPHN_kjt_cabinet_appoint = yes }
			if = { limit = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_kmu_cabinet_set } NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } } TFRKPHN_kmu_cabinet_appoint = yes }
		}
	}
}
'''

ROLE = {'HM': '국무총리', 'FM': '외교부 장관', 'EM': '기획재정부 장관', 'IM': '내무부 장관', 'IntelM': '국가정보원장', 'TM': '국방부 장관'}
# 장관 설명 (2026-12-04 사용자 "우공 장관들 설명써줘"). 실제 이력은 2021년까지만 쓴다.
DESC = {
    'kim_tae_heum': ('1963년 대한민국 충청남도 보령', '김태흠은 충청남도에서 정치를 배웠습니다. 2012년 고향 보령과 서천에서 제19대 국회의원에 당선되었고, 2020년까지 내리 세 번 당선되었습니다. 원내대변인과 최고위원을 지냈습니다.', '김진태 대통령은 우리공화당에 사람이 모자라다는 것을 알았습니다. 충청 의원들을 붙잡아 둘 사람으로 그를 총리에 앉혔습니다. 국회와 정부 사이에서 큰소리를 내는 것이 그가 맡은 일입니다.'),
    'lee_yong_joon': ('대한민국', '이용준은 외무고시로 외교관이 되어 북핵 문제를 오래 맡았습니다. 외교통상부 북핵 담당 대사와 차관보를 지내고 2010년 주말레이시아 대사가 되었습니다. 협상으로 북한의 핵을 없앨 수 있다는 기대를 일찍부터 의심한 외교관입니다.', '김진태 정부의 외교는 협상이 아니라 대비라고 말합니다. 회담장보다 국방부 회의실에 더 자주 앉습니다.'),
    'roh_sang_won': ('1962년 대한민국 경상북도 문경', '노상원은 대전고등학교를 나와 육군사관학교 41기에 수석으로 들어갔습니다. 보병으로 시작해 소령 때 정보 병과로 옮겼고, 7사단 대대장과 연대장, 육군참모총장 수석전속부관, 대통령경호실 군사관리관을 거쳐 777사령관과 국군정보사령관을 지냈습니다.', '야전보다 권력의 곁을 지켜 온 군인입니다. 김진태 정부에서 국방부를 맡아, 정보 부대를 대통령의 귀와 손으로 씁니다.'),
    'min_kyung_wook': ('1963년 대한민국 인천', '민경욱은 연세대학교 행정학과를 나와 1992년 KBS 기자가 되었습니다. 워싱턴 특파원과 문화부장을 거쳐 9시 뉴스 앵커를 맡았고, 2014년 박근혜 정부 청와대 대변인으로 자리를 옮겼습니다. 2016년 인천 연수구을에서 국회의원이 되었고, 2020년 총선에서 낙선한 뒤 선거가 조작되었다고 주장하며 소송을 이끌었습니다.', '김진태 정부의 정보와 공보를 함께 맡습니다. 발표되는 지지율 숫자는 그의 책상을 거쳐 나갑니다.'),
    'hwang_kyo_ahn': ('1957년 대한민국 서울', '황교안은 성균관대학교 법과대학을 나와 검사가 되었습니다. 공안 검사로 오래 일했고, 2013년 법무부 장관, 2015년 국무총리가 되어 2016년 말부터 대통령 권한대행을 맡았습니다. 2019년 자유한국당 대표가 되었고, 2020년 총선 패배 뒤 대표에서 물러났습니다.', '김문수 정부의 총리입니다. 선거 관리 제도를 손보는 일을 가장 먼저 꺼냅니다.'),
    'park_jin': ('1956년 대한민국', '박진은 서울대학교 법과대학을 나와 외무고시에 붙어 외교관이 되었습니다. 옥스퍼드 대학교에서 정치학 박사 학위를 받았고, 김영삼 대통령 곁에서 공보와 통역을 맡았습니다. 2002년 서울 종로에서 국회의원이 된 뒤 세 번 내리 당선되었고, 2020년 서울 강남구 을에서 다시 국회에 들어갔습니다.', '워싱턴과 도쿄에 이름이 알려진 몇 안 되는 여권 인사입니다. 조원진 정부가 남긴 외교의 빈자리를 메우는 것이 그의 일입니다. 동맹국들은 그를 통해서만 청와대와 말을 섞으려 합니다.'),
    'choo_kyung_ho': ('1960년 대한민국 대구 달성', '추경호는 고려대학교 경제학과를 나와 행정고시로 공직에 들어섰습니다. 기획재정부 제1차관, 금융위원회 부위원장, 국무조정실장을 지냈습니다. 2016년 고향 대구 달성군에서 제20대 국회의원에 당선되었고 2020년 다시 당선되었습니다.', '나라 살림을 아는 관료 출신이 우리공화당 정부에 거의 없었습니다. 김진태 대통령은 그에게 예산과 세금을 통째로 맡겼습니다. 그는 천막에서 나온 공약들을 숫자로 바꾸느라 밤을 새웁니다.'),
    'jeong_jeom_sig': ('1965년 대한민국 경상남도 고성', '정점식은 서울대학교 법과대학을 나와 검사가 되었습니다. 대검찰청 공안부장을 지냈고, 법무부에서 통합진보당 위헌정당 해산 심판을 맡은 팀을 이끌었습니다. 2019년 통영과 고성 보궐선거에서 국회의원에 당선되었고 2020년 다시 당선되었습니다.', '공안 검사 출신 내무부 장관입니다. 김진태 대통령처럼 검사 출신입니다. 광장의 시위와 노조의 파업은 이제 그의 책상 위에서 다루어집니다.'),
    'kim_kyou_hyun': ('1953년 대한민국', '김규현은 외무고시로 외교관이 되어 북미국장과 외교부 제1차관을 지냈습니다. 박근혜 정부에서 청와대 국가안보실 제1차장과 외교안보수석을 맡았습니다. 2017년 정권이 바뀌며 공직을 떠났습니다.', '박근혜 청와대의 마지막 외교안보수석이 정보기관의 수장이 되었습니다. 우리공화당 사람들은 그를 옛 정부에서 넘어온 다리로 봅니다. 그가 올리는 보고서에는 북한보다 국회 이야기가 더 많습니다.'),
    'shin_won_sik': ('1958년 대한민국', '신원식은 육군사관학교 37기로 임관했습니다. 국방부 정책기획관과 합동참모본부 작전본부장을 거쳐 합동참모본부 차장을 끝으로 2015년 중장으로 전역했습니다. 2020년 미래한국당 비례대표로 제21대 국회의원에 당선되었습니다.', '군복을 벗은 지 오래지 않은 장군입니다. 김진태 대통령은 여의도 포격 이후 흔들린 군을 다잡을 사람으로 그를 골랐습니다. 장교들은 그가 누구의 편에 설지 아직 지켜보고 있습니다.'),
    'won_hee_ryong': ('1964년 대한민국 제주', '원희룡은 학력고사 전국 수석으로 서울대학교에 들어갔고 사법시험에도 수석으로 붙었습니다. 검사를 거쳐 2000년 서울 양천구 갑에서 국회의원에 당선되었고 세 번 내리 당선되었습니다. 2014년 제주도지사가 되어 2018년 다시 당선되었고, 2021년 국민의힘 대선 경선에 나섰습니다.', '김문수 대통령은 개혁 보수의 얼굴을 총리로 데려왔습니다. 우리공화당 강경파는 그를 못 미더워합니다. 그는 중도층과 청와대 사이에서 다리를 놓으려 합니다.'),
    'kim_sung_han': ('1960년 대한민국', '김성한은 고려대학교 정치외교학과를 나와 텍사스 대학교에서 정치학 박사 학위를 받았습니다. 외교안보연구원 교수로 일했고, 이명박 정부에서 외교통상부 제2차관을 지냈습니다. 그 뒤 고려대학교 국제대학원으로 돌아가 가르쳤습니다.', '한미 동맹을 평생 연구한 학자가 외교부를 맡았습니다. 김문수 대통령의 거친 말을 외교의 말로 옮기는 것이 그의 첫 번째 일입니다.'),
    'choi_sang_mok': ('1963년 대한민국', '최상목은 서울대학교 경제학과를 나와 행정고시로 공직에 들어섰습니다. 박근혜 정부에서 청와대 경제금융비서관과 기획재정부 제1차관을 지냈습니다. 2019년에는 농협대학교 총장을 맡았습니다.', '거시 경제를 다뤄 온 관료입니다. 김문수 대통령은 성장률과 환율만큼은 이념 밖에 두겠다고 말했고, 그 약속을 그에게 맡겼습니다.'),
    'lee_sang_min': ('1965년 대한민국', '이상민은 서울대학교 법과대학을 나와 사법시험에 붙었습니다. 오랫동안 판사로 일하며 대전지방법원 부장판사를 지냈고, 법복을 벗은 뒤 변호사로 일했습니다.', '정치 경력이 없는 법률가가 내무부를 맡았습니다. 김문수 대통령은 경찰과 지방 행정을 조용히 굴릴 사람을 원했습니다. 그는 회의에서 말을 아끼고 서류로 답합니다.'),
    'kim_tae_hyo': ('1967년 대한민국 서울', '김태효는 성균관대학교를 나와 시카고 대학교에서 정치학 박사 학위를 받았습니다. 성균관대학교 교수로 일하다 이명박 정부에서 청와대 대외전략기획관을 맡았습니다. 2012년 한일 군사정보보호협정을 서둘러 처리하려 했다는 비판 속에 물러났습니다.', '대북 강경론으로 이름난 학자가 정보기관을 맡았습니다. 김문수 대통령은 북쪽을 보는 눈을 그에게 맡겼습니다. 그는 일본과의 정보 협력을 다시 꺼내 들었습니다.'),
    'han_ki_ho': ('1952년 대한민국', '한기호는 육군사관학교 31기로 임관했습니다. 제5군단장과 육군 교육사령관을 지내고 중장으로 전역했습니다. 2008년 비례대표로 제18대 국회의원이 되었고, 2016년과 2020년 강원도 철원, 화천, 양구, 인제에서 당선되었습니다.', '휴전선 접경 지역을 지역구로 둔 장군 출신입니다. 김문수 대통령은 군의 원로로서 그를 국방부에 앉혔습니다. 대아 전쟁의 전선은 그가 가장 잘 아는 땅입니다.'),
}
def desc(c):
    born, life, world = DESC[c[2]]
    return f'출생: {born}\\n\\n이력: 대한민국의 {ROLE[c[1]]}\\n{life}\\n\\n{world}'

def loc():
    L = ['l_korean:', ' # [안내] 김진태 정부, 김문수 정부 내각 (2026-12-04). tools/kjt_kmu_cab.py 가 만든다.']
    for c in CAB:
        L.append(f' {iid(c)}:0 "{c[3]}"')
        L.append(f' {tid(c)}:0 "{c[6]}"')
        L.append(f' {iid(c)}_desc:0 "{desc(c)}"')
    L.append(' TFRKPHN_kjt_cabinet_tt:0 "조원진 내각이 물러나고 §Y김진태 내각§!이 들어섭니다. 총리 김태흠, 외교 이용준, 경제 추경호, 내무 정점식, 정보 민경욱, 국방 노상원."')
    L.append(' TFRKPHN_kmu_cabinet_tt:0 "조원진 내각이 물러나고 §Y김문수 내각§!이 들어섭니다. 총리 황교안, 외교 김성한, 경제 최상목, 내무 이상민, 정보 김태효, 국방 한기호."')
    return '\n'.join(L) + '\n'

if __name__ == '__main__':
    wr('common/ideas/TFRKPHN_kjt_kmu_cabinet_ideas.txt', ideas())
    wr('common/country_leader/TFRKPHN_kjt_kmu_traits_ministers.txt', traits())
    wr('common/scripted_effects/TFRKPHN_kjt_kmu_cabinet_scripted_effects.txt', effects())
    wr('common/on_actions/TFRKPHN_kjt_kmu_cabinet_on_actions.txt', ON)
    wr('localisation/korean/TFRKPHN_kjt_kmu_cabinet_l_korean.yml', loc(), bom=True)
    for p, a, who in (('events/TFRKPHN_cho3_events.txt', '\t\t\tset_country_flag = TFRKPHN_kjt_pres\n', 'kjt'), ('events/TFRKPHN_kmu_events.txt', '\t\t\tset_country_flag = TFRKPHN_kmu_pres\n', 'kmu')):
        t = rd(p)
        if MARK not in t:
            assert t.count(a) == 1, p
            t = t.replace(a, a + f'\t\t\tTFRKPHN_{who}_cabinet_appoint = yes\t{MARK} 새 내각\n')
            b = f'\t\tcustom_effect_tooltip = TFRKPHN_{who}_elected_tt'
            assert t.count(b) == 1, p
            t = t.replace(b, f'\t\tcustom_effect_tooltip = TFRKPHN_{who}_cabinet_tt\t{MARK}\n' + b)
            wr(p, t)
    print('ok', len(CAB))
