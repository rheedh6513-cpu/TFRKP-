# [안내] 신민당 대표(원로 헌법학자)를 실존 인물 허영으로 (사용자 2026-12-09 14시 36분 "허영으로").
# 허영: 1936년 충남 부여, 뮌헨대 헌법학 박사, 초대 헌법재판연구원장. 어느 김씨 쪽에도 속하지 않은 대표.
# 원본(가장 높은 z 파일)의 문장만 바꿔 더 높은 z 파일로 덮는다.
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
OUT = 'localisation/korean/replace/zzzzzzzzzzzzzzzz_TFRKPHN_heo_young_l_korean.yml'
SUB = {
 'tfrkphn.7082.d': [('대표는 어느 김씨 쪽에도 안 속한 원로 헌법학자가 맡았으며', '대표는 어느 김씨 쪽에도 안 속한 원로 헌법학자 허영이 맡았으며')],
 'tfrkphn.7063.d': [('후보 지명권을 당 대표에게 넘기라고', '후보 지명권을 허영 대표에게 넘기라고')],
}
fs = sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml'), key=lambda x: len(os.path.basename(x)))
fs = [f for f in fs if not f.endswith(os.path.basename(OUT))]
win = {}
for f in fs:
    for k, v in re.findall(r'^ ([\w.]+):\d? "(.*)"', open(f, encoding='utf-8-sig', errors='ignore').read(), re.M):
        if k in SUB: win[k] = v
L = ['l_korean:', ' # [안내] tools/sk_pics/heo_young.py 가 만든다. 신민당 대표를 허영으로.']
for k, pairs in SUB.items():
    v = win[k]
    for a, b in pairs:
        assert a in v, (k, a)
        v = v.replace(a, b)
    L.append(f' {k}:0 "{v}"')
open(R + OUT, 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print('ok')
