# 홍문표를 이정현 이야기(더미)에 넣는다 (2026-12-04 19시 20분 사용자 "이정현쪽에 지금만든거 더미로", "늙어서 대통령은 안한다고").
# 국회 폭발 뒤 계룡에 모인 생존자 가운데 가장 선수가 높은 홍문표가 대통령은 사양하고 이정현을 밀며, 총리로 곁을 지킨다.
# 이정현 중점 TFRKPHN_ljh_02 가 사건 7457 을 부른다. 글과 선택지는 더미. 다시 돌려도 된다 (# hmp_ljh 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# hmp_ljh'
p = 'common/national_focus/TFRKPHN_ljh_focus.txt'
t = open(R + p, encoding='utf-8-sig', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
i = t.index('id = TFRKPHN_ljh_02'); a = 'completion_reward = { add_political_power = 25 }'; j = t.index(a, i)
if M not in t:
    t = t[:j] + 'completion_reward = { add_political_power = 25 country_event = { id = tfrkphn.7457 days = 1 } }\t' + M + t[j + len(a):]
    open(R + p, 'w', encoding='utf-8', newline='').write(t)
open(R + 'events/TFRKPHN_hmp_ljh_events.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 이정현 이야기 (더미): 계룡의 노인 홍문표. tools/hmp/ljh.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7457
	title = tfrkphn.7457.t
	desc = tfrkphn.7457.d
	picture = GFX_TFRKPHN_hmpp_elder
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7457.a
		custom_effect_tooltip = TFRKPHN_ljh_hmp_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_hmp if = { limit = { NOT = { has_idea = TFRKPHN_hong_moon_pyo_HM } } add_ideas = TFRKPHN_hong_moon_pyo_HM } }
	}
	option = {	# 사용자 2026-12-04 19시 26분 "다른 국무총리면" "인요한"
		name = tfrkphn.7457.c
		custom_effect_tooltip = TFRKPHN_ljh_iyh_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_iyh if = { limit = { NOT = { has_idea = TFRKPHN_in_yo_han_HM } } add_ideas = TFRKPHN_in_yo_han_HM } }
	}
	option = {	# 사용자 2026-12-04 19시 28분 "그리고 강선영도"
		name = tfrkphn.7457.d
		custom_effect_tooltip = TFRKPHN_ljh_ksy_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_ksy if = { limit = { NOT = { has_idea = TFRKPHN_kang_sun_young_HM } } add_ideas = TFRKPHN_kang_sun_young_HM } }
	}
	option = {	# 사용자 2026-12-04 19시 30분 "김병주도 추가"
		name = tfrkphn.7457.e
		custom_effect_tooltip = TFRKPHN_ljh_kbj_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_kbj if = { limit = { NOT = { has_idea = TFRKPHN_kim_byung_joo_HM } } add_ideas = TFRKPHN_kim_byung_joo_HM } }
	}
	option = {	# 사용자 2026-12-04 19시 34분 "전재수나 박형준으로"
		name = tfrkphn.7457.f
		custom_effect_tooltip = TFRKPHN_ljh_jjs_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_jjs if = { limit = { NOT = { has_idea = TFRKPHN_jeon_jae_soo_HM } } add_ideas = TFRKPHN_jeon_jae_soo_HM } }
	}
	option = {
		name = tfrkphn.7457.g
		custom_effect_tooltip = TFRKPHN_ljh_phj_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_phj if = { limit = { NOT = { has_idea = TFRKPHN_park_heong_joon_HM } } add_ideas = TFRKPHN_park_heong_joon_HM } }
	}
}
''')
D = """계룡 임시 청사의 회의실에는 의자가 남아돌았다. 국회에서 살아 나온 사람은 손가락으로 셀 만큼이었고, 그나마 절반은 회의에 나오지 않았다.

맨 끝자리에 홍문표가 앉아 있었다. 여든을 넘긴 그는 원래 이런 자리에 앉을 사람이 아니었다. 충청에서 다음 대통령감으로 꼽히던 사람들은 숙청과 국회 폭발 속에 하나도 남지 않았다. 도지사도, 젊은 재선 의원들도, 당 대표를 노리던 중진들도 이름만 남았다. 빈자리를 세다 보니 마지막에 남은 사람이 그였다. 어쩌다 보니 그는 충청의 사실상 지도자가 되어 있었다.

계룡에 모인 피란민 대표들은 날마다 그를 찾아와 결정을 물었고, 그는 묻는 대로 답했다. 원해서 맡은 자리가 아니었지만 대신 맡겠다는 사람도 없었다.

회의가 시작되자 누군가 이제 그가 나서야 한다고 말했다. 홍문표는 고개를 저었다. 자기는 너무 늙었고, 이 나라를 다시 세우는 데는 십 년이 넘게 걸릴 텐데 그 끝을 볼 자신이 없다고 했다. 대통령은 끝을 볼 사람이 해야 한다는 것이었다.

그는 대신 이정현을 바라보았다. 절대 이길 수 없는 곳에서 끝까지 출마했던 사람이라면, 아무도 나서지 않는 지금도 나설 거라고 했다. 자기는 그 옆에서 서류를 들겠다고 했다. 큰 그림은 젊은 사람이 그리고, 예산서는 늙은이가 끝까지 읽으면 된다는 것이었다.

회의가 끝나고 두 사람은 청사 뒤편 운동장을 한 바퀴 걸었다. 무슨 말을 나눴는지는 아무도 듣지 못했다."""
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
open(R + 'localisation/korean/TFRKPHN_hmp_ljh_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
 'l_korean:\n # [안내] 이정현 이야기 (더미): 계룡의 노인. tools/hmp/ljh.py 가 만든다.\n'
 ' tfrkphn.7457.t:0 "계룡의 노인"\n'
 f' tfrkphn.7457.d:0 "{esc(D)}"\n'
 ' tfrkphn.7457.a:0 "서류는 노인에게 맡긴다."\n'
 ' tfrkphn.7457.c:0 \"순천의 의사에게 맡긴다.\"\n'
 ' TFRKPHN_ljh_iyh_tt:0 \"§Y인요한§!이 국무총리가 됩니다. 홍문표는 충청에 남아 이정현을 돕습니다.\"\n'
 ' tfrkphn.7457.d:0 \"헬기 사령관에게 맡긴다.\"\n'
 ' TFRKPHN_ljh_ksy_tt:0 \"§Y강선영§!이 국무총리가 됩니다. 군이 정부 한가운데로 들어옵니다. 홍문표는 충청에 남아 이정현을 돕습니다.\"\n'
 ' tfrkphn.7457.e:0 \"민주당의 4성 장군에게 맡긴다.\"\n'
 ' TFRKPHN_ljh_kbj_tt:0 \"§Y김병주§!가 국무총리가 됩니다. 민주당 출신이 정부에 들어와 진영을 넘은 내각이 됩니다. 홍문표는 충청에 남아 이정현을 돕습니다.\"\n'
 ' tfrkphn.7457.f:0 \"세 번 떨어진 부산 사람에게 맡긴다.\"\n'
 ' TFRKPHN_ljh_jjs_tt:0 \"§Y전재수§!가 국무총리가 됩니다. 부산에서 세 번 떨어지고 네 번째에 당선된 민주당 의원입니다. 호남의 보수와 영남의 민주당이 한 정부에 앉습니다. 홍문표는 충청에 남아 이정현을 돕습니다.\"\n'
 ' tfrkphn.7457.g:0 \"부산시장에게 맡긴다.\"\n'
 ' TFRKPHN_ljh_phj_tt:0 \"§Y박형준§!이 국무총리가 됩니다. 국회 밖에서 시청을 지키던 사람이라 숙청과 폭발을 피했습니다. 홍문표는 충청에 남아 이정현을 돕습니다.\"\n'
 ' TFRKPHN_ljh_hmp_tt:0 "§Y홍문표§!가 국무총리가 됩니다. 대통령 자리는 맡지 않습니다."\n')
# 총리 카드 그림: tools/hmp/photos/<줄기>.png 가 있으면 그 사진, 없으면 임시 그림. 정진석 카드와 같은 액자.
from PIL import Image, ImageDraw
import numpy as np, glob as _glob
def card(stem):
    ref = np.asarray(Image.open(R + 'gfx/interface/ideas/TFRKPHN_chung_jin_suk.png').convert('RGBA')).astype(int)
    src = R + f'tools/hmp/photos/{stem}.png'
    if os.path.exists(src):
        ph = Image.open(src).convert('RGB'); W, H = ph.size; cw = int(W / 1.35); ph = ph.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H))
    else:
        ph = Image.new('RGB', (60, 80), (70, 74, 84)); d = ImageDraw.Draw(ph); d.ellipse((18, 14, 42, 40), fill=(130, 136, 146)); d.rounded_rectangle((8, 44, 52, 100), 12, fill=(130, 136, 146))
    ring = np.zeros(ref.shape[:2], bool); ring[:5] = ring[-5:] = True; ring[:, :5] = ring[:, -5:] = True
    same = []
    for f in _glob.glob(R + 'gfx/interface/ideas/TFRKPHN_*.png'):
        if any(k in f for k in ('in_yo_han', 'hong_moon', 'kang_sun_young')): continue
        x = np.asarray(Image.open(f).convert('RGBA')).astype(int)
        if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 1: same.append(x)
    m = np.stack(same)[..., :3].std(0).mean(-1) > 8
    rows = [y for y in range(m.shape[0]) if m[y].sum() > 20]; y0, y1 = rows[0], rows[-1] + 1
    xs0 = min(np.where(m[y])[0].min() for y in rows); xs1 = max(np.where(m[y])[0].max() for y in rows) + 1
    w, h = xs1 - xs0, y1 - y0; W, H = ph.size
    if W / H > w / h: nw = int(H * w / h); ph = ph.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: ph = ph.crop((0, 0, W, int(W * h / w)))
    inner = np.asarray(ph.resize((w, h), Image.LANCZOS).convert('RGBA')).astype(int); out = ref.copy()
    for y in rows:
        xx = np.where(m[y])[0]; a0, a1 = xx.min(), xx.max() + 1; out[y, a0:a1] = inner[y - y0, a0 - xs0:a1 - xs0]
    names = {'iyh': 'in_yo_han', 'ksy': 'kang_sun_young', 'kbj': 'kim_byung_joo', 'jjs': 'jeon_jae_soo', 'phj': 'park_heong_joon'}
    Image.fromarray(out.astype('uint8'), 'RGBA').save(R + f'gfx/interface/ideas/TFRKPHN_{names[stem]}.png')
    return 'photo' if os.path.exists(src) else 'placeholder'
st = {k: card(k) for k in ('iyh', 'ksy', 'kbj', 'jjs', 'phj')}
open(R + 'interface/TFRKPHN_iyh.gfx', 'w', encoding='utf-8', newline='\n').write('spriteTypes = {\n\tspriteType = { name = "GFX_idea_TFRKPHN_in_yo_han" texturefile = "gfx/interface/ideas/TFRKPHN_in_yo_han.png" }\n\tspriteType = { name = "GFX_idea_TFRKPHN_kang_sun_young" texturefile = "gfx/interface/ideas/TFRKPHN_kang_sun_young.png" }\n\tspriteType = { name = "GFX_idea_TFRKPHN_kim_byung_joo" texturefile = "gfx/interface/ideas/TFRKPHN_kim_byung_joo.png" }\n\tspriteType = { name = "GFX_idea_TFRKPHN_jeon_jae_soo" texturefile = "gfx/interface/ideas/TFRKPHN_jeon_jae_soo.png" }\n\tspriteType = { name = "GFX_idea_TFRKPHN_park_heong_joon" texturefile = "gfx/interface/ideas/TFRKPHN_park_heong_joon.png" }\n}\n')
open(R + 'common/ideas/TFRKPHN_iyh_ideas.txt', 'w', encoding='utf-8', newline='\n').write("""# [안내] 인요한 국무총리 (이정현 이야기). tools/hmp/ljh.py 가 만든다.
ideas = {
	head_minister = {
		TFRKPHN_jeon_jae_soo_HM = {
			picture = TFRKPHN_jeon_jae_soo
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_idea = TFRKPHN_jeon_jae_soo_HM }
			traits = {
				KOR_faction_DPK
				TFRKPHN_trait_jjs_fourth
			}
		}
		TFRKPHN_park_heong_joon_HM = {
			picture = TFRKPHN_park_heong_joon
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_idea = TFRKPHN_park_heong_joon_HM }
			traits = {
				KOR_faction_PPP
				TFRKPHN_trait_phj_mayor
			}
		}
		TFRKPHN_kim_byung_joo_HM = {
			picture = TFRKPHN_kim_byung_joo
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_idea = TFRKPHN_kim_byung_joo_HM }
			traits = {
				KOR_faction_DPK
				TFRKPHN_trait_kbj_cfc
			}
		}
		TFRKPHN_kang_sun_young_HM = {
			picture = TFRKPHN_kang_sun_young
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_idea = TFRKPHN_kang_sun_young_HM }
			traits = {
				KOR_faction_none
				TFRKPHN_trait_ksy_heli
			}
		}
		TFRKPHN_in_yo_han_HM = {
			picture = TFRKPHN_in_yo_han
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_idea = TFRKPHN_in_yo_han_HM }
			traits = {
				KOR_faction_none
				TFRKPHN_trait_iyh_doctor
			}
		}
	}
}
""")
open(R + 'common/country_leader/TFRKPHN_iyh_traits.txt', 'w', encoding='utf-8', newline='\n').write("""# [안내] 인요한 특성. tools/hmp/ljh.py 가 만든다.
leader_traits = {
	TFRKPHN_trait_jjs_fourth = {
		random = no
		political_power_factor = 0.05
		stability_factor = 0.02
	}
	TFRKPHN_trait_phj_mayor = {
		random = no
		production_speed_buildings_factor = 0.05
		political_power_factor = 0.03
	}
	TFRKPHN_trait_kbj_cfc = {
		random = no
		army_defence_factor = 0.04
		stability_factor = 0.03
	}
	TFRKPHN_trait_ksy_heli = {
		random = no
		army_org_factor = 0.03
		stability_factor = 0.02
		war_support_factor = 0.03
	}
	TFRKPHN_trait_iyh_doctor = {
		random = no
		stability_factor = 0.03
		opinion_gain_monthly_factor = 0.10
		war_support_factor = 0.02
	}
}
""")
BIO = ('출생: 1959년 대한민국 전라북도 전주\\n\\n이력: 대한민국의 국무총리\\n'
 '인요한은 19세기 말 한국에 온 미국 선교사 집안의 4대손입니다. 전라남도 순천에서 자랐고, 1980년 5월 광주에서 외신 기자들의 통역을 맡았습니다. '
 '연세대학교 의과대학을 나와 세브란스병원 국제진료센터 소장으로 일했고, 한국형 구급차를 보급하는 데 앞장섰습니다. 1990년대부터 여러 차례 북한을 찾아 결핵 환자 치료를 도왔습니다. '
 '2012년 특별귀화 제1호로 한국 국적을 얻었습니다.\\n\\n'
 '국회 폭발 뒤 그는 계룡에서 부상자들을 돌보고 있었습니다. 그가 자란 순천은 이정현이 보수 정당 깃발로 처음 당선된 곳이기도 합니다.')
BIO_K = ('출생: 1966년 대한민국 전라남도 여수\\n\\n이력: 대한민국의 국무총리\\n'
 '강선영은 1990년 육군 소위로 임관했습니다. 1993년 육군항공학교 헬기 조종 과정을 수석으로 마쳤고, 특수전 부대에서 여군으로는 처음인 기록을 여럿 남겼습니다. '
 '항공단장과 육군항공학교장을 거쳐 2019년 11월 소장으로 진급하면서 한국군 최초의 여성 2성 장군이 되었고, 최초의 여성 육군항공작전사령관을 지냈습니다. 2021년 군복을 벗었습니다.\\n\\n'
 '국회가 무너진 뒤 그는 다시 군복을 입고 계룡에서 헬기로 부상자와 피란민을 실어 날랐습니다. 살아남은 사람들 가운데 하늘길을 아는 사람은 많지 않았습니다.')
BIO_B = ('출생: 1962년 대한민국 경상북도 예천\\n\\n이력: 대한민국의 국무총리\\n'
 '김병주는 육군사관학교 40기로 임관했습니다. 기계화보병사단장과 제3군단장을 거쳐 2017년 대장으로 진급해 한미연합사령부 부사령관을 지냈고, 2019년 4월 전역했습니다. '
 '2020년 1월 더불어민주당에 들어가 그해 총선에서 비례대표 국회의원이 되었습니다.\\n\\n'
 '극좌 정권의 숙청은 민주당의 온건파도 비켜 가지 않았습니다. 국회가 무너지던 날 그는 지방 부대 시찰로 여의도를 비우고 있었고, 살아남은 민주당 의원 가운데 군을 아는 사람은 그 하나뿐이었습니다.')
BIO_J = ('출생: 1971년 대한민국\\n\\n이력: 대한민국의 국무총리\\n'
 '전재수는 부산 구포에서 자랐습니다. 노무현 대통령 당선 뒤 인수위원회 행정관으로 일했고, 참여정부 청와대에서 경제비서실 행정관과 제2부속실장을 지냈습니다. '
 '2006년 부산 북구청장 선거, 제18대와 제19대 총선에서 민주당 후보로 나섰다가 모두 떨어졌습니다. 2016년 네 번째 도전 끝에 부산 북구강서갑에서 당선되었고, 2020년 다시 당선되었습니다.\\n\\n'
 '영남에서 민주당으로 버틴 그와 호남에서 보수로 버틴 이정현은 서로 반대편에서 같은 일을 해 온 사람들입니다.')
BIO_P = ('출생: 1960년 대한민국 부산광역시 동구\\n\\n이력: 대한민국의 국무총리\\n'
 '박형준은 고려대학교에서 사회학 박사 학위를 받고 중앙일보 기자와 동아대학교 교수로 일했습니다. 2004년 제17대 총선에서 부산 수영구 국회의원에 당선되었고, '
 '이명박 정부에서 청와대 정무수석비서관을 지냈습니다. 2014년부터 2016년까지 국회사무총장을 맡았고, 2021년 4월 보궐선거에서 부산시장에 당선되었습니다.\\n\\n'
 '국회가 무너지던 날 그는 부산시청에 있었습니다. 국회 밖에서 행정을 쥐고 있던 몇 안 되는 사람 가운데 하나입니다.')
open(R + 'localisation/korean/TFRKPHN_iyh_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
 'l_korean:\n # [안내] 인요한 (이정현 이야기). tools/hmp/ljh.py 가 만든다.\n'
 f' TFRKPHN_in_yo_han_HM:0 "인요한"\n TFRKPHN_in_yo_han_HM_desc:0 "{BIO}"\n TFRKPHN_trait_iyh_doctor:0 "순천의 의사"\n'
 f' TFRKPHN_kang_sun_young_HM:0 "강선영"\n TFRKPHN_kang_sun_young_HM_desc:0 "{BIO_K}"\n TFRKPHN_trait_ksy_heli:0 "헬기 사령관"\n'
 f' TFRKPHN_kim_byung_joo_HM:0 "김병주"\n TFRKPHN_kim_byung_joo_HM_desc:0 "{BIO_B}"\n TFRKPHN_trait_kbj_cfc:0 "연합사의 대장"\n'
 f' TFRKPHN_jeon_jae_soo_HM:0 "전재수"\n TFRKPHN_jeon_jae_soo_HM_desc:0 "{BIO_J}"\n TFRKPHN_trait_jjs_fourth:0 "네 번째 도전"\n'
 f' TFRKPHN_park_heong_joon_HM:0 "박형준"\n TFRKPHN_park_heong_joon_HM_desc:0 "{BIO_P}"\n TFRKPHN_trait_phj_mayor:0 "시청을 지킨 사람"\n')
print('ok', len(D.replace('\n', '')), st)
# 미루기 선택지와 반기문은 ljh_wait.py 가 붙인다 (이 파일이 사건 파일을 새로 쓰므로 이어서 돌린다)
import subprocess as _sp, sys as _sy
_sp.run([_sy.executable, R + 'tools/hmp/ljh_wait.py'], check=True)
