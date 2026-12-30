# 2022년 지방선거와 홍준표 당선 경로의 달서병 보선. 별도 상황실 없이 기존 소식에 결과를 싣는다.
from pathlib import Path
import re
from dalseo import STORIES

R = str(Path(__file__).resolve().parents[2]) + '/'
HEAD = '''2022년 6월 1일 치러진 제8회 전국동시지방선거에서 국민의힘이 광역단체장 17곳 가운데 12곳을 차지했습니다. 더불어민주당은 광주와 전남, 전북, 경기, 제주 5곳에서 이겼습니다. 4년 전 민주당이 14곳을 가져갔던 지도가 그대로 뒤집혔습니다.

서울에서는 오세훈 시장이 다시 당선되었습니다. 부산은 박형준, 인천은 유정복, 대전은 이장우, 울산은 김두겸, 세종은 최민호 후보가 당선되었습니다. 강원은 김진태, 충북은 김영환, 충남은 김태흠, 경북은 이철우, 경남은 박완수 후보가 이겼습니다. 서울 구청장 25곳 가운데서도 국민의힘이 17곳을 가져갔고, 전국 기초단체장 역시 절반을 훌쩍 넘는 곳이 국민의힘으로 돌아섰습니다.'''
DG_H = '대구에서는 국민의힘에 복당한 홍준표 후보가 큰 차이로 당선되었습니다. 대선에서 물러난 지 석 달 만에 고향에서 다시 일어선 셈입니다.'
DG_N = '대구에서는 달서병 국회의원을 지낸 국민의힘 김용판 후보가 시장에 당선됐습니다. 김 당선인은 옛 두류정수장 터에 시청 신청사를 짓겠다는 약속을 지키겠다고 밝혔습니다.'
TAIL = '''가장 치열했던 곳은 경기였습니다. 민주당 김동연 후보와 국민의힘 김은혜 후보는 개표 내내 엎치락뒤치락했고, 김동연 후보가 새벽에 0.15%포인트 차이로 역전승을 거두었습니다. 광주는 강기정, 전남은 김영록, 전북은 김관영, 제주는 오영훈 후보가 민주당의 자리를 지켰습니다.

투표율은 50.9%에 그쳤습니다. 대선을 치른 지 석 달 만에 열린 선거였고, 유권자의 절반이 투표소에 가지 않았습니다. 민주당 지도부는 개표 다음 날 선거 결과에 책임을 지고 모두 물러나겠다고 밝혔습니다.

같은 날 치러진 국회의원 보궐선거 7곳에서는 국민의힘이 5곳, 민주당이 2곳을 가져갔습니다. 인천 계양을에서는 민주당 이재명 후보가, 제주을에서는 민주당 김한규 후보가 당선되었습니다. 성남 분당갑은 안철수, 원주갑은 박정하, 보령서천은 장동혁, 대구 수성을은 이인선, 창원 의창은 김영선 후보가 국민의힘 이름으로 당선되었습니다. 민주당이 지키던 원주갑을 국민의힘이 가져가면서 국회 의석도 한 석이 옮겨 갔습니다.'''
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
A = HEAD + '\n\n' + DG_H + '\n\n' + TAIL
BYE_HONG = '같은 날 국회의원 보궐선거가 치러진 8곳에서는 국민의힘이 6곳, 민주당이 2곳을 차지했습니다. 김용판 후보가 시장 선거에 나서며 자리가 빈 대구 달서병에서는 국민의힘에 복당한 조원진 후보가 당선돼 2년 만에 4선 의원으로 국회에 복귀했습니다. 국민의힘은 대구 수성을 이인선, 성남 분당갑 안철수, 원주갑 박정하, 보령서천 장동혁, 창원 의창 김영선 후보가 당선됐습니다. 민주당은 인천 계양을 이재명, 제주을 김한규 후보가 당선됐습니다. 정당이 바뀐 곳은 민주당에서 국민의힘으로 넘어간 원주갑 한 곳입니다.'
B = '\n\n'.join([HEAD, DG_N, TAIL.rsplit('\n\n', 1)[0], BYE_HONG])
HONG = 'has_country_leader = { character = KOR_hong_joon_pyo_char ruling_only = yes }'
events = f'''# [안내] 제8회 지방선거 결과 소식. tools/le22/build.py 가 만든다.
add_namespace = tfrkphn
news_event = {{
	id = tfrkphn.7927
	title = tfrkphn.7927.t
	desc = {{ text = tfrkphn.7927.d_h trigger = {{ KOR = {{ NOT = {{ {HONG} }} }} }} }}
	desc = {{ text = tfrkphn.7927.d trigger = {{ KOR = {{ {HONG} }} }} }}
	picture = GFX_TFRKPHN_le22_news	# 사용자 그림 (선관위 안내)
	is_triggered_only = yes
	fire_only_once = yes
	major = yes
	immediate = {{
		hidden_effect = {{
			if = {{ limit = {{ original_tag = KOR NOT = {{ has_global_flag = TFRKPHN_le22_seats }} }}
				set_global_flag = TFRKPHN_le22_seats
				if = {{ limit = {{ NOT = {{ {HONG} }} }} set_global_flag = TFRKPHN_le22_hong_daegu }}
				else = {{
					set_global_flag = TFRKPHN_le22_kim_daegu
					set_country_flag = TFRKPHN_cho_dalseo_won
				}}
				if = {{ limit = {{ has_variable = KOR_NatAsm_PPP_seats }} add_to_variable = {{ KOR_NatAsm_PPP_seats = 1 }} }}	# 원주갑 민주→국힘
				if = {{ limit = {{ has_variable = KOR_NatAsm_DP_seats }} add_to_variable = {{ KOR_NatAsm_DP_seats = -1 }} }}
			}}
		}}
	}}
	option = {{
		name = tfrkphn.7927.a
	}}
}}
'''
# 5월 25일 유세 → 당일 저녁 통화 → 26일 아침 죽전네거리. 선택 시점과 무관하게 예약한다.
followups = {7962: (7964, 19), 7964: (7965, 12)}
for number, _, _, picture, _ in STORIES:
    followup = ''
    if number in followups:
        next_id, hours = followups[number]
        followup = f'\timmediate = {{ hidden_effect = {{ country_event = {{ id = tfrkphn.{next_id} hours = {hours} }} }} }}\n'
    events += f'''country_event = {{
	id = tfrkphn.{number}
	title = tfrkphn.{number}.t
	desc = tfrkphn.{number}.d
	picture = GFX_TFRKPHN_{picture}
	is_triggered_only = yes
	fire_only_once = yes
{followup}	option = {{ name = tfrkphn.{number}.a }}
}}
'''
Path(R, 'events/TFRKPHN_le22_events.txt').write_text(events, encoding='utf-8', newline='\n')
daily = '''# [안내] 홍준표 정부의 달서병 보선과 모든 경로의 제8회 지방선거. tools/le22/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = {
					original_tag = KOR date > 2022.3.22 date < 2022.6.2
					@HONG@
					NOT = { has_global_flag = TFRKPHN_le22_news }
					NOT = { has_country_flag = TFRKPHN_cho_dalseo_nominee }
				}
				# 구버전에서는 7960에서 이미 복당 표시를 남겼다. 전화는 다시 걸지 않는다.
				if = { limit = {
						NOT = { has_country_flag = TFRKPHN_cho_hong_called }
						NOT = { has_country_flag = TFRKPHN_cho_returned_ppp }
					}
					set_country_flag = TFRKPHN_cho_hong_called
					country_event = { id = tfrkphn.7960 }
				}
				else_if = { limit = { NOT = { has_country_flag = TFRKPHN_cho_hong_consulted } }
					set_country_flag = TFRKPHN_cho_hong_consulted
					country_event = { id = tfrkphn.7963 }
				}
				else_if = { limit = { date > 2022.5.11 }
					set_country_flag = TFRKPHN_cho_returned_ppp
					set_country_flag = TFRKPHN_cho_dalseo_nominee
					country_event = { id = tfrkphn.7961 }
				}
			}
			# 6월 1일 보궐선거 일주일 전, 공천을 받은 조원진의 달서병 유세.
			if = { limit = {
					original_tag = KOR
					NOT = { date < 2022.5.25 }
					date < 2022.5.26
					@HONG@
					has_country_flag = TFRKPHN_cho_dalseo_nominee
					NOT = { has_global_flag = TFRKPHN_le22_news }
				}
				country_event = { id = tfrkphn.7962 }
			}
			if = { limit = { original_tag = KOR date > 2022.6.1 date < 2022.7.1 NOT = { has_global_flag = TFRKPHN_le22_news } }
				set_global_flag = TFRKPHN_le22_news
				news_event = { id = tfrkphn.7927 }
			}
		}
	}
}
'''.replace('@HONG@', HONG)
Path(R, 'common/on_actions/TFRKPHN_le22_on_actions.txt').write_text(daily, encoding='utf-8', newline='\n')
L = ['l_korean:', ' # [안내] tools/le22/build.py 가 만든다. 홍준표 대통령 경로에는 달서병 보선이 추가된다.',
     ' tfrkphn.7927.t:0 "제8회 지방선거, 국민의힘 12곳 민주당 5곳"', f' tfrkphn.7927.d:0 "{esc(B)}"', f' tfrkphn.7927.d_h:0 "{esc(A)}"', ' tfrkphn.7927.a:0 "확인"']
for number, title, choice, _, body in STORIES:
    assert len(body.replace('\n', '')) >= 630, number
    for key, text in [('t', title), ('d', body), ('a', choice)]:
        L.append(f' tfrkphn.{number}.{key}:0 "{esc(text)}"')

# 시도지사 탭. 이미 저장된 액자를 재사용한다. 김용판 액자 제작은 frame.cjs 참조.
gfx = Path(R, 'interface/TFRKPHN_gov.gfx')
gov = Path(R, 'common/scripted_localisation/TFRKPHN_gov_scripted_loc.txt')
loc = Path(R, 'localisation/korean')
src = (loc / 'replace/zzzzzz_TFRKPHN_rewrite_l_korean.yml').read_text(encoding='utf-8-sig')
template = re.search(r'^ TFRKPHN_gov_daegu_i:\d? "(.*)"', src, re.M).group(1)
sprites = gfx.read_text(encoding='utf-8')
script = gov.read_text(encoding='utf-8')
fallback = '\ttext = { trigger = { date > 2022.6.30 } localization_key = TFRKPHN_gov_daegu_i }'
for suffix, name, flag in [('hjp', 'hong_joon_pyo', 'hong'), ('kyp', 'kim_yong_pan', 'kim')]:
    assert Path(R, f'gfx/interface/TFRKPHN_gov_frames/TFRKPHN_gvf_{name}.png').is_file()
    if f'GFX_TFRKPHN_gvp_{name}"' not in sprites:
        ref = next(line for line in sprites.splitlines() if 'GFX_TFRKPHN_gvp_choo_kyung_ho"' in line)
        sprites = sprites.replace(ref, ref + '\n' + ref.replace('choo_kyung_ho', name))
    key = 'TFRKPHN_gov_daegu_' + suffix
    if key not in script:
        assert script.count(fallback) == 1
        rule = f'\ttext = {{ trigger = {{ date > 2022.6.30 has_global_flag = TFRKPHN_le22_{flag}_daegu }} localization_key = {key} }}'
        script = script.replace(fallback, rule + '\n' + fallback)
    L.append(f' {key}:0 "{template.replace("choo_kyung_ho", name)}"')
gfx.write_text(sprites, encoding='utf-8', newline='\n')
gov.write_text(script, encoding='utf-8', newline='\n')
(loc / 'TFRKPHN_le22_l_korean.yml').write_text('\n'.join(L) + '\n', encoding='utf-8-sig', newline='\n')

# 양쪽 모두 2026년 추경호는 현직 시장이 아닌 후보로 출마한다.
bio = re.search(r'^ TFRKPHN_l6_bio_g3:.*$', src, re.M).group()
bio = bio.replace('§!  현직', '§!  도전').replace(' 지금 이 자리를 맡고 있습니다.', '')
(loc / 'replace/zzzzzzz_TFRKPHN_le22_l_korean.yml').write_text(
    'l_korean:\n' + bio + '\n', encoding='utf-8-sig', newline='\n')
