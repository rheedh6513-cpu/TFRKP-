# 홍준표 승전 루트 TNO식 장치 (2026-12-03): 승리의 청구서, 대통령과 총리, 국회 본회의 법안, 총파업, 승전 장성
# 만드는 파일은 모두 TFRKPHN_tnoh_ 로 시작한다. 홍준표 트리와 기존 파일은 patch.py 가 고친다.
import os, re
R = '/home/claude/work'
def W(p, s, bom=False):
    p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

HDR = '# [안내] 홍준표 승전 루트 TNO식 장치 (사용자 2026-12-03 0시: TNO 브라질처럼). tnoh/build.py 가 만든다.\n'

# ---------------------------------------------------------------- 법안
# 번호, 이름 키, 중점, 기본 찬성 비율 (국민의힘, 민주당, 정의당, 국민의당, 기타 원외 성향 정당, 무소속)
BILLS = [
    (1, 'TFRKPHN_hong_b03_07', dict(PPP=0.90, DP=0.05, JP=0.00, PP=0.50, ORP=0.10, Ind=0.30)),
    (2, 'TFRKPHN_hong_b03_12', dict(PPP=0.80, DP=0.35, JP=0.30, PP=0.50, ORP=0.20, Ind=0.40)),
    (3, 'TFRKPHN_hong_b03_29', dict(PPP=0.95, DP=0.10, JP=0.00, PP=0.60, ORP=0.10, Ind=0.30)),
    (4, 'TFRKPHN_hong_b03_42', dict(PPP=0.80, DP=0.55, JP=0.60, PP=0.50, ORP=0.40, Ind=0.50)),
    (5, 'TFRKPHN_hong_b03_37', dict(PPP=0.75, DP=0.10, JP=0.00, PP=0.30, ORP=0.05, Ind=0.30)),
]
PARTIES = ['PPP', 'DP', 'JP', 'PP', 'ORP', 'Ind']
# 통과했을 때의 효과 = 중점에서 옮겨 온 효과
PASS = {
1: '''	custom_effect_tooltip = TFRKPHN_sp_jin_07_tt
	hidden_effect = {
		TFRKPHN_sp_jin_init = yes
		add_to_variable = { TFRKPHN_sp_jin_eff = 0.05 }
		add_to_variable = { TFRKPHN_sp_jin_ind = 0.02 }
	}
	country_event = tfrkphn.756
	add_political_power = 50
	set_temp_variable = { income_var_temp = 15 }
	add_income_with_inflation = yes
	custom_effect_tooltip = TFRKPHN_tnoh_gs_warn_tt
	hidden_effect = { if = { limit = { NOT = { has_country_flag = TFRKPHN_gs_done } NOT = { has_country_flag = TFRKPHN_gs_on } } country_event = { id = tfrkphn.7388 days = 20 } } }
''',
2: '''	country_event = tfrkphn.761
	army_experience = 50
	if = { limit = { has_idea = KOR_only_male_service } remove_ideas = KOR_only_male_service }
	if = { limit = { has_idea = medium_female_service } remove_ideas = medium_female_service }
	if = { limit = { NOT = { has_idea = higher_female_service } } add_ideas = higher_female_service }
	custom_effect_tooltip = TFRKPHN_tnoh_gn_up5_tt
	hidden_effect = { add_to_variable = { TFRKPHN_gn_voice = 5 } TFRKPHN_gn_refresh = yes }
''',
3: '''	country_event = tfrkphn.823
	set_temp_variable = { income_var_temp = 25 }
	add_income_with_inflation = yes
	add_ideas = TFRKPHN_corp_tax_cut
''',
4: '''	country_event = tfrkphn.809
	set_temp_variable = { TFRKPHN_dev_tmp = 0.005 }
	custom_effect_tooltip = TFRKPHN_dev_m_pov_up_tt
	hidden_effect = { add_to_variable = { TFRKPHN_dev_m_pov = 0.005 } TFRKPHN_dev_monthly_ensure = yes }
	add_stability = 0.03
''',
5: '''	country_event = tfrkphn.804
	add_war_support = 0.05
	army_experience = 25
	custom_effect_tooltip = TFRKPHN_tnoh_gn_up5_tt
	hidden_effect = { add_to_variable = { TFRKPHN_gn_voice = 5 } TFRKPHN_gn_refresh = yes }
''',
}

# 홍준표 루트 전체(whole.py)의 법안 6~11
try:
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from whole_bills import BILLS2, PASS2
    BILLS += BILLS2; PASS.update(PASS2)
except ImportError:
    pass

eff = HDR
# ---------------- 승리의 청구서
eff += '''
# ===== 1. 승리의 청구서: 전쟁 빚, 보훈 부담, 대만 재건 약속, 중국의 보복, 물가 (0~100) =====
TFRKPHN_tnoh_start = {
	custom_effect_tooltip = TFRKPHN_tnoh_start_tt
	hidden_effect = {
		if = { limit = { NOT = { has_country_flag = TFRKPHN_vb_on } }
			set_country_flag = TFRKPHN_vb_on
			set_variable = { TFRKPHN_vb_debt = 60 }
			set_variable = { TFRKPHN_vb_vet = 55 }
			set_variable = { TFRKPHN_vb_tw = 40 }
			set_variable = { TFRKPHN_vb_cn = 60 }
			set_variable = { TFRKPHN_vb_price = 45 }
			# 전쟁 때 무엇을 했는지에 따라 청구서가 달라진다
			if = { limit = { has_completed_focus = TFRKPHN_hong_b02_12 } add_to_variable = { TFRKPHN_vb_vet = 15 } add_to_variable = { TFRKPHN_vb_debt = 5 } }
			if = { limit = { has_completed_focus = TFRKPHN_hong_b02_04 } add_to_variable = { TFRKPHN_vb_debt = 5 } }
			if = { limit = { has_completed_focus = TFRKPHN_hong_b02_06 } add_to_variable = { TFRKPHN_vb_debt = 5 } }
			if = { limit = { has_completed_focus = TFRKPHN_hong_b02_11 } add_to_variable = { TFRKPHN_vb_debt = -10 } }
			if = { limit = { has_completed_focus = TFRKPHN_hong_b02_07 } add_to_variable = { TFRKPHN_vb_cn = 10 } }
			if = { limit = { has_country_flag = TFRKPHN_hong_tw_bill_passed } add_to_variable = { TFRKPHN_vb_tw = 15 } }
			set_variable = { TFRKPHN_vb_tick = 0 }
			add_dynamic_modifier = { modifier = TFRKPHN_vb_mod }
			TFRKPHN_vb_refresh = yes
		}
		if = { limit = { always = no }	# 이낙연 루트로 옮김 (tools/nak_pm)
			set_country_flag = TFRKPHN_pq_on
			set_variable = { TFRKPHN_pq_bal = 50 }
			set_variable = { TFRKPHN_pq_rel = 55 }
			add_dynamic_modifier = { modifier = TFRKPHN_pq_mod }
			TFRKPHN_pq_refresh = yes
		}
		if = { limit = { NOT = { has_variable = TFRKPHN_gn_voice } }
			set_variable = { TFRKPHN_gn_voice = 30 }
			add_dynamic_modifier = { modifier = TFRKPHN_gn_mod }
			TFRKPHN_gn_refresh = yes
		}
		set_country_flag = TFRKPHN_bl_open
	}
}
TFRKPHN_vb_refresh = {
	clamp_variable = { var = TFRKPHN_vb_debt min = 0 max = 100 }
	clamp_variable = { var = TFRKPHN_vb_vet min = 0 max = 100 }
	clamp_variable = { var = TFRKPHN_vb_tw min = 0 max = 100 }
	clamp_variable = { var = TFRKPHN_vb_cn min = 0 max = 100 }
	clamp_variable = { var = TFRKPHN_vb_price min = 0 max = 100 }
	# 소비재 공장: 빚 100이면 +10%
	set_variable = { TFRKPHN_vb_m_cg = TFRKPHN_vb_debt }
	multiply_variable = { TFRKPHN_vb_m_cg = 0.001 }
	# 안정도: 물가 30 넘는 만큼 0.2%씩 깎인다
	set_variable = { TFRKPHN_vb_m_stab = TFRKPHN_vb_price }
	subtract_from_variable = { TFRKPHN_vb_m_stab = 30 }
	clamp_variable = { var = TFRKPHN_vb_m_stab min = 0 max = 70 }
	multiply_variable = { TFRKPHN_vb_m_stab = -0.002 }
	# 정치력: 보훈 부담 100이면 -15%
	set_variable = { TFRKPHN_vb_m_pp = TFRKPHN_vb_vet }
	multiply_variable = { TFRKPHN_vb_m_pp = -0.0015 }
	# 공장 생산: 중국의 보복 100이면 -10%
	set_variable = { TFRKPHN_vb_m_ind = TFRKPHN_vb_cn }
	multiply_variable = { TFRKPHN_vb_m_ind = -0.001 }
	# 대만 재건 약속: 남은 만큼 정치력 일일 획득이 준다 (100이면 -0.2)
	set_variable = { TFRKPHN_vb_m_ppd = TFRKPHN_vb_tw }
	multiply_variable = { TFRKPHN_vb_m_ppd = -0.002 }
	set_variable = { TFRKPHN_vb_sum = TFRKPHN_vb_debt }
	add_to_variable = { TFRKPHN_vb_sum = TFRKPHN_vb_vet }
	add_to_variable = { TFRKPHN_vb_sum = TFRKPHN_vb_tw }
	add_to_variable = { TFRKPHN_vb_sum = TFRKPHN_vb_cn }
	add_to_variable = { TFRKPHN_vb_sum = TFRKPHN_vb_price }
	divide_variable = { TFRKPHN_vb_sum = 5 }
	round_variable = TFRKPHN_vb_sum
	force_update_dynamic_modifier = yes
}
TFRKPHN_vb_monthly = {
	# 이자: 빚은 다달이 1씩 는다
	add_to_variable = { TFRKPHN_vb_debt = 1 }
	# 빚이 많으면 물가가 오르고, 적으면 내린다
	if = { limit = { check_variable = { TFRKPHN_vb_debt > 60 } } add_to_variable = { TFRKPHN_vb_price = 1 } }
	if = { limit = { check_variable = { TFRKPHN_vb_debt < 30 } } add_to_variable = { TFRKPHN_vb_price = -1 } }
	# 중국의 보복은 시간이 지나면 조금씩 풀린다
	add_to_variable = { TFRKPHN_vb_cn = -1 }
	# 보훈 부담이 크면 예비역 장성들의 목소리가 커진다
	if = { limit = { check_variable = { TFRKPHN_vb_vet > 50 } } add_to_variable = { TFRKPHN_gn_voice = 1 } }
	if = { limit = { check_variable = { TFRKPHN_vb_vet < 30 } } add_to_variable = { TFRKPHN_gn_voice = -1 } }
	TFRKPHN_gn_refresh = yes
	TFRKPHN_vb_refresh = yes
}

# ===== 2. 대통령과 총리: 관계(0~100) 하나 =====
# 2026-12-04 사용자 "청와대와 총리공관 좀 복잡한거같다" -> 관계 하나만 남긴다.
# 예전의 힘의 균형(pq_bal)은 늘 50에 둔다. 어디서든 균형을 옮기면 그 절반이 관계로 바뀐다
# (총리 쪽 = 협조, 대통령 쪽 = 마찰). 그래서 균형을 건드리던 중점, 사건, 결정은 그대로 둬도 된다.
TFRKPHN_pq_refresh = {
	if = { limit = { has_variable = TFRKPHN_pq_bal }
		set_temp_variable = { TFRKPHN_pq_t = TFRKPHN_pq_bal }
		subtract_from_temp_variable = { TFRKPHN_pq_t = 50 }
		divide_temp_variable = { TFRKPHN_pq_t = 2 }
		add_to_variable = { TFRKPHN_pq_rel = TFRKPHN_pq_t }
	}
	set_variable = { TFRKPHN_pq_bal = 50 }
	clamp_variable = { var = TFRKPHN_pq_rel min = 0 max = 100 }
	# 관계가 50보다 좋으면 정치력(±10%)과 안정도(±5%)가 오르고, 나쁘면 내린다
	set_variable = { TFRKPHN_pq_m_pp = TFRKPHN_pq_rel }
	subtract_from_variable = { TFRKPHN_pq_m_pp = 50 }
	multiply_variable = { TFRKPHN_pq_m_pp = 0.002 }
	set_variable = { TFRKPHN_pq_m_stab = TFRKPHN_pq_rel }
	subtract_from_variable = { TFRKPHN_pq_m_stab = 50 }
	multiply_variable = { TFRKPHN_pq_m_stab = 0.001 }
	set_variable = { TFRKPHN_pq_m_ws = 0 }
	force_update_dynamic_modifier = yes
}
TFRKPHN_pq_daily = {
	if = { limit = { NOT = { OR = { has_idea = TFRKPHN_jeong_chung_rae_HM has_idea = TFRKPHN_kim_kyung_soo_HM } } }
		clr_country_flag = TFRKPHN_pq_on
		remove_dynamic_modifier = { modifier = TFRKPHN_pq_mod }
	}
	else_if = { limit = { check_variable = { TFRKPHN_pq_rel < 20 } NOT = { has_country_flag = TFRKPHN_pq_ev_resign } }
		set_country_flag = TFRKPHN_pq_ev_resign
		activate_mission = TFRKPHN_pq_crisis
	}
}
TFRKPHN_pq_monthly = {
	TFRKPHN_pq_refresh = yes
}
# 중점에서 부른다: TFRKPHN_pq_d 만큼 균형을 옮긴다 (음수는 대통령 쪽)
TFRKPHN_pq_shift = {
	if = { limit = { has_country_flag = TFRKPHN_pq_on }
		add_to_variable = { TFRKPHN_pq_bal = TFRKPHN_pq_d }
		TFRKPHN_pq_refresh = yes
	}
}

# ===== 3. 승전 장성들의 목소리 (0~100) =====
TFRKPHN_gn_refresh = {
	clamp_variable = { var = TFRKPHN_gn_voice min = 0 max = 100 }
	set_variable = { TFRKPHN_gn_m_ws = TFRKPHN_gn_voice }
	multiply_variable = { TFRKPHN_gn_m_ws = 0.0005 }
	set_variable = { TFRKPHN_gn_m_stab = TFRKPHN_gn_voice }
	multiply_variable = { TFRKPHN_gn_m_stab = -0.0005 }
	force_update_dynamic_modifier = yes
	if = { limit = { check_variable = { TFRKPHN_gn_voice > 59.5 } NOT = { has_country_flag = TFRKPHN_gn_ev1 } has_country_flag = TFRKP_HN_hong_president }
		set_country_flag = TFRKPHN_gn_ev1
		country_event = { id = tfrkphn.7392 days = 2 }
	}
	if = { limit = { check_variable = { TFRKPHN_gn_voice > 84.5 } NOT = { has_country_flag = TFRKPHN_gn_ev2 } has_country_flag = TFRKP_HN_hong_president }
		set_country_flag = TFRKPHN_gn_ev2
		country_event = { id = tfrkphn.7393 days = 2 }
	}
}

# ===== 4. 국회 본회의: 법안 하나씩 45일 토론 뒤 표결. 찬성 = 정당별 의석 x 찬성 비율 =====
'''
# 법안 발의 (중점에서)
for n, fid, base in BILLS:
    eff += f'''TFRKPHN_bl_submit_{n} = {{
	custom_effect_tooltip = TFRKPHN_bl_submit_{n}_tt
	hidden_effect = {{ set_country_flag = TFRKPHN_bl_q{n} set_country_flag = TFRKPHN_bl_open clr_country_flag = TFRKPHN_bl_fail{n} TFRKPHN_bl_next = yes }}
}}
TFRKPHN_bl_pass_{n} = {{
{PASS[n]}}}
'''
eff += 'TFRKPHN_bl_next = {\n\tif = { limit = { NOT = { has_country_flag = TFRKPHN_bl_on } NOT = { check_variable = { TFRKPHN_bl_cur > 0 } } }\n'
first = True
for n, fid, base in BILLS:
    kw = 'if' if first else 'else_if'; first = False
    sets = ' '.join(f'set_variable = {{ TFRKPHN_bl_f{p} = {base[p]} }}' for p in PARTIES)
    eff += f'\t\t{kw} = {{ limit = {{ has_country_flag = TFRKPHN_bl_q{n} }} clr_country_flag = TFRKPHN_bl_q{n} set_variable = {{ TFRKPHN_bl_cur = {n} }} {sets} set_country_flag = TFRKPHN_bl_on set_variable = {{ TFRKPHN_bl_days = 45 }} TFRKPHN_bl_count = yes }}\n'
eff += '\t}\n}\n'
eff += 'TFRKPHN_bl_count = {\n'
for p in PARTIES:
    eff += f'\tif = {{ limit = {{ NOT = {{ has_variable = KOR_NatAsm_{p}_seats }} }} set_variable = {{ KOR_NatAsm_{p}_seats = 0 }} }}\n'
for p in PARTIES:
    eff += f'\tclamp_variable = {{ var = TFRKPHN_bl_f{p} min = 0 max = 1 }}\n'
eff += '\tset_variable = { TFRKPHN_bl_yes = 0 }\n'
for p in PARTIES:
    eff += f'\tset_temp_variable = {{ TFRKPHN_bl_t = KOR_NatAsm_{p}_seats }} multiply_temp_variable = {{ TFRKPHN_bl_t = TFRKPHN_bl_f{p} }} add_to_variable = {{ TFRKPHN_bl_yes = TFRKPHN_bl_t }}\n'
eff += '\tround_variable = TFRKPHN_bl_yes\n'
eff += '\tset_variable = { TFRKPHN_bl_all = 0 }\n'
for p in PARTIES:
    eff += f'\tadd_to_variable = {{ TFRKPHN_bl_all = KOR_NatAsm_{p}_seats }}\n'
eff += '\tif = { limit = { check_variable = { TFRKPHN_bl_all < 1 } } set_variable = { TFRKPHN_bl_all = 300 } }\n'
eff += '\tset_variable = { TFRKPHN_bl_need = TFRKPHN_bl_all }\n\tdivide_variable = { TFRKPHN_bl_need = 2 }\n\tround_variable = TFRKPHN_bl_need\n\tadd_to_variable = { TFRKPHN_bl_need = 1 }\n\tTFRKPHN_rc_sync = yes\n}\n'
eff += '''# 모든 정당의 찬성 비율을 TFRKPHN_bl_d 만큼 더한다 (군소 정당만이면 TFRKPHN_bl_small = 1)
TFRKPHN_bl_add = {
	if = { limit = { NOT = { check_variable = { TFRKPHN_bl_small = 1 } } } add_to_variable = { TFRKPHN_bl_fPPP = TFRKPHN_bl_d } add_to_variable = { TFRKPHN_bl_fDP = TFRKPHN_bl_d } }
	add_to_variable = { TFRKPHN_bl_fJP = TFRKPHN_bl_d }
	add_to_variable = { TFRKPHN_bl_fPP = TFRKPHN_bl_d }
	add_to_variable = { TFRKPHN_bl_fORP = TFRKPHN_bl_d }
	add_to_variable = { TFRKPHN_bl_fInd = TFRKPHN_bl_d }
	set_variable = { TFRKPHN_bl_small = 0 }
	TFRKPHN_bl_count = yes
}
TFRKPHN_bl_daily = {
	# 찬성이 180석을 넘으면 토론을 기다리지 않고 바로 가결 (2026-12-04 사용자 "국회본회의 180석 넘으면 자동으로 통과되게")
	TFRKPHN_bl_count = yes
	if = { limit = { check_variable = { TFRKPHN_bl_yes > 179.5 } }
		set_variable = { TFRKPHN_bl_days = 0 }
		TFRKPHN_rc_finish = yes
		clr_country_flag = TFRKPHN_bl_on
		country_event = { id = tfrkphn.7385 }
	}
	else = {
	subtract_from_variable = { TFRKPHN_bl_days = 1 }
	if = { limit = { check_variable = { TFRKPHN_bl_days < 0.5 } }
		TFRKPHN_bl_count = yes
		TFRKPHN_rc_finish = yes
		clr_country_flag = TFRKPHN_bl_on
		if = { limit = { check_variable = { TFRKPHN_bl_yes > TFRKPHN_bl_need } } country_event = { id = tfrkphn.7385 } }
		else_if = { limit = { check_variable = { TFRKPHN_bl_yes = TFRKPHN_bl_need } } country_event = { id = tfrkphn.7385 } }
		else = { country_event = { id = tfrkphn.7384 } }
	}
	}
}
TFRKPHN_bl_resolve_pass = {
'''
for n, fid, base in BILLS:
    kw = 'if' if n == 1 else 'else_if'
    eff += f'\t{kw} = {{ limit = {{ check_variable = {{ TFRKPHN_bl_cur = {n} }} }} set_country_flag = TFRKPHN_bl_passed{n} TFRKPHN_bl_pass_{n} = yes }}\n'
eff += '\tset_variable = { TFRKPHN_bl_cur = 0 }\n\thidden_effect = { TFRKPHN_bl_next = yes }\n}\nTFRKPHN_bl_resolve_fail = {\n'
for n, fid, base in BILLS:
    kw = 'if' if n == 1 else 'else_if'
    eff += f'\t{kw} = {{ limit = {{ check_variable = {{ TFRKPHN_bl_cur = {n} }} }} set_country_flag = TFRKPHN_bl_fail{n} }}\n'
eff += '\tset_variable = { TFRKPHN_bl_cur = 0 }\n\thidden_effect = { TFRKPHN_bl_next = yes }\n}\n'

eff += '''
# ===== 5. 총파업: 노동계의 힘, 투쟁 열기 (0~100) =====
TFRKPHN_gs_refresh = {
	clamp_variable = { var = TFRKPHN_gs_power min = 0 max = 100 }
	clamp_variable = { var = TFRKPHN_gs_heat min = 0 max = 100 }
	set_variable = { TFRKPHN_gs_m_ind = TFRKPHN_gs_power }
	multiply_variable = { TFRKPHN_gs_m_ind = -0.0015 }
	set_variable = { TFRKPHN_gs_m_stab = TFRKPHN_gs_heat }
	multiply_variable = { TFRKPHN_gs_m_stab = -0.001 }
	force_update_dynamic_modifier = yes
}
TFRKPHN_gs_daily = {
	add_to_variable = { TFRKPHN_gs_days = 1 }
	add_to_variable = { TFRKPHN_gs_tick = 1 }
	if = { limit = { check_variable = { TFRKPHN_gs_tick > 6.5 } }
		set_variable = { TFRKPHN_gs_tick = 0 }
		if = { limit = { check_variable = { TFRKPHN_gs_heat > 50 } } add_to_variable = { TFRKPHN_gs_power = 1 } }
		if = { limit = { check_variable = { TFRKPHN_gs_power > 60 } } add_to_variable = { TFRKPHN_gs_heat = 1 } }
		TFRKPHN_gs_refresh = yes
	}
	if = { limit = { check_variable = { TFRKPHN_gs_heat < 15.5 } } TFRKPHN_gs_end = yes country_event = { id = tfrkphn.7389 } }
	else_if = { limit = { check_variable = { TFRKPHN_gs_power < 20.5 } } TFRKPHN_gs_end = yes country_event = { id = tfrkphn.7391 } }
	else_if = { limit = { check_variable = { TFRKPHN_gs_days > 179.5 } } TFRKPHN_gs_end = yes country_event = { id = tfrkphn.7390 } }
}
TFRKPHN_gs_end = {
	clr_country_flag = TFRKPHN_gs_on
	set_country_flag = TFRKPHN_gs_done
	remove_dynamic_modifier = { modifier = TFRKPHN_gs_mod }
}
'''
W('common/scripted_effects/TFRKPHN_tnoh_scripted_effects.txt', eff)

# ---------------------------------------------------------------- 변동치
W('common/dynamic_modifiers/TFRKPHN_tnoh_dynamic_modifiers.txt', HDR + '''TFRKPHN_vb_mod = {
	enable = { always = yes }
	remove_trigger = { OR = { NOT = { has_country_flag = TFRKPHN_vb_on } TFRKPHN_vb_over = yes } }
	icon = GFX_idea_TFRKP_placehold_idea
	consumer_goods_factor = TFRKPHN_vb_m_cg
	stability_factor = TFRKPHN_vb_m_stab
	political_power_factor = TFRKPHN_vb_m_pp
	industrial_capacity_factory = TFRKPHN_vb_m_ind
	political_power_gain = TFRKPHN_vb_m_ppd
}
TFRKPHN_pq_mod = {
	enable = { always = yes }
	remove_trigger = { NOT = { has_country_flag = TFRKPHN_pq_on } }
	icon = GFX_idea_TFRKP_placehold_idea
	political_power_factor = TFRKPHN_pq_m_pp
	stability_factor = TFRKPHN_pq_m_stab
	war_support_factor = TFRKPHN_pq_m_ws
}
TFRKPHN_gn_mod = {
	enable = { always = yes }
	icon = GFX_idea_TFRKP_placehold_idea
	war_support_factor = TFRKPHN_gn_m_ws
	stability_factor = TFRKPHN_gn_m_stab
}
TFRKPHN_gs_mod = {
	enable = { always = yes }
	remove_trigger = { NOT = { has_country_flag = TFRKPHN_gs_on } }
	icon = GFX_idea_TFRKP_placehold_idea
	industrial_capacity_factory = TFRKPHN_gs_m_ind
	stability_factor = TFRKPHN_gs_m_stab
}
TFRKPHN_gs_scar = {
	icon = GFX_idea_TFRKP_placehold_idea
	stability_factor = -0.04
}
TFRKPHN_gs_stall = {
	icon = GFX_idea_TFRKP_placehold_idea
	industrial_capacity_factory = -0.08
	consumer_goods_factor = 0.03
}
TFRKPHN_gs_deal = {
	icon = GFX_idea_TFRKP_placehold_idea
	stability_factor = 0.03
	production_speed_buildings_factor = 0.05
}
''')

# ---------------------------------------------------------------- 결정 탭
W('common/decisions/categories/TFRKPHN_tnoh_categories.txt', HDR + '''TFRKPHN_vb_category = {
	icon = generic_economy
	priority = 240
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_vb_on NOT = { TFRKPHN_vb_over = yes } }
	visible_when_empty = yes
}
TFRKPHN_pq_category = {
	icon = generic_political_actions
	priority = 239
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_pq_on }
	visible_when_empty = yes
}
TFRKPHN_bl_category = {
	scripted_gui = TFRKPHN_rc_panel
	icon = generic_political_actions
	priority = 238
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_bl_open has_country_flag = TFRKP_HN_hong_president }
	visible_when_empty = yes
}
TFRKPHN_gs_category = {
	icon = generic_civil_support
	picture = GFX_TFRKPHN_gs_picture	# 사용자가 준 총파업 깃발 사진 (2026-12-08, 언론사 표시는 잘라 냄)
	priority = 237
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_gs_on }
	visible_when_empty = yes
}
''')

def dec(key, cost, days, eff, avail='', icon='GFX_decision_generic_political_actions', vis='always = yes', income=0):
    av = avail
    if income:
        av += f' set_temp_variable = {{ income_trigger_temp_var = {income} }} has_income_with_inflation_greater_than_or_equals = yes'
        eff = f'\t\t\tset_temp_variable = {{ income_var_temp = -{income} }} add_income_with_inflation = yes\n' + eff
    return f'''	{key} = {{
		icon = {icon}
		cost = {cost}
		days_re_enable = {days}
		visible = {{ {vis} }}
		available = {{ {av} }}
		complete_effect = {{
			TFRKPHN_lij_tire_dec = yes
{eff}		}}
		ai_will_do = {{ factor = 0 }}
	}}
'''
def vb(var, d): return f'add_to_variable = {{ TFRKPHN_vb_{var} = {d} }}'
D = HDR + 'TFRKPHN_vb_category = {\n'
D += dec('TFRKPHN_vb_d_refi', 50, 60, f'\t\t\tcustom_effect_tooltip = TFRKPHN_vb_d_refi_tt\n\t\t\thidden_effect = {{ {vb("debt", -12)} {vb("price", 4)} TFRKPHN_vb_refresh = yes }}\n', icon='GFX_decision_generic_construction')
D += dec('TFRKPHN_vb_d_repay', 0, 90, f'\t\t\tcustom_effect_tooltip = TFRKPHN_vb_d_repay_tt\n\t\t\thidden_effect = {{ {vb("debt", -15)} TFRKPHN_vb_refresh = yes }}\n', icon='GFX_decision_generic_construction', income=20)
D += dec('TFRKPHN_vb_d_vet', 60, 60, f'\t\t\tadd_war_support = 0.02\n\t\t\tcustom_effect_tooltip = TFRKPHN_vb_d_vet_tt\n\t\t\thidden_effect = {{ {vb("vet", -15)} {vb("debt", 4)} add_to_variable = {{ TFRKPHN_gn_voice = -3 }} TFRKPHN_gn_refresh = yes TFRKPHN_vb_refresh = yes }}\n', icon='GFX_decision_generic_civil_support')
D += dec('TFRKPHN_vb_d_tw', 40, 90, f'\t\t\tcustom_effect_tooltip = TFRKPHN_vb_d_tw_tt\n\t\t\thidden_effect = {{ {vb("tw", -15)} {vb("debt", 5)} TFRKPHN_vb_refresh = yes }}\n\t\t\tif = {{ limit = {{ country_exists = CHI }} CHI = {{ add_opinion_modifier = {{ target = ROOT modifier = TFRKPHN_postwar_friend }} }} }}\n', icon='GFX_decision_generic_attract_foreign_investors')
D += dec('TFRKPHN_vb_d_cn', 75, 120, f'\t\t\tadd_stability = -0.03\n\t\t\tcustom_effect_tooltip = TFRKPHN_vb_d_cn_tt\n\t\t\thidden_effect = {{ {vb("cn", -20)} TFRKPHN_vb_refresh = yes set_temp_variable = {{ TFRKPHN_pq_d = 5 }} TFRKPHN_pq_shift = yes add_to_variable = {{ TFRKPHN_gn_voice = 4 }} TFRKPHN_gn_refresh = yes }}\n', icon='GFX_decision_generic_political_discourse')
D += dec('TFRKPHN_vb_d_rate', 30, 60, f'\t\t\tcustom_effect_tooltip = TFRKPHN_vb_d_rate_tt\n\t\t\thidden_effect = {{ {vb("price", -12)} {vb("debt", 3)} TFRKPHN_vb_refresh = yes }}\n', icon='GFX_decision_generic_construction')
D += dec('TFRKPHN_gn_d_rule', 50, 60, '\t\t\tadd_war_support = -0.02\n\t\t\tcustom_effect_tooltip = TFRKPHN_gn_d_rule_tt\n\t\t\thidden_effect = { add_to_variable = { TFRKPHN_gn_voice = -10 } TFRKPHN_gn_refresh = yes }\n', icon='GFX_decision_generic_military')
D += dec('TFRKPHN_gn_d_dinner', 30, 45, f'\t\t\tcustom_effect_tooltip = TFRKPHN_gn_d_dinner_tt\n\t\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_gn_voice = -5 }} {vb("vet", -5)} TFRKPHN_gn_refresh = yes TFRKPHN_vb_refresh = yes }}\n', icon='GFX_decision_generic_military')
D += dec('TFRKPHN_gn_d_nominate', 25, 90, '\t\t\tcustom_effect_tooltip = TFRKPHN_gn_d_nominate_tt\n\t\t\thidden_effect = { add_to_variable = { TFRKPHN_gn_voice = 10 } TFRKPHN_gn_refresh = yes set_temp_variable = { TFRKPHN_pq_d = -5 } TFRKPHN_pq_shift = yes }\n', icon='GFX_decision_generic_military', vis='has_country_flag = TFRKP_HN_hong_president')
D += '}\nTFRKPHN_pq_category = {\n'
def pq(b, r): return f'add_to_variable = {{ TFRKPHN_pq_bal = {b} }} add_to_variable = {{ TFRKPHN_pq_rel = {r} }} TFRKPHN_pq_refresh = yes'
D += dec('TFRKPHN_pq_d_meet', 25, 30, f'\t\t\tcustom_effect_tooltip = TFRKPHN_pq_d_meet_tt\n\t\t\thidden_effect = {{ {pq(0, 8)} add_to_variable = {{ TFRKPHN_pq_i1 = 1 }} if = {{ limit = {{ check_variable = {{ TFRKPHN_pq_i1 > 3.5 }} }} set_variable = {{ TFRKPHN_pq_i1 = 0 }} }} }}\n', icon='GFX_decision_generic_speech')
D += dec('TFRKPHN_pq_d_delegate', 0, 60, vis='always = no', eff= f'\t\t\tadd_political_power = 30\n\t\t\tcustom_effect_tooltip = TFRKPHN_pq_d_delegate_tt\n\t\t\thidden_effect = {{ {pq(12, 5)} add_to_variable = {{ TFRKPHN_pq_i2 = 1 }} if = {{ limit = {{ check_variable = {{ TFRKPHN_pq_i2 > 3.5 }} }} set_variable = {{ TFRKPHN_pq_i2 = 0 }} }} }}\n', icon='GFX_decision_generic_political_discourse')
D += dec('TFRKPHN_pq_d_direct', 0, 60, f'\t\t\tadd_political_power = 40\n\t\t\tadd_stability = 0.02\n\t\t\tcustom_effect_tooltip = TFRKPHN_pq_d_direct_tt\n\t\t\thidden_effect = {{ {pq(-12, -6)} add_to_variable = {{ TFRKPHN_pq_i3 = 1 }} if = {{ limit = {{ check_variable = {{ TFRKPHN_pq_i3 > 3.5 }} }} set_variable = {{ TFRKPHN_pq_i3 = 0 }} }} }}\n', icon='GFX_decision_generic_political_actions')
D += dec('TFRKPHN_pq_d_staff', 40, 90, vis='always = no', eff= f'\t\t\tadd_political_power = 60\n\t\t\tcustom_effect_tooltip = TFRKPHN_pq_d_staff_tt\n\t\t\thidden_effect = {{ {pq(-15, -12)} }}\n', icon='GFX_decision_generic_political_actions')
D += '''	TFRKPHN_pq_crisis = {
		icon = GFX_decision_generic_political_actions
		allowed = { original_tag = KOR }
		activation = { always = no }
		is_good = no
		days_mission_timeout = 60
		available = { custom_trigger_tooltip = { tooltip = TFRKPHN_pq_crisis_ok_tt check_variable = { TFRKPHN_pq_rel > 34.5 } } }
		complete_effect = { custom_effect_tooltip = TFRKPHN_pq_crisis_good_tt hidden_effect = { clr_country_flag = TFRKPHN_pq_ev_resign } }
		timeout_effect = { custom_effect_tooltip = TFRKPHN_pq_crisis_fail_tt country_event = { id = tfrkphn.7512 } }
	}
'''
D += '}\nTFRKPHN_bl_category = {\n'
D += '''	TFRKPHN_bl_d_info = {
		icon = GFX_decision_generic_political_discourse
		visible = { has_country_flag = TFRKPHN_bl_on }
		available = { custom_trigger_tooltip = { tooltip = TFRKPHN_bl_d_info_tt always = no } }
		complete_effect = { }
		ai_will_do = { factor = 0 }
	}
'''
def bl(d, small=False):
    s = 'set_variable = { TFRKPHN_bl_small = 1 } ' if small else ''
    return f'{s}set_temp_variable = {{ TFRKPHN_bl_d = {d} }} TFRKPHN_bl_add = yes'
D += dec('TFRKPHN_bl_d_whip', 30, 15, '\t\t\tcustom_effect_tooltip = TFRKPHN_bl_d_whip_tt\n\t\t\thidden_effect = { add_to_variable = { TFRKPHN_bl_fPPP = 0.08 } TFRKPHN_bl_count = yes }\n', vis='has_country_flag = TFRKPHN_bl_on')
D += dec('TFRKPHN_bl_d_dp', 50, 20, '\t\t\tadd_stability = -0.01\n\t\t\tcustom_effect_tooltip = TFRKPHN_bl_d_dp_tt\n\t\t\thidden_effect = { add_to_variable = { TFRKPHN_bl_fDP = 0.12 } TFRKPHN_bl_count = yes }\n', vis='has_country_flag = TFRKPHN_bl_on')
D += dec('TFRKPHN_bl_d_small', 35, 15, f'\t\t\tcustom_effect_tooltip = TFRKPHN_bl_d_small_tt\n\t\t\thidden_effect = {{ {bl(0.12, True)} }}\n', vis='has_country_flag = TFRKPHN_bl_on')
D += dec('TFRKPHN_bl_d_pm', 25, 20, f'\t\t\tcustom_effect_tooltip = TFRKPHN_bl_d_pm_tt\n\t\t\thidden_effect = {{ {bl(0.04)} set_temp_variable = {{ TFRKPHN_pq_d = 4 }} TFRKPHN_pq_shift = yes }}\n', vis='has_country_flag = TFRKPHN_bl_on has_country_flag = TFRKPHN_pq_on', avail='custom_trigger_tooltip = { tooltip = TFRKPHN_bl_need_rel_tt check_variable = { TFRKPHN_pq_rel > 39.5 } }')
D += dec('TFRKPHN_bl_d_tv', 40, 30, f'\t\t\tcustom_effect_tooltip = TFRKPHN_bl_d_tv_tt\n\t\t\thidden_effect = {{ {bl(0.05)} }}\n', icon='GFX_decision_generic_speech', vis='has_country_flag = TFRKPHN_bl_on')
for n, fid, base in BILLS:
    D += dec(f'TFRKPHN_bl_d_re{n}', 60, 90, f'\t\t\tTFRKPHN_bl_submit_{n} = yes\n', vis=f'has_country_flag = TFRKPHN_bl_fail{n}', avail='')
D += '}\nTFRKPHN_gs_category = {\n'
def gs(p, h): return f'add_to_variable = {{ TFRKPHN_gs_power = {p} }} add_to_variable = {{ TFRKPHN_gs_heat = {h} }} TFRKPHN_gs_refresh = yes'
D += dec('TFRKPHN_gs_d_talk', 40, 20, f'\t\t\tcustom_effect_tooltip = TFRKPHN_gs_d_talk_tt\n\t\t\thidden_effect = {{ {gs(2, -10)} }}\n', icon='GFX_decision_generic_speech')
D += dec('TFRKPHN_gs_d_media', 30, 20, f'\t\t\tcustom_effect_tooltip = TFRKPHN_gs_d_media_tt\n\t\t\thidden_effect = {{ {gs(-5, 3)} }}\n', icon='GFX_decision_generic_political_discourse')
D += dec('TFRKPHN_gs_d_ban', 50, 30, f'\t\t\tadd_stability = -0.01\n\t\t\tcustom_effect_tooltip = TFRKPHN_gs_d_ban_tt\n\t\t\thidden_effect = {{ {gs(-10, 10)} }}\n', icon='GFX_decision_generic_civil_support')
D += dec('TFRKPHN_gs_d_wage', 0, 45, f'\t\t\tcustom_effect_tooltip = TFRKPHN_gs_d_wage_tt\n\t\t\thidden_effect = {{ {gs(0, -12)} if = {{ limit = {{ has_country_flag = TFRKPHN_vb_on }} {vb("debt", 4)} TFRKPHN_vb_refresh = yes }} }}\n', icon='GFX_decision_generic_welfare', income=15)
D += dec('TFRKPHN_gs_d_police', 75, 60, f'\t\t\tadd_stability = -0.03\n\t\t\tcustom_effect_tooltip = TFRKPHN_gs_d_police_tt\n\t\t\thidden_effect = {{ {gs(-20, 15)} }}\n', icon='GFX_decision_generic_civil_support')
D += '}\n'
W('common/decisions/TFRKPHN_tnoh_decisions.txt', D)

# ---------------------------------------------------------------- 매일
W('common/on_actions/TFRKPHN_tnoh_on_actions.txt', HDR + '''on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_vb_on }
				add_to_variable = { TFRKPHN_vb_tick = 1 }
				if = { limit = { check_variable = { TFRKPHN_vb_tick > 29.5 } }
					set_variable = { TFRKPHN_vb_tick = 0 }
					if = { limit = { NOT = { TFRKPHN_vb_over = yes } } TFRKPHN_vb_monthly = yes }	# 오세훈, 이인제 정부에서는 멈춤
					if = { limit = { has_country_flag = TFRKPHN_pq_on } TFRKPHN_pq_monthly = yes }
				}
			}
			if = { limit = { has_country_flag = TFRKPHN_pq_on } TFRKPHN_pq_daily = yes }
			if = { limit = { has_country_flag = TFRKPHN_bl_on } TFRKPHN_bl_daily = yes }
			if = { limit = { has_country_flag = TFRKPHN_gs_on } TFRKPHN_gs_daily = yes }
		}
	}
}
''')

# ---------------------------------------------------------------- 법안 이름 (스크립트 글)
sl = HDR + 'defined_text = {\n\tname = TFRKPHN_bl_name\n'
for n, fid, base in BILLS:
    sl += f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_bl_cur = {n} }} }} localization_key = TFRKPHN_bl_name_{n} }}\n'
sl += '\ttext = { localization_key = TFRKPHN_bl_name_0 }\n}\n'
sl += 'defined_text = {\n\tname = TFRKPHN_pq_status\n'
for th, k in ((84.5, 1), (64.5, 2), (44.5, 3), (29.5, 4), (19.5, 5)):
    sl += f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_pq_rel > {th} }} }} localization_key = TFRKPHN_pq_status_{k} }}\n'
sl += '\ttext = { localization_key = TFRKPHN_pq_status_6 }\n}\n'
sl += 'defined_text = {\n\tname = TFRKPHN_pq_dom\n\ttext = { trigger = { check_variable = { TFRKPHN_pq_bal < 35 } } localization_key = TFRKPHN_pq_dom_hong }\n\ttext = { trigger = { check_variable = { TFRKPHN_pq_bal > 65 } } localization_key = TFRKPHN_pq_dom_lee }\n\ttext = { localization_key = TFRKPHN_pq_dom_mid }\n}\n'
for n in (1, 2, 3):
    for part in ('t', 'd'):
        sl += f'defined_text = {{\n\tname = TFRKPHN_pq_rot{n}_{part}\n'
        for j in range(4):
            sl += f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_pq_i{n} = {j} }} }} localization_key = TFRKPHN_pq_rot{n}_{j}_{part} }}\n'
        sl += f'\ttext = {{ localization_key = TFRKPHN_pq_rot{n}_0_{part} }}\n}}\n'
W('common/scripted_localisation/TFRKPHN_tnoh_scripted_localisation.txt', sl)
print('ok')
