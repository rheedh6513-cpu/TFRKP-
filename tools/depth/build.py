# -*- coding: utf-8 -*-
# [안내] 사건 글 보강 모음. tools/depth/*.py 의 T 를 모아 replace/zzzzzzzzzzzzzzzzzzzzz_TFRKPHN_depth_l_korean.yml 로 쓴다.
import glob, importlib.util, os
R = '/home/claude/work/'
T = {}
for p in sorted(glob.glob(R + 'tools/depth/*.py')):
    if p.endswith('build.py'): continue
    spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    T.update(m.T)
out = ['l_korean:', ' # [안내] tools/depth/build.py 가 만든다. 사건 글 보강 (2026-12-11). polish 뒤에 읽힌다.']
for k in sorted(T, key=lambda x: (int(x.split('.')[1]), x)):
    out.append(' %s:0 "%s"' % (k, T[k]))
open(R + 'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzz_TFRKPHN_depth_l_korean.yml', 'w', encoding='utf-8-sig').write('\n'.join(out) + '\n')
for k in sorted(T): print(k, len(T[k].replace('\\n', '').replace('\\"', '"')))
