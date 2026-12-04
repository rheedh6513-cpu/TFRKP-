# 홍준표 루트 전체를 TNO 브라질처럼 (2026-12-04 사용자 "홍준표 루트 전반 전체가 TNO 브라질 느낌 나게 특정만 아닌").
# 사용자가 고른 것: 출범부터 청와대-총리 줄다리기, 출범 개혁을 국회 법안으로, 패전 뒤 백일 위기. 장치 + 사건 많이.
#  1) 「홍준표 정부 출범」 사흘 뒤 7430: 대통령-총리 장치(pq)와 국회 본회의(bl)가 출범 때부터 열린다. 승전 전에는 다달이 따로 센다.
#     출범 가지와 전쟁 가지의 중점이 균형을 옮긴다. 참전(b02_02) 닷새 뒤 7431 전시 내각.
#  2) 출범 개혁 여섯(b01_03~08)이 법안 6~11이 된다. 원래 효과는 가결되어야 생긴다(tnoh/whole_pass.json 에 보관).
#     민주당이 150석을 넘으면 첫 법안에서 필리버스터(7432).
#  3) 「나락」(b05_01)부터 백일 위기(hc): 패전하면 탄핵은 무조건 된다(사용자 2026-12-04 "홍준표 패전하면 탄핵은 무조건되게").
#     위기 탭의 결정은 탄핵을 늦출 뿐이다(사용자 "100일 위기는 그저 늦춰주는 페이크결정"): 결정마다 남은 날을 5~15일 늘린다(모두 합쳐 60일까지).
#     위기 중이라도 찬성이 200을 넘으면 바로 탄핵된다 (2026-12-04 사용자 요청으로 바꿈).
#     남은 날이 0이 되면 탄핵소추안이 표결에 오른다. 지지도 40을 넘기면 여당이 흩어지지 않은 채(7437), 못 넘기면 갈라진 채(7438) 맞는다.
#     30일, 60일, 90일에 사건(7434~7436). 결정 여섯.
# build.py 와 events.py 를 고치지 않는다: 법안 6~11은 whole_bills.py 를 build.py 가 읽어 붙인다. 다시 돌려도 된다 (# tnow 표시).
import os, re, json
R = '/home/claude/work/'
T_DIR = os.path.dirname(os.path.abspath(__file__))
MARK = '# tnow'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
HDR = '# [안내] 홍준표 루트 전체 TNO식 장치 (2026-12-04). tools/tnoh/whole.py 가 만든다.\n'

BILL2 = [  # 번호, 중점, 이름, 찬성 비율
    (6, 'TFRKPHN_hong_b01_03', '사법시험 부활법', dict(PPP=0.85, DP=0.25, JP=0.10, PP=0.60, ORP=0.50, Ind=0.40)),
    (7, 'TFRKPHN_hong_b01_04', '근로기준법 개정안', dict(PPP=0.90, DP=0.05, JP=0.00, PP=0.50, ORP=0.30, Ind=0.30)),
    (8, 'TFRKPHN_hong_b01_05', '병역 제도 전환법', dict(PPP=0.70, DP=0.45, JP=0.50, PP=0.60, ORP=0.10, Ind=0.40)),
    (9, 'TFRKPHN_hong_b01_06', '고등교육법 개정안', dict(PPP=0.85, DP=0.35, JP=0.20, PP=0.60, ORP=0.60, Ind=0.50)),
    (10, 'TFRKPHN_hong_b01_07', '국가수사국 설치법', dict(PPP=0.80, DP=0.20, JP=0.10, PP=0.40, ORP=0.50, Ind=0.30)),
    (11, 'TFRKPHN_hong_b01_08', '공영방송 지배구조법', dict(PPP=0.75, DP=0.02, JP=0.00, PP=0.30, ORP=0.60, Ind=0.20)),
]
SHIFT = {'TFRKPHN_hong_b01_04': 5, 'TFRKPHN_hong_b01_07': -5, 'TFRKPHN_hong_b01_09': -5, 'TFRKPHN_hong_b01_10': 5, 'TFRKPHN_hong_b01_11': -5}

def block(s, fid):
    i = s.index(f'id = {fid}\n'); j = s.index('completion_reward = {', i)
    k = j + len('completion_reward = {'); d = 1
    while d:
        c = s[k]; d += (c == '{') - (c == '}'); k += 1
    return j, k

# ---------------------------------------------------------------- 1. 중점 고치기 (한 번만)
fp = 'common/national_focus/TFRKPHN_hong_focus.txt'
s = rd(fp)
PJ = os.path.join(T_DIR, 'whole_pass.json')
if MARK not in s:
    def rewrite(fid, fn):
        global s
        j, k = block(s, fid)
        body = s[j + len('completion_reward = {'):k - 1]
        s = s[:j] + 'completion_reward = {' + fn(body) + '}' + s[k:]
    PASS = {}
    for n, fid, nm, base in BILL2:
        j, k = block(s, fid)
        body = s[j + len('completion_reward = {'):k - 1]
        story = '\n'.join(l for l in body.split('\n') if '야당의 얼굴' in l)  # 다른 이야기 사건은 중점에 남긴다
        PASS[n] = '\n'.join(l for l in body.split('\n') if l.strip() and '야당의 얼굴' not in l) + '\n'
        rewrite(fid, lambda b, n=n, story=story: '\n\t\t\t' + MARK + f' 법안이 된다: 원래 효과는 TFRKPHN_bl_pass_{n} 로 옮겼다\n' + (story + '\n' if story else '') + f'\t\t\tTFRKPHN_bl_submit_{n} = yes\n\t\t\teffect_tooltip = {{ TFRKPHN_bl_pass_{n} = yes }}\n\t\t')
    json.dump(PASS, open(PJ, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rewrite('TFRKPHN_hong_b01_01', lambda b: b + '\t' + MARK + ' 청와대와 총리공관, 국회 본회의가 출범 때부터 열린다\n\t\t\thidden_effect = { country_event = { id = tfrkphn.7430 days = 3 } }\n\t\t')
    for fid, d in SHIFT.items():
        tt = 'p5' if d > 0 else 'm5'
        rewrite(fid, lambda b, d=d, tt=tt: b + f'\t{MARK}\n\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_pq_on }} custom_effect_tooltip = TFRKPHN_tnoh_pq_{tt}_tt hidden_effect = {{ set_temp_variable = {{ TFRKPHN_pq_d = {d} }} TFRKPHN_pq_shift = yes }} }}\n\t\t')
    rewrite('TFRKPHN_hong_b02_02', lambda b: b + f'\t{MARK} 전시 내각\n\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.7431 days = 5 }} }}\n\t\t')
    rewrite('TFRKPHN_hong_b05_01', lambda b: b + f'\t{MARK} 백일 위기\n\t\t\tcustom_effect_tooltip = TFRKPHN_hc_start_tt\n\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.7433 days = 2 }} }}\n\t\t')
    wr(fp, s)
PASS = {int(k): v for k, v in json.load(open(PJ, encoding='utf-8')).items()}

# 찬성이 200석을 넘으면 위기가 남아 있어도 탄핵 (2026-12-04 사용자 "탄핵 200석 넘으면 100일위기 남아도 무조건 탄핵").
# 예전에 더했던 위기 중 막는 조건을 뺀다.
ip = 'common/scripted_effects/TFRKPHN_impeach_scripted_effects.txt'; it = rd(ip)
g = ' NOT = { has_country_flag = TFRKPHN_hc_on }'
if g in it:
    assert it.count(g) == 1
    wr(ip, it.replace(g, ''))

# build.py 가 읽을 법안 목록
open(os.path.join(T_DIR, 'whole_bills.py'), 'w', encoding='utf-8', newline='\n').write(
    '# whole.py 가 만든다. build.py 가 읽어 법안 목록 끝에 붙인다.\nBILLS2 = ' + repr([(n, fid, base) for n, fid, nm, base in BILL2]) + '\nPASS2 = ' + repr(PASS) + '\n')
b = open(os.path.join(T_DIR, 'build.py'), encoding='utf-8').read()
hook = "\n# 홍준표 루트 전체(whole.py)의 법안 6~11\ntry:\n    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n    from whole_bills import BILLS2, PASS2\n    BILLS += BILLS2; PASS.update(PASS2)\nexcept ImportError:\n    pass\n"
if 'whole_bills' not in b:
    a = "\neff = HDR\n"
    assert b.count(a) == 1
    b = b.replace(a, hook + a); open(os.path.join(T_DIR, 'build.py'), 'w', encoding='utf-8', newline='\n').write(b)

# ---------------------------------------------------------------- 2. 효과
E = HDR + '''# 출범 때 장치를 연다 (승전의 TFRKPHN_tnoh_start 와 같은 깃발과 값을 쓴다. 승전 때는 이미 열려 있으면 건너뛴다)
TFRKPHN_tnow_start = {
	if = { limit = { NOT = { has_country_flag = TFRKPHN_pq_on } NOT = { has_country_flag = TFRKPHN_pq_lee_out } has_idea = TFRKPHN_lee_in_je_HM }
		set_country_flag = TFRKPHN_pq_on
		set_variable = { TFRKPHN_pq_bal = 50 }
		set_variable = { TFRKPHN_pq_rel = 65 }
		add_dynamic_modifier = { modifier = TFRKPHN_pq_mod }
		TFRKPHN_pq_refresh = yes
	}
	set_country_flag = TFRKPHN_bl_open
	set_variable = { TFRKPHN_tnow_tick = 0 }
}
# 백일 위기: 남은 날, 전국 지지도(TFRKPHN_support_avg), 여당 이탈표(TFRKPHN_imp_def)
TFRKPHN_hc_start = {
	set_country_flag = TFRKPHN_hc_on
	set_variable = { TFRKPHN_hc_days = 100 }
	set_variable = { TFRKPHN_hc_tick = 0 }
	set_variable = { TFRKPHN_hc_delay = 0 }
	set_country_flag = TFRKPHN_hc_begun
	if = { limit = { NOT = { has_variable = TFRKPHN_imp_def } } set_variable = { TFRKPHN_imp_def = 0 } }
	add_dynamic_modifier = { modifier = TFRKPHN_hc_mod }
}
TFRKPHN_hc_sup = {	# TFRKPHN_support_delta 만큼 전국 지지도를 옮긴다
	TFRKPHN_support_add_all = yes
}
TFRKPHN_hc_def = {	# TFRKPHN_hc_d 만큼 여당 이탈표를 옮긴다
	add_to_variable = { TFRKPHN_imp_def = TFRKPHN_hc_d }
	clamp_variable = { var = TFRKPHN_imp_def min = 0 max = 120 }
	if = { limit = { OR = { has_country_flag = TFRKPHN_imp_on has_country_flag = TFRKPHN_hc_on } } TFRKPHN_imp_refresh = yes }
}
TFRKPHN_hc_push = {	# 표결을 TFRKPHN_hc_add 일 늦춘다. 모두 합쳐 60일을 넘지 않는다
	set_temp_variable = { TFRKPHN_hc_room = 60 }
	subtract_from_temp_variable = { TFRKPHN_hc_room = TFRKPHN_hc_delay }
	if = { limit = { check_variable = { TFRKPHN_hc_add > TFRKPHN_hc_room } } set_temp_variable = { TFRKPHN_hc_add = TFRKPHN_hc_room } }
	if = { limit = { check_variable = { TFRKPHN_hc_add > 0 } }
		add_to_variable = { TFRKPHN_hc_days = TFRKPHN_hc_add }
		add_to_variable = { TFRKPHN_hc_delay = TFRKPHN_hc_add }
	}
}
TFRKPHN_hc_daily = {
	# 200석이 넘어 탄핵이 먼저 왔으면 위기를 조용히 닫는다
	if = { limit = { OR = { has_country_flag = TFRKPHN_imp_ready has_country_flag = TFRKPHN_imp_done } }
		clr_country_flag = TFRKPHN_hc_on
		remove_dynamic_modifier = { modifier = TFRKPHN_hc_mod }
	}
	else = {
	# 위기 중에는 매일 찬성 표를 센다 (200을 넘으면 imp_refresh 가 탄핵을 부른다)
	TFRKPHN_imp_refresh = yes
	subtract_from_variable = { TFRKPHN_hc_days = 1 }
	add_to_variable = { TFRKPHN_hc_tick = 1 }
	if = { limit = { check_variable = { TFRKPHN_hc_tick > 9.5 } }
		set_variable = { TFRKPHN_hc_tick = 0 }
		# 지지도가 낮으면 열흘마다 여당 의원들이 흔들린다
		if = { limit = { check_variable = { TFRKPHN_support_avg < 35 } } set_temp_variable = { TFRKPHN_hc_d = 3 } TFRKPHN_hc_def = yes }
		else_if = { limit = { check_variable = { TFRKPHN_support_avg < 40 } } set_temp_variable = { TFRKPHN_hc_d = 1 } TFRKPHN_hc_def = yes }
	}
	if = { limit = { check_variable = { TFRKPHN_hc_days < 70.5 } NOT = { has_country_flag = TFRKPHN_hc_e70 } } set_country_flag = TFRKPHN_hc_e70 country_event = { id = tfrkphn.7434 } }
	if = { limit = { check_variable = { TFRKPHN_hc_days < 40.5 } NOT = { has_country_flag = TFRKPHN_hc_e40 } } set_country_flag = TFRKPHN_hc_e40 country_event = { id = tfrkphn.7435 } }
	if = { limit = { check_variable = { TFRKPHN_hc_days < 10.5 } NOT = { has_country_flag = TFRKPHN_hc_e10 } } set_country_flag = TFRKPHN_hc_e10 country_event = { id = tfrkphn.7436 } }
	if = { limit = { check_variable = { TFRKPHN_hc_days < 0.5 } }
		clr_country_flag = TFRKPHN_hc_on
		remove_dynamic_modifier = { modifier = TFRKPHN_hc_mod }
		if = { limit = { check_variable = { TFRKPHN_support_avg > 39.999 } } country_event = { id = tfrkphn.7439 } }
		else = { country_event = { id = tfrkphn.7438 } }
	}
	}
}
'''
wr('common/scripted_effects/TFRKPHN_tnow_scripted_effects.txt', E)
wr('common/dynamic_modifiers/TFRKPHN_tnow_dynamic_modifiers.txt', HDR + '''TFRKPHN_hc_mod = {
	enable = { always = yes }
	remove_trigger = { NOT = { has_country_flag = TFRKPHN_hc_on } }
	icon = GFX_idea_TFRKP_placehold_idea
	political_power_factor = -0.15
	stability_weekly = -0.002
}
TFRKPHN_hc_scar = {
	icon = GFX_idea_TFRKP_placehold_idea
	stability_factor = -0.03
	political_power_factor = -0.05
}
TFRKPHN_hc_held = {
	icon = GFX_idea_TFRKP_placehold_idea
	stability_factor = 0.03
	political_power_factor = 0.05
}
''')
wr('common/on_actions/TFRKPHN_tnow_on_actions.txt', HDR + '''on_actions = {
	on_daily_KOR = {
		effect = {
			# 승전 전에는 대통령-총리 장치를 다달이 따로 센다 (승전 뒤에는 청구서가 센다)
			if = { limit = { has_country_flag = TFRKPHN_pq_on NOT = { has_country_flag = TFRKPHN_vb_on } }
				add_to_variable = { TFRKPHN_tnow_tick = 1 }
				if = { limit = { check_variable = { TFRKPHN_tnow_tick > 29.5 } } set_variable = { TFRKPHN_tnow_tick = 0 } TFRKPHN_pq_monthly = yes }
			}
			if = { limit = { has_country_flag = TFRKPHN_hc_on } TFRKPHN_hc_daily = yes }
			# 패전했는데 첫 패전 중점을 미뤄도 60일 뒤에는 백일 위기가 시작된다 (패전하면 탄핵은 무조건)
			if = { limit = { has_global_flag = PRC_taiwan_war_won has_completed_focus = TFRKPHN_hong_b02_02 NOT = { has_country_flag = TFRKPHN_hc_begun } NOT = { has_country_flag = TFRKPHN_imp_done } NOT = { has_country_flag = TFRKPHN_imp_ready } }
				add_to_variable = { TFRKPHN_hc_wait = 1 }
				if = { limit = { check_variable = { TFRKPHN_hc_wait > 59.5 } } country_event = { id = tfrkphn.7433 } }
			}
			# 민주당이 과반 가까이 쥐고 있으면 처음 토론하는 법안에 필리버스터
			if = { limit = { has_country_flag = TFRKPHN_bl_on NOT = { has_country_flag = TFRKPHN_tnow_fb } has_variable = KOR_NatAsm_DP_seats check_variable = { KOR_NatAsm_DP_seats > 149.5 } check_variable = { TFRKPHN_bl_days < 35.5 } }
				set_country_flag = TFRKPHN_tnow_fb
				country_event = { id = tfrkphn.7432 }
			}
		}
	}
}
''')

# ---------------------------------------------------------------- 3. 결정 (백일 위기)
def dec(key, cost, days, eff, avail='', icon='GFX_decision_generic_political_actions', once=False):
    rr = '' if once else f'\t\tdays_re_enable = {days}\n'
    fo = '\t\tfire_only_once = yes\n' if once else ''
    return f'''	{key} = {{
		icon = {icon}
		cost = {cost}
{rr}{fo}		available = {{ {avail} }}
		complete_effect = {{
{eff}		}}
		ai_will_do = {{ factor = 0 }}
	}}
'''
def sup(d): return f'set_temp_variable = {{ TFRKPHN_support_delta = {d} }} TFRKPHN_hc_sup = yes'
def dfx(d): return f'set_temp_variable = {{ TFRKPHN_hc_d = {d} }} TFRKPHN_hc_def = yes'
D = HDR + 'TFRKPHN_hc_category = {\n'
D += dec('TFRKPHN_hc_d_apology', 50, 30, f'\t\t\tcustom_effect_tooltip = TFRKPHN_hc_d_apology_tt\n\t\t\thidden_effect = {{ set_temp_variable = {{ TFRKPHN_hc_add = 7 }} TFRKPHN_hc_push = yes {sup(3)} }}\n', icon='GFX_decision_generic_speech', avail='check_variable = { TFRKPHN_hc_delay < 60 }')
D += dec('TFRKPHN_hc_d_fire', 40, 0, f'\t\t\tadd_war_support = -0.03\n\t\t\tcustom_effect_tooltip = TFRKPHN_hc_d_fire_tt\n\t\t\thidden_effect = {{ set_temp_variable = {{ TFRKPHN_hc_add = 10 }} TFRKPHN_hc_push = yes {sup(2)} {dfx(-4)} }}\n', once=True, avail='check_variable = { TFRKPHN_hc_delay < 60 }')
D += dec('TFRKPHN_hc_d_cabinet', 0, 0, f'\t\t\tadd_political_power = -50\n\t\t\tcustom_effect_tooltip = TFRKPHN_hc_d_cabinet_tt\n\t\t\thidden_effect = {{ TFRKPHN_clear_foreign_minister = yes TFRKPHN_clear_economic_minister = yes TFRKPHN_clear_interior_minister = yes TFRKPHN_clear_intelligence_minister = yes TFRKPHN_clear_theorist_minister = yes set_temp_variable = {{ TFRKPHN_hc_add = 15 }} TFRKPHN_hc_push = yes {sup(5)} {dfx(-8)} }}\n', avail='check_variable = { TFRKPHN_hc_delay < 60 }', once=True)
D += dec('TFRKPHN_hc_d_elders', 30, 20, f'\t\t\tcustom_effect_tooltip = TFRKPHN_hc_d_elders_tt\n\t\t\thidden_effect = {{ set_temp_variable = {{ TFRKPHN_hc_add = 5 }} TFRKPHN_hc_push = yes {dfx(-5)} }}\n', avail='check_variable = { TFRKPHN_hc_delay < 60 }')
D += dec('TFRKPHN_hc_d_rally', 25, 30, f'\t\t\tadd_war_support = 0.02\n\t\t\tcustom_effect_tooltip = TFRKPHN_hc_d_rally_tt\n\t\t\thidden_effect = {{ set_temp_variable = {{ TFRKPHN_hc_add = 5 }} TFRKPHN_hc_push = yes {dfx(-3)} {sup(-1)} }}\n', icon='GFX_decision_generic_civil_support', avail='check_variable = { TFRKPHN_hc_delay < 60 }')
D += dec('TFRKPHN_hc_d_summit', 60, 45, f'\t\t\tcustom_effect_tooltip = TFRKPHN_hc_d_summit_tt\n\t\t\thidden_effect = {{ set_temp_variable = {{ TFRKPHN_hc_add = 10 }} TFRKPHN_hc_push = yes {sup(2)} {dfx(-6)} if = {{ limit = {{ has_country_flag = TFRKPHN_pq_on }} set_temp_variable = {{ TFRKPHN_pq_d = 10 }} TFRKPHN_pq_shift = yes }} }}\n', icon='GFX_decision_generic_political_discourse', avail='check_variable = { TFRKPHN_hc_delay < 60 }')
D += '}\n'
wr('common/decisions/TFRKPHN_tnow_decisions.txt', D)
wr('common/decisions/categories/TFRKPHN_tnow_categories.txt', HDR + '''TFRKPHN_hc_category = {
	icon = generic_political_actions
	priority = 241
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_hc_on }
	visible_when_empty = yes
}
''')

# ---------------------------------------------------------------- 4. 사건
def ev(i, pic, opts, immediate=''):
    s = f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n\tdesc = tfrkphn.{i}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
    if immediate: s += f'\timmediate = {{ {immediate} }}\n'
    for k, body in opts: s += f'\toption = {{\n\t\tname = tfrkphn.{i}.{k}\n{body}\t}}\n'
    return s + '}\n'
def pq(b, r): return f'set_temp_variable = {{ TFRKPHN_pq_d = {b} }} TFRKPHN_pq_shift = yes add_to_variable = {{ TFRKPHN_pq_rel = {r} }} TFRKPHN_pq_refresh = yes'
V = HDR + 'add_namespace = tfrkphn\n'
V += ev(7430, 'GFX_TFRKPHN_cabinet', [('a', '\t\tcustom_effect_tooltip = TFRKPHN_tnow_start_tt\n\t\tTFRKPHN_tnow_start = yes\n')])
V += ev(7431, 'GFX_TFRKPHN_hong_press', [
    ('a', f'\t\tadd_war_support = 0.03\n\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_pq_on }} custom_effect_tooltip = TFRKPHN_tnow_pq_m15_tt hidden_effect = {{ {pq(-15, -5)} }} }}\n'),
    ('b', f'\t\tadd_stability = 0.02\n\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_pq_on }} custom_effect_tooltip = TFRKPHN_tnow_pq_p10_tt hidden_effect = {{ {pq(10, 5)} }} }}\n')])
V += ev(7432, 'GFX_TFRKPHN_assembly_vote', [
    ('a', '\t\tcustom_effect_tooltip = TFRKPHN_tnow_fb_wait_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_bl_days = 15 } }\n\t\tadd_political_power = 25\n'),
    ('b', '\t\tadd_political_power = -40\n\t\tadd_stability = -0.01\n\t\tcustom_effect_tooltip = TFRKPHN_tnow_fb_cut_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_bl_days = 5 } add_to_variable = { TFRKPHN_bl_fDP = -0.05 } add_to_variable = { TFRKPHN_bl_fPPP = 0.05 } TFRKPHN_bl_count = yes }\n')])
V += ev(7433, 'GFX_TFRKPHN_angry_rally', [('a', '\t\tcustom_effect_tooltip = TFRKPHN_hc_open_tt\n')], immediate='hidden_effect = { if = { limit = { NOT = { has_country_flag = TFRKPHN_hc_begun } NOT = { has_country_flag = TFRKPHN_imp_done } NOT = { has_country_flag = TFRKPHN_imp_ready } } TFRKPHN_hc_start = yes } }')
V += ev(7434, 'GFX_TFRKPHN_angry_rally', [
    ('a', f'\t\tadd_political_power = -30\n\t\tcustom_effect_tooltip = TFRKPHN_hc_e1a_tt\n\t\thidden_effect = {{ {sup(2)} }}\n'),
    ('b', f'\t\tadd_war_support = 0.02\n\t\tcustom_effect_tooltip = TFRKPHN_hc_e1b_tt\n\t\thidden_effect = {{ {sup(-2)} {dfx(-2)} }}\n')])
V += ev(7435, 'GFX_TFRKPHN_amend_assembly', [
    ('a', f'\t\tcustom_effect_tooltip = TFRKPHN_hc_e2a_tt\n\t\thidden_effect = {{ {dfx(-10)} if = {{ limit = {{ has_country_flag = TFRKPHN_pq_on }} set_temp_variable = {{ TFRKPHN_pq_d = 15 }} TFRKPHN_pq_shift = yes }} }}\n\t\tadd_political_power = -50\n'),
    ('b', f'\t\tadd_political_power = 50\n\t\tcustom_effect_tooltip = TFRKPHN_hc_e2b_tt\n\t\thidden_effect = {{ {dfx(6)} }}\n')])
V += ev(7436, 'GFX_TFRKPHN_hong_press', [
    ('a', f'\t\tadd_political_power = -75\n\t\tcustom_effect_tooltip = TFRKPHN_hc_e3a_tt\n\t\thidden_effect = {{ {sup(3)} }}\n'),
    ('b', '\t\tcustom_effect_tooltip = TFRKPHN_hc_e3b_tt\n')])
# 페이크를 넘겨도 탄핵: 지지도 40을 지키고 백일을 버티면 자서전 대목이 다시 불거진다 (2026-12-04 사용자 "강제로 100일을 했다치면 돼지발정제 나오게")
V += ev(7439, 'GFX_TFRKPHN_hong_press', [('a', f'\t\tadd_political_power = -50\n\t\tadd_stability = -0.05\n\t\tcustom_effect_tooltip = TFRKPHN_hc_pig_tt\n\t\thidden_effect = {{ set_country_flag = TFRKPHN_hc_survived set_country_flag = TFRKPHN_hc_pig set_temp_variable = {{ TFRKPHN_support_delta = -10 }} TFRKPHN_support_add_all = yes if = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_imp_done }} NOT = {{ has_country_flag = TFRKPHN_imp_ready }} }} set_country_flag = TFRKPHN_imp_ready clr_country_flag = TFRKPHN_imp_on country_event = {{ id = tfrkphn.7023 days = 7 }} }} }}\n')])
V += ev(7437, 'GFX_TFRKPHN_cabinet', [('a', f'\t\tadd_political_power = 50\n\t\tcustom_effect_tooltip = TFRKPHN_hc_held_tt\n\t\thidden_effect = {{ set_country_flag = TFRKPHN_hc_survived if = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_imp_done }} NOT = {{ has_country_flag = TFRKPHN_imp_ready }} }} set_country_flag = TFRKPHN_imp_ready clr_country_flag = TFRKPHN_imp_on country_event = {{ id = tfrkphn.7023 days = 7 }} }} }}\n')])
V += ev(7438, 'GFX_TFRKPHN_imp_gavel', [('a', f'\t\tadd_stability = -0.05\n\t\tadd_dynamic_modifier = {{ modifier = TFRKPHN_hc_scar days = 365 }}\n\t\tcustom_effect_tooltip = TFRKPHN_hc_fail_tt\n\t\thidden_effect = {{ set_country_flag = TFRKPHN_hc_failed if = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_imp_done }} NOT = {{ has_country_flag = TFRKPHN_imp_ready }} }} set_country_flag = TFRKPHN_imp_ready clr_country_flag = TFRKPHN_imp_on country_event = {{ id = tfrkphn.7023 days = 7 }} }} }}\n')])
V = V.replace('if = { NOT = { has_country_flag = TFRKPHN_imp_on } } ', '')
wr('events/TFRKPHN_tnow_events.txt', V)
print('ok', len(PASS))
