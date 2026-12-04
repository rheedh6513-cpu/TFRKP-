# 조원진 정부 성적표(포격 이후 s, 조원진 정부 곁가지 j)를 대통령 선거(21 김진태, k21 김문수)로 잇는다
# (2026-12-04 사용자 "해협이나 참전용사 저런 정부성적도 대통령 선거랑 이어지게").
# 1) 계통도: 선거 중점에 '둘 중 하나' 선행 묶음을 더해 각 가지 끝(s3, s6, j3, j6)에서 선이 내려오게 한다. 20이 늘 들어 있어 막지는 않는다.
# 2) 선거 날: 끝낸 성적표 중점 하나마다 정치력 +15, 안정도 +1%를 후보가 물려받는다.
# 다시 돌려도 된다 (# rc_link 표시).
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# rc_link'
FOCUS = 'common/national_focus/TFRKPHN_cho_focus.txt'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
RC = [f'TFRKPHN_cho_{b}{n}' for b in 'sj' for n in range(1, 7)]
ENDS = ['TFRKPHN_cho_s3', 'TFRKPHN_cho_s6', 'TFRKPHN_cho_j3', 'TFRKPHN_cho_j6']

SE = '# [안내] 성적표를 대통령 선거로 잇는다. tools/rc_link.py 가 만든다.\nTFRKPHN_rc_carry = {\n\tset_temp_variable = { TFRKPHN_rc_n = 0 }\n'
for f in RC: SE += f'\tif = {{ limit = {{ has_completed_focus = {f} }} add_to_temp_variable = {{ TFRKPHN_rc_n = 1 }} }}\n'
SE += '''\tset_temp_variable = { TFRKPHN_rc_pp = TFRKPHN_rc_n }
	multiply_temp_variable = { TFRKPHN_rc_pp = 15 }
	set_temp_variable = { TFRKPHN_rc_st = TFRKPHN_rc_n }
	multiply_temp_variable = { TFRKPHN_rc_st = 0.01 }
	add_political_power = TFRKPHN_rc_pp
	add_stability = TFRKPHN_rc_st
	set_variable = { TFRKPHN_rc_carried = TFRKPHN_rc_n }
}
'''
LOC = '''l_korean:
 # [안내] 성적표를 대통령 선거로 잇는다 (2026-12-04). tools/rc_link.py 가 만든다.
 TFRKPHN_rc_carry_tt:0 "§Y조원진 정부의 성적표§!를 물려받습니다. 포격 이후 가지와 조원진 정부 가지에서 끝낸 중점 하나마다 정치력 §G+15§!, 안정도 §G+1%§!."
'''
if __name__ == '__main__':
    wr('common/scripted_effects/TFRKPHN_rc_link_scripted_effects.txt', SE)
    wr('localisation/korean/TFRKPHN_rc_link_l_korean.yml', LOC, bom=True)
    t = rd(FOCUS); n = 0
    for k in ('21', 'k21'):
        m = re.search(r'\n\t\tid = TFRKPHN_cho_' + k + r'\s*\n', t)
        e = t.find('\n\tfocus = {', m.end()); e = len(t) if e < 0 else e
        blk = t[m.start():e]
        if MARK in blk: continue
        a = '\t\tprerequisite = { focus = TFRKPHN_cho_20 }\n'
        assert blk.count(a) == 1, k
        blk = blk.replace(a, a + '\t\tprerequisite = { focus = TFRKPHN_cho_20 ' + ' '.join(f'focus = {x}' for x in ENDS) + f' }}\t{MARK} 성적표 가지에서 선이 내려온다 (20이 들어 있어 막지 않음)\n', 1)
        a = '\t\tcompletion_reward = {\n'
        assert blk.count(a) == 1, k
        blk = blk.replace(a, a + f'\t\t\tcustom_effect_tooltip = TFRKPHN_rc_carry_tt\t{MARK}\n\t\t\thidden_effect = {{ TFRKPHN_rc_carry = yes }}\n', 1)
        t = t[:m.start()] + blk + t[e:]; n += 1
    wr(FOCUS, t)
    print('ok', n)
