# [안내] 김문수 쪽에서 조원진이 임기를 1년 남기고 물러나는 이유: 옐친식 계산 (2026-12-15 사용자 "옐친식으로").
# 「마지막 해」(cho_20)를 찍으면 김문수 쪽이면 7894 비서실장의 계산 → 7일 → 7284 새해 첫 떡국(사퇴 담화). 김진태 쪽(7173)은 그대로.
# 국회 포격은 건드리지 않는다. 실존 인물에게 병이나 범죄를 지어내지 않는다.
import re
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
T='비서실장의 계산'
A='방송 시간을 비워 둔다.'
D='''섣달을 한 달 앞둔 저녁, 대통령 비서실장은 집무실 탁자 위에 표 두 장을 올렸다. 첫 장은 지지율 그래프였다. 취임 첫해 오십 퍼센트를 넘던 숫자는 총리가 세 번 바뀌고 탄핵 표결까지 치르는 사이 삼십 퍼센트대 초반까지 내려와 있었다. 둘째 장은 국회 의석표였다. 지난번 탄핵안은 열일곱 표 차로 부결됐다. 여당에서 아홉 명만 돌아서면 다음 표결에서는 숫자가 찼다.

비서실장은 두 갈래를 설명했다. 임기를 다 채우면 마지막 해에 탄핵안이 한 번 더 올라오고, 이번에는 통과될 가능성이 높았다. 그러면 후계자도 함께 무너진다. 대통령이 연말에 스스로 물러나면 헌법에 따라 국무총리가 권한대행이 되고, 예순 날 안에 대선이 열린다. 야당은 후보를 정할 시간도 없이 현직 권한대행과 싸워야 한다.

조원진은 오래 말이 없었다. 그는 민주화 이후 임기 중에 스스로 물러난 대통령이 있었느냐고 물었다. 비서실장은 없었다고 답했다. 그래서 아무도 대비하지 못한다고 덧붙였다. 그는 셋째 장을 꺼냈다. 권한대행이 첫날 서명할 문서들의 목록이었다.

정무수석은 반대했다. 물러나는 순간 그동안 막아 둔 특검법들이 국회를 통과할 수 있다고 했다. 비서실장은 그 법안들이 새 대통령의 책상에 올라가는 날까지 석 달은 걸린다고 답했다. 그 석 달 동안 나라를 맡을 사람은 대통령이 고른 총리였다.

조원진은 표 석 장을 접어 양복 안주머니에 넣었다. 그는 비서실장에게 섣달그믐 정오의 방송 시간을 비워 두라고 지시했고, 이튿날 아침 김문수 총리를 관저로 불렀다.'''
for b in BAN: assert b not in D+T+A,b
n=len(D.replace('\n','')); assert n>=630,n; print(n)
EV='''# [안내] 김문수 쪽 조원진 조기 사퇴의 계산 (2026-12-15). tools/cho_yeltsin/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7894
	title = tfrkphn.7894.t
	desc = tfrkphn.7894.d
	picture = GFX_TFRKPHN_imp_doc
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7894.a
		add_political_power = 25
		hidden_effect = { country_event = { id = tfrkphn.7284 days = 7 } }
	}
}
'''
open(W+'events/TFRKPHN_cho_yeltsin_events.txt','w',encoding='utf-8',newline='\n').write(EV)
open(W+'localisation/korean/TFRKPHN_cho_yeltsin_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('l_korean:\n # [안내] 김문수 쪽 조원진 조기 사퇴의 계산 (tools/cho_yeltsin)\n tfrkphn.7894.t:0 "%s"\n tfrkphn.7894.d:0 "%s"\n tfrkphn.7894.a:0 "%s"\n'%(T,D.replace('\n','\\n'),A))
p=W+'common/national_focus/TFRKPHN_cho_focus.txt'; raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig')
a='country_event = { id = tfrkphn.7284 days = 1 } } else = { country_event = { id = tfrkphn.7173 days = 1 } }'
if a in s:
    s=s.replace(a,'country_event = { id = tfrkphn.7894 days = 1 } } else = { country_event = { id = tfrkphn.7173 days = 1 } }',1)
    open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s.encode())
assert 'tfrkphn.7894 days = 1' in s
print('ok')
