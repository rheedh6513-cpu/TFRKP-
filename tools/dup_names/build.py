# 모드 안에서 이름이 똑같던 중점을 갈라 둔다 (사용자 2026-12-06 14시 25분).
#   우공 김문수 m2 「노사정 대타협」 (김동연 트리와 같음), 김진태 q2 「작은 정부」 (홍준표 트리와 같음),
#   우원식 woo_12 「군의 정치 개입 금지」 (헌정회복연대 woo_init_08 「군의 정치 개입 금지법」과 같음).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = {
    'TFRKPHN_cho_m2': '공장 앞의 탁자',
    'TFRKPHN_cho_q2': '보고서는 한 장',
    'TFRKPHN_woo_12': '헌법에 새긴 문민 통제',
    'TFRKPHN_woo_12_desc': '군인이 정치에 끼어드는 것을 헌법 조문으로 영원히 막습니다. 총성이 울렸던 본회의장에서 이 조문이 마지막 표결을 기다립니다.',
}
out = ['l_korean:'] + [f' {k}:0 "{v}"' for k, v in D.items()]
open(os.path.join(R, 'localisation/korean/replace/zzzzzzzzzzzzzzz_TFRKPHN_dup_names_l_korean.yml'), 'w', encoding='utf-8-sig').write('\n'.join(out) + '\n')
print('ok')
