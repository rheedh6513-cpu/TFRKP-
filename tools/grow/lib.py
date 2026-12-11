# -*- coding: utf-8 -*-
# [안내] tools/grow/*.py 가 같이 쓰는 것: 지금 게임에 보이는 사건 글을 읽고, 문단 사이에 새 대목을 끼워 tools/depth/<이름>.py 로 적는다.
import re, glob, json
R = '/home/claude/work/'
def load():
    D = {}
    for f in sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml')):
        if 'TFRKP_HN_l_korean' in f or 'zzz_user' in f or 'my_poem' in f: continue
        for l in open(f, encoding='utf-8-sig', errors='replace'):
            m = re.match(r'\s*(tfrkphn\.(\d+)\.d(?:esc)?):\d*\s*"(.*)"', l)
            if m: D[int(m.group(2))] = (m.group(1), m.group(3))
    return D
def esc(t): return t.strip().replace('"', '\\"').replace('\n', '\\n')
def write(name, note, A):
    D = load(); T = {}
    for n, (pos, txt) in A.items():
        key, v = D[n]
        paras = v.rstrip().split('\\n\\n')
        assert pos <= len(paras), (n, len(paras))
        T[key] = '\\n\\n'.join(paras[:pos] + [esc(txt)] + paras[pos:])
    src = '# -*- coding: utf-8 -*-\n# [안내] tools/grow/%s.py 가 적었다. %s (전체 본문).\nimport json\nT = json.loads(r\'\'\'%s\'\'\')\n' % (name, note, json.dumps(T, ensure_ascii=False, indent=0))
    open(R + 'tools/depth/%s.py' % name, 'w', encoding='utf-8').write(src)
    print(' | '.join('%s %d' % (k.split('.')[1], len(re.sub(r'\\n|\\"', '', v))) for k, v in T.items()))
