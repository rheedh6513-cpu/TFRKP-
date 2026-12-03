# 모든 엔딩은 대아대전에서 이겨야 열린다 (2026-12-04 사용자 "모든 엔딩은 대아대전 승리해야 열수있게").
# 이인제, 오세훈, 삼김 엔딩은 이미 그렇다 (PRC_japanese_gaw_victory_global). 여기서는 조원진 루트 엔딩 네 갈래와 우원식 마지막 중점을 막는다.
# 시험용 깃발 TFRKPHN_gaw_end_test(사건 tfrkphn.599)도 같이 연다. 다시 돌려도 된다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
GAW = 'OR = { has_global_flag = PRC_japanese_gaw_victory_global has_country_flag = TFRKPHN_gaw_end_test }'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s): open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
p = 'common/national_focus/TFRKPHN_cho_focus.txt'; t = rd(p); n = 0
for fid, flag in (('eh0', 'kjt_hold_path'), ('ef0', 'kjt_fall_path'), ('kh0', 'kmu_hold_path'), ('kf0', 'kmu_fall_path')):
    for kw in ('allow_branch', 'available'):
        a = f'\t\t{kw} = {{ has_country_flag = TFRKPHN_{flag} }}\n'
        b = f'\t\t{kw} = {{ has_country_flag = TFRKPHN_{flag} {GAW} }}\t# 대아대전 승리 뒤에만 (gaw_gate.py)\n'
        if a in t: t = t.replace(a, b); n += 1
        assert b in t, (fid, kw)
wr(p, t)
p = 'common/national_focus/TFRKPHN_woo_focus.txt'; t = rd(p)
a = '\t\tavailable = { date > 2028.4.1 }\n'
b = f'\t\tavailable = {{ date > 2028.4.1 {GAW} }}\t# 대아대전 승리 뒤에만 (gaw_gate.py)\n'
i = t.index('\t\tid = TFRKPHN_woo_20\n'); j = t.index('\n\t}', i)
blk = t[i:j]
if a in blk: t = t[:i] + blk.replace(a, b) + t[j:]
assert b in t
wr(p, t)
print('ok', n)
