# 홍준표 트리, 전당대회, 2027 규칙, 전쟁 국채 물려받기를 고친다 (한 번만 돌린다. 이미 고쳤으면 건너뛴다)
import re
R = '/home/claude/work/'
def rd(p): return open(R + p, encoding='utf-8').read()
def wr(p, s): open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
MARK = '# tnoh'
fp = 'common/national_focus/TFRKPHN_hong_focus.txt'
s = rd(fp)
if MARK not in s:
    def block(fid):
        i = s.index(f'id = {fid}\n')
        j = s.index('completion_reward = {', i)
        # 괄호 맞춰 끝 찾기
        k = j + len('completion_reward = {'); d = 1
        while d:
            c = s[k]
            if c == '{': d += 1
            elif c == '}': d -= 1
            k += 1
        return j, k
    def rewrite(fid, fn):
        global s
        j, k = block(fid)
        body = s[j + len('completion_reward = {'):k - 1]
        s = s[:j] + 'completion_reward = {' + fn(body) + '}' + s[k:]
    # 승리의 날: 장치 시작
    rewrite('TFRKPHN_hong_b03_01', lambda b: b + '\t' + MARK + ' 승리의 청구서, 대통령과 총리, 국회 본회의 (tnoh/patch.py)\n\t\t\tTFRKPHN_tnoh_start = yes\n\t\t\thidden_effect = { country_event = { id = tfrkphn.7380 days = 7 } }\n\t\t')
    # 법안이 되는 중점: 효과를 법안 가결로 옮긴다. 남는 것은 다른 이야기 사건뿐
    keep = {
        'TFRKPHN_hong_b03_07': '', 'TFRKPHN_hong_b03_37': '',
        'TFRKPHN_hong_b03_12': '\t\t\thidden_effect = { country_event = { id = tfrkphn.514 days = 3 } }	# 유승민 이야기 (yoo_hong_build.py)\n',
        'TFRKPHN_hong_b03_29': '\t\t\thidden_effect = { country_event = { id = tfrkphn.516 days = 3 } }	# 유승민 이야기 (yoo_hong_build.py)\n',
        'TFRKPHN_hong_b03_42': '\t\t\thidden_effect = { country_event = { id = tfrkphn.515 days = 3 } }	# 유승민 이야기 (yoo_hong_build.py)\n',
    }
    num = {'TFRKPHN_hong_b03_07': 1, 'TFRKPHN_hong_b03_12': 2, 'TFRKPHN_hong_b03_29': 3, 'TFRKPHN_hong_b03_42': 4, 'TFRKPHN_hong_b03_37': 5}
    for fid, n in num.items():
        rewrite(fid, lambda b, fid=fid, n=n: '\n\t\t\t' + MARK + f' 법안이 된다: 원래 효과는 TFRKPHN_bl_pass_{n} 로 옮겼다\n' + keep[fid] + f'\t\t\tTFRKPHN_bl_submit_{n} = yes\n\t\t\teffect_tooltip = {{ TFRKPHN_bl_pass_{n} = yes }}\n\t\t')
    # 채무 제로, G7: 청구서가 남으면 반쪽 성과
    rewrite('TFRKPHN_hong_b03_32', lambda b: '\n\t\t\t' + MARK + ' 청구서가 남으면 빚은 남았다\n\t\t\tcustom_effect_tooltip = TFRKPHN_tnoh_zero_tt\n\t\t\tif = { limit = { OR = { NOT = { has_country_flag = TFRKPHN_vb_on } check_variable = { TFRKPHN_vb_debt < 15 } } }\n\t' + b.strip().replace('\n', '\n\t') + '\n\t\t\t}\n\t\t\telse = { country_event = tfrkphn.7387 }\n\t\t')
    rewrite('TFRKPHN_hong_b03_44', lambda b: '\n\t\t\t' + MARK + ' 청구서가 남으면 G7의 문턱\n\t\t\tcustom_effect_tooltip = TFRKPHN_tnoh_g7_tt\n\t\t\tif = { limit = { OR = { NOT = { has_country_flag = TFRKPHN_vb_on } AND = { check_variable = { TFRKPHN_vb_debt < 40 } check_variable = { TFRKPHN_vb_price < 40 } check_variable = { TFRKPHN_vb_cn < 40 } } } }\n\t' + b.strip().replace('\n', '\n\t') + '\n\t\t\t}\n\t\t\telse = { country_event = tfrkphn.7386 }\n\t\t')
    # 대통령 쪽 / 총리 쪽 중점
    for fid, d, tt in (('TFRKPHN_hong_b03_08', -5, 'm5'), ('TFRKPHN_hong_b03_09', -5, 'm5'), ('TFRKPHN_hong_b03_27', 5, 'p5'), ('TFRKPHN_hong_b03_28', 5, 'p5')):
        rewrite(fid, lambda b, d=d, tt=tt: b + f'\t{MARK}\n\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_pq_on }} custom_effect_tooltip = TFRKPHN_tnoh_pq_{tt}_tt hidden_effect = {{ set_temp_variable = {{ TFRKPHN_pq_d = {d} }} TFRKPHN_pq_shift = yes }} }}\n\t\t')
    # 승전 장성들의 목소리
    for fid in ('TFRKPHN_hong_b03_10', 'TFRKPHN_hong_b03_13', 'TFRKPHN_hong_b03_38'):
        rewrite(fid, lambda b: b + f'\t{MARK}\n\t\t\tcustom_effect_tooltip = TFRKPHN_tnoh_gn_up5_tt\n\t\t\thidden_effect = {{ add_to_variable = {{ TFRKPHN_gn_voice = 5 }} TFRKPHN_gn_refresh = yes }}\n\t\t')
    wr(fp, s)

# 전당대회 (tfrkphn.89): 총리가 물러났으면 오세훈, 아니면 힘의 균형만큼 이인제의 문턱이 바뀐다
ep = 'events/TFRKP_HN_events.txt'
e = rd(ep)
if MARK not in e:
    a = '''		else_if = {
			limit = { check_variable = { TFRKPHN_support_avg > 49.999 } }
			country_event = { id = tfrkphn.90 }
		}
		else = { country_event = { id = tfrkphn.91 } }'''
    assert e.count(a) == 1
    b = '''		else_if = {	''' + MARK + ''' 총리가 사표를 냈으면 오세훈
			limit = { has_country_flag = TFRKPHN_pq_lee_out }
			country_event = { id = tfrkphn.91 }
		}
		else_if = {	# 이인제의 문턱: 50 - (관계 - 50) / 5 (2026-12-04 힘의 균형을 없애며 관계로), 실세 총리를 받아들였으면 3 더 낮다
			limit = {
				set_temp_variable = { TFRKPHN_conv_need = 50 }
				if = { limit = { has_variable = TFRKPHN_pq_rel } set_temp_variable = { TFRKPHN_conv_t = TFRKPHN_pq_rel } subtract_from_temp_variable = { TFRKPHN_conv_t = 50 } divide_temp_variable = { TFRKPHN_conv_t = 5 } subtract_from_temp_variable = { TFRKPHN_conv_need = TFRKPHN_conv_t } }
				if = { limit = { has_country_flag = TFRKPHN_pq_lee_heir } subtract_from_temp_variable = { TFRKPHN_conv_need = 3 } }
				check_variable = { TFRKPHN_support_avg > TFRKPHN_conv_need }
			}
			country_event = { id = tfrkphn.90 }
		}
		else = { country_event = { id = tfrkphn.91 } }'''
    e = e.replace(a, b)
    wr(ep, e)

# 2027 대선 규칙: 전당대회를 거치지 않았는데 총리가 물러났으면 오세훈
op = 'common/on_actions/TFRKPHN_on_actions.txt'
o = rd(op)
if MARK not in o:
    a = '''	else_if = {	# 지지도 50 미만이면 무조건 오세훈 (amend_oh_fix.py)'''
    assert o.count(a) == 1
    o = o.replace(a, '''	else_if = {	''' + MARK + ''' 총리가 사표를 냈으면 오세훈
		limit = { has_country_flag = TFRKPHN_pq_lee_out }
		country_event = { id = tfrkphn.702 }
	}
''' + a)
    wr(op, o)

# 전쟁 국채 물려받기: 청구서의 전쟁 빚이 많으면 더, 적으면 덜
ip = 'common/scripted_effects/TFRKPHN_inherit_scripted_effects.txt'
t = rd(ip)
if MARK not in t:
    a = '''		hidden_effect = {
			clamp_variable = { var = TFRKPHN_wd_left min = 60 max = 210 }'''
    assert t.count(a) == 1
    t = t.replace(a, '''		if = {	''' + MARK + ''' 승리의 청구서
			limit = { has_country_flag = TFRKPHN_vb_on check_variable = { TFRKPHN_vb_debt > 60 } }
			custom_effect_tooltip = TFRKPHN_tnoh_inh_more_tt
			hidden_effect = { add_to_variable = { TFRKPHN_wd_left = 20 } }
		}
		if = {
			limit = { has_country_flag = TFRKPHN_vb_on check_variable = { TFRKPHN_vb_debt < 30 } }
			custom_effect_tooltip = TFRKPHN_tnoh_inh_less_tt
			hidden_effect = { add_to_variable = { TFRKPHN_wd_left = -20 } }
		}
''' + a)
    wr(ip, t)
print('patched')
