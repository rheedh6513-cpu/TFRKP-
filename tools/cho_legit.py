# 조원진이 일을 해냈다는 근거 (2026-12-03, 사용자: "조원진이 일도 잘하고 간첩도 잡아서 집권했다는 당위성").
# 중점 셋(새 헌법 뒤 오른쪽 가지)과 사건 넷 7395~7398. 후계자(김진태, 김문수)가 그 성적표를 물려받는다.
# 한 번만 고친다: 이미 고쳤으면 건너뛴다 (# cho_legit 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# cho_legit'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

# ---------------------------------------------------------------- 중점
FOC = '''	focus = {	''' + MARK + ''' 도발에는 응징을
		id = TFRKPHN_cho_s1
		allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }
		icon = GFX_goal_generic_military_sphere
		x = 16
		y = 7
		cost = 5	# 35일 (2026-12-03 사용자)
		prerequisite = { focus = TFRKPHN_cho_12 }
		available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
		ai_will_do = { factor = 1 }
		completion_reward = {
			add_war_support = 0.03
			if = { limit = { TFRKPHN_cho_curtain = yes } custom_effect_tooltip = TFRKPHN_ct_s1_tt }
			else = { custom_effect_tooltip = TFRKPHN_cho_s1_tt }
			hidden_effect = { country_event = { id = tfrkphn.7395 days = 5 } }
		}
	}
	focus = {	''' + MARK + ''' 간첩망을 걷어 낸다
		id = TFRKPHN_cho_s2
		allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }
		icon = GFX_goal_generic_intelligence_exchange
		x = 16
		y = 8
		cost = 5	# 35일 (2026-12-03 사용자)
		prerequisite = { focus = TFRKPHN_cho_s1 }
		available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
		ai_will_do = { factor = 1 }
		completion_reward = {
			add_political_power = 50
			if = { limit = { TFRKPHN_cho_curtain = yes } custom_effect_tooltip = TFRKPHN_ct_s2_tt }
			else = { custom_effect_tooltip = TFRKPHN_cho_s2_tt }
			hidden_effect = { country_event = { id = tfrkphn.7396 days = 5 } }
		}
	}
	focus = {	''' + MARK + ''' 공단에 불을 켠다
		id = TFRKPHN_cho_s3
		allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }
		icon = GFX_goal_generic_construct_civ_factory
		x = 16
		y = 9
		cost = 5	# 35일 (2026-12-03 사용자)
		prerequisite = { focus = TFRKPHN_cho_s2 }
		available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
		ai_will_do = { factor = 1 }
		completion_reward = {
			if = { limit = { TFRKPHN_cho_curtain = yes } custom_effect_tooltip = TFRKPHN_ct_s3_tt }
			else = { custom_effect_tooltip = TFRKPHN_cho_s3_tt }
			hidden_effect = { country_event = { id = tfrkphn.7397 days = 5 } }
		}
	}
'''

# 성적표 한 칸을 채운다
def REC(n):
    who = 'kjt' if n in (1, 2, 4) else 'kmu'
    return f'''		hidden_effect = {{
			set_country_flag = TFRKPHN_cho_rec{n}
			add_to_variable = {{ TFRKPHN_cho_rec = 1 }}
			if = {{ limit = {{ TFRKPHN_cho_curtain = yes }} TFRKPHN_ct_update = yes }}
		}}
		if = {{ limit = {{ TFRKPHN_cho_curtain = yes }} custom_effect_tooltip = TFRKPHN_ct_{who}_tt }}
		else = {{ custom_effect_tooltip = TFRKPHN_cho_rec_tt }}
'''
CR = lambda v: f'''		if = {{ limit = {{ has_variable = TFRKPHN_cr }} custom_effect_tooltip = TFRKPHN_cho_cr{v}_tt hidden_effect = {{ add_to_variable = {{ TFRKPHN_cr = {v} }} clamp_variable = {{ var = TFRKPHN_cr min = 0 max = 100 }} TFRKPHN_cr_refresh = yes }} }}
'''

EV = '''# [안내] 조원진 정부의 성적표 (7395~7398). tools/cho_legit.py 가 만든다. 글은 Claude 가 씀.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7395
	title = tfrkphn.7395.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7395.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no NOT = { has_country_flag = TFRKPHN_cho27 } } text = tfrkphn.7395.d }
	desc = { trigger = { has_country_flag = TFRKPHN_cho27 } text = tfrkphn.7395.d27 }
	picture = GFX_TFRKPHN_ph_7269
	is_triggered_only = yes
	option = {
		name = tfrkphn.7395.a
		add_stability = 0.05
		add_war_support = 0.05
''' + CR(10) + REC(1) + '''	}
}
country_event = {
	id = tfrkphn.7396
	title = tfrkphn.7396.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7396.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no } text = tfrkphn.7396.d }
	picture = GFX_TFRKPHN_ph_7273
	is_triggered_only = yes
	option = {
		name = tfrkphn.7396.a
		add_stability = 0.03
		add_political_power = 50
		hidden_effect = { country_event = { id = tfrkphn.7403 days = 90 } }	# 열네 곳
''' + CR(5) + REC(2) + '''	}
}
country_event = {
	id = tfrkphn.7397
	title = tfrkphn.7397.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7397.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no } text = tfrkphn.7397.d }
	picture = GFX_TFRKPHN_ph_7274
	is_triggered_only = yes
	option = {
		name = tfrkphn.7397.a
		add_stability = 0.03
		set_temp_variable = { industrial_development_var_temp = 0.05 }
		add_industrial_development = yes
		random_owned_controlled_state = {
			limit = { is_core_of = ROOT free_building_slots = { building = industrial_complex size > 1 include_locked = no } }
			prioritize = { 870 }
			add_building_construction = { type = industrial_complex level = 2 instant_build = yes }
		}
''' + CR(5) + REC(3) + '''	}
}
country_event = {	# 물려받은 성적표: 권한대행이 들어서고 보름 뒤
	id = tfrkphn.7398
	title = tfrkphn.7398.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7398.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no } text = tfrkphn.7398.d }
	picture = GFX_TFRKPHN_ph_7283
	is_triggered_only = yes
	trigger = { check_variable = { TFRKPHN_cho_rec > 0 } }
	immediate = { hidden_effect = { if = { limit = { TFRKPHN_cho_curtain = yes } TFRKPHN_ct_tally = yes } } }
	option = {
		name = tfrkphn.7398.a
		if = {
			limit = { TFRKPHN_cho_curtain = yes }
			TFRKPHN_ct_inherit = yes
		}
		else_if = {
			limit = { has_country_flag = TFRKPHN_kp_init }
			custom_effect_tooltip = TFRKPHN_cho_rec_kjt_tt
			hidden_effect = {
				set_temp_variable = { cho_rec_t = TFRKPHN_cho_rec }
				multiply_temp_variable = { cho_rec_t = 4 }
				add_to_variable = { TFRKPHN_kp_real = cho_rec_t }
				divide_temp_variable = { cho_rec_t = 2 }
				add_to_variable = { TFRKPHN_kp_show = cho_rec_t }
				TFRKPHN_kp_refresh = yes
			}
		}
		else = {
			custom_effect_tooltip = TFRKPHN_cho_rec_kmu_tt
			hidden_effect = {
				if = { limit = { check_variable = { TFRKPHN_cho_rec > 5.5 } } add_stability = 0.12 }
				else_if = { limit = { check_variable = { TFRKPHN_cho_rec > 4.5 } } add_stability = 0.10 }
				else_if = { limit = { check_variable = { TFRKPHN_cho_rec > 3.5 } } add_stability = 0.08 }
				else_if = { limit = { check_variable = { TFRKPHN_cho_rec > 2.5 } } add_stability = 0.06 }
				else_if = { limit = { check_variable = { TFRKPHN_cho_rec > 1.5 } } add_stability = 0.04 }
				else = { add_stability = 0.02 }
			}
		}
	}
}
'''

# 반중으로 국민 통합 (사용자 2026-12-03 14시 31분: "중국에게 패전했으니 강력한 반중으로 국민통합도")
MARK2 = '# cho_legit2'
FOC2 = '''	focus = {	''' + MARK2 + ''' 해협을 잊지 않는다
		id = TFRKPHN_cho_s4
		allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }
		icon = GFX_goal_generic_national_unity
		x = 18
		y = 7
		cost = 5	# 35일 (2026-12-03 사용자)
		prerequisite = { focus = TFRKPHN_cho_12 }
		available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
		ai_will_do = { factor = 1 }
		completion_reward = {
			add_political_power = 25
			if = { limit = { TFRKPHN_cho_curtain = yes } custom_effect_tooltip = TFRKPHN_ct_s4_tt }
			else = { custom_effect_tooltip = TFRKPHN_cho_s4_tt }
			hidden_effect = { country_event = { id = tfrkphn.7399 days = 5 } }
		}
	}
	focus = {	''' + MARK2 + ''' 중국 없는 공급망
		id = TFRKPHN_cho_s5
		allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }
		icon = GFX_goal_generic_trade
		x = 18
		y = 8
		cost = 5	# 35일 (2026-12-03 사용자)
		prerequisite = { focus = TFRKPHN_cho_s4 }
		available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
		ai_will_do = { factor = 1 }
		completion_reward = {
			if = { limit = { TFRKPHN_cho_curtain = yes } custom_effect_tooltip = TFRKPHN_ct_s5_tt }
			else = { custom_effect_tooltip = TFRKPHN_cho_s5_tt }
			hidden_effect = { country_event = { id = tfrkphn.7400 days = 5 } }
		}
	}
'''
IDEA = '''# [안내] 해협의 날 (조원진 정부, 반중 국민 통합). tools/cho_legit.py 가 만든다. 값은 임시.
ideas = {
	country = {
		TFRKPHN_cho_strait = {
			picture = TFRKP_placehold_idea
			allowed = { original_tag = KOR }
			removal_cost = -1
			modifier = {
				stability_factor = 0.05
				war_support_factor = 0.08
				political_power_factor = 0.05
			}
		}
	}
}
'''
EV2 = '''country_event = {
	id = tfrkphn.7399
	title = tfrkphn.7399.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7399.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no NOT = { has_country_flag = TFRKPHN_cho27 } } text = tfrkphn.7399.d }
	desc = { trigger = { has_country_flag = TFRKPHN_cho27 } text = tfrkphn.7399.d27 }
	picture = GFX_TFRKPHN_ph_7283
	is_triggered_only = yes
	option = {
		name = tfrkphn.7399.a
		add_ideas = TFRKPHN_cho_strait
''' + CR(10) + REC(4) + '''	}
}
country_event = {
	id = tfrkphn.7400
	title = tfrkphn.7400.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7400.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no } text = tfrkphn.7400.d }
	picture = GFX_TFRKPHN_ph_7274
	is_triggered_only = yes
	option = {
		name = tfrkphn.7400.a
		add_stability = 0.02
		set_temp_variable = { industrial_development_var_temp = 0.03 }
		add_industrial_development = yes
		random_owned_controlled_state = {
			limit = { is_core_of = ROOT free_building_slots = { building = industrial_complex size > 0 include_locked = no } }
			add_building_construction = { type = industrial_complex level = 1 instant_build = yes }
		}
''' + CR(5) + REC(5) + '''	}
}
'''

EV = EV + EV2

# 국산화 총력 (사용자 2026-12-03 14시 34분: "국산화 총력 느낌의 이벤도")
MARK3 = '# cho_legit3'
FOC3 = '''	focus = {	''' + MARK3 + ''' 국산화 총력
		id = TFRKPHN_cho_s6
		allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }
		icon = GFX_goal_generic_production
		x = 18
		y = 9
		cost = 5	# 35일 (2026-12-03 사용자)
		prerequisite = { focus = TFRKPHN_cho_s5 }
		available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
		ai_will_do = { factor = 1 }
		completion_reward = {
			if = { limit = { TFRKPHN_cho_curtain = yes } custom_effect_tooltip = TFRKPHN_ct_s6_tt }
			else = { custom_effect_tooltip = TFRKPHN_cho_s6_tt }
			hidden_effect = { country_event = { id = tfrkphn.7401 days = 5 } }
		}
	}
'''
IDEA = IDEA.replace('''	}
}
''', '''		TFRKPHN_cho_kuksan = {
			picture = TFRKP_placehold_idea
			allowed = { original_tag = KOR }
			removal_cost = -1
			modifier = {
				industrial_capacity_factory = 0.05
				research_speed_factor = 0.03
				consumer_goods_factor = 0.02
			}
		}
	}
}
''', 1)
EV = EV + '''country_event = {
	id = tfrkphn.7401
	title = tfrkphn.7401.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7401.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no } text = tfrkphn.7401.d }
	picture = GFX_TFRKPHN_ph_7274
	is_triggered_only = yes
	option = {
		name = tfrkphn.7401.a
		add_ideas = TFRKPHN_cho_kuksan
		set_temp_variable = { industrial_development_var_temp = 0.04 }
		add_industrial_development = yes
''' + CR(5) + REC(6) + '''	}
}
'''

# 간첩 사건 뒤 보궐선거 대승 (사용자 2026-12-03 14시 57분)
EV = EV + '''country_event = {
	id = tfrkphn.7403
	title = tfrkphn.7403.t
	desc = { trigger = { TFRKPHN_cho_curtain = yes } text = tfrkphn.7403.curtain }
	desc = { trigger = { TFRKPHN_cho_curtain = no NOT = { has_country_flag = TFRKPHN_cho27 } } text = tfrkphn.7403.d }
	desc = { trigger = { has_country_flag = TFRKPHN_cho27 } text = tfrkphn.7403.d27 }
	picture = GFX_TFRKPHN_ph_7283
	is_triggered_only = yes
	option = {
		name = tfrkphn.7403.a
		add_stability = 0.04
		add_political_power = 100
		set_country_flag = TFRKPHN_cho_byelec_won
''' + CR(10) + '''	}
}
'''

SL = '''# [안내] 7398 성적표의 문단 셋: 조원진이 해낸 일만 나온다. tools/cho_legit.py 가 만든다.
defined_text = { name = TFRKPHN_cho_rec_l1 text = { trigger = { has_country_flag = TFRKPHN_cho_rec1 } localization_key = TFRKPHN_cho_rec_p1 } text = { localization_key = TFRKPHN_empty_rec } }
defined_text = { name = TFRKPHN_cho_rec_l2 text = { trigger = { has_country_flag = TFRKPHN_cho_rec2 } localization_key = TFRKPHN_cho_rec_p2 } text = { localization_key = TFRKPHN_empty_rec } }
defined_text = { name = TFRKPHN_cho_rec_l3 text = { trigger = { has_country_flag = TFRKPHN_cho_rec3 } localization_key = TFRKPHN_cho_rec_p3 } text = { localization_key = TFRKPHN_empty_rec } }
defined_text = { name = TFRKPHN_cho_rec_l4 text = { trigger = { has_country_flag = TFRKPHN_cho_rec4 } localization_key = TFRKPHN_cho_rec_p4 } text = { localization_key = TFRKPHN_empty_rec } }
defined_text = { name = TFRKPHN_cho_rec_l6 text = { trigger = { has_country_flag = TFRKPHN_cho_rec6 } localization_key = TFRKPHN_cho_rec_p6 } text = { localization_key = TFRKPHN_empty_rec } }
defined_text = { name = TFRKPHN_cho_rec_l5 text = { trigger = { has_country_flag = TFRKPHN_cho_rec5 } localization_key = TFRKPHN_cho_rec_p5 } text = { localization_key = TFRKPHN_empty_rec } }
'''

T = {}
T['TFRKPHN_cho_s1'] = '도발에는 응징을'
T['TFRKPHN_cho_s1_desc'] = '나라 안이 흔들릴 때 바깥은 그 틈을 봅니다. 쏜 자뿐 아니라 쏘라고 명령한 자까지 값을 치르게 하는 것이 이 정부의 원칙입니다.'
T['TFRKPHN_cho_s2'] = '간첩망을 걷어 낸다'
T['TFRKPHN_cho_s2_desc'] = '전쟁 동안 우리 배의 항로가 새어 나갔습니다. 누구의 사무실로 이어지든 방첩 수사를 끝까지 하되, 증거는 공개 법정에서 보입니다.'
T['TFRKPHN_cho_s3'] = '공단에 불을 켠다'
T['TFRKPHN_cho_s3_desc'] = '안보가 서야 돈이 돌아옵니다. 미뤄 둔 설비 투자를 불러들이고 구미와 창원, 울산의 공단을 다시 돌립니다.'
T['TFRKPHN_cho_s1_tt'] = '북쪽의 도발이 온다. §Y응징§!의 결과는 §Y조원진 정부의 성적표§!에 남습니다.'
T['TFRKPHN_cho_s2_tt'] = '방첩 수사의 결과는 §Y조원진 정부의 성적표§!에 남습니다.'
T['TFRKPHN_cho_s3_tt'] = '§G민간 공장 2개§!, §G산업 발전도 +0.05§!. 성장의 결과는 §Y조원진 정부의 성적표§!에 남습니다.'
T['TFRKPHN_cho_rec_tt'] = '§Y조원진 정부의 성적표§!에 한 줄이 더해집니다. 후계자는 한 줄마다 김진태라면 §G실제 민심 +4§!, 김문수라면 §G안정도 +2%§!를 물려받습니다. (최대 여섯 줄)'
T['TFRKPHN_cho_cr10_tt'] = '광장 열기 §G+10§!'
T['TFRKPHN_cho_cr5_tt'] = '광장 열기 §G+5§!'
T['TFRKPHN_cho_rec_kjt_tt'] = '성적표 한 줄마다 실제 민심 §G+4§!, 발표 지지율 §G+2§!'
T['TFRKPHN_cho_rec_kmu_tt'] = '성적표 한 줄마다 안정도 §G+2%§!'
T['TFRKPHN_empty_rec'] = ''

E = {}
E['7395.t'] = '스무 분'
E['7395.d'] = '''새벽 다섯 시 십이 분, 북쪽 해안포 진지에서 날아온 포탄 열네 발이 연평도 동쪽 바다와 해병대 진지 철책 앞에 떨어졌다. 대만해협 전쟁이 끝난 지 얼마 되지 않았고, 서울에서 국회 돔이 그을린 지 넉 달째였다. 평양은 남쪽이 안에서 흔들리고 있다고 보았다.

합참 상황실에 대통령이 들어온 것은 다섯 시 이십구 분이었다. 작전본부장은 교전 규칙에 따라 같은 양으로 대응 사격하겠다고 보고했다. 대통령은 지도 위의 북쪽 진지를 짚으며 쏜 포만이 아니라 쏘라고 명령한 지휘소까지 치라고 했다. 본부장이 확전 가능성을 말하자 대통령은 책임은 자기가 진다고 했고, 그 말을 명령서에 적어 넣으라고 했다. 부관이 그 자리에서 받아 적었다.

자주포 여섯 문과 전투기 넷이 움직였다. 첫 포탄이 나간 지 스무 분 만에 북쪽 해안포 진지 둘과 그 뒤의 연대 지휘소가 조용해졌다. 그날 북쪽은 더 쏘지 않았다. 사흘 뒤 판문점 연락 채널로 짧은 통지문이 왔다. 우발적인 사고였다는 내용이었다.

연평도 주민들은 대피소에서 하룻밤을 보냈다. 집 두 채의 유리창이 깨졌고 다친 사람은 해병 둘이었다. 대피소에서 나온 식당 주인은 기자에게 이번에는 저쪽이 먼저 조용해졌다고 말했다.

다음 주 여론조사에서 대통령 지지율은 열한 포인트 올랐다. 국회 포격을 두고 정부를 비판해 온 신문 하나도 사설에서 이번 대응은 옳았다고 썼다. 야당은 국회에서 확전의 위험을 따졌지만 대응 자체가 잘못이었다고는 하지 않았다.

해병대 진지의 한 중사는 그날 밤 철책 앞 포탄 구덩이를 사진으로 찍어 가족 대화방에 올렸다. 어머니의 답이 먼저 왔다. 밥은 먹었냐.'''
E['7395.a'] = '쏜 자도, 쏘라고 한 자도 값을 치른다.'

E['7396.t'] = '난수표'
E['7396.d'] = '''국군방첩사령부가 진해 해군기지의 군무원 한 사람을 체포한 것은 석 달 동안 지켜본 끝이었다. 그는 대만해협 전쟁 동안 호위함 출항 일정을 사진으로 찍어, 한 무역 회사 명의의 전자우편 계정 임시 보관함에 넣어 두었다. 같은 계정에는 단둥에서 접속한 기록이 마흔한 번 남아 있었다.

수사는 거기서 둘로 늘었다. 부산의 수산물 수입 업자, 그리고 원내 의석 두 석의 극좌 야당 정책연구실 간부였다. 수입 업자의 창고에서는 단파 수신기와 난수표가 나왔다. 정책연구실 간부는 국회 국방위원회 자료를 받아 볼 수 있는 자리에 있었고, 그의 수첩에는 같은 난수표의 해독표가 끼워져 있었다.

그 당은 체포 다음 날 공안 조작이라는 성명을 냈다. 당 대표는 국회 앞에서 농성을 시작했고, 지지자들은 방첩사 정문 앞에서 촛불을 들었다.

대통령은 법무부 장관에게 공개 재판으로 하라고 했다. 증거는 법정에서 보이라는 것이었다. 그는 국회에 있던 시절 간첩 사건이 정치 싸움으로 번지는 것을 여러 번 보았고, 이번에는 그럴 틈을 주고 싶지 않았다.

첫 공판에서 검찰은 해독표와 접속 기록, 단둥의 호텔 로비에서 찍힌 사진을 법정 화면에 띄웠다. 제1야당 의원 하나는 휴정 시간에 기자들에게, 정부를 비판할 일은 많지만 이 증거는 다툴 것이 없다고 말했다. 그 주에 국회 앞 농성은 끝났다. 극좌 야당은 그 간부를 제명했고, 당원 삼분의 일이 탈당계를 냈다. 당 대표는 몰랐다고 했다.

넉 달 뒤 세 사람에게 유죄가 선고되었다. 해군은 전쟁 동안 북쪽 잠수함과 유난히 자주 마주쳤던 항로 세 곳을 다시 그렸다.

진해 기지의 한 부사관은 판결 기사를 읽고, 그 항로로 나갔다가 돌아오지 못한 동기의 이름을 사무실 칠판 구석에 적었다. 아무도 지우지 않았다.'''
E['7396.a'] = '증거는 법정에서 보인다.'

E['7397.t'] = '채용 공고'
E['7397.d'] = '''한국은행이 분기 경제 성장률을 발표하는 날 아침, 경북 구미의 한 전자 부품 공장 정문 앞에 채용 공고가 붙었다. 생산직 백이십 명. 지난해 이맘때 이 공장은 라인 하나를 세우고 직원 마흔 명을 내보냈다.

발표된 숫자는 연율 4.6퍼센트였다. 전쟁 뒤 가장 높은 숫자였다. 서해의 도발을 막아 낸 뒤 외국 신용평가 회사들은 한국의 등급을 내리지 않았고, 국채 금리가 자리를 잡자 미뤄 두었던 설비 투자가 한꺼번에 돌아왔다. 일본과 동남아로 가는 수출이 넉 달째 늘었고 실업률은 한 해 만에 2퍼센트포인트 내려갔다.

대통령은 그날 오후 구미 공장을 찾았다. 그는 대구에서 국회의원을 지내는 동안 이 공단의 공장이 하나씩 문을 닫는 것을 보았다. 그는 라인 앞에서 새로 뽑힌 직원들과 사진을 찍었는데, 사진 속 직원 절반이 스무 살 남짓이었다.

공단의 다른 공장들도 뒤를 따랐다. 석 달 사이 구미에서만 채용 공고가 서른 건 넘게 붙었고, 문을 닫았던 공단 기숙사 두 동이 다시 불을 켰다. 직업소개소 유리창에는 사람을 구하는 쪽지가 일자리를 구하는 쪽지보다 많아졌다.

모든 숫자가 좋지는 않았다. 수도권 아파트값이 다시 오르기 시작했고, 수출이 늘어난 업종과 그렇지 않은 업종의 임금 차이가 벌어졌다. 야당은 성장의 열매가 대기업에만 간다고 비판했다. 경제부총리는 다음 분기에도 이 숫자가 나와야 진짜라고 말했다.

그래도 공장 앞 식당 주인은 점심 장사를 한 시간 늘렸다. 저녁이면 공단 버스 정류장에 줄이 다시 생겼다.

새로 들어온 직원 하나는 첫 월급날 부모님께 내복을 보냈다. 상자에는 회사 이름이 찍힌 테이프가 붙어 있었다.'''
E['7397.a'] = '안보가 서야 돈이 돌아온다.'

E['7398.t'] = '물려받은 것'
E['7398.d'] = '''여당 중앙당사 4층 여론분석실에서 연구원 둘이 밤늦게 표를 만들고 있었다. 새 대통령이 취임한 지 보름째였다. 질문은 하나였다. 국회를 쏜 정부의 당을, 사람들은 왜 아직 찍겠다고 하는가.\\n\\n[TFRKPHN_cho_rec_l1][TFRKPHN_cho_rec_l2][TFRKPHN_cho_rec_l3][TFRKPHN_cho_rec_l4][TFRKPHN_cho_rec_l5][TFRKPHN_cho_rec_l6]연구원들은 표 아래에 반대쪽 답도 적었다. 그을린 국회, 광장의 완장, 바뀐 헌법. 그렇게 답한 사람도 적지 않았다. 다만 그들 가운데 상당수는 그래서 누구를 찍겠느냐는 물음에 답하지 않았다. 대안을 묻는 칸은 절반이 비어 있었다.\\n\\n보고서는 다음 날 아침 대통령에게 올라갔다. 제목은 물려받은 것이었다. 대통령은 첫 장을 오래 읽었고, 반대쪽 답이 적힌 마지막 장은 접어서 서류철 맨 뒤에 꽂았다.'''
E['7398.a'] = '사람들은 이 정부가 해낸 일을 기억한다.'
T['TFRKPHN_cho_rec_p1'] = '서해를 꼽은 답이 많았다. 북쪽이 연평도에 포를 쐈을 때 스무 분 만에 저쪽을 조용하게 만든 정부라는 것이다. 국회 포격이 잘못이었다고 답한 사람 가운데서도 서해의 대응은 잘했다고 답한 사람이 절반을 넘었다.\\n\\n'
T['TFRKPHN_cho_rec_p2'] = '진해의 간첩 사건을 꼽은 답도 많았다. 법정 화면에 해독표가 뜨던 장면, 공안 조작이라던 정당이 결국 제 간부를 내보내던 장면을 기억한다는 답이었다. 적어도 이 정부는 말로만이 아니라 증거로 간첩을 잡았다는 것이다.\\n\\n'
T['TFRKPHN_cho_rec_p3'] = '월급을 꼽은 답도 있었다. 구미와 창원, 울산의 공단 지역에서는 일자리가 늘었다는 답이 다른 무엇보다 많았다. 스무 살 남짓한 응답자들은 처음 받은 월급 이야기를 했다.\\n\\n'

T['TFRKPHN_cho_s4'] = '해협을 잊지 않는다'
T['TFRKPHN_cho_s4_desc'] = '우리는 해협에서 졌습니다. 그러나 남의 섬을 빼앗으려 한 것은 베이징이었습니다. 진 전쟁을 부끄러워하지 않고, 돌아오지 못한 이들의 이름을 나라가 함께 기억합니다.'
T['TFRKPHN_cho_s4_tt'] = '패전일이 §Y해협의 날§!이 됩니다. 국가정신 §Y해협의 날§! (안정도 §G+5%§!, 전쟁 지지도 §G+8%§!, 정치력 획득 §G+5%§!). 결과는 §Y조원진 정부의 성적표§!에 남습니다.'
T['TFRKPHN_cho_strait'] = '해협의 날'
T['TFRKPHN_cho_strait_desc'] = '해마다 패전일이면 광화문에서 해협에서 돌아오지 못한 장병의 이름을 하나씩 읽습니다. 여당과 야당이 같은 마이크 앞에 서는 몇 안 되는 날입니다.'
T['TFRKPHN_cho_s5'] = '중국 없는 공급망'
T['TFRKPHN_cho_s5_desc'] = '전쟁 때 베이징은 요소수와 희토류를 끊어 우리 공장을 세웠습니다. 값이 오르더라도 다시는 목줄을 남의 손에 쥐여 주지 않습니다.'
T['TFRKPHN_cho_s5_tt'] = '§G민간 공장 1개§!, §G산업 발전도 +0.03§!. 결과는 §Y조원진 정부의 성적표§!에 남습니다.'
T['TFRKPHN_cho_rec_p4'] = '해협의 날을 꼽은 답도 많았다. 광화문의 이름 읽기를 보았다는 사람들은, 적어도 이 정부는 진 전쟁을 부끄러워하지 않았다고 답했다. 이 답에서는 여당 지지층과 야당 지지층의 차이가 거의 없었다.\\n\\n'
T['TFRKPHN_cho_rec_p5'] = '군산의 요소 공장을 꼽은 답도 있었다. 그 겨울 휴게소에 멈춰 선 화물차를 기억하는 사람들은, 값이 올라도 다시는 베이징에 목줄을 잡히지 않겠다는 정부를 믿는다고 답했다.\\n\\n'

E['7399.t'] = '이름 읽기'
E['7399.d'] = """패전 일 년째 되는 날, 광화문 광장에 의자 사천여 개가 놓였다. 대만해협에서 돌아오지 못한 장병 한 사람에 하나씩이었다. 의자마다 이름표와 생일이 붙었고, 아침 아홉 시부터 이름 읽기가 시작되었다.

첫 이름은 대통령이 읽었다. 다음은 국회의장, 그다음은 야당 대표였다. 국회 포격 뒤 한 번도 같은 자리에 서지 않았던 사람들이 같은 마이크 앞에 줄을 섰다. 야당 대표는 행사 전날 당 회의에서 정부와 싸울 일은 하루 미루겠다고 했다.

대통령은 추모사에서 그 전쟁을 일으킨 것은 베이징이었다고 말했다. 남의 섬을 빼앗으려 한 나라에 맞서 배를 보낸 일은 부끄러운 일이 아니며, 진 것은 힘이 모자랐기 때문이지 옳지 않았기 때문이 아니라고 했다. 그는 이날을 해협의 날로 정하고 해마다 이름을 읽겠다고 했다. 광장에서는 박수 대신 긴 침묵이 이어졌다.

그 주 여론조사에서 중국을 가장 위협적인 나라로 꼽은 사람은 여든두 퍼센트였다. 여당 지지층과 야당 지지층의 차이가 처음으로 열 포인트 안으로 좁혀졌고, 지역별 차이도 거의 없었다. 광장의 태극기 집회에 처음 나왔다는 이십 대가 부쩍 늘었다.

그늘도 있었다. 같은 주 서울 대림동의 중국 음식점 두 곳 유리창에 붉은 글씨가 칠해졌다. 대통령은 다음 날 국무회의에서 우리가 맞선 것은 베이징의 정부이지 이웃 가게 주인이 아니라고 했고, 경찰은 그 동네에 순찰을 늘렸다. 붙잡힌 사람 하나는 스무 살 대학생이었다.

이름 읽기는 밤 열한 시가 넘어 끝났다. 마지막 이름을 읽은 사람은 해협에서 아들을 잃은 어머니였다. 그는 이름을 읽고 나서 의자 위의 이름표를 떼어 가방에 넣었다."""
E['7399.a'] = '진 것은 힘이 모자라서였지, 옳지 않아서가 아니다.'

E['7400.t'] = '빨간 줄'
E['7400.d'] = """산업부 공급망 대책반 사무실 벽에는 큰 표가 붙어 있었다. 반도체 소재와 배터리 원료, 의약품 원료, 요소수까지, 중국 한 나라에서 절반 넘게 들여오는 품목 이백십 개였다. 대책반장은 품목 하나를 해결할 때마다 빨간 줄을 그었다. 첫 달에 그은 줄은 일곱 개였다.

해협 전쟁 때 베이징은 요소수와 희토류 수출을 하루아침에 멈췄다. 화물차가 서고 공장 라인이 섰다. 사람들은 그 겨울을 잊지 않았고, 대통령은 그 기억을 정책으로 바꾸었다. 오스트레일리아의 희토류 광산에 지분을 넣고, 베트남과 인도네시아에 요소 공장을 짓고, 국내로 돌아오는 공장에는 세금을 깎았다. 그는 국무회의에서 다시는 남의 손에 목줄을 쥐여 주지 않겠다고 했다.

값은 비쌌다. 새 공급처의 원료는 중국산보다 이삼십 퍼센트 비쌌고 생활용품 값이 따라 올랐다. 중국에 공장을 둔 중소기업 몇 곳은 철수 비용을 감당하지 못해 문을 닫았다. 야당은 속도를 늦추자고 했지만, 이번에는 야당 안에서도 방향 자체에 반대하는 목소리는 크지 않았다. 값이 올라도 중국 의존을 줄여야 한다는 답은 여론조사에서 일흔 퍼센트를 넘었다.

전북 군산의 문 닫았던 조선소 부지에 요소 공장이 들어섰다. 첫 출하 날 공장 앞에 화물차 기사들이 줄을 섰다. 그중 한 사람은 그 겨울 요소수가 없어 고속도로 휴게소에 열흘을 서 있었다고 했다. 그는 첫 통을 받아 들고 사진을 한 장 찍었다.

한 해가 지나자 대책반 벽의 표에는 빨간 줄이 여든세 개 그어졌다. 대책반장은 남은 품목을 세어 보고 표를 새것으로 바꾸지 않았다. 마지막 줄을 긋는 날까지 그 표를 그대로 걸어 두기로 했다."""
E['7400.a'] = '다시는 목줄을 남의 손에 쥐여 주지 않는다.'

T['TFRKPHN_cho_s6'] = '국산화 총력'
T['TFRKPHN_cho_s6_desc'] = '사 오던 것을 우리 손으로 만듭니다. 백열두 개 품목을 회사마다 하나씩 맡기고, 개발비의 절반은 나라가 댑니다. 매달 첫 월요일, 시제품이 청와대 탁자에 오릅니다.'
T['TFRKPHN_cho_s6_tt'] = '국가정신 §Y국산화 총력§! (공장 생산량 §G+5%§!, 연구 속도 §G+3%§!, 소비재 공장 §R+2%§!), §G산업 발전도 +0.04§!. 결과는 §Y조원진 정부의 성적표§!에 남습니다.'
T['TFRKPHN_cho_kuksan'] = '국산화 총력'
T['TFRKPHN_cho_kuksan_desc'] = '공공기관과 대기업은 처음 삼 년 동안 국산 부품을 먼저 삽니다. 값은 비싸고 불량도 나오지만, 공장마다 우리 손으로 만든 첫 출하 현수막이 걸립니다.'
T['TFRKPHN_cho_rec_p6'] = '국산화를 꼽은 답도 있었다. 창원과 시화의 부품 공장에서 일하는 응답자들은, 처음으로 자기 공장 물건이 중국산 대신 쓰이는 것을 보았다고 답했다.\\n\\n'
E['7401.t'] = '셋째 시제품'
E['7401.d'] = """경남 창원의 한 공작기계 부품 회사 회의실 벽에 달력이 걸려 있었다. 날짜마다 빨간 동그라미가 쳐져 있었는데, 정부가 정한 국산화 납기였다. 이 회사가 맡은 것은 공장 로봇에 들어가는 감속기였다. 전쟁 전까지 국내 공장들은 이 부품을 거의 다 중국과 일본에서 사 왔다.

정부는 국산화 총력이라는 이름으로 백열두 개 품목을 골라 회사마다 하나씩 맡겼다. 개발비의 절반은 나라가 대고, 처음 삼 년 동안은 공공기관과 대기업이 국산품을 먼저 사도록 했다. 대통령은 매달 첫 월요일 청와대 대회의실에서 국산화 점검 회의를 열었다. 탁자에는 그달 나온 시제품이 하나씩 올라왔고, 대통령은 그것을 직접 들어 보고 무게와 값을 물었다.

창원 회사의 첫 시제품은 넉 달 만에 나왔다. 시험대에서 이천 시간을 버티지 못하고 기어가 갈렸다. 둘째도 그랬다. 개발팀장은 그 무렵 공장 숙직실에서 잤고, 직원 열네 명 가운데 셋이 그만두었다. 납품을 약속한 대기업 구매 담당자는 회의 때마다 중국산 가격표를 탁자 위에 올려 두었다.

셋째 시제품은 일곱 달째에 나왔다. 오천 시간을 넘겼다. 개발팀장은 시험대 앞에 한참 서 있다가 휴대폰으로 기어 사진을 찍어 아내에게 보냈다.

다음 달 점검 회의 탁자에 그 감속기가 올랐다. 대통령은 그것을 두 손으로 들어 보고 생각보다 무겁다고 했다. 회의가 끝나고 산업부는 국산화를 마친 품목이 서른한 개라고 발표했다. 나머지 여든하나 가운데 열다섯은 개발을 접었고, 그 회사들 가운데 몇은 문을 닫았다.

창원 공장 정문에 현수막이 걸렸다. 우리 손으로 만든 감속기 첫 출하. 글씨는 직원 하나가 붓으로 썼다."""
E['7401.a'] = '사 오던 것을 우리 손으로 만든다.'

E['7403.t'] = '열네 곳'
E['7403.d'] = """보궐선거는 열네 곳에서 치러졌다. 극좌 야당의 두 석은 간첩 사건 뒤 그 당 의원 둘이 함께 물러나면서 비었고, 나머지 열두 곳은 국회 포격 뒤 의원직을 내려놓은 사람들의 자리였다. 선거 전 여론조사는 여당이 다섯 곳쯤 가져갈 것으로 보았다.

선거운동 마지막 주, 여당 후보들의 현수막에는 같은 사진이 붙었다. 법정 화면에 떴던 해독표였다. 제1야당은 간첩 사건을 선거에 쓰지 말라고 했지만, 그 말을 하는 동안에도 지역구마다 지난 총선 때 극좌 야당과 후보를 단일화하며 찍은 사진이 돌았다.

개표 방송은 밤 열한 시에 사실상 끝났다. 여당이 열네 곳 가운데 열세 곳을 가져갔다. 극좌 야당이 두 번 내리 이겼던 공단 지역구에서는 여당 후보가 이십 포인트 넘게 앞섰고, 제1야당이 사십 년 동안 진 적 없던 지역구 하나도 넘어갔다. 여당은 새 헌법 뒤 처음으로 국회 단독 과반을 넘겼다.

대통령은 당사에 나오지 않았다. 그는 관저에서 개표 방송을 끝까지 보고 나서, 내일 국무회의 안건을 하나도 바꾸지 말라고 비서실장에게 일렀다. 과반이 생겼다고 서두르는 모습을 보이지 말라는 뜻이었다.

투표율은 사십일 퍼센트였다. 진 쪽은 그 숫자를 붙들었다. 제1야당 대변인은 열 명 가운데 여섯이 투표하지 않은 선거를 민심이라 부를 수 없다고 했다. 극좌 야당은 다음 날 당을 해산할지 논의하는 전당대회 날짜를 잡았다.

공단 지역구의 한 투표소 참관인은 개표가 끝난 뒤 투표함 봉인 딱지를 떼어 수첩에 붙였다. 그는 지난 총선 때 극좌 야당의 참관인이었고, 이번에는 여당의 참관인이었다."""
E['7403.a'] = '표가 말했다.'

def y(s): return '\\n\\n'.join(p.strip().replace('\n', ' ') for p in s.strip().split('\n\n')).replace('"', '\\"')

if __name__ == '__main__':
    fp = 'common/national_focus/TFRKPHN_cho_focus.txt'
    s = rd(fp)
    if MARK not in s:
        a = '\t# Korea Plus 원본의 국방개혁 가지'
        assert s.count(a) == 1
        s = s.replace(a, FOC + a)
        wr(fp, s)
    if MARK2 not in s:
        a = '\t# Korea Plus 원본의 국방개혁 가지'
        assert s.count(a) == 1
        s = s.replace(a, FOC2 + a)
        wr(fp, s)
    if MARK3 not in s:
        a = '\t# Korea Plus 원본의 국방개혁 가지'
        assert s.count(a) == 1
        s = s.replace(a, FOC3 + a)
        wr(fp, s)
    wr('common/ideas/TFRKPHN_cho_legit_ideas.txt', IDEA)
    wr('events/TFRKPHN_cho_legit_events.txt', EV)
    wr('common/scripted_localisation/TFRKPHN_cho_legit_scripted_localisation.txt', SL)
    L = ['l_korean:', ' # [안내] 조원진 정부의 성적표 (2026-12-03). Claude 가 쓴 글. tools/cho_legit.py 가 만든다.']
    for k, v in T.items(): L.append(f' {k}:0 "{v}"')
    for k, v in E.items(): L.append(f' tfrkphn.{k}:0 "{y(v) if k.endswith(".d") and "[TFRKPHN" not in v else v}"')
    wr('localisation/korean/TFRKPHN_cho_legit_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    # 후계자가 들어서면 보름 뒤 성적표
    for p, ev in (('events/TFRKPHN_cho3_events.txt', '7174'), ('events/TFRKPHN_kmu_events.txt', '7285')):
        t = rd(p)
        a = f'\t\tname = tfrkphn.{ev}.a\n'
        if MARK not in t[t.index(f'id = tfrkphn.{ev}\n'):t.index(f'id = tfrkphn.{ev}\n') + 1500]:
            assert t.count(a) == 1, p
            t = t.replace(a, a + f'\t\thidden_effect = {{ country_event = {{ id = tfrkphn.7398 days = 15 }} }}\t{MARK} 물려받은 성적표 (cho_legit.py)\n')
            wr(p, t)
    print('ok')
