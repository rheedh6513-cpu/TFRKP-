# 제8회 지방선거(2022.6.1) 결과 소식 7927 (사용자 2026-12-19 "그냥 이벤트로만 뜨고 홍준표가 대통령이 아니라면 복당한 대구에서 홍준표가 당선 정도줄만추가").
# 실제 결과: 국민의힘 12, 민주당 5(광주 전남 전북 경기 제주). 득표율은 경기 0.15%p 차이만 적음. 창(상황실) 없이 세계 소식 하나.
R = '/home/claude/work/'
HEAD = '''2022년 6월 1일 치러진 제8회 전국동시지방선거에서 국민의힘이 광역단체장 17곳 가운데 12곳을 차지했습니다. 더불어민주당은 광주와 전남, 전북, 경기, 제주 5곳에서 이겼습니다. 4년 전 민주당이 14곳을 가져갔던 지도가 그대로 뒤집혔습니다.

서울에서는 오세훈 시장이 다시 당선되었습니다. 부산은 박형준, 인천은 유정복, 대전은 이장우, 울산은 김두겸, 세종은 최민호 후보가 당선되었습니다. 강원은 김진태, 충북은 김영환, 충남은 김태흠, 경북은 이철우, 경남은 박완수 후보가 이겼습니다. 서울 구청장 25곳 가운데서도 국민의힘이 17곳을 가져갔고, 전국 기초단체장 역시 절반을 훌쩍 넘는 곳이 국민의힘으로 돌아섰습니다.'''
DG_H = '대구에서는 국민의힘에 복당한 홍준표 후보가 큰 차이로 당선되었습니다. 대선에서 물러난 지 석 달 만에 고향에서 다시 일어선 셈입니다.'
DG_N = '대구에서도 국민의힘 후보가 큰 차이로 당선되었습니다. 보수의 텃밭이라는 이름은 이번에도 그대로였습니다.'
TAIL = '''가장 치열했던 곳은 경기였습니다. 민주당 김동연 후보와 국민의힘 김은혜 후보는 개표 내내 엎치락뒤치락했고, 김동연 후보가 새벽에 0.15%포인트 차이로 역전승을 거두었습니다. 광주는 강기정, 전남은 김영록, 전북은 김관영, 제주는 오영훈 후보가 민주당의 자리를 지켰습니다.

투표율은 50.9%에 그쳤습니다. 대선을 치른 지 석 달 만에 열린 선거였고, 유권자의 절반이 투표소에 가지 않았습니다. 민주당 지도부는 개표 다음 날 선거 결과에 책임을 지고 모두 물러나겠다고 밝혔습니다.'''
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
A = HEAD + '\n\n' + DG_H + '\n\n' + TAIL
B = HEAD + '\n\n' + DG_N + '\n\n' + TAIL
HONG = 'has_country_leader = { character = KOR_hong_joon_pyo_char ruling_only = yes }'
open(R + 'events/TFRKPHN_le22_events.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 제8회 지방선거 결과 소식. tools/le22/build.py 가 만든다.
add_namespace = tfrkphn
news_event = {{
	id = tfrkphn.7927
	title = tfrkphn.7927.t
	desc = {{ text = tfrkphn.7927.d_h trigger = {{ KOR = {{ NOT = {{ {HONG} }} }} }} }}
	desc = {{ text = tfrkphn.7927.d trigger = {{ KOR = {{ {HONG} }} }} }}
	picture = GFX_TFRKPHN_le26_6751
	is_triggered_only = yes
	fire_only_once = yes
	major = yes
	option = {{
		name = tfrkphn.7927.a
	}}
}}
''')
open(R + 'common/on_actions/TFRKPHN_le22_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 제8회 지방선거 결과 소식 (2022년 6월 2일 무렵 한 번). tools/le22/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { original_tag = KOR date > 2022.6.1 date < 2022.7.1 NOT = { has_global_flag = TFRKPHN_le22_news } }
				set_global_flag = TFRKPHN_le22_news
				news_event = { id = tfrkphn.7927 }
			}
		}
	}
}
''')
L = ['l_korean:', ' # [안내] tools/le22/build.py 가 만든다. 실제 결과.',
     ' tfrkphn.7927.t:0 "제8회 지방선거, 국민의힘 12곳 민주당 5곳"', f' tfrkphn.7927.d:0 "{esc(B)}"', f' tfrkphn.7927.d_h:0 "{esc(A)}"', ' tfrkphn.7927.a:0 "지방의 지도가 바뀌었습니다."']
open(R + 'localisation/korean/TFRKPHN_le22_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print(len(A.replace('\n', '')), len(B.replace('\n', '')))
