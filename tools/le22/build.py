# 제8회 지방선거(2022.6.1) 결과 소식 7927 (사용자 2026-12-19 "그냥 이벤트로만 뜨고 홍준표가 대통령이 아니라면 복당한 대구에서 홍준표가 당선 정도줄만추가").
# 실제 결과: 국민의힘 12, 민주당 5(광주 전남 전북 경기 제주). 득표율은 경기 0.15%p 차이만 적음. 창(상황실) 없이 세계 소식 하나.
R = '/home/claude/work/'
HEAD = '''2022년 6월 1일 치러진 제8회 전국동시지방선거에서 국민의힘이 광역단체장 17곳 가운데 12곳을 차지했습니다. 더불어민주당은 광주와 전남, 전북, 경기, 제주 5곳에서 이겼습니다. 4년 전 민주당이 14곳을 가져갔던 지도가 그대로 뒤집혔습니다.

서울에서는 오세훈 시장이 다시 당선되었습니다. 부산은 박형준, 인천은 유정복, 대전은 이장우, 울산은 김두겸, 세종은 최민호 후보가 당선되었습니다. 강원은 김진태, 충북은 김영환, 충남은 김태흠, 경북은 이철우, 경남은 박완수 후보가 이겼습니다. 서울 구청장 25곳 가운데서도 국민의힘이 17곳을 가져갔고, 전국 기초단체장 역시 절반을 훌쩍 넘는 곳이 국민의힘으로 돌아섰습니다.'''
DG_H = '대구에서는 국민의힘에 복당한 홍준표 후보가 큰 차이로 당선되었습니다. 대선에서 물러난 지 석 달 만에 고향에서 다시 일어선 셈입니다.'
DG_N = '대구에서는 국민의힘 추경호 후보가 큰 차이로 당선되었습니다. 보수의 텃밭이라는 이름은 이번에도 그대로였습니다.'
TAIL = '''가장 치열했던 곳은 경기였습니다. 민주당 김동연 후보와 국민의힘 김은혜 후보는 개표 내내 엎치락뒤치락했고, 김동연 후보가 새벽에 0.15%포인트 차이로 역전승을 거두었습니다. 광주는 강기정, 전남은 김영록, 전북은 김관영, 제주는 오영훈 후보가 민주당의 자리를 지켰습니다.

투표율은 50.9%에 그쳤습니다. 대선을 치른 지 석 달 만에 열린 선거였고, 유권자의 절반이 투표소에 가지 않았습니다. 민주당 지도부는 개표 다음 날 선거 결과에 책임을 지고 모두 물러나겠다고 밝혔습니다.

같은 날 치러진 국회의원 보궐선거 7곳에서는 국민의힘이 5곳, 민주당이 2곳을 가져갔습니다. 인천 계양을에서는 민주당 이재명 후보가, 제주을에서는 민주당 김한규 후보가 당선되었습니다. 성남 분당갑은 안철수, 원주갑은 박정하, 보령서천은 장동혁, 대구 수성을은 이인선, 창원 의창은 김영선 후보가 국민의힘 이름으로 당선되었습니다. 민주당이 지키던 원주갑을 국민의힘이 가져가면서 국회 의석도 한 석이 옮겨 갔습니다.'''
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
	picture = GFX_TFRKPHN_le22_news	# 사용자 그림 (선관위 안내)
	is_triggered_only = yes
	fire_only_once = yes
	major = yes
	immediate = {{
		hidden_effect = {{
			if = {{ limit = {{ original_tag = KOR NOT = {{ has_global_flag = TFRKPHN_le22_seats }} }}
				set_global_flag = TFRKPHN_le22_seats
				if = {{ limit = {{ NOT = {{ {HONG} }} }} set_global_flag = TFRKPHN_le22_hong_daegu }}
				if = {{ limit = {{ has_variable = KOR_NatAsm_PPP_seats }} add_to_variable = {{ KOR_NatAsm_PPP_seats = 1 }} }}	# 원주갑 민주→국힘
				if = {{ limit = {{ has_variable = KOR_NatAsm_DP_seats }} add_to_variable = {{ KOR_NatAsm_DP_seats = -1 }} }}
			}}
		}}
	}}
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
     ' tfrkphn.7927.t:0 "제8회 지방선거, 국민의힘 12곳 민주당 5곳"', f' tfrkphn.7927.d:0 "{esc(B)}"', f' tfrkphn.7927.d_h:0 "{esc(A)}"', ' tfrkphn.7927.a:0 "확인"']
open(R + 'localisation/korean/TFRKPHN_le22_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print(len(A.replace('\n', '')), len(B.replace('\n', '')))

# 시도지사 탭: 홍준표가 대통령이 아닌 판이면 2022.7 부터 대구시장 홍준표 (액자는 추경호 액자 틀에 홍준표 초상)
from PIL import Image
FR = R + 'gfx/interface/TFRKPHN_gov_frames/TFRKPHN_gvf_'
im = Image.open(FR + 'choo_kyung_ho.png').convert('RGBA'); x0, y0, x1, y1 = 5, 21, 118, 175
im.paste(Image.open(R + 'gfx/leaders/KOR/TFRKPHN_hong_joon_pyo.png').convert('RGBA').resize((x1 - x0 + 1, y1 - y0 + 1), Image.LANCZOS), (x0, y0))
# 이름판(y 180~200)의 추경호 글자를 지우고 홍준표로
from PIL import ImageDraw, ImageFont
import subprocess
col = [im.getpixel((20, y)) for y in range(180, 201)]
for x in range(16, 108):
    for i, y in enumerate(range(180, 201)): im.putpixel((x, y), col[i])
fp = [f for f in subprocess.run(['fc-list', ':lang=ko', 'file'], capture_output=True, text=True).stdout.split() if 'Bold' in f and 'Sans' in f][0].rstrip(':')
ft = ImageFont.truetype(fp, 11, index=1 if fp.endswith('ttc') else 0)
ImageDraw.Draw(im).text((61, 190), '홍준표', fill=(210, 194, 185, 255), font=ft, anchor='mm')
im.save(FR + 'hong_joon_pyo.png')
g = R + 'interface/TFRKPHN_gov.gfx'; t = open(g, encoding='utf-8').read()
if 'GFX_TFRKPHN_gvp_hong_joon_pyo"' not in t:
    a = t.index('spriteType = { name = "GFX_TFRKPHN_gvp_choo_kyung_ho"'); b = t.index('}', a) + 1
    t = t[:b] + '\n\tspriteType = { name = "GFX_TFRKPHN_gvp_hong_joon_pyo" texturefile = "gfx/interface/TFRKPHN_gov_frames/TFRKPHN_gvf_hong_joon_pyo.png" legacy_lazy_load = no }' + t[b:]
    open(g, 'w', encoding='utf-8').write(t)
sl = R + 'common/scripted_localisation/TFRKPHN_gov_scripted_loc.txt'; u = open(sl, encoding='utf-8').read()
a = '\ttext = { trigger = { date > 2022.6.30 } localization_key = TFRKPHN_gov_daegu_i }'
if 'TFRKPHN_gov_daegu_hjp' not in u:
    assert a in u
    u = u.replace(a, '\ttext = { trigger = { date > 2022.6.30 has_global_flag = TFRKPHN_le22_hong_daegu } localization_key = TFRKPHN_gov_daegu_hjp }\t# le22 홍준표가 대통령이 아닌 판\n' + a)
    open(sl, 'w', encoding='utf-8').write(u)
import re
src = open(R + 'localisation/korean/replace/zzzzzz_TFRKPHN_rewrite_l_korean.yml', encoding='utf-8-sig').read()
v = re.search(r'^ TFRKPHN_gov_daegu_i:\d? "(.*)"', src, re.M).group(1).replace('choo_kyung_ho', 'hong_joon_pyo')
with open(R + 'localisation/korean/TFRKPHN_le22_l_korean.yml', 'a', encoding='utf-8') as f: f.write(f' TFRKPHN_gov_daegu_hjp:0 "{v}"\n')
