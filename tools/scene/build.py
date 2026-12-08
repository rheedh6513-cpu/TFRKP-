# tools/scene/*.py (b*, fix*) 의 T 를 모아 17z 장면 파일을 만든다.
import glob, os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(here))
T = {}
for p in sorted(glob.glob(os.path.join(here, 'b[0-9]*.py'))) + sorted(glob.glob(os.path.join(here, 'fix*.py'))):
    g = {}
    exec(open(p, encoding='utf-8').read(), g)
    T.update(g['T'])
out = os.path.join(root, 'localisation/korean/replace/zzzzzzzzzzzzzzzzz_TFRKPHN_scene_l_korean.yml')
with open(out, 'w', encoding='utf-8-sig', newline='\n') as f:
    f.write('l_korean:\n')
    for k, v in T.items():
        v = v.strip().replace('"', '\\"').replace('\n', '\\n')
        f.write(f' {k}:0 "{v}"\n')
print(len(T), 'keys')
