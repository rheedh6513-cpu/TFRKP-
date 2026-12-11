# -*- coding: utf-8 -*-
# [안내] 2026-12-11 사용자 "각 루트마다 서로 다른 시가 나오게": 대아대전 뒤 korea.417 (포성이 멎은 지도) 의 제목, 글, 선택지를
# 루트마다 다른 키로 나눈다. 사건이 열릴 때 (결말 트리를 불러오기 전에) 지금 트리를 보고 TFRKPHN_p417 에 루트 번호를 적는다.
# 기본값은 모두 지금 글. 사용자는 replace 폴더의 자기 파일에 같은 키를 적어 덮는다 (그 파일은 압축에 넣지 않는다).
import re, os
R = '/home/claude/work/'
ROUTES = [  # 번호, 키, 이름, 트리
 (1, 'hong', '홍준표', ['hong']), (2, 'nak', '이낙연', ['nak']), (3, 'woo', '우원식', ['woo', 'woo_init']),
 (4, 'kbg', '김부겸', ['kbg']), (5, 'kdy', '김동연', ['kdy']), (6, 'kms', '김무성', ['kms']),
 (7, 'cho', '조원진', ['cho', 'cho_won_jin']), (8, 'sim', '심상정', ['sim']), (9, 'ahn', '안철수', ['ahn_cheol_soo']),
 (10, 'oh', '오세훈', ['oh_se_hoon']), (11, 'lij', '이인제', ['lee_in_je']), (12, 'hmp', '홍문표', ['hmp']),
 (13, 'ljh', '이준혁', ['ljh']), (14, 'nec', '국가비상위원회', ['nec']), (15, 'ggg', '구국군', ['ggg']),
 (16, 'hka', '황교안', ['hwang_kyo_ahn']), (17, 'chung', '권한대행 chung_acting', ['chung_acting']),
 (18, 'n2hng', '다음 대통령 n2hng (경제 관료)', ['n2hng']), (19, 'n2ijs', '다음 대통령 n2ijs (임종석)', ['n2ijs']), (20, 'n2kbg', '다음 대통령 (김부겸)', ['n2kbg']),
 (21, 'n2kdy', '다음 대통령 (김동연)', ['n2kdy']), (22, 'n2kys', '다음 대통령 n2kys (소수 여당)', ['n2kys']),
]
# 트리가 아니라 지금 대통령 깃발로 가르는 루트 (조원진 트리를 같이 쓰는 후계자). 트리 검사 뒤에 덮어쓴다.
FLAG_ROUTES = [(23, 'kjt', '김진태', 'TFRKPHN_kjt_pres'), (24, 'kmu', '김문수', 'TFRKPHN_kmu_pres')]
g = {}; exec(open(R + 'tools/scene/fix03.py', encoding='utf-8').read(), g); T0 = g['BASE']
# 루트별로 따로 정한 글 (사용자가 쓴 것은 한 글자도 바꾸지 않는다)
OVR = {('lij', 'a'): '1950년 8월 그믐 광주 산곡에서'}  # 2026-12-11 15시 14분 사용자: 이인제 루트에
def esc(v): return v.strip().replace('"', '\\"').replace('\n', '\\n')
eff = ['# [안내] tools/p417/build.py 가 만든다. korea.417 이 열릴 때 지금 루트를 적어 둔다.', 'TFRKPHN_p417_pick = {', '\tset_variable = { TFRKPHN_p417 = 0 }']
for n, k, nm, trees in ROUTES:
    cond = ' '.join('has_focus_tree = TFRKPHN_%s_tree' % t for t in trees)
    eff.append('\tif = { limit = { OR = { %s } } set_variable = { TFRKPHN_p417 = %d } }\t# %s' % (cond, n, nm))
for n, k, nm, fl in FLAG_ROUTES:
    eff.append('\tif = { limit = { has_country_flag = %s } set_variable = { TFRKPHN_p417 = %d } }\t# %s' % (fl, n, nm))
eff.append('}')
ROUTES += [(n, k, nm, []) for n, k, nm, fl in FLAG_ROUTES]
open(R + 'common/scripted_effects/TFRKPHN_p417_scripted_effects.txt', 'w', encoding='utf-8').write('\n'.join(eff) + '\n')
sl = ['# [안내] tools/p417/build.py 가 만든다. korea.417 제목, 글, 선택지를 루트마다 고른다.']
for part in ('t', 'd', 'a'):
    sl.append('defined_text = {\n\tname = TFRKPHN_p417_%s' % part)
    for n, k, nm, trees in ROUTES:
        sl.append('\ttext = { trigger = { check_variable = { TFRKPHN_p417 = %d } } localization_key = TFRKPHN_p417_%s_%s }' % (n, k, part))
    sl.append('\ttext = { localization_key = TFRKPHN_p417_base_%s }\n}' % part)
open(R + 'common/scripted_localisation/TFRKPHN_p417_scripted_loc.txt', 'w', encoding='utf-8').write('\n'.join(sl) + '\n')
loc = ['l_korean:', ' # [안내] tools/p417/build.py 가 만든다. 대아대전 뒤 사건 (korea.417) 의 루트별 글. 기본값은 모두 「포성이 멎은 지도」.',
       ' # 바꾸려면 이 파일을 고치지 말고 replace 폴더의 자기 파일에 같은 키를 적는다.']
# 2026-12-11 16시 15분 사용자: 넣지 않은 루트는 공통 글이 나오게. 루트 칸은 공통 키(all)를 가리키고, 사용자는 all 세 줄만 써도 된다.
loc.append(' # 공통 (루트 칸을 따로 쓰지 않은 모든 루트)')
for part in ('t', 'd', 'a'):
    loc.append(' TFRKPHN_p417_all_%s:0 "%s"' % (part, esc(T0[part])))
for k, nm in [('base', '본편 루트')] + [(r[1], r[2]) for r in ROUTES]:
    loc.append(' # %s' % nm)
    for part in ('t', 'd', 'a'):
        v = esc(OVR[(k, part)]) if (k, part) in OVR else '$TFRKPHN_p417_all_%s$' % part
        loc.append(' TFRKPHN_p417_%s_%s:0 "%s"' % (k, part, v))
open(R + 'localisation/korean/TFRKPHN_p417_l_korean.yml', 'w', encoding='utf-8-sig').write('\n'.join(loc) + '\n')
# 사건: 결말 트리를 부르기 전에 루트를 적는다
p = R + 'events/TFR_events_KOR.txt'; s = open(p, encoding='utf-8-sig').read()
i = s.index('\tid = korea.417\n'); j = s.index('KOR_ending_check_effect = yes', i)
if 'TFRKPHN_p417_pick' not in s[i:j]:
    s = s[:j] + 'TFRKPHN_p417_pick = yes\t# 루트별 글 (tools/p417)\n\t\t\t' + s[j:]
    raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf')
    open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))

# 2026-12-11 16시 25분: 미리 보기 사건 tfrkphn.7820. korea.417 과 같은 제목·글·선택지를 보여 주지만 결말 트리·지도는 건드리지 않는다 (콘솔 시험용).
ev = """# [안내] tools/p417/build.py 가 만든다. korea.417 루트별 글 미리 보기 (아무 효과 없음).
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7820
	title = korea.417.t
	desc = korea.417.desc
	picture = GFX_report_event_ending
	is_triggered_only = yes
	immediate = { hidden_effect = { TFRKPHN_p417_pick = yes } }
	option = { name = korea.417.a }
}
"""
open(R + 'events/TFRKPHN_p417_events.txt', 'w', encoding='utf-8').write(ev)
print(len(ROUTES), '루트')
