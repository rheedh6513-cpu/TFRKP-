# [안내] 오세훈 정부 탄핵소추안(7800) 동안 대통령 초상을 바꾼다 (2026-12-17 사용자 사진, gfx/leaders/KOR/TFRKPHN_oh_se_hoon_imp.png).
# 7800이 뜨면 탄핵 초상, 7801 부결이면 대통령 초상으로 되돌림, 7802 가결이면 탄핵 초상 그대로.
# events/TFRKPHN_oh_attack_events.txt 를 고친다. tools/rival/attack.py 를 다시 돌리면 이것도 다시 돌릴 것 (dp_ldr 도).
import re
W = '/home/claude/work/'
g = W + 'interface/TFRKPHN_oh_leader.gfx'; s = open(g, encoding='utf-8').read()
if 'GFX_portrait_TFRKPHN_oh_imp' not in s:
    s = s.rstrip()[:-1].rstrip() + '\n\tspriteType = {\n\t\tname = "GFX_portrait_TFRKPHN_oh_imp"\n\t\ttexturefile = "gfx/leaders/KOR/TFRKPHN_oh_se_hoon_imp.png"\n\t}\n}\n'
    open(g, 'w', encoding='utf-8').write(s)
SET = lambda gfx: 'immediate = { hidden_effect = { if = { limit = { has_character = TFRKPHN_oh_pres_char } TFRKPHN_oh_pres_char = { set_portraits = { civilian = { large = %s } } } } } }\t# oh_face' % gfx
p = W + 'events/TFRKPHN_oh_attack_events.txt'
raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); t = raw.decode('utf-8-sig'); crlf = '\r\n' in t; t = t.replace('\r\n', '\n')
for e, gfx in (('7800', 'GFX_portrait_TFRKPHN_oh_imp'), ('7801', 'GFX_portrait_TFRKPHN_oh_pres')):
    a = '\tid = tfrkphn.%s\n' % e; i = t.index(a); j = t.index('\n}\n', i); blk = t[i:j]
    if '# oh_face' in blk: continue
    nb = blk.replace('\tis_triggered_only = yes\n', '\tis_triggered_only = yes\n\t' + SET(gfx) + '\n', 1)
    t = t[:i] + nb + t[j:]
open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + (t.replace('\n', '\r\n') if crlf else t).encode('utf-8'))
print('ok')
