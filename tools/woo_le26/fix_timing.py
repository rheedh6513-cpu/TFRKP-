# [안내] 2026 지방선거 시점 맞추기 (2026-12-15 사용자 "그래").
# 1) 조원진 정부(TFRKPHN_e21_cho)가 2026년 4월을 맞으면 민주·국힘 상황실 대신 우공 3파전(7404)을 바로 연다.
#    포격도 개헌도 없던 때라서 7404에 새 글 dpre를 붙인다(포격 대목만 바꾼 것).
# 2) 우원식 지방선거 사건들의 날짜 문구는 build.py에서 지우고, 차례는 on_actions에서 띄운다.
import re
W='/home/claude/work/'
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
# dpre 글
src=open(W+'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzz_TFRKPHN_depth_l_korean.yml',encoding='utf-8-sig').read()
t=re.search(r'tfrkphn\.7404\.d:0 "(.*)"',src).group(1)
a='국회 포격 뒤에도 여당과 손을 놓지 않은 옛 보수 정당 사람들과 나눠 낸 후보였다.'
b='두 사람은 포격 뒤 여당과 거리를 둔 몇 안 되는 보수 단체장이었고,'
assert a in t and b in t
t=t.replace(a,'패전 뒤 탈당 행렬을 따라 여당으로 건너온 옛 국민의힘 사람들과 나눠 낸 후보였다.')
t=t.replace(b,'두 사람은 탈당 행렬에 끼지 않고 국민의힘에 남은 몇 안 되는 보수 단체장이었고,')
assert '포격' not in t
open(W+'localisation/korean/TFRKPHN_jl_pre_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('l_korean:\n # [안내] 조원진 정부가 포격 전에 맞는 지방선거 (tools/woo_le26/fix_timing.py)\n tfrkphn.7404.dpre:0 "%s"\n'%t)
def ev(s):
    a='	desc = { trigger = { NOT = { has_country_flag = TFRKPHN_cho27 } } text = tfrkphn.7404.d }'
    if 'tfrkphn.7404.dpre' in s: return s
    assert s.count(a)==1
    return s.replace(a,'	desc = { trigger = { NOT = { has_country_flag = TFRKPHN_cho27 } has_country_flag = TFRKPHN_cho_shell_fired } text = tfrkphn.7404.d }\n	desc = { trigger = { NOT = { has_country_flag = TFRKPHN_cho27 } NOT = { has_country_flag = TFRKPHN_cho_shell_fired } } text = tfrkphn.7404.dpre }',1)
edit(W+'events/TFRKPHN_jo_local_events.txt',ev)
# 민주·국힘 상황실은 조원진 정부에서 열지 않는다
G=' NOT = { has_country_flag = TFRKPHN_woo_pres }'
def oa(s):
    if 'TFRKPHN_woo_pres } NOT = { has_country_flag = TFRKPHN_e21_cho }' in s: return s
    a='has_country_flag = TFRKPHN_gj_merged NOT = { has_country_flag = TFRKPHN_hjr_formed } NOT = { has_country_flag = TFRKPHN_dpk_dissolved }'+G
    assert s.count(a)==1
    return s.replace(a,a+' NOT = { has_country_flag = TFRKPHN_e21_cho }',1)
edit(W+'common/on_actions/TFRKPHN_on_actions.txt',oa)
OA='''# [안내] 조원진 정부가 2026년 4월을 맞으면 우공 3파전 지방선거(7404)를 바로 연다. tools/woo_le26/fix_timing.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_e21_cho NOT = { has_country_flag = TFRKPHN_cho27 } NOT = { has_country_flag = TFRKPHN_woo_pres } date > 2026.4.2 date < 2026.5.1 NOT = { has_country_flag = TFRKPHN_l6_started } NOT = { has_country_flag = TFRKPHN_jl_early } }
				set_country_flag = TFRKPHN_jl_early
				country_event = { id = tfrkphn.7404 }
			}
		}
	}
}
'''
open(W+'common/on_actions/TFRKPHN_jl_early_on_actions.txt','w',encoding='utf-8',newline='\n').write(OA)
print('ok')
