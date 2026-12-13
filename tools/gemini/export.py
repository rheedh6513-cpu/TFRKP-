# -*- coding: utf-8 -*-
# 제미나이 다듬기용 전체 글 내보내기 (2026-12-13 사용자 "제미나이로 다듬게 전체파일").
# 지금 게임에 보이는 글(가장 늦게 읽히는 파일 기준) 가운데 모드가 만든 글만 모은다.
# 빼는 것: 사람이 쓴 글(polish/common.py 의 protected), 시 파일 키(TFRKPHN_p417_), 40자 미만, $키$ 로만 된 글.
# 결과: tools/gemini/export.json (키 -> [원문, 파일]) 과 /home/claude/out/gem/글_NN.yml
import os, re, sys, json, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'polish'))
import common
common.OUT = '/nonexistent'          # polish 파일도 지금 보이는 글이므로 읽는다
common.HUMAN_IDS.add(7262)   # 사람이 쓴 글 목록 (2026-12-11 기준 19편)
D, SRC, FIRST, HF = common.load()
HF.update(f for f in SRC.values() if '_my_poem_' in f or '_my_fix_' in f)
def plain(v): return v.replace('\\n', ' ').replace('\\"', '"')
E = {}
for k, v in D.items():
    if not re.match(r'(tfrkphn\.|TFRKPHN_)', k): continue
    if k.startswith('TFRKPHN_p417_'): continue
    if common.protected(k, D, SRC, HF): continue
    if not re.search('[가-힣]', v): continue
    if re.fullmatch(r'(\s|\\n|\$[^$]+\$)*', v): continue
    if len(plain(v)) < 40: continue
    E[k] = [v, os.path.relpath(SRC[k], common.R)]
json.dump(E, open(os.path.join(os.path.dirname(__file__), 'export.json'), 'w', encoding='utf-8'), ensure_ascii=False)
def order(k):
    m = re.match(r'tfrkphn\.(\d+)\.(.*)', k)
    return (0, int(m.group(1)), m.group(2)) if m else (1, 0, k)
keys = sorted(E, key=order)
out = '/home/claude/out/gem'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
LIM = 60000; n = 0; buf = []; size = 0
def flush():
    global n, buf, size
    if not buf: return
    n += 1
    open(f'{out}/글_{n:02d}.yml', 'w', encoding='utf-8-sig').write('\n'.join(buf) + '\n')
    buf = []; size = 0
for k in keys:
    line = f' {k}:0 "{E[k][0]}"'
    if size + len(line) > LIM: flush()
    buf.append(line); size += len(line)
flush()
print(len(E), 'keys', n, 'files', sum(len(plain(E[k][0])) for k in E), 'chars')
