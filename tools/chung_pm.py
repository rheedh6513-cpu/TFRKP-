# 이인제 총리 사표(7381 받는다) 뒤 국무총리는 정진석 (2026-12-04 사용자 "정진석으로").
# - 사표를 받으면 정진석이 총리 칸에 들어오고, 청와대와 총리공관 탭은 닫힌다 (사용자 "총리와의 관계 디시전은 닫히게").
# - 그 뒤 탄핵이 가결되면 권한대행은 정진석 (이인제가 아니라). 대행을 다룬 글 넷은 이름만 바꾼 글로 갈아 끼우고,
#   이인제 전용 장면(7321 김무성과 권한대행 이인제)은 건너뛴다.
# 다시 돌려도 된다 (# chung_pm 표시).
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
M = '# chung_pm'
def rd(p): return open(R + p, encoding='utf-8-sig', newline='').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s)
def sub1(t, a, b):
    if b in t: return t
    assert t.count(a) == 1, a; return t.replace(a, b)
F = 'TFRKPHN_chung_pm'

# 1. 정진석 총리 칸이 보이게
p = 'common/ideas/TFRKPHN_ideas_KOR.txt'; t = rd(p)
t = sub1(t, 'visible = { has_country_flag = TFRKPHN_successor_lee_in_je }\r\n\t\t\ttraits = {\r\n\t\t\t\tKOR_faction_PPP\r\n\t\t\t\tTFRKPHN_trait_chungcheong_broker' if '\r\n' in t else
         'visible = { has_country_flag = TFRKPHN_successor_lee_in_je }\n\t\t\ttraits = {\n\t\t\t\tKOR_faction_PPP\n\t\t\t\tTFRKPHN_trait_chungcheong_broker',
         ('visible = { OR = { has_country_flag = TFRKPHN_successor_lee_in_je has_idea = TFRKPHN_chung_jin_suk_HM } }\t' + M + '\r\n\t\t\ttraits = {\r\n\t\t\t\tKOR_faction_PPP\r\n\t\t\t\tTFRKPHN_trait_chungcheong_broker') if '\r\n' in t else
         ('visible = { OR = { has_country_flag = TFRKPHN_successor_lee_in_je has_idea = TFRKPHN_chung_jin_suk_HM } }\t' + M + '\n\t\t\ttraits = {\n\t\t\t\tKOR_faction_PPP\n\t\t\t\tTFRKPHN_trait_chungcheong_broker'))
wr(p, t)

# 2. 사표를 받으면 정진석 임명
p = 'events/TFRKPHN_tnoh_events.txt'; t = rd(p)
a = 'remove_ideas = TFRKPHN_lee_in_je_HM\n\t\thidden_effect = { set_country_flag = TFRKPHN_pq_lee_out'
nl = '\r\n' if '\r\n' in t else '\n'; a = a.replace('\n', nl)
t = sub1(t, a, a.replace('remove_ideas = TFRKPHN_lee_in_je_HM' + nl, 'remove_ideas = TFRKPHN_lee_in_je_HM' + nl + '\t\tadd_ideas = TFRKPHN_chung_jin_suk_HM\t' + M + ' 후임 총리' + nl + '\t\thidden_effect = { set_country_flag = ' + F + ' }' + nl))
wr(p, t)

# 3. 관계 탭은 사표 뒤 닫힌다
p = 'common/decisions/categories/TFRKPHN_tnoh_categories.txt'; t = rd(p)
t = sub1(t, 'visible = { has_country_flag = TFRKPHN_pq_on }', 'visible = { has_country_flag = TFRKPHN_pq_on NOT = { has_country_flag = TFRKPHN_pq_lee_out } }\t' + M)
wr(p, t)

# 4. 권한대행: 정진석
p = 'common/scripted_effects/TFRKPHN_chung_pm_scripted_effects.txt'
wr(p, '''# [안내] 이인제 사표 뒤 권한대행 정진석. tools/chung_pm.py 가 만든다.
TFRKPHN_lead_acting_pm = {
	if = { limit = { has_country_flag = TFRKPHN_chung_pm }
		if = { limit = { has_idea = TFRKPHN_chung_jin_suk_HM } remove_ideas = TFRKPHN_chung_jin_suk_HM }
		if = { limit = { NOT = { has_character = KOR_chung_jin_suk_char } } recruit_character = KOR_chung_jin_suk_char }
		if = { limit = { has_character = KOR_chung_jin_suk_char }
			KOR_chung_jin_suk_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_chung_acting_desc ideology = korean_neoconservatism expire = "2065.1.1" } promote_leader = yes } }
		}
		if = { limit = { NOT = { has_country_leader = { character = KOR_chung_jin_suk_char ruling_only = yes } } }
			log = "[TFRKPHN] chung_jin_suk not promoted"
			create_country_leader = { name = KOR_chung_jin_suk_char desc = TFRKPHN_chung_acting_desc picture = GFX_idea_TFRKPHN_chung_jin_suk expire = "2065.1.1" ideology = korean_neoconservatism traits = { } }
		}
	}
	else = { TFRKPHN_lead_lee_in_je = yes }
}
''')
p = 'events/TFRKPHN_impeach_events.txt'; t = rd(p); nl = '\r\n' if '\r\n' in t else '\n'
i = t.index('id = tfrkphn.7023'); j = t.index(nl + 'country_event = {', i)
blk = t[i:j]
blk2 = blk.replace('\t\t\tTFRKPHN_lead_lee_in_je = yes\t# acting_lee.py', '\t\t\tTFRKPHN_lead_acting_pm = yes\t# acting_lee.py, ' + M + ' 사표 뒤면 정진석')
blk2 = blk2.replace('\t\t\tcountry_event = { id = tfrkphn.7321 days = 7 }', '\t\t\tif = { limit = { NOT = { has_country_flag = ' + F + ' } } country_event = { id = tfrkphn.7321 days = 7 } }\t' + M)
assert blk2 != blk or M in blk
t = t[:i] + blk2 + t[j:]

# 5. 대행을 다룬 글: 정진석 판
KEYS = ['tfrkphn.7123.d', 'tfrkphn.7030.d', 'tfrkphn.7031.d', 'tfrkphn.7034.d']
win = {}
fs = sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml'), key=lambda q: (os.path.basename(q).split('_')[0].count('z'), q))
for f in fs:
    if 'TFRKP_HN_l_korean' in f or 'chung_pm' in f: continue
    for l in open(f, encoding='utf-8-sig'):
        m = re.match(r'\s*([\w.]+):\d* "(.*)"\s*$', l)
        if m and m.group(1) in KEYS: win[m.group(1)] = m.group(2)
out = ['l_korean:', ' # [안내] 이인제 사표 뒤 권한대행이 정진석일 때 쓰는 글. tools/chung_pm.py 가 만든다.']
for k in KEYS:
    s = win[k]; assert '이인제 국무총리' in s, k
    s = s.replace('이인제 국무총리', '정진석 국무총리'); assert '이인제' not in s, k
    out.append(f' {k}c:0 "{s}"')
    ev = k[:-2]; a = f'\tid = {ev}'; ii = t.index(a + nl); jj = t.index(nl + 'country_event = {', ii) if (nl + 'country_event = {') in t[ii:] else len(t)
    eb = t[ii:jj]; d = f'\tdesc = {k}{nl}'
    if d in eb:
        eb = eb.replace(d, f'\tdesc = {{ trigger = {{ NOT = {{ has_country_flag = {F} }} }} text = {k} }}{nl}\tdesc = {{ trigger = {{ has_country_flag = {F} }} text = {k}c }}\t{M}{nl}')
        t = t[:ii] + eb + t[jj:]
wr(p, t)
wr('localisation/korean/TFRKPHN_chung_pm_l_korean.yml', '\n'.join(out) + '\n', bom=True)

# 6. 사표 안내 문구
p = 'localisation/korean/replace/zzzzzzzzzzz_TFRKPHN_chung_pm_l_korean.yml'
wr(p, 'l_korean:\n # [안내] tools/chung_pm.py 가 만든다.\n TFRKPHN_tnoh_lee_out_tt:0 "§R이인제 총리가 물러납니다.§! 2027년 전당대회에서 이인제는 후보가 될 수 없습니다.\\n§Y정진석§!이 국무총리가 되고, 청와대와 총리공관 탭은 닫힙니다. 탄핵이 가결되면 정진석이 대통령 권한대행을 맡습니다."\n', bom=True)
print('ok')

# 7. 정권 지킴이: 사표 뒤 대행 기간에는 정진석을 지킨다 (이인제를 다시 불러오지 않게)
p = 'common/on_actions/TFRKPHN_regime_guard_on_actions.txt'; t = rd(p)
a = "\t\t\t\telse_if = { limit = { NOT = { has_country_flag = TFRKPHN_lij_dead } NOT = { has_country_leader = { character = KOR_lee_in_je_char ruling_only = yes } } } TFRKPHN_lead_lee_in_je = yes }"
b = "\t\t\t\telse_if = { limit = { has_country_flag = TFRKPHN_chung_pm NOT = { has_country_leader = { character = KOR_chung_jin_suk_char ruling_only = yes } } } TFRKPHN_lead_acting_pm = yes }\t# chung_pm\n" + a
if 'TFRKPHN_chung_pm NOT' not in t:
    nl = '\r\n' if '\r\n' in t else '\n'; assert t.count(a) == 1; t = t.replace(a, b.replace('\n', nl)); wr(p, t)
print('ok7')
