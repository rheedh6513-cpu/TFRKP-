# [안내] 이인제 루트에서는 대아대전이 2030년 1월 1일 전에 시작되지 않게 한다 (2026-12-15 사용자 "이인제 루트에선 대아대전이 2030이후찍게").
# 막는 길 넷:
#  1. 본편: 한국이 평양을 점령하면 중국이 곧바로 개입(00_TFRKP_on_actions_global) → 2030 전에는 TFRKP_GAW_PYONGYANG_TIMER_FLAG 를 미리 세워 막는다.
#  2. TFR 중국: 「오기 작전」 임무(50일), 「조선 전쟁 참전」 임무(60일) → 2030 전에는 날마다 하루씩 늘려 끝나지 않게 한다.
#  3. 우리 모드: 김정은 참수 뒤 한중 전쟁이면 대아대전 시작(gaw_sure) → 2030 전에는 이인제 루트를 뺀다.
#  4. 2030년 1월 1일이 되면 막은 것을 풀고, 그때 한국이 북한과 싸우고 있거나 평양을 쥐고 있으면 본편처럼 중국이 개입한다.
# 이인제 루트 = TFRKPHN_successor_lee_in_je 이면서 홍문표 정부(TFRKPHN_hmp_pres)가 아닐 때.
import re
W='/home/claude/work/'
OA='''# [안내] 이인제 루트 대아대전은 2030년부터. tools/lee_gaw2030/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { tag = KOR has_country_flag = TFRKPHN_successor_lee_in_je NOT = { has_country_flag = TFRKPHN_hmp_pres } NOT = { has_global_flag = TFRKP_GAW_is_started_flag } NOT = { has_global_flag = PRC_japanese_gaw_victory_global } NOT = { has_global_flag = PRC_chinese_gaw_victory_global } }
				if = { limit = { date < 2030.1.1 }
					if = { limit = { NOT = { has_global_flag = TFRKP_GAW_PYONGYANG_TIMER_FLAG } } set_global_flag = TFRKP_GAW_PYONGYANG_TIMER_FLAG set_country_flag = TFRKPHN_lg30_hold }	# 평양 점령 즉시 개입을 막는다
					if = { limit = { country_exists = PRC }
						PRC = {
							if = { limit = { has_active_mission = PRC_wu_qi_operation_mission } add_days_mission_timeout = { mission = PRC_wu_qi_operation_mission days = 1 } }
							if = { limit = { has_active_mission = PRC_korean_war_joining } add_days_mission_timeout = { mission = PRC_korean_war_joining days = 1 } }
						}
					}
				}
				else_if = { limit = { has_country_flag = TFRKPHN_lg30_hold NOT = { has_country_flag = TFRKPHN_lg30_open } }
					set_country_flag = TFRKPHN_lg30_open
					clr_global_flag = TFRKP_GAW_PYONGYANG_TIMER_FLAG
					if = { limit = { country_exists = PRC PRC = { NOT = { has_war_with = KOR } } OR = { AND = { country_exists = PRK has_war_with = PRK } 1043 = { is_controlled_by = KOR } } }
						set_global_flag = TFRKP_GAW_PYONGYANG_TIMER_FLAG
						PRC = { TFRKP_GAW_timer_clear_effect = yes }	# 본편의 평양 점령 뒤 개입과 같다
					}
				}
			}
		}
	}
}
'''
open(W+'common/on_actions/TFRKPHN_lee_gaw2030_on_actions.txt','w',encoding='utf-8',newline='\n').write(OA)
p=W+'common/on_actions/TFRKPHN_gaw_sure_on_actions.txt'; raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig')
a='\t\t\t\t\thas_country_flag = TFRKPHN_kju_op_done\n\t\t\t\t\thas_war_with = PRC\n\t\t\t\t\tNOT = { has_global_flag = TFRKP_GAW_is_started_flag }\n'
if 'lee_gaw2030' not in s:
    if a not in s: a=a.replace('\n','\r\n')
    assert s.count(a)==1
    nl='\r\n' if '\r\n' in a else '\n'
    s=s.replace(a,a+'\t\t\t\t\tNOT = { AND = { has_country_flag = TFRKPHN_successor_lee_in_je NOT = { has_country_flag = TFRKPHN_hmp_pres } date < 2030.1.1 } }\t# 이인제 루트는 2030년부터 (tools/lee_gaw2030)'+nl)
    open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s.encode())
print('ok')
