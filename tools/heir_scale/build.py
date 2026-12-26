# -*- coding: utf-8 -*-
# [안내] 우공 후계를 결과로 (사용자 2026-12-09 20시 37분 "3번", 20시 38분 "가로 해", 20시 39분 저울 아이콘).
#  후계 저울 TFRKPHN_heir: 양수면 김진태(강경, 법과 질서), 음수면 김문수(대중, 선거와 공단). 0 이상이면 김진태.
#   광장 열기: (광장 - 50) / 5
#   2026 지선 3파전: (8 - 우공이 이긴 광역 수) x 0.75   (많이 이기면 김문수 쪽)
#   유승민, 이준석 사건: 막으면 +2, 내버려 두면 -2 (TFRKPHN_heir_adj, tools/cho_opp 에서)
#   국회 포격 뒤에는 실적 사건 s1, s2, s4 각 +1, s3, s5, s6 각 -1. j4, j5는 양쪽 경로에서 각 -1.
#   국민투표 경로: 응징(s1), 간첩망(s2) 각 +1 / 공단에 불(s3), 돌아온 공장(j4), 태극기 마을(j5) 각 -1
#   대통령의 한마디: +4 / -4 / 0 (TFRKPHN_heir_say)
#  흐름: 「총리를 바꾼다」(cho_19) -> (포격 경로 7955) -> 7950~7952 -> 7734 여당 후계 경선 -> 7일 뒤 7735 대통령의 한마디 -> 5일 뒤 7172 새해 첫 떡국(결과대로 한 선택지만 열림)
#  직접 지명은 남기지 않는다.
#  토요일 광장 탭 오른쪽 아래에 저울 아이콘(사용자가 준 그림)과 현재 저울을 보인다. 저울은 매주 다시 잰다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'scale.png')
def rd(p): return open(R + p, encoding='utf-8').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 우공 후계 저울. tools/heir_scale/build.py 가 만든다.\n'

def icon():
    from PIL import Image
    im = Image.open(SRC).convert('L')
    w, h = im.size; b = im.getbbox() if False else None
    # 검은 저울 -> 밝은 금빛, 흰 바탕 -> 투명
    out = Image.new('RGBA', im.size)
    px = im.load(); op = out.load()
    for y in range(h):
        for x in range(w):
            a = 255 - px[x, y]
            op[x, y] = (236, 206, 128, a)
    bb = out.getbbox(); out = out.crop(bb)
    side = max(out.size); sq = Image.new('RGBA', (side, side)); sq.paste(out, ((side - out.width) // 2, (side - out.height) // 2))
    os.makedirs(R + 'gfx/interface/TFRKPHN_cho_rally', exist_ok=True)
    sq.resize((40, 40), Image.LANCZOS).save(R + 'gfx/interface/TFRKPHN_cho_rally/TFRKPHN_heir_scale.png')
    bg = Image.new('RGBA', (296, 44), (0, 0, 0, 165)); bg.save(R + 'gfx/interface/TFRKPHN_cho_rally/TFRKPHN_heir_back.png')  # 사진 위에서 읽히게 어두운 띠
    wr('interface/TFRKPHN_heir_scale.gfx', 'spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_heir_scale" texturefile = "gfx/interface/TFRKPHN_cho_rally/TFRKPHN_heir_scale.png" }\n\tspriteType = { name = "GFX_TFRKPHN_heir_back" texturefile = "gfx/interface/TFRKPHN_cho_rally/TFRKPHN_heir_back.png" }\n}\n')

CALC = HDR + '''TFRKPHN_heir_calc = {
	set_variable = { TFRKPHN_heir = 0 }
	if = { limit = { has_variable = TFRKPHN_cr } set_temp_variable = { h_t = TFRKPHN_cr } subtract_from_temp_variable = { h_t = 50 } divide_temp_variable = { h_t = 5 } add_to_variable = { TFRKPHN_heir = h_t } }
	if = { limit = { has_variable = TFRKPHN_jl_wg } set_temp_variable = { h_t = 8 } subtract_from_temp_variable = { h_t = TFRKPHN_jl_wg } multiply_temp_variable = { h_t = 0.75 } add_to_variable = { TFRKPHN_heir = h_t } }
	if = {
		limit = { TFRKPHN_cho_curtain = yes }
		TFRKPHN_ct_tally = yes
		add_to_variable = { TFRKPHN_heir = TFRKPHN_ct_kjt }
		subtract_from_variable = { TFRKPHN_heir = TFRKPHN_ct_kmu }
	}
	else = {
		if = { limit = { has_completed_focus = TFRKPHN_cho_s1 } add_to_variable = { TFRKPHN_heir = 1 } }
		if = { limit = { has_completed_focus = TFRKPHN_cho_s2 } add_to_variable = { TFRKPHN_heir = 1 } }
		if = { limit = { has_completed_focus = TFRKPHN_cho_s3 } add_to_variable = { TFRKPHN_heir = -1 } }
	}
	if = { limit = { has_completed_focus = TFRKPHN_cho_j4 } add_to_variable = { TFRKPHN_heir = -1 } }
	if = { limit = { has_completed_focus = TFRKPHN_cho_j5 } add_to_variable = { TFRKPHN_heir = -1 } }
	if = { limit = { has_variable = TFRKPHN_heir_adj } add_to_variable = { TFRKPHN_heir = TFRKPHN_heir_adj } }
	if = { limit = { has_variable = TFRKPHN_heir_say } add_to_variable = { TFRKPHN_heir = TFRKPHN_heir_say } }
	round_variable = TFRKPHN_heir
	set_variable = { TFRKPHN_heir_abs = TFRKPHN_heir }
	if = { limit = { check_variable = { TFRKPHN_heir < 0 } } multiply_variable = { TFRKPHN_heir_abs = -1 } }
}
'''
SLOC = HDR + '''defined_text = {
	name = TFRKPHN_heir_side
	text = { trigger = { check_variable = { TFRKPHN_heir > -0.5 } } localization_key = TFRKPHN_heir_kjt }
	text = { localization_key = TFRKPHN_heir_kmu }
}
'''
ON = HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_e21_cho NOT = { has_country_flag = TFRKPHN_kjt_route } NOT = { has_country_flag = TFRKPHN_kmu_route } NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
				TFRKPHN_heir_calc = yes
			}
		}
	}
}
'''
EV = {
 7734: ('여당 후계 경선', 'GFX_TFRKPHN_hp_7734', '경선 일정을 승인한다.',
  '조원진이 다음 선거에 나서지 않는다는 말이 청와대 밖으로 새어 나간 다음 날, 여당이 대통령 후보 경선 일정을 발표했다. 후보 등록 첫날 두 사람이 이름을 올렸다. 내무부 장관 김진태와 전 경기도지사 김문수였다.\n\n'
  '김진태 캠프는 광화문에서 출정식을 열었다. 검사 출신 장관은 간첩망 수사와 거리의 질서를 내세웠고, 연단 앞줄에는 태극기를 든 사람들이 섰다. 김문수 캠프는 구로의 공장 식당에서 출정식을 열었다. 노동 운동가 출신의 전직 지사는 공장과 일자리를 내세웠고, 앞줄에는 작업복 차림의 사람들이 앉았다.\n\n'
  '당원 투표는 두 달 뒤였다. 여당 사무처는 대의원들의 표심을 매주 집계해 청와대에 올렸다. 광장이 뜨거울수록, 지방선거 성적이 나쁠수록 표심은 강경한 쪽으로 기울었다. 방송과 행사를 막아 온 정부의 지난 결정들도 대의원들의 기억에 남아 있었다.\n\n'
  '비서실장은 집계표 맨 아래에 한 줄을 덧붙였다. 대통령께서 한마디 하시면 열 표는 움직입니다.'),
 7735: ('대통령의 한마디', 'GFX_TFRKPHN_hp_7735', None,
  '당원 투표를 한 주 앞둔 저녁, 조원진은 관저로 두 후보를 따로 불렀다. 김진태는 서류철을 들고 왔다. 간첩망 수사 결과와 거리의 질서 통계가 한 장씩 정리돼 있었다. 김문수는 빈손으로 왔다. 그는 공단의 공장 가동률과 청년 전역병의 취업 숫자를 외워서 말했다.\n\n'
  '두 사람이 돌아간 뒤 비서실장이 편지 두 묶음을 올렸다. 광장 단체 대표들은 김진태를, 공단 지역 의원들은 김문수를 밀어 달라고 했다. 광장은 김문수가 너무 무르다고 했고, 공단은 김진태가 너무 차갑다고 했다. 여당 사무처의 마지막 집계표는 저울의 바늘이 어느 쪽으로 기울어 있는지 보여 주고 있었다.\n\n'
  '대통령이 누구의 손을 드느냐에 따라 대의원 열 표쯤은 움직일 것이었다. 다만 손을 드는 순간, 손을 받지 못한 쪽 사람들은 그 일을 오래 기억할 것이었다.\n\n'
  '조원진은 오래 창밖을 보았다. 한 해 전 그는 다음 선거에 나서지 않겠다고 말했다. 이제 남은 일은 누구에게 열쇠를 넘기느냐였다.'),
}
SAY = [('a', '김진태의 손을 든다.', 'set_variable = { TFRKPHN_heir_say = 4 }', 'if = { limit = { has_variable = TFRKPHN_cr } add_to_variable = { TFRKPHN_cr = 3 } }', '후계 저울 김진태 쪽 §Y+4§!\\n광장 열기 §Y+3§!'),
       ('b', '김문수의 손을 든다.', 'set_variable = { TFRKPHN_heir_say = -4 }', 'if = { limit = { has_variable = TFRKPHN_cr } add_to_variable = { TFRKPHN_cr = -3 } } add_stability = -0.02', '후계 저울 김문수 쪽 §Y+4§!\\n광장 열기 §Y-3§!\\n강경파가 반발합니다 (안정도 §R-2%§!)'),
       ('c', '아무 말도 하지 않는다.', 'set_variable = { TFRKPHN_heir_say = 0 }', 'add_political_power = 50', '저울은 그대로입니다.')]

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/heir_scale/build.py 가 만든다. Claude가 쓴 글.',
         ' TFRKPHN_heir_kjt:0 "김진태 쪽"', ' TFRKPHN_heir_kmu:0 "김문수 쪽"',
         ' TFRKPHN_hs_txt:0 "후계 저울 §Y[TFRKPHN_heir_side] [?TFRKPHN_heir_abs|0]§!"',
         ' TFRKPHN_hs_icon_tt:0 "§Y후계 저울§!\\n지금: §Y[TFRKPHN_heir_side] [?TFRKPHN_heir_abs|0]§! (0이면 김진태)\\n\\n광장 열기가 50보다 높을수록 §Y김진태§! 쪽\\n2026 지방선거에서 8곳보다 많이 이길수록 §Y김문수§! 쪽\\n유승민, 이준석의 방송과 행사를 막으면 §Y김진태§! 쪽, 내버려 두면 §Y김문수§! 쪽\\n[TFRKPHN_ct_explain]\\n\\n여당 경선은 이 저울대로 갈립니다."',
         ' TFRKPHN_hs_now_tt:0 "후계 저울: §Y[TFRKPHN_heir_side] [?TFRKPHN_heir_abs|0]§! (0이면 김진태)"',
         ' TFRKPHN_hs_res_kjt_tt:0 "§Y여당 경선에서 김진태가 이겼습니다.§!"',
         ' TFRKPHN_hs_res_kmu_tt:0 "§Y여당 경선에서 김문수가 이겼습니다.§!"']
    for eid, (t, pic, opt, d) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = {{ trigger = {{ TFRKPHN_cho_curtain = yes }} text = tfrkphn.{eid}.curtain }}\n\tdesc = {{ trigger = {{ TFRKPHN_cho_curtain = no }} text = tfrkphn.{eid}.d }}\n\tpicture = {pic}\n\tis_triggered_only = yes\n'
        if eid == 7734:
            ev += '\timmediate = { hidden_effect = { TFRKPHN_heir_calc = yes } }\n'
            ev += ('\toption = {\n\t\tname = tfrkphn.7734.a\n\t\tcustom_effect_tooltip = TFRKPHN_hs_now_tt\n\t\tcustom_effect_tooltip = TFRKPHN_hs_icon_tt\n'
                   '\t\thidden_effect = { country_event = { id = tfrkphn.7735 days = 7 } }\n\t}\n')
            L.append(f' tfrkphn.7734.a:0 "{esc(opt)}"')
        else:
            ev += '\timmediate = { hidden_effect = { TFRKPHN_heir_calc = yes } }\n'
            for k, nm, say, eff, tt in SAY:
                ev += (f'\toption = {{\n\t\tname = tfrkphn.7735.{k}\n\t\tcustom_effect_tooltip = tfrkphn.7735.{k}_tt\n\t\t{eff}\n'
                       f'\t\thidden_effect = {{ {say} TFRKPHN_heir_calc = yes if = {{ limit = {{ has_variable = TFRKPHN_cr }} TFRKPHN_cr_refresh = yes }} country_event = {{ id = tfrkphn.7172 days = 5 }} }}\n\t}}\n')
                L += [f' tfrkphn.7735.{k}:0 "{esc(nm)}"', f' tfrkphn.7735.{k}_tt:0 "{tt}"']
        ev += '}\n'
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
    wr('events/TFRKPHN_heir_scale_events.txt', ev)
    wr('localisation/korean/TFRKPHN_heir_scale_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('common/scripted_effects/TFRKPHN_heir_scale_scripted_effects.txt', CALC)
    wr('common/scripted_localisation/TFRKPHN_heir_scale_scripted_loc.txt', SLOC)
    wr('common/on_actions/TFRKPHN_heir_scale_on_actions.txt', ON)

def patch():
    # 1) 경선 앞의 세 사건은 events/TFRKPHN_cho_succession_events.txt에서 관리한다.
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    i = s.index('\t\tid = TFRKPHN_cho_19\n')
    j = s.index('\n\t}', i)
    focus = s[i:j]
    target = 'hidden_effect = { country_event = { id = tfrkphn.7950 days = 1 } }\t# heir_scale 동상이몽부터'
    if target not in focus:
        focus, n = re.subn(r'hidden_effect = \{ country_event = \{ id = tfrkphn\.(?:7172|7734) days = 1 \} \}(?:\t# heir_scale 경선부터)?', target, focus)
        assert n == 1, 'cho_19 후계 사건 호출 확인 필요'
        wr(p, s[:i] + focus + s[j:])
    # 2) 떡국: 저울대로 한 선택지만
    p = 'events/TFRKPHN_cho2_events.txt'; s = rd(p)
    if 'TFRKPHN_hs_res_kjt_tt' not in s:
        i = s.index('id = tfrkphn.7172\n')
        a = '\t\tname = tfrkphn.7172.a\n'; j = s.index(a, i)
        s = s[:j + len(a)] + '\t\ttrigger = { check_variable = { TFRKPHN_heir > -0.5 } }\t# heir_scale\n\t\tcustom_effect_tooltip = TFRKPHN_hs_res_kjt_tt\n' + s[j + len(a):]
        a = '\t\tname = tfrkphn.7172.b\n'; j = s.index(a, i)
        s = s[:j + len(a)] + '\t\ttrigger = { NOT = { check_variable = { TFRKPHN_heir > -0.5 } } }\t# heir_scale\n\t\tcustom_effect_tooltip = TFRKPHN_hs_res_kmu_tt\n' + s[j + len(a):]
        wr(p, s)
    # 3) 토요일 광장 탭에 저울 아이콘과 글
    p = 'interface/TFRKPHN_cho_rally.gui'; s = rd(p)
    if 'TFRKPHN_hs_back' not in s:
        s = '\n'.join(l for l in s.split('\n') if '# heir_scale' not in l)
        a = '\t\t\tbuttonType = { name = "TFRKPHN_cr_b1"'
        assert s.count(a) == 1
        add = ('\t\t\ticonType = { name = "TFRKPHN_hs_back" position = { x = 196 y = 82 } spriteType = "GFX_TFRKPHN_heir_back" alwaystransparent = yes }\t# heir_scale\n'
               '\t\t\ticonType = { name = "TFRKPHN_hs_icon" position = { x = 446 y = 84 } spriteType = "GFX_TFRKPHN_heir_scale" pdx_tooltip = "TFRKPHN_hs_icon_tt" }\t# heir_scale\n'
               '\t\t\tinstantTextBoxType = { name = "TFRKPHN_hs_txt" position = { x = 196 y = 96 } text = "TFRKPHN_hs_txt" font = "hoi_16mbs" format = right maxWidth = 244 maxHeight = 20 alwaystransparent = yes }\t# heir_scale\n')
        s = s.replace(a, add + a)
        wr(p, s)

if __name__ == '__main__':
    icon(); build(); patch(); print('ok')
