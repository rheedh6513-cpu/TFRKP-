# 우공(조원진) 트리 기간 줄이기 (2026-12-18 사용자 "2030까지 줄이자"): TFRKPHN_cho_tree 의 모든 중점 cost 를 0.75 배.
# 한 판 약 2,870일(2032) -> 약 2,150일(2030). 이미 줄인 줄에는 '# x0.75' 표시가 있어 두 번 줄이지 않는다.
# 다른 도구가 cho 트리를 다시 만들면 이것을 다시 돌린다.
import re
import sys
# 2026-12-18 사용자 "1번으로": 우원식(woo, woo_init)과 3김(kbg, kdy, kms) 트리도 0.75배. 3김 다음 대선 뒤 트리(n2kbg, n2kdy)는 그대로.
FILES = ['cho', 'woo', 'woo_init', 'kbg', 'kdy', 'kms']
n = 0
def f(m):
    global n
    if '# x0.75' in m.group(0): return m.group(0)
    n += 1; v = round(float(m.group(2)) * 0.75, 3)
    return f'{m.group(1)}{v:g}\t# x0.75 (원래 {m.group(2)})'
for k in FILES:
    p = f'/home/claude/work/common/national_focus/TFRKPHN_{k}_focus.txt'
    raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); s = raw.decode('utf-8-sig')
    s = re.sub(r'^(\t\tcost = )([\d.]+)[^\r\n]*', f, s, flags=re.M)
    open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))
print('줄임', n)
