# 이인제 사표는 늘 돌려보낸다 (2026-12-04 19시 16분 사용자 "이인제 오세훈만 나오게하고 사표 이벤뜨면 사표를 돌려보낸다").
# 7381 의 "사표를 받는다"(홍문표 총리) 선택지는 지우지 않고 감춘다 (always = no). 홍문표 장치는 다른 자리에 쓰기 전까지 잠들어 있다.
# 다시 돌려도 된다 (# keep_lee 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# keep_lee'
p = 'events/TFRKPHN_tnoh_events.txt'
t = open(R + p, encoding='utf-8-sig', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
a = f'\toption = {{{nl}\t\tname = tfrkphn.7381.a{nl}'
if M not in t:
    assert t.count(a) == 1
    t = t.replace(a, a + f'\t\ttrigger = {{ always = no }}\t{M} 사표는 받지 않는다{nl}')
    open(R + p, 'w', encoding='utf-8', newline='').write(t)
open(R + 'localisation/korean/replace/zzzzzzzzzzzz_TFRKPHN_keep_lee_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
 'l_korean:\n # [안내] 이인제 사표는 늘 돌려보낸다. tools/hmp/keep_lee.py 가 만든다.\n'
 ' tfrkphn.7381.b:0 "사표를 돌려보낸다."\n'
 ' TFRKPHN_pq_crisis_desc:0 "대통령과 총리 사이가 무너졌습니다. 60일 안에 관계를 되살리지 못하면 총리가 사표를 던집니다. 대통령은 사표를 돌려보내겠지만, 그 값은 비쌉니다."\n'
 ' TFRKPHN_pq_crisis_fail_tt:0 "§R이인제 총리가 사표를 던집니다.§! 대통령은 사표를 돌려보내고 정치력을 크게 잃습니다."\n')
print('ok')
