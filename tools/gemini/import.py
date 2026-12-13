# 제미나이가 다듬어 돌려준 글_NN.yml 을 받아 덮어쓰기 파일 하나로 넣는다 (사용자 2026-12-07 10시 51분 "제미나이로 글 한번 수정하게 전체파일").
# 쓰는 법: python3 tools/gemini/import.py 받은파일1.yml 받은파일2.yml ...
# 내보낸 원문(export.json)과 비교해 아래 줄은 원래 글로 둔다:
#   내보낸 뒤 모드에서 글이 바뀐 줄, 키가 없거나 새로 생긴 줄, 색 코드(§?)와 $..$ 와 [..] 와 \n 의 개수나 모양이 달라진 줄, 글꼴에 없는 글자가 든 줄, 길이가 60~150% 밖인 줄.
# 결과: localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_gemini3_l_korean.yml (22 z, 받은 것을 모두 합쳐 다시 쓴다). 내보내기는 tools/gemini/export.py.
import os, re, sys, json, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
E = json.load(open(os.path.join(os.path.dirname(__file__), 'export.json'), encoding='utf-8'))
OUT = R + 'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_gemini3_l_korean.yml'	# 2026-12-13: depth(21 z)보다 늦게 읽히게 22 z. 옛 gemini2(16 z)는 그대로 둔다
# 내보낸 뒤 글이 바뀐 키는 넣지 않는다 (새 글을 옛 글의 다듬은 판으로 덮지 않게).
def current():
    fs = sorted(glob.glob(R + 'localisation/korean/**/*.yml', recursive=True),
                key=lambda f: ((len(re.match(r'z*', os.path.basename(f)).group(0)) if '/replace/' in f else -1), os.path.basename(f)))
    D = {}
    for f in fs:
        if f == OUT: continue
        for line in open(f, encoding='utf-8-sig'):
            m = re.match(r'\s*([^\s:#]+):\d*\s*"(.*)"\s*$', line)
            if m: D[m.group(1)] = m.group(2)
    return D
CUR = current()
KEEP = {}
if os.path.exists(OUT):
    for line in open(OUT, encoding='utf-8-sig'):
        m = re.match(r'\s*([^\s:#]+):0\s*"(.*)"\s*$', line)
        if m: KEEP[m.group(1)] = m.group(2)
def sig(t):
    return (sorted(re.findall(r'§.', t)), sorted(re.findall(r'\$[^$]*\$', t)), sorted(re.findall(r'\[[^\]]*\]', t)), t.count('\\n'))
def font_ok(t): return all(('가' <= c <= '힣') or ord(c) < 128 or c in '§£' for c in t)
ok = bad = 0; why = {}
for p in sys.argv[1:]:
    for line in open(p, encoding='utf-8-sig', errors='replace'):
        m = re.match(r'\s*([^\s:#]+):\d*\s*"(.*)"\s*$', line)
        if not m: continue
        k, v = m.group(1), m.group(2)
        if k not in E: why['없는 키'] = why.get('없는 키', 0) + 1; bad += 1; continue
        o = E[k][0]
        if CUR.get(k) != o: why['내보낸 뒤 바뀐 글'] = why.get('내보낸 뒤 바뀐 글', 0) + 1; bad += 1; continue
        r = None
        if sig(v) != sig(o): r = '코드나 줄바꿈이 달라짐'
        elif not font_ok(v): r = '글꼴에 없는 글자'
        elif not (0.6 <= len(v) / max(1, len(o)) <= 1.5): r = '길이'
        elif re.search(r'(?<!\\)"', v): r = '따옴표'
        if r: why[r] = why.get(r, 0) + 1; bad += 1; continue
        if v != o: KEEP[k] = v
        ok += 1
lines = ['l_korean:', ' # [안내] 제미나이로 다듬은 글 (마지막 내보내기 기준). tools/gemini/import.py 가 만든다. 사람이 쓴 글은 들어 있지 않다.'] + [f' {k}:0 "{v}"' for k, v in sorted(KEEP.items())]
open(OUT, 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(lines) + '\n')
print('받은 줄', ok, '버린 줄', bad, why, '바뀐 키 합계', len(KEEP))
