# [안내] 22대 총선을 전쟁 중에 치르고(7883 전시 판, 국민의힘 164석) 그 뒤 패전한 판에서, 우리공화당이 원내 2당으로 크는 다리 (2026-12-15 사용자 "1,2부터해봐" 가운데 2).
# 한국은 대통령이 국회를 해산할 수 없어 조기 총선이 없다. 그래서 두 번째 집단 탈당으로 잇는다.
# 7883 전시 판이 TFRKPHN_ge22_war 깃발을 세운다. 「국민의힘 강경파의 탈당」(7024) 20일 뒤, 그 깃발이 있으면 7887 「두 번째 행렬」: 국민의힘 40석이 우리공화당으로.
import re
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
T='두 번째 행렬'
A='명단을 받아 든다.'
D='''첫 탈당이 있은 지 스무 날 뒤, 국민의힘 의원 마흔 명이 국회 본관 계단에 섰다. 대부분 지난봄 전시 총선에서 처음 배지를 단 초선이었다. 그들은 전쟁을 끝까지 책임지라는 구호로 당선됐고, 패전과 함께 그 구호를 지역구에서 매일 되돌려 받고 있었다.

전시 총선에서 국민의힘이 얻은 백예순넉 석은 이제 짐이 됐다. 과반 여당이 패전을 막지 못했다는 말이 동네 시장에서 먼저 돌았다. 지역구 사무실마다 전사자 유족과 실직한 청년들이 찾아왔다. 초선 의원 한 사람은 기자들에게 지역구 노인정에서 당 점퍼를 벗고 다닌다고 털어놓았다.

탈당계를 낸 의원들은 그날 오후 우리공화당 당사로 갔다. 황교안 전 국무총리가 입구에서 한 사람씩 맞았다. 그는 이들 가운데 여럿에게 지난 몇 주 동안 직접 전화를 걸었다. 조원진은 강당 단상에서 의원들의 이름을 하나씩 불렀고, 마흔 번째 이름을 부른 뒤 우리공화당이 원내 2당이 됐다고 말했다.

국민의힘은 하루 만에 과반을 잃었다. 원내대표는 남은 의원들을 붙잡으려 비상 의원총회를 열었지만, 회의 도중에도 휴대 전화를 들고 복도로 나가는 의원이 있었다. 더불어민주당은 여당의 붕괴를 지켜보며 탄핵 표결의 셈을 다시 했다. 이제 탄핵소추에 필요한 이백 표는 여당의 협조 없이도 가까워 보였다.

저녁 무렵 조원진은 황교안에게서 아직 망설이는 국민의힘 의원들의 명단을 받았다. 그는 명단을 접어 양복 안주머니에 넣고, 다음 주 광화문 집회의 연단 순서를 다시 짰다.'''
for b in BAN: assert b not in D+T+A,b
n=len(D.replace('\n','')); assert n>=630,n; print(n)
EV='''# [안내] 전시 총선 뒤 패전한 판의 두 번째 집단 탈당 (2026-12-15). tools/orp_wave2/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7887
	title = tfrkphn.7887.t
	desc = tfrkphn.7887.d
	picture = GFX_TFRKPHN_ph_7024
	is_triggered_only = yes
	fire_only_once = yes
	trigger = { has_country_flag = TFRKPHN_ge22_war has_global_flag = PRC_taiwan_war_won }
	option = {
		name = tfrkphn.7887.a
		custom_effect_tooltip = TFRKPHN_orp_wave2_tt
		hidden_effect = {
			if = { limit = { NOT = { has_variable = KOR_NatAsm_ORP_seats } } set_variable = { KOR_NatAsm_ORP_seats = 0 } }
			set_temp_variable = { w2 = 40 }
			if = { limit = { check_variable = { KOR_NatAsm_PPP_seats < 40 } } set_temp_variable = { w2 = KOR_NatAsm_PPP_seats } }
			subtract_from_variable = { KOR_NatAsm_PPP_seats = w2 }
			add_to_variable = { KOR_NatAsm_ORP_seats = w2 }
			KOR_rerender_NatAsm = yes
		}
		add_stability = -0.03
	}
}
'''
open(W+'events/TFRKPHN_orp_wave2_events.txt','w',encoding='utf-8',newline='\n').write(EV)
L='l_korean:\n # [안내] 전시 총선 뒤 두 번째 집단 탈당 (tools/orp_wave2)\n'
L+=' tfrkphn.7887.t:0 "%s"\n tfrkphn.7887.d:0 "%s"\n tfrkphn.7887.a:0 "%s"\n'%(T,D.replace('\n','\\n'),A)
L+=' TFRKPHN_orp_wave2_tt:0 "국민의힘 의원 §Y40§!명이 §Y우리공화당§!으로 옮겨 갑니다. 국민의힘은 과반을 잃습니다."\n'
open(W+'localisation/korean/TFRKPHN_orp_wave2_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(L)
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
# 7883 전시 판에 깃발 (ge22_all 빌드에도 넣는다)
def ge(s):
    a='add_stability = 0.03\n'
    if 'TFRKPHN_ge22_war' in s: return s
    assert s.count(a)==1; return s.replace(a,'add_stability = 0.03\n\t\t\tset_country_flag = TFRKPHN_ge22_war\t# 전시 총선 (tools/orp_wave2)\n')
edit(W+'events/TFRKPHN_ge22_all_events.txt',ge)
edit(W+'tools/ge22_all/build.py',lambda s: s if 'TFRKPHN_ge22_war' in s else s.replace('\t\t\tadd_stability = 0.03\n','\t\t\tadd_stability = 0.03\n\t\t\tset_country_flag = TFRKPHN_ge22_war\t# 전시 총선 (tools/orp_wave2)\n',1))
# 7024 뒤 20일
def e7024(s):
    if 'tfrkphn.7887' in s: return s
    m=re.search(r'\n\tid = tfrkphn\.7024\s*\n',s); i=s.index('\t\tname = tfrkphn.7024.a',m.start())
    k=s.index('\n',i)
    return s[:k]+'\n\t\tif = { limit = { has_country_flag = TFRKPHN_ge22_war } hidden_effect = { country_event = { id = tfrkphn.7887 days = 20 } } }\t# 전시 총선 판의 두 번째 탈당 (tools/orp_wave2)'+s[k:]
edit(W+'events/TFRKPHN_impeach_events.txt',e7024)
print('ok')
