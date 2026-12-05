# 이낙연 루트 「청와대와 총리공관」 (사용자 2026-12-05 21시 6분 "홍준표쪽에있는 총리와의 갈등 디시전을 여기로 옮기자", "이낙연루트 초대총리는 정청래로").
# 홍준표 루트의 관계 장치(TFRKPHN_pq_*, tools/tnoh)를 그대로 쓴다. 두 루트는 함께 일어나지 않으므로 변수와 결정을 같이 쓴다.
# 홍준표 쪽은 장치가 열리지 않게 막고(이인제 총리 조건 -> always = no), 이낙연이 대통령이 되면 정청래 총리와 함께 연다.
# 사진: 사용자가 준 정청래와 이낙연 사진 (21시 8분), tools/nak_pm/src_jcr_lny.jpg.
# 기준: 실존 인물에게 지어낸 죄 없음, 지어낸 말은 따옴표 없이.
import os, re, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
def W(p, s, enc='utf-8', nl='\n'): open(R + p, 'w', encoding=enc, newline='').write(s.replace('\n', nl))

# 1. 홍준표 쪽: 장치를 열지 않는다, 끄는 조건과 사표 사건은 이낙연 쪽으로
def patch(p, a, b):
    s = open(R + p, encoding='utf-8', newline='').read()
    if a in s: s = s.replace(a, b); open(R + p, 'w', encoding='utf-8', newline='').write(s)
    # 이미 바뀌었으면 건너뛴다 (여러 번 돌려도 같다)
OPEN_OFF = 'always = no }\t# 이낙연 루트로 옮김 (tools/nak_pm)'
for p in ('tools/tnoh/build.py', 'common/scripted_effects/TFRKPHN_tnoh_scripted_effects.txt'):
    patch(p, 'if = { limit = { NOT = { has_country_flag = TFRKPHN_pq_on } has_idea = TFRKPHN_lee_in_je_HM }', 'if = { limit = { ' + OPEN_OFF)
    patch(p, 'if = { limit = { NOT = { has_idea = TFRKPHN_lee_in_je_HM } }', 'if = { limit = { NOT = { has_idea = TFRKPHN_jeong_chung_rae_HM } }')
    patch(p, 'if = { limit = { NOT = { has_idea = TFRKPHN_jeong_chung_rae_HM } }', 'if = { limit = { NOT = { OR = { has_idea = TFRKPHN_jeong_chung_rae_HM has_idea = TFRKPHN_kim_kyung_soo_HM } } }')
for p in ('tools/tnoh/whole.py', 'common/scripted_effects/TFRKPHN_tnow_scripted_effects.txt'):
    patch(p, 'if = { limit = { NOT = { has_country_flag = TFRKPHN_pq_on } NOT = { has_country_flag = TFRKPHN_pq_lee_out } has_idea = TFRKPHN_lee_in_je_HM }', 'if = { limit = { ' + OPEN_OFF)
for p in ('tools/tnoh/build.py', 'common/decisions/TFRKPHN_tnoh_decisions.txt'):
    patch(p, 'country_event = { id = tfrkphn.7381 } }', 'country_event = { id = tfrkphn.7512 } }')

# 2. 정청래 총리
HMS = 'KOR_NCfU_hog_HM KOR_ahn_cheol_soo_HM KOR_baek_jong_heon_HM KOR_cheon_ha_ram_HM KOR_cho_eung_cheon_HM KOR_cho_kuk_HM KOR_choi_kang_wook_HM KOR_chu_mi_ae_HM KOR_chung_sye_kyun_HM KOR_ha_tae_kyung_HM KOR_han_dong_hoon_HM KOR_han_duck_soo_HM KOR_han_min_soo_HM KOR_hong_jun_pyo_HM KOR_hwang_un_ha_HM KOR_im_jong_seok_HM KOR_jeong_seong_ho_HM KOR_kang_deuk_gu_HM KOR_kim_bu_gyeom_HM KOR_kim_gi_hyeon_HM KOR_kim_min_seok_HM KOR_kim_moon_soo_HM KOR_kwon_young_se_HM KOR_lee_jang_woo_HM KOR_lee_jeong_mi_HM KOR_lee_jun_seok_HM KOR_lee_ki_in_HM KOR_lee_nak_yon_HM KOR_nam_yeong_shin_HM KOR_park_chan_dae_HM KOR_song_myung_sook_HM KOR_yeo_young_guk_HM KOR_yoon_eui_cheol_HM KOR_yoon_ho_jung_HM'.split()
W('common/ideas/TFRKPHN_nak_pm_ideas.txt', '''# [안내] 이낙연 정부 초대 총리 정청래. tools/nak_pm/build.py 가 만든다. 그림은 본편 초상화로 만든 것.
ideas = {
	head_minister = {
		TFRKPHN_jeong_chung_rae_HM = {
			picture = TFRKPHN_jeong_chung_rae_HM
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_country_flag = TFRKPHN_nak_pm_set }
			traits = {
				KOR_faction_DPK
				hog_flamboyant_tough_guy
			}
		}
		TFRKPHN_kim_kyung_soo_HM = {	# 승전 뒤 두 번째 총리 (사용자 2026-12-05 21시 12분 "승전하면 다음 총리를 김경수로"), 사건 7313
			picture = TFRKPHN_kim_kyung_soo_HM
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_country_flag = TFRKPHN_nak_pm2_set }
			traits = {
				KOR_faction_DPK
				hog_effective_manager
			}
		}
	}
}
''', nl='\r\n')
W('interface/TFRKPHN_nak_pm.gfx', '''# [안내] tools/nak_pm/build.py 가 만든다.
spriteTypes = {
	spriteType = { name = "GFX_idea_TFRKPHN_jeong_chung_rae_HM" texturefile = "gfx/interface/ideas/TFRKPHN_jeong_chung_rae_HM.png" }
	spriteType = { name = "GFX_idea_TFRKPHN_kim_kyung_soo_HM" texturefile = "gfx/interface/ideas/TFRKPHN_kim_kyung_soo_HM.png" }
	spriteType = { name = "GFX_TFRKPHN_nak_pm_pair" texturefile = "gfx/event_pictures/TFRKPHN_nak_pm_pair.png" }
	spriteType = { name = "GFX_TFRKPHN_nak_pm_pair_small" texturefile = "gfx/interface/TFRKPHN_nak/TFRKPHN_nak_pm_pair_small.png" }
}
''')
src = Image.open(R + 'tools/nak_pm/src_jcr_lny.jpg').convert('RGB')
def cover(im, w, h, cy=0.4):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
cover(src, 500, 250, 0.3).save(R + 'gfx/event_pictures/TFRKPHN_nak_pm_pair.png')
subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_nak_pm_pair.png'], check=True)
cover(src, 360, 180, 0.3).save(R + 'gfx/interface/TFRKPHN_nak/TFRKPHN_nak_pm_pair_small.png')

import numpy as np, glob
if not os.path.exists(R + 'tools/nak_pm/src_kks.png'):	# 사진이 오기 전 임시 아이콘: 빈 얼굴
    ref = np.asarray(Image.open(R + 'gfx/interface/ideas/TFRKPHN_lee_in_je.png').convert('RGBA')).astype(int)
    fs = [f for f in glob.glob(R + 'gfx/interface/ideas/*.png') if Image.open(f).size == (62, 67)]
    ring = np.zeros(ref.shape[:2], bool); ring[:3] = ring[-3:] = True; ring[:, :3] = ring[:, -3:] = True
    same = [x for x in (np.asarray(Image.open(f).convert('RGBA')).astype(int) for f in fs) if np.abs(x - ref)[ring].mean() < 3]
    msk = np.stack(same)[..., :3].std(0).mean(-1) > 8
    a = ref.copy(); yy, xx = np.where(msk)
    cy, cx = (yy.min() + yy.max()) / 2, (xx.min() + xx.max()) / 2
    for y, x in zip(yy, xx):
        head = ((y - (cy - 5)) / 10) ** 2 + ((x - cx) / 8) ** 2 < 1
        body = y > cy + 8 and abs(x - cx) < (y - cy - 4) * 1.4
        a[y, x, :3] = (70, 70, 78) if head or body else (104, 84, 140)
    Image.fromarray(a.astype('uint8'), 'RGBA').save(R + 'gfx/interface/ideas/TFRKPHN_kim_kyung_soo_HM.png')

W('common/scripted_effects/TFRKPHN_nak_pm_scripted_effects.txt', '# [안내] tools/nak_pm/build.py 가 만든다.\n'
  'TFRKPHN_nak_pm_start = {\n\tset_country_flag = TFRKPHN_nak_pm_set\n'
  + ''.join(f'\tif = {{ limit = {{ has_idea = {h} }} remove_ideas = {h} }}\n' for h in HMS) +
  '\tadd_ideas = TFRKPHN_jeong_chung_rae_HM\n'
  '\tif = { limit = { NOT = { has_country_flag = TFRKPHN_pq_on } }\n\t\tset_country_flag = TFRKPHN_pq_on\n\t\tset_variable = { TFRKPHN_pq_bal = 50 }\n\t\tset_variable = { TFRKPHN_pq_rel = 60 }\n'
  '\t\tadd_dynamic_modifier = { modifier = TFRKPHN_pq_mod }\n\t\tTFRKPHN_pq_refresh = yes\n\t}\n}\n'
  '# 승전 뒤 사건 7313: 정청래 -> 김경수. 관계는 새로 60에서, 위기와 사표 깃발은 지운다\n'
  'TFRKPHN_nak_pm2_start = {\n\tset_country_flag = TFRKPHN_nak_pm2_set\n'
  + ''.join(f'\tif = {{ limit = {{ has_idea = {h} }} remove_ideas = {h} }}\n' for h in HMS + ['TFRKPHN_jeong_chung_rae_HM']) +
  '\tadd_ideas = TFRKPHN_kim_kyung_soo_HM\n\tclr_country_flag = TFRKPHN_pq_lee_out\n\tclr_country_flag = TFRKPHN_pq_ev_resign\n'
  '\tif = { limit = { NOT = { has_country_flag = TFRKPHN_pq_on } } set_country_flag = TFRKPHN_pq_on add_dynamic_modifier = { modifier = TFRKPHN_pq_mod } }\n'
  '\tset_variable = { TFRKPHN_pq_bal = 50 }\n\tset_variable = { TFRKPHN_pq_rel = 60 }\n\tTFRKPHN_pq_refresh = yes\n}\n')
# 7313 (사용자 글, 효과만 붙인다)
patch('events/TFRKPHN_nak_ev_events.txt', '\toption = { name = tfrkphn.7313.a }', '\toption = { name = tfrkphn.7313.a custom_effect_tooltip = TFRKPHN_nak_pm2_tt hidden_effect = { TFRKPHN_nak_pm2_start = yes } }\t# 김경수 총리 (tools/nak_pm)')
# 이낙연 트리가 붙으면 바로 (매일 보고 한 번). 매일 확인과 한 달 셈은 홍준표 쪽 on_actions(tnoh, tnow)가 TFRKPHN_pq_on 만 보고 이미 한다.
W('common/on_actions/TFRKPHN_nak_pm_on_actions.txt', '''# [안내] tools/nak_pm/build.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { has_focus_tree = TFRKPHN_nak_tree has_country_flag = TFRKP_HN_DPK_lee_nakyeon NOT = { has_country_flag = TFRKPHN_nak_pm_set } }
				TFRKPHN_nak_pm_start = yes
			}
		}
	}
}
''')
EV = ('총리의 사표',
  '세종 청사에서 올라온 봉투는 얇았다. 정청래 총리는 봉투 겉에 아무것도 쓰지 않았다. 국회에서 그는 할 말을 참지 않는 사람으로 통했다. 사표에도 길게 쓴 말은 없었다. 총리를 맡은 뒤로 자기 말이 청와대의 말과 엇갈릴 때마다, 그는 한 발 물러서는 법을 배우려 애썼다고 했다.\n\n'
  '지난 몇 달 동안 주례 회동은 두 번 미뤄졌고, 한 번은 비서실장이 대신 나갔다. 국무회의에서 총리가 꺼낸 안건은 대통령의 한마디에 다음 회의로 넘어갔다. 기자들은 총리실과 청와대 사이의 온도를 재기 시작했다.\n\n'
  '이낙연은 봉투를 책상 위에 반듯하게 놓았다. 그는 원고 한 줄도 허투루 넘기지 않는 사람이었다. 총리 시절, 그도 청와대와 총리공관 사이의 그 거리를 걸어 본 적이 있었다. 그는 봉투를 열지 않고 오래 바라보았다.',
  '사표를 받는다', '사표를 돌려보낸다')
EV2 = ('김경수 총리의 봉투는 손으로 쓴 것이었다. 승전 뒤에 총리를 맡으며 그는 나라의 상처를 꿰매는 일을 하겠다고 했다. 그 일은 청와대의 일정표와 자주 부딪혔다.\n\n'
  '주례 회동은 짧아졌고, 총리실이 올린 지역 균형 예산은 두 번 깎여 돌아왔다. 총리가 경남의 공단을 돌며 들은 말들은 청와대 회의실까지 올라가지 못했다.\n\n'
  '이낙연은 봉투를 책상 위에 반듯하게 놓았다. 어둠 속에 있던 사람을 다시 불러낸 것은 자신이었다. 그는 봉투를 열지 않고 오래 바라보았다.')
W('events/TFRKPHN_nak_pm_events.txt', f'''# [안내] tools/nak_pm/build.py 가 만든다. 관계가 20 아래로 떨어지고 60일 안에 되살리지 못하면.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.7512
	title = tfrkphn.7512.t
	desc = {{ text = tfrkphn.7512.d2 trigger = {{ has_idea = TFRKPHN_kim_kyung_soo_HM }} }}
	desc = {{ text = tfrkphn.7512.d trigger = {{ NOT = {{ has_idea = TFRKPHN_kim_kyung_soo_HM }} }} }}
	picture = GFX_TFRKPHN_nak_pm_pair
	is_triggered_only = yes
	option = {{
		name = tfrkphn.7512.a
		add_stability = -0.03
		custom_effect_tooltip = TFRKPHN_nak_pm_out_tt
		if = {{ limit = {{ has_idea = TFRKPHN_jeong_chung_rae_HM }} remove_ideas = TFRKPHN_jeong_chung_rae_HM }}
		if = {{ limit = {{ has_idea = TFRKPHN_kim_kyung_soo_HM }} remove_ideas = TFRKPHN_kim_kyung_soo_HM }}
		hidden_effect = {{ set_country_flag = TFRKPHN_pq_lee_out clr_country_flag = TFRKPHN_pq_on remove_dynamic_modifier = {{ modifier = TFRKPHN_pq_mod }} }}
	}}
	option = {{
		name = tfrkphn.7512.b
		add_political_power = -100
		custom_effect_tooltip = TFRKPHN_tnoh_pq_r30b10_tt
		hidden_effect = {{ clr_country_flag = TFRKPHN_pq_ev_resign add_to_variable = {{ TFRKPHN_pq_rel = 30 }} add_to_variable = {{ TFRKPHN_pq_bal = 10 }} TFRKPHN_pq_refresh = yes }}
	}}
}}
''')
L = ['l_korean:', ' # [안내] 이낙연 루트 청와대와 총리공관. tools/nak_pm/build.py 가 만든다. 설명과 사건 글은 Claude가 쓴 글.',
 ' TFRKPHN_jeong_chung_rae_HM:0 "정청래"',
 f' tfrkphn.7512.t:0 "{EV[0]}"', f' tfrkphn.7512.d:0 "{esc(EV[1])}"', f' tfrkphn.7512.a:0 "{EV[2]}"', f' tfrkphn.7512.d2:0 "{esc(EV2)}"',
 ' TFRKPHN_kim_kyung_soo_HM:0 "김경수"',
 ' TFRKPHN_nak_pm2_tt:0 "§Y김경수§!가 새 국무총리가 됩니다. 청와대와 총리공관의 관계는 §Y60§!에서 다시 시작합니다."',
 ' TFRKPHN_nak_pm_name_jcr:0 "정청래"', ' TFRKPHN_nak_pm_name_kks:0 "김경수"', f' tfrkphn.7512.b:0 "{EV[3]}"',
 ' TFRKPHN_nak_pm_out_tt:0 "§R[TFRKPHN_nak_pm_name] 총리가 물러납니다.§! 청와대와 총리공관 탭이 닫힙니다."',
 ' TFRKPHN_pq_category_desc:0 "£GFX_TFRKPHN_nak_pm_pair_small\\n\\n이낙연 대통령과 [TFRKPHN_nak_pm_name] 총리가 얼마나 손발이 맞는지 보여 줍니다.\\n\\n- 관계가 50(흰 금)보다 높으면 정치력과 안정도가 오르고, 낮으면 내립니다.\\n- §R20(빨간 금) 아래로 떨어지면 지도부의 위기가 시작되고, 60일 안에 되살리지 못하면 총리가 사표를 냅니다.§!\\n\\n관계를 올리려면 §Y주례 회동§!, 정치력이 급하면 §Y대통령이 직접 챙긴다§!를 누르십시오.\\n\\n[TFRKPHN_pq_status]  §Y[?TFRKPHN_pq_rel|0]§! / 100\\n[TFRKPHN_pq_bar]\\n\\n"',
 ' TFRKPHN_pq_crisis_desc:0 "대통령과 총리 사이가 무너졌습니다. 60일 안에 관계를 35 이상으로 되살리지 못하면 [TFRKPHN_nak_pm_name] 총리가 사표를 냅니다."',
 ' TFRKPHN_pq_crisis_fail_tt:0 "§R[TFRKPHN_nak_pm_name] 총리가 사표를 냅니다.§!"',
 ' TFRKPHN_pq_d_direct_desc:0 "총리를 거치지 않고 대통령이 장관 회의를 직접 주재합니다. 일은 빨라지지만 총리공관은 서운해합니다."',
]
W('common/scripted_localisation/TFRKPHN_nak_pm_scripted_localisation.txt', '# [안내] tools/nak_pm/build.py 가 만든다. 지금 총리 이름.\ndefined_text = {\n\tname = TFRKPHN_nak_pm_name\n\ttext = { trigger = { has_idea = TFRKPHN_kim_kyung_soo_HM } localization_key = TFRKPHN_nak_pm_name_kks }\n\ttext = { localization_key = TFRKPHN_nak_pm_name_jcr }\n}\n')
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§£' for ch in s), s
W('localisation/korean/replace/zzzzzzzzzzzzz_TFRKPHN_nak_pm_l_korean.yml', '\n'.join(L) + '\n', 'utf-8-sig')
print('ok')
