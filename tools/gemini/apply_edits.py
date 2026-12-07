# 직접 다듬은 글을 넣는다 (사용자 2026-12-07 17시 41분 "그냥 너가해 최고모델로").
# mine/*.txt 는 한 줄에  키 ||| 옛 구절 ||| 새 구절  이다. 옛 구절은 그 키의 내보낸 글(export.json)에 꼭 한 번 나와야 한다.
# 고친 줄을 mine/_out.yml 로 쓰고, 그 파일을 import.py 에 넘기면 같은 검사를 거쳐 덮어쓰기 파일에 합쳐진다.
import os, sys, json, glob, collections
H = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(H + '/export.json', encoding='utf-8'))
T = {}; bad = 0; PAIRS = []
for f in sorted(glob.glob(H + '/mine/*.txt')):
    for n, line in enumerate(open(f, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'): continue
        p = line.split(' ||| ')
        if len(p) != 3: print('형식', f, n); bad += 1; continue
        k, a, b = p
        if k not in E: print('없는 키', f, n, k); bad += 1; continue
        t = T.get(k, E[k][0])
        if ' ~~ ' in a:   # 옛 구절을  시작 ~~ 끝  으로 적으면 시작부터 끝까지를 통째로 바꾼다
            x, y = a.split(' ~~ ')
            i = t.find(x); j = t.find(y, i + len(x)) if i >= 0 else -1
            if i < 0 or j < 0 or t.count(x) != 1: print('범위 못 찾음', os.path.basename(f), n, k, x[:30]); bad += 1; continue
            a = t[i:j + len(y)]
        if t.count(a) != 1: print('구절이 %d번' % t.count(a), os.path.basename(f), n, k, a[:30]); bad += 1; continue
        T[k] = t.replace(a, b)
        if len(a) >= 18: PAIRS.append((a, b))
# 같은 글이 다른 키에 그대로 들어 있으면(.hmp, lg_, story 따위) 거기에도 같은 고침을 넣는다.
for a, b in PAIRS:
    for k2, (t2, _) in E.items():
        t = T.get(k2, t2)
        if t.count(a) == 1 and b not in t: T[k2] = t.replace(a, b)
open(H + '/mine/_out.yml', 'w', encoding='utf-8-sig').write('l_korean:\n' + ''.join(f' {k}:0 "{v}"\n' for k, v in T.items()))
print('고친 키', len(T), '잘못된 줄', bad)
