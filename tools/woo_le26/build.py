# [안내] 우원식 정부 때의 2026 지방선거 (2026-12-15 사용자 "우원식때 지방선거는 민주 국힘 구도임").
# 민주당·국민의힘 16곳 대결 장치(le26, 6751)는 헌정회복연대가 섰거나 민주당이 해산된 판에서는 열지 않는다.
# 대신 2026.6.3에 우원식 정부(TFRKPHN_woo_pres)면 사건 7895 「당 마크 없는 지방선거」: 헌정회복연대, 민주계 무소속, 우리공화당, 제3지대, 진보.
import re
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
T='당 마크 없는 지방선거'
A='시도지사들을 부른다.'
D='''6월 3일, 제9회 전국동시지방선거가 치러졌다. 민주당이 해산되고 국민의힘 사람들이 헌정회복연대로 옮겨 간 뒤 처음 치르는 전국 선거였다. 투표용지에는 낯선 이름의 정당과 정당 칸이 비어 있는 후보들이 섞여 있었다. 선거관리위원회는 투표소마다 정당 안내문을 새로 붙였다.

옛 민주당 사람들은 무소속으로 나왔다. 해산된 당의 이름과 강령은 쓸 수 없었기 때문에, 그들의 벽보에는 후보의 얼굴과 이름, 그리고 예전 경력만 적혔다. 후보들은 서로 같은 색 점퍼를 맞춰 입었다. 유권자들은 그 색을 보고 누가 옛 민주당 사람인지 알아보았다.

헌정회복연대는 연정 안에서 후보를 조율했다. 수도권 몇 곳에서는 연대 안의 보수 후보와 진보 후보가 단일화를 놓고 막판까지 다퉜다. 우리공화당은 대구와 경북에 힘을 모았다. 조원진이 물러난 뒤 흩어졌던 지지층이 얼마나 돌아올지가 그 당의 첫 시험이었다.

개표가 끝나자 광역단체장 열일곱 자리는 다섯 갈래로 나뉘었다. 헌정회복연대가 일곱 곳, 민주계 무소속이 여섯 곳을 가져갔다. 우리공화당은 대구와 경북을 지켰고, 제3지대와 진보 정당이 한 곳씩 이겼다. 어느 한쪽이 휩쓴 곳은 없었다. 기초단체장 선거에서도 당적 없는 당선자가 역대 가장 많이 나왔다.

우원식 대통령은 개표 다음 날 당적이 없는 대통령으로서 결과를 받아들인다고 밝혔다. 그는 새 시도지사 열일곱 명을 모두 청와대로 불러 당적을 묻지 않고 같은 탁자에 앉혔고, 첫 안건으로 지방 재정 분권을 올렸다.'''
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
		add_stability = 0.03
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
