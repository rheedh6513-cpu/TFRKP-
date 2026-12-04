# 이정현 이야기는 이낙연 정부의 최악의 상황에서만 나온다 (사용자 2026-12-05 0시 47분 "이정현은 최악의 상황에서만 나오게해줘").
# 최악의 상황 = 아래를 모두 채울 때 (매일 확인, 한 번만):
#   1. 이낙연 정부 (TFRKP_HN_DPK_lee_nakyeon)
#   2. 대만전쟁에 참전했다가 졌다 (본편 깃발 KOR_lee_taiwan_war_defeat_supported)
#   3. 정부 지지율 25 미만, 민생 지지율 25 미만 (민생 탭의 두 막대. 탭이 아직 안 열렸으면 둘 다 바닥으로 본다)
#   4. 안정도 30% 미만
# 채우면 깃발 TFRKPHN_ljh_worst 를 세우고 30일 뒤 사건 tfrkphn.7337 「이정현 이야기」가 뜬다 (사용자가 쓴 글, 배경이 패전 -> 극좌 집권 -> 숙청 -> 국회 폭발).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def low(v): return f'OR = {{ NOT = {{ has_variable = {v} }} check_variable = {{ {v} < 25 }} }}'
S = ('# [안내] 이정현 이야기의 문: 이낙연 정부 최악의 상황에서만 연다. tools/ljh_gate/build.py 가 만든다.\n'
     'TFRKPHN_ljh_worst_case = {\n'
     '\thas_country_flag = TFRKP_HN_DPK_lee_nakyeon\n'
     '\thas_country_flag = KOR_lee_taiwan_war_defeat_supported\n'
     f'\t{low("TFRKPHN_nak_gov")}\n'
     f'\t{low("TFRKPHN_nak_ms")}\n'
     '\thas_stability < 0.3\n'
     '}\n')
open(R + 'common/scripted_triggers/TFRKPHN_ljh_gate_scripted_triggers.txt', 'w', encoding='utf-8', newline='\n').write(S)
open(R + 'common/on_actions/TFRKPHN_ljh_gate_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 이정현 이야기의 문 (매일 확인, 한 번만). tools/ljh_gate/build.py 가 만든다.\n'
    'on_actions = {\n\ton_daily_KOR = { effect = { if = { limit = { NOT = { has_country_flag = TFRKPHN_ljh_worst } TFRKPHN_ljh_worst_case = yes } '
    'set_country_flag = TFRKPHN_ljh_worst country_event = { id = tfrkphn.7337 days = 30 } } } }\n}\n')
p = R + 'events/TFRKPHN_ljh_events.txt'; s = open(p, encoding='utf-8', newline='').read()
s = s.replace('지금은 콘솔(event tfrkphn.7337)로만 띄운다. 이낙연 루트와 잇는 자리는 아직 없다.',
              '이낙연 정부 최악의 상황(대만전쟁 참전 패전, 정부와 민생 지지율 25 미만, 안정도 30% 미만)에서만 뜬다 (tools/ljh_gate/build.py).')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
