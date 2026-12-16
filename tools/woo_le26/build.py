# [안내] 우원식 정부의 2026 지방선거 (2026-12-15).
# 사용자: "우원식때 지방선거는 민주 국힘 구도임" → "상대후보는 극좌 극우" → "실제로 할수있게, 전에 우원식 전용 무너짐과 개혁동력으로 극단주의 체포, 되돌리지 못한다고".
# 3월 20일(또는 우원식 정부가 선 날)부터 6월 2일까지 결정 탭 「아홉 번째 지방선거」가 열린다.
#   무너짐(TFRKPHN_woo_collapse): 45에서 시작해 하루 0.1씩 오른다. 높을수록 양 끝 후보가 이긴다.
#   개혁 동력(TFRKPHN_woo_reform): 20에서 시작해 하루 0.2씩 오른다. 결정의 비용.
#   결정: 연정 후보 단일화, 시장 유세, 지방 재정 분권 공약, 우리공화당 집회 조직 체포(7897), 노동자연대 체포(7898). 체포는 되돌릴 수 없다(개방 -10). 실존 단체는 실제 공개 발언·집회를 근거로 정부가 기소하는 형태로만, 지어낸 범죄 없음.
# 6월 3일 7895에서 결과. 7896은 선거전이 열릴 때. 3월 5일 7899 민주노동당 창당: 사민주의는 헌정회복연대에 있으니 제안을 거절하고 일부만 합류. 자유지상·권위 사회주의 정당명만 민주노동당으로.
import subprocess
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
def chk(t,minlen=630):
    for b in BAN: assert b not in t,(b,t[:30])
    import re
    n=len(re.sub(r'\[[^\]]*\]','',t).replace('\n',''))
    assert n>=minlen,(n,t[:30]); return n
EV={}
EV[7896]=('집회와 투표 사이','선거 상황판을 펼친다.','''중앙선거관리위원회가 6월 3일에 치를 제9회 전국동시지방선거 일정을 다시 공고했다. 두 해 사이에 대통령 두 명이 탄핵으로 물러난 나라에서 치르는 첫 전국 선거였다. 민주당은 해산되었고 국민의힘 사람들은 헌정회복연대로 옮겨 갔다. 옛 민주당 사람들은 얼마 전 신민당이라는 새 당명을 내걸고 제1야당 자리를 노렸다.

광장은 비어 있지 않았다. 토요일마다 서울역과 광화문에는 태극기를 든 사람들이 모였고, 청년 애국단은 완장을 차고 행렬 앞에 섰다. 그들은 두 번의 탄핵을 의회 쿠데타라고 불렀고, 우리공화당은 그 행렬에서 후보를 골랐다. 일요일에는 반대편 사람들이 같은 자리를 메웠다. 얼마 전 연정 밖의 좌파들이 모여 창당한 민주노동당이 그 자리의 주인이었다. 그들은 재벌 해체와 태평양방위조약기구 탈퇴를 외치며 울산에 윤종오, 경기에 김재연을 세우는 등 광역단체장 후보를 냈고, 노동자연대 회원들은 그 유세장에서 신문을 나눠 주었다. 그들은 연정을 탄핵 세력의 연장이라고 불렀다.

여론조사 회사들은 숫자를 내놓기를 망설였다. 응답을 거부하는 사람이 절반을 넘었고, 응답한 사람들의 표는 양쪽 끝으로 몰렸다. 서울에서는 여당 연정의 오세훈과 신민당의 정원오가 맞붙었고, 개혁신당의 김정철과 민주노동당의 권영국이 그 틈을 노렸다. 부산에서도 현직 박형준과 전재수가 같은 처지였다. 신민당 후보들은 창당한 지 몇 주 만에 선거를 치러야 했다.

청와대 정무수석실은 두 개의 숫자를 따로 적어 올렸다. 하나는 거리의 분노가 얼마나 쌓였는지였고, 다른 하나는 연정이 아직 쓸 수 있는 개혁의 힘이었다. 우원식 대통령은 보고서를 읽고 선거일까지 매주 그 두 숫자를 직접 보고받겠다고 지시했다.''')
EV[7897]=('집회 조직 담당자들','수사는 법대로 간다.','''서울중앙지검은 새벽에 우리공화당 집회 조직 담당자들의 자택과 당 사무실을 압수수색했다. 검찰이 문제 삼은 것은 지난 몇 달 동안 서울역과 광화문 주말 집회에서 나온 연설이었다. 검찰은 두 번의 탄핵을 인정하지 말자는 연설과 선거 불복을 부추기는 구호가 선거를 방해하려는 선동에 해당한다고 보고, 조직 담당자들을 집시법과 공직선거법 위반으로 체포했다.

우리공화당은 즉시 반발했다. 당은 집회가 모두 신고된 것이었고 연설은 정치적 의견 표명이었다고 밝히며 이번 체포를 정치 탄압이자 선거 개입이라고 규정했다. 후보 등록을 마친 몇몇 사람은 유세를 접고 경찰서 앞으로 갔다. 서울역 광장에는 오후부터 사람들이 모여 탄핵에 이어 이제는 사람까지 잡아간다고 외쳤다.

연정 안에서도 목소리가 갈렸다. 헌정회복연대의 보수 의원들은 표현의 자유를 거론하며 불편한 기색을 드러냈다. 인권 단체들은 연설을 이유로 정당 관계자를 체포한 것은 열린 나라를 내건 정부가 스스로 내세운 원칙을 버린 일이라고 비판했다. 몇몇 단체는 우리공화당의 주장과 거리를 두면서도 이번 체포에는 반대한다는 공동 성명을 냈다.

한번 잡아들인 사람을 선거 전에 풀어 줄 방법은 없었다. 석방하면 정부가 물러선 꼴이 되고, 붙잡아 두면 그들은 옥중 후보가 된다. 우원식 대통령은 그날 저녁 국무회의를 열어 수사는 법대로 끝까지 가겠다고 말했고, 대변인에게 그 말을 그대로 발표하라고 지시했다.''')
EV[7898]=('노동자연대의 사무실','멈춘 사업장과 협상한다.','''경찰은 목요일 오후 노동자연대 사무실과 지역 모임 장소 열두 곳을 동시에 수색했다. 단체 운영을 맡은 사람들이 체포되었다. 검찰은 노동자연대가 신문과 집회에서 한미동맹 폐기와 자본주의 철폐를 주장해 온 것을 문제 삼아 국가보안법을 적용했다. 압수물은 대부분 단체 신문과 집회 홍보물이었고, 수사관들은 지난 몇 년 치 신문 묶음을 상자에 담아 차에 실었다.

노동자연대는 체포된 사람들이 한 일은 신문을 만들고 집회에서 말한 것밖에 없다며 정치 탄압이라고 맞섰다. 몇몇 사업장은 하루 동안 조업을 멈췄고, 대학가에는 체포된 사람들의 이름을 적은 대자보가 붙었다. 민주노동당은 노동자연대와 거리를 두면서도 국가보안법 적용에는 반대한다고 밝혔고, 그 유세장을 돕던 사람들은 이번 체포를 탄핵 정권의 연장이라고 불렀다. 호남과 울산의 유세장에서는 연정 후보의 연설이 야유에 묻혔다.

연정 안의 진보 쪽 의원들이 가장 곤란해졌다. 국가보안법 폐지를 오래 주장해 온 그들이 그 법으로 사람을 잡아들인 정부에 앉아 있었다. 진보 정당 출신 의원 한 명은 비공개 연정 회의에서 기소를 거둬 달라고 요구했다가 받아들여지지 않자 자리를 떴다.

한번 시작한 수사를 거둬들일 길은 없었다. 우원식 대통령은 다음 날 아침 청와대에서 노동계 대표들을 만났다. 그는 사업장 문제와 수사는 따로 다루겠다고 말한 뒤, 노동부 장관에게 멈춘 사업장들과 직접 협상하라고 지시했다.''')
EV[7899]=('민주노동당 창당','일부만 건너갔다.','''서울 영등포의 한 노동회관 강당에서 민주노동당 창당 대회가 열렸다. 연정에 들어가지 않은 좌파들이 한자리에 모였다. 진보당 계열의 지역 조직과 노동당 사람들, 혁명적 사회주의를 내건 작은 그룹들이 같은 강령에 서명했다. 이십여 년 전 국회에 처음 진보 정당 의원을 보냈던 당의 이름을 다시 쓰기로 한 것은 표결 끝에 정해졌다. 공동대표로는 진보당 계열의 윤종오와 노동당 계열의 이백윤이 뽑혔고, 진보당 대표를 지낸 김재연은 경기지사 후보를 맡았다.

창당 준비위원회는 몇 주 전부터 연정 안의 사회민주주의자들에게 사람을 보냈다. 정의당 출신으로 헌정회복연대에 들어간 의원들에게 함께 새 당을 만들자고 제안했다. 의원들은 오래 고민하지 않았다. 그들은 연정 안에서 노동법 개정안을 손에 쥐고 있었고, 그것을 놓고 거리로 나갈 생각은 없다고 답했다.

거절은 깔끔하게 끝나지 않았다. 정의당 계열의 청년 당원 수백 명과 지역위원장 몇 사람이 탈당계를 내고 창당 대회에 왔다. 노동 변호사 권영국도 그 가운데 있었고, 그는 그 자리에서 서울시장 후보로 나서겠다고 밝혔다. 그들은 연정이 탄핵 뒤의 질서를 지키는 데만 매달린다고 말했다. 창당 대회 단상에서는 재벌 해체와 태평양방위조약기구 탈퇴를 담은 강령이 박수로 통과되었다.

연정 안의 진보 쪽 의원들은 그날 저녁 자기 당원들이 빠져나간 명단을 받아 보았다. 우원식 대통령은 다음 날 그 의원들을 청와대로 불러 노동법 개정안을 지방선거 전에 국회에 올리자고 말했고, 정무수석에게 일정표를 다시 짜라고 지시했다.''')
EV[7900]=('태극기 선대위','대구에서 시작한다.','''우리공화당은 대구 달서구의 실내 체육관에서 지방선거 선거대책위원회 출범식을 열었다. 조원진이 물러난 뒤 당을 이끌 얼굴을 찾던 당원들은 황교안 전 국무총리를 상임선거대책위원장으로 다시 앞에 세웠다. 대통령 권한대행을 지낸 사람이 원외 정당의 지방선거를 맡게 되었다.

단상 옆자리에는 서청원 상임고문이 앉았다. 여덟 번 국회의원을 지낸 그는 연단에 올라 대구와 경북에서 한 번만 더 믿어 달라고 말했다. 체육관을 채운 사람들은 태극기를 흔들었고, 몇몇은 두 번의 탄핵을 받아들이지 않겠다는 손팻말을 들었다. 당 사무국은 체육관 밖에도 대형 화면을 세웠고, 자리를 얻지 못한 사람들이 주차장에 서서 연설을 지켜보았다. 행사가 끝날 무렵 체육관 입구에는 입당 원서를 받는 책상이 네 개나 놓여 있었다.

출범식의 관심은 대구시장 선거에 쏠렸다. 당은 박근혜 전 대통령의 변호를 맡았던 유영하를 후보로 내세웠고, 헌정회복연대 추경호와 신민당 김부겸 사이에서 삼파전을 치르겠다고 밝혔다. 지역 언론은 보수 표가 둘로 갈리면 김부겸이 어부지리를 얻을 수도 있다고 내다봤다. 경북지사 후보로는 지난 탈당 행렬 때 국민의힘을 떠나온 김재원이 나서 현직 이철우와 맞붙었다. 헌정회복연대 대구시당은 그날 저녁 긴급 회의를 열었다.

황교안은 출범식이 끝난 뒤 기자들 앞에 섰다. 그는 연정이 탄핵으로 만든 질서를 지키는 데만 매달린다고 비판한 뒤, 서청원과 함께 대구 서문시장으로 첫 유세를 떠났다.''')
EV[7895]=('양 끝에서 올라온 사람들','시도지사들을 부른다.','''6월 3일, 제9회 전국동시지방선거가 치러졌다. 두 해 사이에 대통령 두 명이 탄핵으로 물러났고, 민주당은 해산되었으며, 국민의힘 사람들은 헌정회복연대로 옮겨 갔다. 유권자 상당수는 어느 정당도 믿지 않았다. 투표율은 지난 지방선거보다 낮았고, 투표장에 나온 사람들은 화가 나 있었다.

거리에서 목소리를 키워 온 후보들이 그 분노를 가져가려 했다. 우리공화당은 두 번의 탄핵을 모두 의회 쿠데타라고 불렀고, 태극기 집회에 나오던 사람들을 영남 곳곳의 후보로 세웠다. 반대편에서는 연정 밖의 좌파들이 모여 만든 민주노동당이 재벌 해체와 태평양방위조약기구 탈퇴를 내걸고 후보를 냈다. 양쪽 모두 헌정회복연대를 기득권 연정이라고 공격했다. [TFRKPHN_woo_le_arr]

헌정회복연대와 신민당은 여당과 야당으로 맞서면서도, 극단 후보가 강한 곳에서는 막판에 서로 후보를 양보했다. 여러 곳에서 마지막 승부는 중도 후보와 한쪽 끝의 후보가 맞붙는 구도가 되었다. 서울과 경기의 개표는 새벽까지 이어졌다.

개표가 끝나자 광역단체장 열일곱 자리의 주인이 정해졌다. 헌정회복연대가 [?TFRKPHN_woo_le_h|0]곳, 신민당이 [?TFRKPHN_woo_le_d|0]곳을 가져갔다. 우리공화당은 [?TFRKPHN_woo_le_r|0]곳, 민주노동당은 [?TFRKPHN_woo_le_l|0]곳, 제3지대는 [?TFRKPHN_woo_le_t|0]곳에서 이겼다. [TFRKPHN_woo_le_out] [TFRKPHN_woo_le_seoul] [TFRKPHN_woo_le_daegu] [TFRKPHN_woo_le_gb] [TFRKPHN_woo_le_ulsan] [TFRKPHN_woo_le_busan] [TFRKPHN_woo_le_gg] 기초단체장 선거에서도 당적 없는 당선자가 역대 가장 많이 나왔다.

우원식 대통령은 개표 다음 날 결과를 받아들인다고 밝혔다. 그는 새 시도지사 열일곱 명을 모두 청와대로 불렀고, 탄핵 때 서로 반대편 광장에 섰던 단체장들을 같은 탁자에 앉힌 뒤 첫 안건으로 지방 재정 분권을 올렸다.''')
for k,(t,a,d) in EV.items(): chk(t+a,0); print(k,chk(d))
DT={'arr_both':'선거를 앞두고 양쪽 끝의 조직 담당자들이 모두 체포된 뒤였다. 남은 후보들은 갇힌 동지들의 사진을 들고 유세에 나섰다.',
 'arr_r':'우리공화당 집회 조직 담당자들이 체포된 뒤 우익 집회는 눈에 띄게 줄었지만, 남은 사람들은 더 날카로워졌다.',
 'arr_l':'노동자연대 운영진이 체포된 뒤 좌익 유세장은 조용해졌지만, 멈췄던 사업장마다 분노가 남았다.',
 'arr_none':'정부는 어느 쪽 조직에도 손대지 않았고, 광장은 선거 전날까지 주말마다 가득 찼다.',
 'out_hi':'헌정회복연대와 신민당은 합쳐서 예상보다 많은 곳을 지켰고, 양 끝의 후보들은 대부분 막판에 밀려났다.',
 'out_mid':'헌정회복연대와 신민당을 합쳐도 겨우 과반이었다. 영남과 호남의 몇몇 당선자는 당선 소감에서 중앙 정부에 협조하지 않겠다고 밝혔다.',
 'out_lo':'헌정회복연대와 신민당은 합쳐도 과반을 잃었다. 양 끝에서 올라온 단체장들이 광역 자치단체의 절반 넘게 차지했다.'}
DT.update({'seoul_oh':'서울에서는 정원오가 물러난 뒤 오세훈이 김정철과 권영국을 누르고 시장직을 지켰다.',
 'seoul_jwo':'서울에서는 오세훈이 물러난 뒤 정원오가 김정철과 권영국을 누르고 시장이 되었다.',
 'seoul_lost':'서울에서는 여야 후보가 끝까지 버텼지만, 거리의 분노를 등에 업은 김정철이 근소한 차이로 시장실을 차지했다.',
 'seoul_none':'서울에서는 오세훈과 정원오가 끝까지 함께 나와 표를 나눴고, 오세훈이 김정철을 한 자릿수 차이로 겨우 따돌렸다.',
 'busan_r':'부산에서는 여야 후보들의 표가 흩어진 틈에 우리공화당 후보가 시장실을 차지했다.',
 'busan_oh':'부산에서는 서울을 내준 대가로 극단 견제 단일 후보가 된 전재수가 박형준 지지층 일부의 이탈에도 시장이 되었다.',
 'busan_jwo':'부산에서는 서울을 내준 대가로 극단 견제 단일 후보가 된 박형준이 시장직을 지켰다.',
 'busan_none':'부산에서는 박형준과 전재수가 끝까지 함께 나와 표를 나눴고, 박형준이 근소하게 앞섰다.',
 'gg_l':'경기에서는 김재연이 양향자와 추미애를 누르고 당선되었다.',
 'gg_n':'경기에서는 김재연이 양향자와 추미애의 접전 사이에서 3위에 머물렀다.',
 'daegu_r':'대구에서는 황교안과 서청원이 유세를 이끈 유영하가 추경호와 김부겸을 모두 눌렀다.',
 'daegu_n':'대구에서는 추경호가 유영하를 간신히 따돌렸다.',
 'gb_r':'경북에서는 김재원이 이철우를 누르고 도지사가 되었다.',
 'gb_n':'경북에서는 이철우가 김재원을 따돌리고 3선에 성공했다.',
 'ulsan_l':'울산에서는 윤종오가 당선되어 민주노동당의 첫 광역단체장이 되었다.',
 'ulsan_n':'울산에서는 윤종오가 중도 후보에게 근소한 차이로 졌다.'})
for v in DT.values(): chk(v,0)
# ---- 사건
P={7900:'GFX_TFRKPHN_woo_le_orp',7899:'GFX_TFRKPHN_woo_le_dlp',7895:'GFX_report_event_kor_election_season',7896:'GFX_TFRKPHN_woo_le_seoul',7897:'GFX_TFRKPHN_gwanghwamun_rally',7898:'GFX_report_event_generic_rally_1'}
ev='# [안내] 우원식 정부의 2026 지방선거 (2026-12-15). tools/woo_le26/build.py 가 만든다.\nadd_namespace = tfrkphn\n'
OPT={7899:'''		set_party_name = { ideology = libertarian_socialist long_name = KOR_libertarian_socialist_party_DLP_long name = KOR_libertarian_socialist_party_DLP }
		set_party_name = { ideology = communist long_name = KOR_communist_party_DLP_long name = KOR_communist_party_DLP }
		set_country_flag = TFRKPHN_woo_dlp
''',7896:'',7900:'',7897:'',7898:'',
7895:'''		if = { limit = { check_variable = { TFRKPHN_woo_le_c > 11 } } add_stability = 0.03 add_political_power = 50 }
		else_if = { limit = { check_variable = { TFRKPHN_woo_le_c > 8 } } add_stability = -0.03 add_political_power = 25 }
		else = { add_stability = -0.08 custom_effect_tooltip = TFRKPHN_woo_col_p10_tt hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = 10 } clamp_variable = { var = TFRKPHN_woo_collapse min = 0 max = 100 } } }
'''}
for k in (7899,7896,7900,7897,7898,7895):
    ev+='''country_event = {
	id = tfrkphn.%d
	title = tfrkphn.%d.t
	desc = tfrkphn.%d.d
	picture = %s
	is_triggered_only = yes
	option = {
		name = tfrkphn.%d.a
%s	}
}
'''%(k,k,k,P[k],k,OPT[k])
open(W+'events/TFRKPHN_woo_le26_events.txt','w',encoding='utf-8',newline='\n').write(ev)
# ---- 계산
SE='''# [안내] 우원식 정부 지방선거 계산. tools/woo_le26/build.py 가 만든다.
TFRKPHN_woo_le_calc = {
	set_variable = { TFRKPHN_woo_le_r = 1 }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 24 } } set_variable = { TFRKPHN_woo_le_r = 2 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 44 } } set_variable = { TFRKPHN_woo_le_r = 3 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 64 } } set_variable = { TFRKPHN_woo_le_r = 4 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 84 } } set_variable = { TFRKPHN_woo_le_r = 5 } }
	set_variable = { TFRKPHN_woo_le_l = 1 }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 34 } } set_variable = { TFRKPHN_woo_le_l = 2 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 54 } } set_variable = { TFRKPHN_woo_le_l = 3 } }
	if = { limit = { check_variable = { TFRKPHN_woo_collapse > 74 } } set_variable = { TFRKPHN_woo_le_l = 4 } }
	if = { limit = { has_country_flag = TFRKPHN_woo_arrest_r } subtract_from_variable = { TFRKPHN_woo_le_r = 3 } }
	if = { limit = { has_country_flag = TFRKPHN_woo_arrest_l } subtract_from_variable = { TFRKPHN_woo_le_l = 2 } }
	if = { limit = { has_country_flag = TFRKPHN_woo_le_unite } subtract_from_variable = { TFRKPHN_woo_le_r = 1 } subtract_from_variable = { TFRKPHN_woo_le_l = 1 } }
	clamp_variable = { var = TFRKPHN_woo_le_r min = 0 max = 17 }
	clamp_variable = { var = TFRKPHN_woo_le_l min = 0 max = 17 }
	set_variable = { TFRKPHN_woo_le_t = 1 }
	set_variable = { TFRKPHN_woo_le_c = 17 }
	subtract_from_variable = { TFRKPHN_woo_le_c = TFRKPHN_woo_le_r }
	subtract_from_variable = { TFRKPHN_woo_le_c = TFRKPHN_woo_le_l }
	subtract_from_variable = { TFRKPHN_woo_le_c = TFRKPHN_woo_le_t }
	set_variable = { TFRKPHN_woo_le_h = TFRKPHN_woo_le_c }
	multiply_variable = { TFRKPHN_woo_le_h = 0.56 }
	round_variable = TFRKPHN_woo_le_h
	set_variable = { TFRKPHN_woo_le_d = TFRKPHN_woo_le_c }
	subtract_from_variable = { TFRKPHN_woo_le_d = TFRKPHN_woo_le_h }
}
'''
open(W+'common/scripted_effects/TFRKPHN_woo_le26_scripted_effects.txt','w',encoding='utf-8',newline='\n').write(SE)
# ---- 매일
OA='''# [안내] 우원식 정부의 2026 지방선거. 3월 20일부터 선거전, 6월 3일 개표. tools/woo_le26/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_woo_pres has_country_flag = TFRKPHN_dpk_dissolved date > 2026.2.28 date < 2026.6.3 NOT = { has_country_flag = TFRKPHN_snd_formed } NOT = { has_country_flag = TFRKPHN_woo_snd_done } }
				set_country_flag = TFRKPHN_woo_snd_done
				country_event = { id = tfrkphn.7901 }	# 신민당 창당 (snd_early.py)
			}
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_woo_pres date > 2026.3.4 date < 2026.6.3 NOT = { has_country_flag = KOR_jinbo_party_all_annexed } NOT = { has_country_flag = TFRKPHN_woo_dlp_done } }
				set_country_flag = TFRKPHN_woo_dlp_done
				set_country_flag = { flag = TFRKPHN_woo_dlp_wait days = 10 }
				country_event = { id = tfrkphn.7899 }	# 민주노동당 창당 (사민주의는 연정에 남는다)
			}
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_woo_pres date > 2026.3.19 date < 2026.6.3 has_country_flag = TFRKPHN_woo_dlp_done OR = { NOT = { has_country_flag = TFRKPHN_woo_dlp_wait } date > 2026.5.20 } NOT = { has_country_flag = TFRKPHN_woo_le_init } NOT = { has_country_flag = TFRKPHN_l6_done } }
				set_country_flag = TFRKPHN_woo_le_init
				set_country_flag = { flag = TFRKPHN_woo_le_wait days = 5 }
				set_country_flag = TFRKPHN_l6_started
				set_variable = { TFRKPHN_woo_collapse = 45 }
				set_variable = { TFRKPHN_woo_reform = 20 }
				TFRKPHN_woo_le_calc = yes
				country_event = { id = tfrkphn.7896 }
			}
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_woo_le_init NOT = { has_country_flag = TFRKPHN_woo_le_wait } date < 2026.6.3 NOT = { has_country_flag = TFRKPHN_woo_orp_sdc } }
				set_country_flag = TFRKPHN_woo_orp_sdc
				country_event = { id = tfrkphn.7900 }
			}
			if = { limit = { original_tag = KOR has_country_flag = TFRKPHN_woo_le_init NOT = { has_country_flag = TFRKPHN_woo_le26_done } }
				add_to_variable = { TFRKPHN_woo_collapse = 0.1 }
				add_to_variable = { TFRKPHN_woo_reform = 0.2 }
				clamp_variable = { var = TFRKPHN_woo_collapse min = 0 max = 100 }
				clamp_variable = { var = TFRKPHN_woo_reform min = 0 max = 100 }
				TFRKPHN_woo_le_calc = yes
				if = { limit = { date > 2026.6.2 }
					set_country_flag = TFRKPHN_woo_le26_done
					country_event = { id = tfrkphn.7895 }
				}
			}
		}
	}
}
'''
open(W+'common/on_actions/TFRKPHN_woo_le26_on_actions.txt','w',encoding='utf-8',newline='\n').write(OA)
# ---- 결정 탭
CAT='''# [안내] 우원식 정부의 2026 지방선거 탭. tools/woo_le26/build.py 가 만든다.
TFRKPHN_woo_le_category = {
	icon = generic_political_actions
	priority = 213
	visible_when_empty = yes
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_woo_le_init NOT = { has_country_flag = TFRKPHN_woo_le26_done } }
}
'''
open(W+'common/decisions/categories/TFRKPHN_woo_le26_decision_categories.txt','w',encoding='utf-8',newline='\n').write(CAT)
def dec(k,cost,body,once=True,pp=None,extra=''):
    c=('custom_cost_trigger = { check_variable = { TFRKPHN_woo_reform > %s } } custom_cost_text = TFRKPHN_woo_rf%d_cost\n\t\t'%(cost-0.01,cost)) if cost else ''
    sub=('custom_effect_tooltip = TFRKPHN_woo_rf%d_tt hidden_effect = { subtract_from_variable = { TFRKPHN_woo_reform = %d } }\n\t\t\t'%(cost,cost)) if cost else ''
    return '''	TFRKPHN_woo_le_%s = {
		icon = generic_political_discourse
		%s%s%s
		complete_effect = {
			%s%s
			hidden_effect = { clamp_variable = { var = TFRKPHN_woo_collapse min = 0 max = 100 } TFRKPHN_woo_le_calc = yes }
		}
		ai_will_do = { factor = 1 }
	}
'''%(k,c,('cost = %d '%pp if pp else ''),('fire_only_once = yes' if once else 'days_re_enable = 20')+extra,sub,body)
D='# [안내] 우원식 정부의 2026 지방선거 결정. tools/woo_le26/build.py 가 만든다.\nTFRKPHN_woo_le_category = {\n'
D+=dec('unite',15,'set_country_flag = TFRKPHN_woo_le_unite set_country_flag = TFRKPHN_woo_le_u_oh custom_effect_tooltip = TFRKPHN_woo_le_unite_tt',extra='\n\t\tavailable = { NOT = { has_country_flag = TFRKPHN_woo_le_unite } }')
D+=dec('unite_j',15,'set_country_flag = TFRKPHN_woo_le_unite set_country_flag = TFRKPHN_woo_le_u_jwo custom_effect_tooltip = TFRKPHN_woo_le_unite_tt',extra='\n\t\tavailable = { NOT = { has_country_flag = TFRKPHN_woo_le_unite } }')
D+=dec('market',0,'custom_effect_tooltip = TFRKPHN_woo_col_m5_tt hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = -5 } }',once=False,pp=50)
D+=dec('fiscal',20,'custom_effect_tooltip = TFRKPHN_woo_col_m8_tt hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = -8 } }')
for s,e in (('r',7897),('l',7898)):
    D+=dec('arrest_'+s,35,'''custom_effect_tooltip = TFRKPHN_woo_irrev_tt
			set_country_flag = TFRKPHN_woo_arrest_%s
			add_stability = -0.02
			custom_effect_tooltip = TFRKPHN_woo_col_m12_tt
			custom_effect_tooltip = TFRKPHN_woo_open_m10_tt
			custom_effect_tooltip = TFRKPHN_woo_le_arrest_%s_tt
			hidden_effect = { add_to_variable = { TFRKPHN_woo_collapse = -12 } add_to_variable = { TFRKPHN_woo_open = -10 } clamp_variable = { var = TFRKPHN_woo_open min = 0 max = 100 } country_event = { id = tfrkphn.%d } }'''%(s,s,e))
D+='}\n'
open(W+'common/decisions/TFRKPHN_woo_le26_decisions.txt','w',encoding='utf-8',newline='\n').write(D)
# ---- 정의 글
SL='# [안내] 우원식 정부 지방선거 결과 글. tools/woo_le26/build.py 가 만든다.\ndefined_text = {\n\tname = TFRKPHN_woo_le_arr\n'
SL+='\ttext = { trigger = { has_country_flag = TFRKPHN_woo_arrest_r has_country_flag = TFRKPHN_woo_arrest_l } localization_key = TFRKPHN_woo_le_arr_both }\n'
SL+='\ttext = { trigger = { has_country_flag = TFRKPHN_woo_arrest_r } localization_key = TFRKPHN_woo_le_arr_r }\n'
SL+='\ttext = { trigger = { has_country_flag = TFRKPHN_woo_arrest_l } localization_key = TFRKPHN_woo_le_arr_l }\n'
SL+='\ttext = { localization_key = TFRKPHN_woo_le_arr_none }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_out\n'
SL+='\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_c > 11 } } localization_key = TFRKPHN_woo_le_out_hi }\n'
SL+='\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_c > 8 } } localization_key = TFRKPHN_woo_le_out_mid }\n'
SL+='\ttext = { localization_key = TFRKPHN_woo_le_out_lo }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_seoul\n\ttext = { trigger = { NOT = { check_variable = { TFRKPHN_woo_le_c > 8 } } } localization_key = TFRKPHN_woo_le_seoul_lost }\n\ttext = { trigger = { has_country_flag = TFRKPHN_woo_le_u_oh } localization_key = TFRKPHN_woo_le_seoul_oh }\n\ttext = { trigger = { has_country_flag = TFRKPHN_woo_le_u_jwo } localization_key = TFRKPHN_woo_le_seoul_jwo }\n\ttext = { localization_key = TFRKPHN_woo_le_seoul_none }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_daegu\n\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_r > 1 } } localization_key = TFRKPHN_woo_le_daegu_r }\n\ttext = { localization_key = TFRKPHN_woo_le_daegu_n }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_ulsan\n\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_l > 1 } } localization_key = TFRKPHN_woo_le_ulsan_l }\n\ttext = { localization_key = TFRKPHN_woo_le_ulsan_n }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_busan\n\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_r > 3 } } localization_key = TFRKPHN_woo_le_busan_r }\n\ttext = { trigger = { has_country_flag = TFRKPHN_woo_le_u_oh } localization_key = TFRKPHN_woo_le_busan_oh }\n\ttext = { trigger = { has_country_flag = TFRKPHN_woo_le_u_jwo } localization_key = TFRKPHN_woo_le_busan_jwo }\n\ttext = { localization_key = TFRKPHN_woo_le_busan_none }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_gg\n\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_l > 2 } } localization_key = TFRKPHN_woo_le_gg_l }\n\ttext = { localization_key = TFRKPHN_woo_le_gg_n }\n}\n'
SL+='defined_text = {\n\tname = TFRKPHN_woo_le_gb\n\ttext = { trigger = { check_variable = { TFRKPHN_woo_le_r > 0 } } localization_key = TFRKPHN_woo_le_gb_r }\n\ttext = { localization_key = TFRKPHN_woo_le_gb_n }\n}\n'
open(W+'common/scripted_localisation/TFRKPHN_woo_le26_scripted_loc.txt','w',encoding='utf-8',newline='\n').write(SL)
# ---- 글
L={}
for k,(t,a,d) in EV.items(): L['tfrkphn.%d.t'%k]=t; L['tfrkphn.%d.d'%k]=d; L['tfrkphn.%d.a'%k]=a
for k,v in DT.items(): L['TFRKPHN_woo_le_'+k]=v
L['TFRKPHN_woo_le_category']='아홉 번째 지방선거'
L['TFRKPHN_woo_le_category_desc']='두 번의 탄핵 뒤 처음 치르는 전국 선거입니다. 광장의 분노가 클수록 양 끝의 후보들이 이깁니다.\\n\\n§R무너짐§!: [?TFRKPHN_woo_collapse|0] / 100 (날마다 조금씩 오릅니다)\\n§G개혁 동력§!: [?TFRKPHN_woo_reform|0] / 100 (날마다 조금씩 모입니다)\\n\\n§Y지금 선거를 치른다면§! (광역단체장 17곳)\\n헌정회복연대 §Y[?TFRKPHN_woo_le_h|0]§!, 신민당 §Y[?TFRKPHN_woo_le_d|0]§!, 우리공화당 §R[?TFRKPHN_woo_le_r|0]§!, 민주노동당 §R[?TFRKPHN_woo_le_l|0]§!, 제3지대 §Y[?TFRKPHN_woo_le_t|0]§!\\n\\n선거일은 §Y6월 3일§!입니다. 헌정회복연대와 신민당이 합쳐 §G12곳§! 이상이면 안정도가 오르고, §R9곳§!보다 적으면 위기가 옵니다.'
for k,n,d in (('unite','극단 견제 협약: 서울은 오세훈','여당 연정과 신민당이 극단 견제 협약을 맺어, 극단 후보가 강한 곳마다 한 사람만 내보냅니다. 서울에서는 정원오가 물러나 오세훈이 단일 후보가 되고, 대신 부산은 전재수가 맡습니다. 표가 갈리지 않으면 양 끝의 후보들이 막판에 밀려납니다.'),
              ('unite_j','극단 견제 협약: 서울은 정원오','여당 연정과 신민당이 극단 견제 협약을 맺어, 극단 후보가 강한 곳마다 한 사람만 내보냅니다. 서울에서는 오세훈이 물러나 정원오가 단일 후보가 되고, 대신 부산은 박형준이 맡습니다.'),
              ('market','광장 대신 시장으로','대통령이 직접 전통시장과 공단을 돌며 연정 후보들의 손을 들어 줍니다. 광장의 분노가 조금 가라앉습니다.'),
              ('fiscal','지방 재정 분권 공약','지방 세수의 몫을 늘리겠다고 약속합니다. 버려졌다고 느끼던 지역의 분노가 꽤 가라앉습니다.'),
              ('arrest_r','우리공화당 집회 조직 체포','주말 집회의 탄핵 불복 연설을 선거 방해 선동으로 보고, 우리공화당 집회 조직 담당자들을 집시법과 공직선거법 위반으로 체포합니다.\\n\\n§R이 결정은 되돌릴 수 없습니다.§! 체포된 사람들은 선거 전에 풀려나지 않고, 열린 나라를 내건 정부의 이름에 흠이 남습니다.'),
              ('arrest_l','노동자연대 체포','한미동맹 폐기와 자본주의 철폐를 주장해 온 노동자연대 운영진을 국가보안법으로 체포합니다.\\n\\n§R이 결정은 되돌릴 수 없습니다.§! 체포된 사람들은 선거 전에 풀려나지 않고, 열린 나라를 내건 정부의 이름에 흠이 남습니다.')):
    L['TFRKPHN_woo_le_'+k]=n; L['TFRKPHN_woo_le_%s_desc'%k]=d
for c in (15,20,35):
    L['TFRKPHN_woo_rf%d_cost'%c]='§G%d§! 개혁 동력'%c
    L['TFRKPHN_woo_rf%d_cost_blocked'%c]='§R%d§! 개혁 동력'%c
    L['TFRKPHN_woo_rf%d_tt'%c]='§G개혁 동력§!: §R-%d§!'%c
for c in (5,8,12): L['TFRKPHN_woo_col_m%d_tt'%c]='§R무너짐§!: §G-%d§!'%c
L['TFRKPHN_woo_col_p10_tt']='§R무너짐§!: §R+10§!'
L['TFRKPHN_woo_open_m10_tt']='§Y개방§!: §R-10§!'
L['TFRKPHN_woo_irrev_tt']='§R되돌릴 수 없습니다.§!'
L['TFRKPHN_woo_le_unite_tt']='우리공화당과 민주노동당의 예상 당선이 §G한 곳씩§! 줄어듭니다.'
L['TFRKPHN_woo_le_arrest_r_tt']='우리공화당의 예상 당선이 §G세 곳§! 줄어듭니다.'
L['TFRKPHN_woo_le_arrest_l_tt']='민주노동당의 예상 당선이 §G두 곳§! 줄어듭니다.'
for v in L.values(): chk(v,0)
y='l_korean:\n # [안내] 우원식 정부의 2026 지방선거 (tools/woo_le26)\n'+''.join(' %s:0 "%s"\n'%(k,v.replace('\n','\\n')) for k,v in L.items())
open(W+'localisation/korean/TFRKPHN_woo_le26_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
exec(open(W+'tools/woo_le26/_gate.py',encoding='utf-8').read())
exec(open(W+'tools/woo_le26/bios.py',encoding='utf-8').read())
exec(open(W+'tools/woo_le26/snd_early.py',encoding='utf-8').read())
