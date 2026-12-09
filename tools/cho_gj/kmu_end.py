# [안내] 김문수 퇴임(무너짐 결말 7305 「인정」)의 칼럼을 조갑제 칼럼으로 (사용자 2026-12-09 12시 47분 "김문수 퇴임할때 이사람 글이 최종으로 나오게").
# 본문은 그대로 두고 이름줄과 맺음줄만 붙인다. 그림은 GFX_TFRKPHN_ph_cho_gj_2 (책장 앞 인터뷰).
# 본문 원본: replace/zzzzzzzzzzz_TFRKPHN_kjt_postwar_l_korean.yml (tools/kjt_postwar.py). 그쪽을 다시 돌리면 이 파일도 다시 돌린다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
SRC = R + 'localisation/korean/replace/zzzzzzzzzzz_TFRKPHN_kjt_postwar_l_korean.yml'
OUT = 'localisation/korean/replace/zzzzzzzzzzzzzzzz_TFRKPHN_cho_gj_l_korean.yml'
s = open(SRC, encoding='utf-8-sig').read()
d = re.search(r'^ tfrkphn\.7305\.d:0 "(.*)"\s*$', s, re.M).group(1)
TITLE = '§Y[칼럼] 김문수의 실패는 보수의 실패다§!'
assert d.startswith(TITLE)
d = TITLE + '\\n§g조갑제닷컴 대표 조갑제§!' + d[len(TITLE):] + '\\n\\n§g조갑제닷컴§!'
open(R + OUT, 'w', encoding='utf-8-sig', newline='\n').write(
    'l_korean:\n # [안내] tools/cho_gj/kmu_end.py 가 만든다. 7305 칼럼에 조갑제 이름줄을 붙인 것.\n'
    f' tfrkphn.7305.d:0 "{d}"\n')
ev = R + 'events/TFRKPHN_kmu_events.txt'
e = open(ev, encoding='utf-8').read()
old = '\tid = tfrkphn.7305\n\ttitle = tfrkphn.7305.t\n\tdesc = tfrkphn.7305.d\n\tpicture = GFX_TFRKPHN_ph_7305\n'
if old in e:
    e = e.replace(old, old.replace('GFX_TFRKPHN_ph_7305', 'GFX_TFRKPHN_ph_cho_gj_2\t# 조갑제 칼럼 (tools/cho_gj/kmu_end.py)'))
    open(ev, 'w', encoding='utf-8', newline='\n').write(e)
print('ok')
