# [안내] 우원식 정부 때의 2026 지방선거 (2026-12-15 사용자 "우원식때 지방선거는 민주 국힘 구도임").
# 민주당·국민의힘 16곳 대결 장치(le26, 6751)는 헌정회복연대가 섰거나 민주당이 해산된 판에서는 열지 않는다.
# 대신 2026.6.3에 우원식 정부(TFRKPHN_woo_pres)면 사건 7895 「당 마크 없는 지방선거」: 헌정회복연대, 민주계 무소속, 우리공화당, 제3지대, 진보.
import re
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
T='양 끝에서 올라온 사람들'
A='시도지사들을 부른다.'
D='''6월 3일, 제9회 전국동시지방선거가 치러졌다. 두 해 사이에 대통령 두 명이 탄핵으로 물러났고, 민주당은 해산되었으며, 국민의힘 사람들은 헌정회복연대로 옮겨 갔다. 유권자 상당수는 어느 정당도 믿지 않았다. 투표율은 지난 지방선거보다 낮았고, 투표장에 나온 사람들은 화가 나 있었다.

거리에서 목소리를 키워 온 후보들이 그 분노를 가져갔다. 우리공화당은 탄핵 두 번을 모두 의회 쿠데타라고 불렀고, 태극기 집회에 나오던 사람들을 영남 곳곳의 후보로 세웠다. 반대편에서는 진보당과 노동계 강경파가 재벌 해체와 미군 철수를 내걸고 연합 공천을 했다. 양쪽 모두 헌정회복연대를 기득권 연정이라고 공격했다.

헌정회복연대와 민주계 무소속은 막판에 서로 후보를 양보하며 표를 모았다. 여러 곳에서 결선은 연정 후보와 한쪽 끝의 후보가 맞붙는 구도가 되었다. 서울과 경기에서는 연정 후보가 이겼지만 표 차이는 한 자릿수에 그쳤다.

개표가 끝나자 광역단체장 열일곱 자리 가운데 연정 쪽이 아홉 곳을 지켰다. 헌정회복연대가 다섯 곳, 민주계 무소속이 네 곳이었다. 우리공화당은 대구와 경북, 경남, 울산을 가져갔다. 진보당 연합 후보는 광주와 전남, 전북에서 이겼다. 제3지대는 세종 한 곳을 얻었다. 영남과 호남의 단체장들은 당선 소감에서 연정에 협조하지 않겠다고 밝혔다.

우원식 대통령은 개표 다음 날 결과를 받아들인다고 밝혔다. 그는 새 시도지사 열일곱 명을 모두 청와대로 불렀고, 탄핵 때 서로 반대편 광장에 섰던 단체장들을 같은 탁자에 앉힌 뒤 첫 안건으로 지방 재정 분권을 올렸다.'''
for b in BAN: assert b not in D+T+A,b
n=len(D.replace('\n','')); assert n>=630,n; print(n)
EV='''# [안내] 우원식 정부의 2026 지방선거 (2026-12-15). tools/woo_le26/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7895
	title = tfrkphn.7895.t
	desc = tfrkphn.7895.d
	picture = GFX_report_event_kor_election_season
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7895.a
		add_stability = -0.03
		add_political_power = 25
	}
}
'''
open(W+'events/TFRKPHN_woo_le26_events.txt','w',encoding='utf-8',newline='\n').write(EV)
OA='''# [안내] 우원식 정부의 2026 지방선거를 6월 3일에. tools/woo_le26/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { original_tag = KOR date > 2026.6.2 date < 2026.7.1 has_country_flag = TFRKPHN_woo_pres NOT = { has_country_flag = TFRKPHN_woo_le26_done } NOT = { has_country_flag = TFRKPHN_l6_done } }
				set_country_flag = TFRKPHN_woo_le26_done
				set_country_flag = TFRKPHN_l6_started
				country_event = { id = tfrkphn.7895 }
			}
		}
	}
}
'''
open(W+'common/on_actions/TFRKPHN_woo_le26_on_actions.txt','w',encoding='utf-8',newline='\n').write(OA)
open(W+'localisation/korean/TFRKPHN_woo_le26_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('l_korean:\n # [안내] 우원식 정부의 2026 지방선거 (tools/woo_le26)\n tfrkphn.7895.t:0 "%s"\n tfrkphn.7895.d:0 "%s"\n tfrkphn.7895.a:0 "%s"\n'%(T,D.replace('\n','\\n'),A))
# 민주·국힘 대결 장치(le26)와 제3지대 3파전(tri_local)은 헌정회복연대나 민주당 해산 판에서 열지 않는다
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
G=' NOT = { has_country_flag = TFRKPHN_hjr_formed } NOT = { has_country_flag = TFRKPHN_dpk_dissolved } NOT = { has_country_flag = TFRKPHN_woo_pres }'
def oa(s):
    a='if = { limit = { original_tag = KOR date > 2026.4.3 date < 2026.6.1 NOT = { has_country_flag = TFRKPHN_l6_started } has_country_flag = TFRKPHN_gj_merged }'
    if 'TFRKPHN_gj_merged'+G in s: return s
    assert s.count(a)==1
    return s.replace(a,a[:-2]+G+' }',1)
edit(W+'common/on_actions/TFRKPHN_on_actions.txt',oa)
def tri(s):
    a='NOT = { has_country_flag = TFRKPHN_l6_started } OR = { AND = { has_country_flag = TFRKPHN_e21_ahn'
    if G.strip() in s: return s
    assert s.count(a)==1
    return s.replace(a,'NOT = { has_country_flag = TFRKPHN_l6_started }'+G+' OR = { AND = { has_country_flag = TFRKPHN_e21_ahn',1)
edit(W+'common/on_actions/TFRKPHN_tri_local_on_actions.txt',tri)
print('ok')
