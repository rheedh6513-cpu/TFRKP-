# [안내] 우원식 루트 23대 총선(woo_20)에서 국회 의석을 다시 나누고, 신민당 창당(7082)에서 제3지대가 합류해 민주당 칸을 이어받게 한다 (2026-12-15 사용자
# "우원식 루트에 총선 이벤이 안떠서 신민당이 국회에 표시안됨", "신민당은 민주당탭을 덮기"). 국회 1번 칸(민주당)은 TFRKPHN_snd_formed 깃발이 서면 신민당 이름과 설명으로 바뀐다.
import re
W='/home/claude/work/'
SE='''# [안내] 우원식 루트 23대 총선 의석과 신민당 합류. tools/woo_ge28/build.py 가 만든다.
TFRKPHN_woo_ge28 = {
	set_country_flag = TFRKPHN_woo_ge28_done
	set_variable = { KOR_NatAsm_PPP_seats = 104 }	# 헌정회복연대 (2번 칸)
	set_variable = { KOR_NatAsm_DP_seats = 92 }	# 민주계 (1번 칸, 뒤에 신민당)
	set_variable = { KOR_NatAsm_PP_seats = 38 }	# 제3지대
	set_variable = { KOR_NatAsm_JP_seats = 22 }	# 진보 정당
	set_variable = { KOR_NatAsm_ORP_seats = 26 }	# 우리공화당
	set_variable = { KOR_NatAsm_Ind_seats = 18 }
	set_variable = { TFRKPHN_dpk_vac = 0 }
	if = { limit = { has_country_flag = TFRKPHN_dpk_dissolved NOT = { has_country_flag = TFRKPHN_snd_formed } }
		set_country_flag = TFRKPHN_dpk_indbloc
		set_party_name = { ideology = social_liberal long_name = TFRKPHN_dpk_indbloc_party_long name = TFRKPHN_dpk_indbloc_party }
	}
	KOR_rerender_NatAsm = yes
}
TFRKPHN_snd_merge = {
	if = { limit = { NOT = { has_country_flag = TFRKPHN_woo_ge28_done } } TFRKPHN_woo_ge28 = yes }	# 총선을 건너뛴 판에서도 의석이 비지 않게
	set_temp_variable = { snd_in = 30 }
	if = { limit = { check_variable = { KOR_NatAsm_PP_seats < 30 } } set_temp_variable = { snd_in = KOR_NatAsm_PP_seats } }
	subtract_from_variable = { KOR_NatAsm_PP_seats = snd_in }
	add_to_variable = { KOR_NatAsm_DP_seats = snd_in }
	clr_country_flag = TFRKPHN_dpk_indbloc
	set_party_name = { ideology = social_liberal long_name = TFRKPHN_snd_party_long name = TFRKPHN_snd_party }
	KOR_rerender_NatAsm = yes
}
'''
open(W+'common/scripted_effects/TFRKPHN_woo_ge28_scripted_effects.txt','w',encoding='utf-8',newline='\n').write(SE)
L='''l_korean:
 # [안내] 우원식 23대 총선 의석, 신민당 합류 툴팁 (tools/woo_ge28)
 TFRKPHN_woo_ge28_tt:0 "§Y23대 총선§! 결과가 국회에 반영됩니다.\\n헌정회복연대 §Y104§!석, 민주계 §Y92§!석, 제3지대 §Y38§!석, 우리공화당 §Y26§!석, 진보 정당 §Y22§!석, 무소속 §Y18§!석"
 TFRKPHN_snd_merge_tt:0 "제3지대 의원 §Y30§!명이 합류해 §Y신민당§!이 국회의 민주당 칸을 이어받습니다."
'''
open(W+'localisation/korean/TFRKPHN_woo_ge28_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(L)
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
def woo(s):
    if 'TFRKPHN_woo_ge28 = yes' in s: return s
    m=re.search(r'\n\tfocus\s*=\s*\{\s*\n\s*id\s*=\s*TFRKPHN_woo_20\s',s); j=s.index('completion_reward = {',m.end()); k=j+len('completion_reward = {')
    return s[:k]+'\n\t\t\tcustom_effect_tooltip = TFRKPHN_woo_ge28_tt hidden_effect = { TFRKPHN_woo_ge28 = yes }\t# 23대 총선 의석 (tools/woo_ge28)'+s[k:]
edit(W+'common/national_focus/TFRKPHN_woo_focus.txt',woo)
def snd(s):
    if 'TFRKPHN_snd_merge' in s: return s
    a='\t\tset_country_flag = TFRKPHN_snd_formed\t# 국회 탭 이름 (natasm_dp.py)\n'
    if a not in s: a=a.replace('\n','\r\n')
    assert s.count(a)==1
    nl='\r\n' if a.endswith('\r\n') else '\n'
    return s.replace(a,a+'\t\tcustom_effect_tooltip = TFRKPHN_snd_merge_tt hidden_effect = { TFRKPHN_snd_merge = yes }\t# 신민당이 민주당 칸을 이어받음 (tools/woo_ge28)'+nl)
edit(W+'events/TFRKPHN_samkim_events.txt',snd)
print('ok')
