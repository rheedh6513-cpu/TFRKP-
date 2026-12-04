# 엔딩 중점은 모두 14일 (2026-12-04 사용자 "엔딩 중점은 전부 14일 고정").
# 엔딩 가지 = 대아대전 승리(PRC_japanese_gaw_victory_global)로 열리는 중점과 그 뒤에 달린 중점 전부.
# 조원진 루트 네 갈래(eh, ef, kh, kf), 삼김 총리 셋(g0~), 이인제(g1~), 오세훈(w1~), 우원식 마지막 중점.
# 다시 돌려도 된다. cho_more.py 를 다시 돌린 뒤에는 이것도 다시 돌린다 (cho_more 는 조원진 엔딩을 35일로 쓴다).
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
tot = 0
for f in sorted(glob.glob(R + 'common/national_focus/TFRKPHN_*.txt')):
    raw = open(f, 'rb').read(); bom = raw[:3] == b'\xef\xbb\xbf'; t = raw.decode('utf-8-sig')
    parts = re.split(r'(\n\tfocus = \{)', t)
    F = {}
    for k in range(2, len(parts), 2):
        b = parts[k]; m = re.search(r'id = (\S+)', b)
        if not m: continue
        pre = [x for p in re.findall(r'prerequisite = \{([^}]*)\}', b) for x in re.findall(r'focus = (\S+)', p)]
        F[m.group(1)] = (k, pre, 'PRC_japanese_gaw_victory_global' in b.split('completion_reward')[0])
    S = {i for i, v in F.items() if v[2]}
    if not S: continue
    grew = True
    while grew:
        grew = False
        for i, (k, pre, g) in F.items():
            if i not in S and pre and all(p in S for p in pre): S.add(i); grew = True
    n = 0
    for i in S:
        k = F[i][0]
        new, c = re.subn(r'(\n\t\tcost = )[\d.]+[^\n\r]*', r'\g<1>2\t# 14일 (end_days.py)', parts[k], count=1)
        assert c == 1, i
        if new != parts[k]: parts[k] = new; n += 1
    if n:
        open(f, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + ''.join(parts).encode('utf-8'))
    tot += n; print(os.path.basename(f), len(S), 'changed', n)
print('ok', tot)
