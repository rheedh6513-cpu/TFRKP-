# 김진태 정부, 김문수 정부 내각 (2026-12-04 사용자 "김진태 김문수 내각이 조원진내각 그대로임", "지도자도 조원진 그대로임").
# 대통령 선거 사건(김진태 7174, 김문수 7285)에서 조원진 내각을 내리고 새 내각 여섯 명을 앉힌다.
# 지도자: 탄핵을 거치지 않은 루트(2027 대선으로 조원진이 집권)에는 지도자 지킴이가 없어서, 여기서 따로 지킨다.
# 그림은 본편(Korea Plus) 장관 그림과 이 모드의 그림만 쓴다. 다시 돌려도 된다 (# kjt_kmu_cab 표시).
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# kjt_kmu_cab'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

SLOT = {'HM': 'head_minister', 'FM': 'foreign_minister', 'EM': 'economic_minister', 'IM': 'interior_minister', 'IntelM': 'intelligence_minister', 'TM': 'theorist_minister'}
# (내각, 자리, 아이디 줄기, 이름, 그림, 특성 키, 특성 이름, 특성 효과)
CAB = [
    ('kjt', 'HM', 'kim_tae_heum', '김태흠', 'TFRKPHN_kim_tae_heum', 'kjt_hm', '충청의 맏형', 'political_power_factor = 0.05\n\t\tstability_factor = 0.02'),
    ('kjt', 'FM', 'park_jin', '박진', 'KOR_park_jin', 'kjt_fm', '외교관 출신 중진', 'opinion_gain_monthly_factor = 0.10'),
    ('kjt', 'EM', 'choo_kyung_ho', '추경호', 'KOR_choo_kyung_hoo', 'kjt_em', '기획재정부 관료', 'consumer_goods_factor = -0.03'),
    ('kjt', 'IM', 'jeong_jeom_sig', '정점식', 'TFRKPHN_jeong_jeom_sig', 'kjt_im', '공안 검사 출신', 'stability_factor = 0.03\n\t\tpolitical_power_factor = -0.02'),
    ('kjt', 'IntelM', 'kim_kyou_hyun', '김규현', 'KOR_kim_kyou_hyun', 'kjt_intel', '외교관 출신 정보 수장', 'decryption_factor = 0.05\n\t\tencryption_factor = 0.05'),
    ('kjt', 'TM', 'shin_won_sik', '신원식', 'KOR_shin_won_sik', 'kjt_tm', '합참 차장 출신', 'army_org_factor = 0.03\n\t\twar_support_factor = 0.03'),
    ('kmu', 'HM', 'won_hee_ryong', '원희룡', 'KOR_won_hee_ryong', 'kmu_hm', '도지사 출신 총리', 'political_power_factor = 0.05\n\t\tproduction_speed_buildings_factor = 0.03'),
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
				KOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism }
			}
			if = { limit = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } NOT = { has_country_flag = TFRKPHN_imp_done } has_character = KOR_kim_moon_soo_char NOT = { has_country_leader = { character = KOR_kim_moon_soo_char ruling_only = yes } } }
				KOR_kim_moon_soo_char = { promote_character = ultra_conservatism }
			}
			# 예전 저장: 이미 대통령이 바뀌었는데 조원진 내각이 남아 있으면
			if = { limit = { has_country_flag = TFRKPHN_kjt_pres NOT = { has_country_flag = TFRKPHN_kjt_cabinet_set } NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } } TFRKPHN_kjt_cabinet_appoint = yes }
			if = { limit = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_kmu_cabinet_set } NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed } } TFRKPHN_kmu_cabinet_appoint = yes }
		}
	}
}
'''

def loc():
    L = ['l_korean:', ' # [안내] 김진태 정부, 김문수 정부 내각 (2026-12-04). tools/kjt_kmu_cab.py 가 만든다.']
    for c in CAB:
        L.append(f' {iid(c)}:0 "{c[3]}"')
        L.append(f' {tid(c)}:0 "{c[6]}"')
    L.append(' TFRKPHN_kjt_cabinet_tt:0 "조원진 내각이 물러나고 §Y김진태 내각§!이 들어섭니다. 총리 김태흠, 외교 박진, 경제 추경호, 내무 정점식, 정보 김규현, 국방 신원식."')
    L.append(' TFRKPHN_kmu_cabinet_tt:0 "조원진 내각이 물러나고 §Y김문수 내각§!이 들어섭니다. 총리 원희룡, 외교 김성한, 경제 최상목, 내무 이상민, 정보 김태효, 국방 한기호."')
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
