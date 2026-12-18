# 안철수 트리: 처음 중점(b01_01, t02~t08)과 초지능 루트(ai01~ai23), 2028 총선(f1)·패치 노트 최종판(f2)만 보이게 하고 나머지는 숨긴 더미 (사용자 2026-12-18 "저것만 남긴체로 기존꺼는 더미로").
# f1 은 특이점(ai23) 뒤로, 비례 명부(7648)도 특이점 뒤에 뜨게. ahn_y2/ahn_pol/ahn_le26 를 다시 돌리면 이것도 다시 돌린다.
import re
R = '/home/claude/work/'; P = 'TFRKPHN_ahn_cheol_soo_'
KEEP = {'b01_01', 't02', 't03', 't04', 't05', 't06', 't07', 't08', 'f1', 'f2'} | {f'ai{n:02d}' for n in range(1, 24)}
p = R + 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); s = raw.decode('utf-8-sig'); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
s = re.sub(r'\n\t\tallow_branch = \{ always = no \}\t# 더미[^\n]*', '', s)
hid = []
def h(m):
    k = m.group(2)
    if k in KEEP: return m.group(0)
    hid.append(k); return m.group(0) + '\n\t\tallow_branch = { always = no }\t# 더미 (사용자 2026-12-18)'
s = re.sub(r'(\n\t\tid = ' + P + r'(\w+)[^\n]*)', h, s)
# f1, f2
i = s.index('id = ' + P + 'f1'); j = s.index('completion_reward', i); b = s[i:j]
b2 = re.sub(r'\t\tprerequisite = [^\n]*\n', '', b)
b2 = re.sub(r'x = 9', 'x = 4', b2, 1); b2 = re.sub(r'y = 7', 'y = 16', b2, 1)
b2 = b2.replace('\t\tavailable =', '\t\tprerequisite = { focus = ' + P + 'ai23 }\t# 특이점 뒤 (2026-12-18)\n\t\tavailable =', 1)
s = s[:i] + b2 + s[j:]
i = s.index('id = ' + P + 'f2'); j = s.index('completion_reward', i); b = s[i:j]
b2 = re.sub(r'x = 9', 'x = 4', b, 1); b2 = re.sub(r'y = 8', 'y = 17', b2, 1); s = s[:i] + b2 + s[j:]
open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.replace('\n', nl).encode('utf-8'))
q = R + 'common/on_actions/TFRKPHN_ahn_le26_on_actions.txt'; t = open(q, encoding='utf-8').read()
a = 'OR = { has_completed_focus = TFRKPHN_ahn_cheol_soo_c4 has_completed_focus = TFRKPHN_ahn_cheol_soo_u4 }'
if a in t: t = t.replace(a, 'OR = { has_completed_focus = TFRKPHN_ahn_cheol_soo_c4 has_completed_focus = TFRKPHN_ahn_cheol_soo_u4 has_completed_focus = TFRKPHN_ahn_cheol_soo_ai23 }')
open(q, 'w', encoding='utf-8').write(t)
print('숨김', len(hid), hid)
