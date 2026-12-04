# 이인제 사표 뒤 2027 후계: 지지도 50 이상이면 홍문표, 아니면 오세훈 (2026-12-04 사용자 "2027 후계").
# 홍문표 정부는 이인제 정부 장치(TFRKPHN_successor_lee_in_je)를 그대로 쓰고, TFRKPHN_hmp_pres 깃발로 사람만 가른다.
# 중점은 TFRKPHN_hmp_tree (tools/hmp/tree.py). 다시 돌려도 된다 (# hmp_succ 표시).
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# hmp_succ'
def rd(p): return open(R + p, encoding='utf-8-sig', newline='').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s)
def nlof(t): return '\r\n' if '\r\n' in t else '\n'
def sub1(p, a, b, key=None):
    t = rd(p); nl = nlof(t); a = a.replace('\n', nl); b = b.replace('\n', nl)
    if (key or b) in t: return
    assert t.count(a) == 1, (p, a[:80]); wr(p, t.replace(a, b))

# 1. 승계 효과: 이인제 효과를 베껴 사람과 중점만 바꾼다
p = 'common/scripted_effects/TFRKPHN_scripted_effects.txt'; t = rd(p); nl = nlof(t)
i = t.index('TFRKPHN_ge2027_lee_in_je_effect = {'); j = t.index(nl + '}', i) + len(nl) + 1
lee = t[i:j]
hmp = lee.replace('TFRKPHN_ge2027_lee_in_je_effect = {', 'TFRKPHN_ge2027_hmp_effect = {')
hmp = hmp.replace('\tset_country_flag = TFRKPHN_successor_lee_in_je' + nl, '\tset_country_flag = TFRKPHN_successor_lee_in_je\t# 이인제 정부 장치를 그대로 쓴다' + nl + '\tset_country_flag = TFRKPHN_hmp_pres' + nl)
a = hmp[hmp.index('\thidden_effect = {' + nl + '\t\tif = { limit = { NOT = { has_character = KOR_lee_in_je_char } }'):]
a = a[:a.index('\t}' + nl) + 2 + len(nl)]
hmp = hmp.replace(a, '\tTFRKPHN_lead_hmp_pres = yes' + nl)
hmp = hmp.replace('tree = TFRKPHN_lee_in_je_tree', 'tree = TFRKPHN_hmp_tree')
assert 'lee_in_je_char' not in hmp and 'hmp_tree' in hmp
p2 = 'common/scripted_effects/TFRKPHN_hmp_succ_scripted_effects.txt'
wr(p2, '# [안내] 홍문표 정부 출범. tools/hmp/succ.py 가 만든다.\n' + hmp.replace(nl, '\n') + '''
TFRKPHN_lead_hmp_pres = {
	hidden_effect = {
		if = { limit = { has_idea = TFRKPHN_hong_moon_pyo_HM } remove_ideas = TFRKPHN_hong_moon_pyo_HM }
		if = { limit = { NOT = { has_character = KOR_TFRKPHN_hong_moon_pyo_char } } recruit_character = KOR_TFRKPHN_hong_moon_pyo_char }
		if = { limit = { has_character = KOR_TFRKPHN_hong_moon_pyo_char NOT = { has_country_flag = TFRKPHN_hmp_role } }
			set_country_flag = TFRKPHN_hmp_role
			KOR_TFRKPHN_hong_moon_pyo_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_hmp_pres_desc ideology = korean_neoconservatism traits = { TFRKPHN_trait_leader_hmp } expire = "2065.1.1" } promote_leader = yes } }
		}
		if = { limit = { has_character = KOR_TFRKPHN_hong_moon_pyo_char NOT = { has_country_leader = { character = KOR_TFRKPHN_hong_moon_pyo_char ruling_only = yes } } } KOR_TFRKPHN_hong_moon_pyo_char = { promote_character = korean_neoconservatism } }
		if = { limit = { NOT = { has_country_leader = { character = KOR_TFRKPHN_hong_moon_pyo_char ruling_only = yes } } NOT = { has_country_flag = TFRKPHN_hmp_made } }
			set_country_flag = TFRKPHN_hmp_made
			log = "[TFRKPHN] hong_moon_pyo not promoted, creating leader"
			create_country_leader = { name = KOR_TFRKPHN_hong_moon_pyo_char desc = TFRKPHN_hmp_pres_desc picture = GFX_portrait_TFRKPHN_hong_moon_pyo expire = "2065.1.1" ideology = korean_neoconservatism traits = { TFRKPHN_trait_leader_hmp } }
		}
	}
}
''')

# 2. 전당대회: 사표 뒤에는 지지도 50 이상이면 홍문표
sub1('events/TFRKP_HN_events.txt',
 '\t\telse_if = {\t# tnoh 총리가 사표를 냈으면 오세훈\n\t\t\tlimit = { has_country_flag = TFRKPHN_pq_lee_out }\n\t\t\tcountry_event = { id = tfrkphn.91 }\n\t\t}',
 '\t\telse_if = {\t# tnoh 총리가 사표를 냈으면 지지도 50 이상 홍문표, 아니면 오세훈 ' + M + '\n\t\t\tlimit = { has_country_flag = TFRKPHN_pq_lee_out }\n\t\t\tif = { limit = { check_variable = { TFRKPHN_support_avg > 49.99 } } country_event = { id = tfrkphn.7442 } }\n\t\t\telse = { country_event = { id = tfrkphn.91 } }\n\t\t}')

# 3. 2027 대선
sub1('common/on_actions/TFRKPHN_on_actions.txt',
 '\telse_if = {\t# tnoh 총리가 사표를 냈으면 오세훈\n\t\tlimit = { has_country_flag = TFRKPHN_pq_lee_out }\n\t\tcountry_event = { id = tfrkphn.702 }\n\t}',
 '\telse_if = {\t# 전당대회에서 홍문표 선출 ' + M + '\n\t\tlimit = { has_country_flag = TFRKPHN_conv_hmp }\n\t\tcountry_event = { id = tfrkphn.7443 }\n\t}\n\telse_if = {\t# tnoh 총리가 사표를 냈으면 지지도 50 이상 홍문표, 아니면 오세훈\n\t\tlimit = { has_country_flag = TFRKPHN_pq_lee_out }\n\t\tif = { limit = { check_variable = { TFRKPHN_support_avg > 49.99 } } country_event = { id = tfrkphn.7443 } }\n\t\telse = { country_event = { id = tfrkphn.702 } }\n\t}')

# 4. 지도자 지킴이
p = 'common/on_actions/TFRKPHN_regime_guard_on_actions.txt'; t = rd(p); nl = nlof(t)
a = '\t\t\tif = { limit = { has_country_flag = TFRKPHN_successor_lee_in_je NOT = { has_country_flag = TFRKPHN_lij_dead } has_government = conservative'
if 'TFRKPHN_hmp_pres' not in t:
    assert t.count(a) == 1
    t = t.replace(a, '\t\t\tif = { limit = { has_country_flag = TFRKPHN_hmp_pres has_government = conservative NOT = { has_country_flag = TFRKPHN_lij_dead } NOT = { has_country_leader = { character = KOR_TFRKPHN_hong_moon_pyo_char ruling_only = yes } } } TFRKPHN_lead_hmp_pres = yes }\t' + M + nl
                  + a.replace('NOT = { has_country_flag = TFRKPHN_lij_dead }', 'NOT = { has_country_flag = TFRKPHN_lij_dead } NOT = { has_country_flag = TFRKPHN_hmp_pres }'))
    wr(p, t)

# 5. 이인제 과로 탭은 이인제가 지도자일 때만 보여서 (TFRKPHN_lij_active) 따로 할 일이 없다

# 6. 사건
EV = '''# [안내] 홍문표 후보 선출, 2027 대선 당선. tools/hmp/succ.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7442
	title = tfrkphn.7442.t
	desc = tfrkphn.7442.d
	picture = GFX_TFRKPHN_empty_desk
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7442.a
		custom_effect_tooltip = TFRKPHN_conv_hmp_tt
		set_country_flag = TFRKPHN_conv_hmp
		clr_country_flag = TFRKPHN_conv_oh
	}
}
country_event = {
	id = tfrkphn.7443
	title = tfrkphn.7443.t
	desc = tfrkphn.7443.d
	picture = GFX_TFRKPHN_hmp_conv
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7443.a
		custom_effect_tooltip = TFRKPHN_ge2027_hmp_tt
		TFRKPHN_ge2027_hmp_effect = yes
	}
}
'''
wr('events/TFRKPHN_hmp_succ_events.txt', EV)
T42 = """체육관 천장에는 당 깃발이 줄지어 걸려 있었다. 원래 이 자리의 주인공은 이인제로 정해져 있었다. 그가 총리공관에서 사표를 던지고 나간 뒤로, 당원들은 한동안 누가 그 빈자리를 채울지 입에 올리지 않았다.

홍문표는 연단에 오르기 전까지 원고를 세 번 고쳤다. 고칠 때마다 문장이 짧아졌다. 그는 이름난 연설가가 아니었다. 그를 아는 사람들은 대신 그가 농어촌공사 사장 시절 저수지 공사 현장을 한 곳도 빼놓지 않고 돌았다는 이야기를 했다.

연단에서 그는 대통령의 이름을 세 번 불렀고, 이인제의 이름은 한 번 불렀다. 전쟁 빚을 갚겠다던 전임 총리의 약속을 자기가 끝까지 들고 가겠다고 했다. 객석 앞줄의 대의원 몇은 고개를 끄덕였고, 뒷줄에서는 박수가 한 박자 늦게 따라왔다.

경선에 함께 나섰던 오세훈은 연설 내내 객석 맨 앞에 앉아 있었다. 그는 박수를 칠 때마다 옆자리 당원들보다 조금 늦었지만 끝까지 자리를 뜨지 않았다.

개표는 한 시간이 걸렸다. 결과가 발표되자 그는 먼저 대통령석 쪽으로 허리를 숙였다. 대통령은 자리에서 일어나 그의 손을 잡고 높이 들어 올렸다. 사진 기자들이 연단 아래로 몰려들었다.

그날 밤 홍성의 한 식당에서는 오래된 지역 당원들이 텔레비전 앞에 모여 앉아 있었다. 누군가 충청에서 대통령이 나오는 걸 살아서 보겠다고 말하자, 다른 누군가가 아직 본선이 남았다고 받았다. 그래도 그날은 아무도 먼저 자리를 뜨지 않았다."""
T43 = """선거 다음 날 새벽 두 시, 개표 방송의 숫자가 마침내 멈췄다. 홍문표는 여의도 당사 상황실에 있었다. 당선이 확실하다는 자막이 뜨자 젊은 당직자들이 먼저 소리를 질렀다. 그는 안경을 벗어 손수건으로 닦고 다시 썼다.

선거운동 기간 내내 상대 진영은 그를 홍준표의 그림자라고 불렀다. 그는 그 말을 부정하지 않았다. 전쟁을 이긴 정부의 빚은 그 정부의 사람이 갚아야 한다는 것이 그의 대답이었다. 화려한 공약은 없었고, 유세의 절반은 지방의 장터와 농협 창고 앞에서 열렸다.

당선 소감은 짧았다. 그는 이긴 전쟁에서 돌아오지 못한 장병들을 가장 먼저 불렀고, 그다음에 전임 대통령의 이름을 불렀다. 사표를 내고 떠난 이인제 전 총리의 이름은 부르지 않았다. 기자들이 묻자 그분이 그려 둔 길을 걷겠다고만 답했다.

개표 내내 충청의 숫자가 먼저 올라왔다. 홍성과 예산의 몇몇 개표소 밖에는 투표함이 도착하기도 전에 마을 사람들이 모여 있었다. 수도권은 새벽까지 엎치락뒤치락했다.

새벽 네 시, 청와대에서 전화가 왔다. 수화기 너머의 대통령은 축하한다는 말 뒤에 한참 말이 없다가, 집무실 책상 서랍에 두고 갈 것이 있다고 했다. 홍문표는 그게 무엇이냐고 묻지 않았다.

해가 뜨자 홍성 시장 상인들이 축하 현수막을 내걸었다. 글씨는 서툴렀지만 아무도 다시 쓰자고 하지 않았다."""
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
wr('localisation/korean/TFRKPHN_hmp_succ_l_korean.yml', 'l_korean:\n # [안내] tools/hmp/succ.py 가 만든다.\n'
   f' tfrkphn.7442.t:0 "대통령 후보 홍문표"\n tfrkphn.7442.d:0 "{esc(T42)}"\n tfrkphn.7442.a:0 "빈자리를 끝까지 들고 간다."\n'
   f' tfrkphn.7443.t:0 "제21대 대통령 홍문표"\n tfrkphn.7443.d:0 "{esc(T43)}"\n tfrkphn.7443.a:0 "서랍을 열어 본다."\n'
   ' TFRKPHN_conv_hmp_tt:0 "다음 대선에서 §Y홍문표§!가 대통령이 됩니다."\n'
   ' TFRKPHN_ge2027_hmp_tt:0 "§Y홍문표§!가 대통령이 됩니다. 이인제 정부의 틀을 이은 홍문표 정부의 중점 트리로 바뀝니다."\n', bom=True)
from PIL import Image, ImageFilter
ph = Image.open(R + 'tools/hmp/photo.png').convert('RGB')
bg = ph.resize((500, 667)).crop((0, 150, 500, 400)).filter(ImageFilter.GaussianBlur(14))
bg = Image.blend(bg, Image.new('RGB', bg.size, (25, 25, 45)), 0.55)
fg = ph.resize((188, 250)); bg.paste(fg, (290, 0))
bg.save(R + 'gfx/event_pictures/TFRKPHN_hmp_conv.png')
wr('interface/TFRKPHN_hmp_succ.gfx', 'spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_hmp_conv" texturefile = "gfx/event_pictures/TFRKPHN_hmp_conv.png" }\n}\n')
print('ok', len(T42.replace('\n', '')), len(T43.replace('\n', '')))

import subprocess, sys as _sys
def _filter(paths): subprocess.run([_sys.executable, R + 'tools/event_filter.py', '--force'] + [R + p for p in paths], check=True)  # 사용자 이벤트 사진 필터 (그림_규칙)
_filter(['gfx/event_pictures/TFRKPHN_hmp_conv.png'])
