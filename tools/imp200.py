# 탄핵 찬성 200석: 패전 뒤라면 탄핵 초읽기 안팎 어디서든 매일 센다 (2026-12-04 20시 53분 사용자 "백일위기 200석 넣으면 탄핵 무조건되게").
# 초읽기 중에는 TFRKPHN_hc_daily 가 이미 매일 센다. 초읽기 전(패전 중점 동안, imp_on)과 끝난 뒤에도 빠짐없이 세도록 따로 매일 부른다.
# 200을 넘기면 TFRKPHN_imp_refresh 가 하루 뒤 탄핵소추안 가결(7023)을 부른다. 다시 돌려도 된다.
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
open(R + 'common/on_actions/TFRKPHN_imp200_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 탄핵 찬성 200석이면 무조건 탄핵: 매일 센다. tools/imp200.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = {
				limit = {
					has_country_flag = TFRKP_HN_hong_president
					OR = { has_country_flag = TFRKPHN_imp_on has_country_flag = TFRKPHN_hc_begun }
					NOT = { has_country_flag = TFRKPHN_hc_on }	# 초읽기 중에는 hc_daily 가 센다
					NOT = { has_country_flag = TFRKPHN_imp_done }
					NOT = { has_country_flag = TFRKPHN_imp_ready }
				}
				TFRKPHN_imp_refresh = yes
			}
		}
	}
}
''')
print('ok')
