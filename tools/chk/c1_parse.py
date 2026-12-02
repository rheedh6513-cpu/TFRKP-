import os, sys
sys.path.insert(0, '/home/claude/chk')
from pdx import *
R = '/home/claude/work'
bad = 0
for d, ds, fs in os.walk(R):
    ds[:] = [x for x in ds if x not in ('.git', 'tools')]
    for f in sorted(fs):
        p = os.path.join(d, f); rel = os.path.relpath(p, R)
        ext = os.path.splitext(f)[1].lower()
        if ext in ('.txt', '.gfx', '.gui', '.asset'):
            if rel.startswith(('map/', 'common/terrain')) or f in ('PHOTO_CREDITS.txt', 'README_KO.txt') or 'history/units' in rel: continue
            t, bom = load(p)
            if bom: print('BOM-in-script', rel); bad += 1
            root, errs = parse(t, rel)
            for ln, e in errs[:5]:
                print('PARSE', rel, ln, e); bad += 1
        elif ext == '.yml':
            t, bom = load(p)
            if not bom: print('NO-BOM-yml', rel); bad += 1
print('issues', bad)
