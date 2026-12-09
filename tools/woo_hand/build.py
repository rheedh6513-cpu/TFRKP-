# -*- coding: utf-8 -*-
# [안내] 우원식 엔딩은 둘 그대로, 넘겨주는 것을 선명하게 (사용자 2026-12-09 23시 36분 "그래").
#  1) 우원식 마지막 중점(woo_20)에서 결말 사건 직전에 무엇을 넘기는지 깃발로 남긴다 (TFRKPHN_woo_hand_set):
#     진실 위원회(woo_05) -> TFRKPHN_woo_h_truth / 망각의 협약(woo_06) -> TFRKPHN_woo_h_forget
#     여의도 협약(woo_18) -> TFRKPHN_woo_h_pact / 일곱 조문 모두 확정(TFRKPHN_wc_all) -> TFRKPHN_woo_h_const
#  2) 결말 7051, 7052 글 끝에 넘긴 것에 따라 바뀌는 두 문단 [TFRKPHN_woo_hand_a] [TFRKPHN_woo_hand_b] (합니다체).
#     본문은 한 글자도 고치지 않고 18z 덮어쓰기 파일에서 끝에 붙이기만 한다.
#  3) 삼김 정부가 들어서고 30일 뒤 7737 「인계 문서」: 진실, 망각, 둘 다 아님 세 판. 재건 기둥과 김부겸 개혁 저항이 움직인다.
#     진실: 법원 +8, 군의 중립 +6, 개혁 저항 -10, 안정도 -2% / 망각: 군의 중립 -6, 개혁 저항 +10, 안정도 +3% / 아님: 정치력 +50
#     여의도 협약을 넘겼으면 국회 +5, 일곱 조문을 다 넘겼으면 국회 +5 더.
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 우원식이 넘겨주는 것. tools/woo_hand/build.py 가 만든다.\n'

SET = HDR + '''TFRKPHN_woo_hand_set = {
	if = { limit = { has_completed_focus = TFRKPHN_woo_05 } set_country_flag = TFRKPHN_woo_h_truth }
	if = { limit = { has_completed_focus = TFRKPHN_woo_06 } set_country_flag = TFRKPHN_woo_h_forget }
	if = { limit = { has_completed_focus = TFRKPHN_woo_18 } set_country_flag = TFRKPHN_woo_h_pact }
	if = { limit = { has_country_flag = TFRKPHN_wc_all } set_country_flag = TFRKPHN_woo_h_const }
}
'''
SLOC = HDR + '''defined_text = {
	name = TFRKPHN_woo_hand_a
	text = { trigger = { has_country_flag = TFRKPHN_woo_h_truth } localization_key = TFRKPHN_woo_hand_truth }
	text = { trigger = { has_country_flag = TFRKPHN_woo_h_forget } localization_key = TFRKPHN_woo_hand_forget }
	text = { localization_key = TFRKPHN_woo_hand_none }
}
defined_text = {
	name = TFRKPHN_woo_hand_b
	text = { trigger = { has_country_flag = TFRKPHN_woo_h_pact has_country_flag = TFRKPHN_woo_h_const } localization_key = TFRKPHN_woo_hand_all }
	text = { trigger = { has_country_flag = TFRKPHN_woo_h_pact } localization_key = TFRKPHN_woo_hand_pact }
	text = { localization_key = TFRKPHN_woo_hand_open }
}
'''
HAND = {
 'TFRKPHN_woo_hand_truth': '진실 위원회의 청문회 기록 열두 권은 국가기록원으로 넘어갔습니다. 다음 정부는 여의도의 사흘에 누가 무엇을 했는지 이름부터 알고 시작할 것입니다. 그 이름들 가운데 몇은 아직 군복을 입고 있었습니다.',
 'TFRKPHN_woo_hand_forget': '망각의 협약은 그대로 남았습니다. 관련자들은 사면을 받았고 여야는 지난 일을 다시 꺼내지 않기로 했습니다. 다음 정부가 그 일을 다시 묻고 싶다면 먼저 이 협약을 넘어야 할 것입니다.',
 'TFRKPHN_woo_hand_none': '여의도의 사흘을 어떻게 기록할지는 끝내 정하지 못했습니다. 그 일은 다음 정부의 책상으로 넘어갔습니다.',
 'TFRKPHN_woo_hand_all': '모든 정당 대표가 서명한 여의도 협약과 일곱 조문이 모두 확정된 헌법은 다음 정부가 고쳐 쓸 필요 없이 물려받을 수 있었습니다.',
 'TFRKPHN_woo_hand_pact': '여의도 협약에는 우리공화당 대표까지 서명했지만, 헌법의 조문 몇은 확정되지 못한 채 다음 국회로 넘어갔습니다.',
 'TFRKPHN_woo_hand_open': '여의도 협약도 헌법도 마무리되지 못했습니다. 다음 정부는 같은 협상을 처음부터 다시 해야 했습니다.',
}

def rb(n, k): return f'if = {{ limit = {{ has_variable = TFRKPHN_rb_{n} }} add_to_variable = {{ TFRKPHN_rb_{n} = {k} }} clamp_variable = {{ var = TFRKPHN_rb_{n} min = 0 max = 100 }} }}'
def kbg(k): return f'if = {{ limit = {{ has_variable = TFRKPHN_kbg_resist }} add_to_variable = {{ TFRKPHN_kbg_resist = {k} }} clamp_variable = {{ var = TFRKPHN_kbg_resist min = 0 max = 100 }} }}'
COMMON = f'if = {{ limit = {{ has_country_flag = TFRKPHN_woo_h_pact }} {rb(1, 5)} }} if = {{ limit = {{ has_country_flag = TFRKPHN_woo_h_const }} {rb(1, 5)} }} if = {{ limit = {{ has_variable = TFRKPHN_rb_1 }} TFRKPHN_rb_refresh = yes TFRKPHN_rb_check = yes }}'
D = {
 'truth': ('취임 첫 주, 새 대통령의 책상 서랍에서 두꺼운 서류철 하나가 나왔다. 표지에는 우원식의 글씨로 인계 문서라고 적혀 있었다. 첫 장은 진실 위원회의 청문회 기록 목록이었다. 여의도의 사흘 동안 누가 전화를 걸었고, 누가 명령서에 서명했고, 누가 부대를 움직이지 않았는지가 날짜와 시각까지 적혀 있었다.\n\n'
   '기록은 이미 모두 공개된 것이었다. 그래서 그 이름들 가운데 몇이 아직 군복을 입고 있다는 것도 모두가 알았다. 국방부 장관이 다음 진급 심사 명단을 들고 왔다. 명단에서 세 사람의 이름 옆에 연필로 물음표가 그려져 있었다.\n\n'
   '서류철 맨 뒤에는 짧은 메모가 한 장 끼워져 있었다. 기록은 남겼으니 판단은 다음 정부의 몫이라는 내용이었다. 메모 아래에는 날짜만 있고 서명은 없었다.\n\n'
   '대통령은 그날 오후 진급 심사를 한 주 미뤘다. 청문회 기록을 처음부터 다시 읽겠다고 했다. 비서실장은 그 기록이 열두 권이라고 말했다.',
   '열두 권을 읽는다.', f'add_stability = -0.02', f'{rb(2, 8)} {rb(4, 6)} {kbg(-10)}',
   '재건 기둥 법원 §G+8§!, 군의 중립 §G+6§!\\n김부겸 정부라면 개혁 저항 §G-10§!'),
 'forget': ('취임 첫 주, 새 대통령의 책상 서랍에서 얇은 서류철 하나가 나왔다. 표지에는 우원식의 글씨로 인계 문서라고 적혀 있었다. 첫 장은 망각의 협약 전문이었다. 여의도의 사흘에 관여한 사람들은 사면을 받고, 여야는 그 일을 다시 꺼내지 않는다는 세 문단짜리 문서였다. 아래에는 모든 정당 대표의 서명이 나란히 있었다.\n\n'
   '협약 덕분에 거리는 조용했다. 기록을 공개하라는 집회는 몇 달 만에 사라졌고, 군은 정치 이야기를 입에 올리지 않았다. 대신 그 사흘 동안 명령서에 서명한 장군 몇이 여전히 같은 자리에 앉아 있었다.\n\n'
   '서류철 맨 뒤에는 짧은 메모가 한 장 끼워져 있었다. 이 협약은 나라를 지키려고 맺은 것이지 그 사람들을 지키려고 맺은 것이 아니라는 내용이었다. 메모 아래에는 날짜만 있고 서명은 없었다.\n\n'
   '대통령은 협약 전문을 두 번 읽었다. 그것을 깨면 거리가 다시 시끄러워질 것이고, 지키면 그 장군들은 그 자리에 계속 앉아 있을 것이었다.',
   '협약을 서랍에 다시 넣는다.', 'add_stability = 0.03', f'{rb(4, -6)} {kbg(10)}',
   '재건 기둥 군의 중립 §R-6§!\\n김부겸 정부라면 개혁 저항 §R+10§!'),
 'none': ('취임 첫 주, 새 대통령의 책상 서랍에서 서류철 하나가 나왔다. 표지에는 우원식의 글씨로 인계 문서라고 적혀 있었다. 그런데 여의도의 사흘을 다룬 장은 비어 있었다. 진실 위원회를 열지도, 망각의 협약을 맺지도 못한 채 임기가 끝났기 때문이었다.\n\n'
   '그 빈 장 때문에 새 정부의 첫 달은 같은 질문으로 채워졌다. 기록을 공개할 것인가, 덮을 것인가. 야당은 공개를 요구했고 군 출신 의원들은 덮자고 했다. 국무회의는 그 이야기 때문에 세 번이나 연장됐다.\n\n'
   '서류철 맨 뒤에는 짧은 메모가 한 장 끼워져 있었다. 정하지 못한 것을 남겨 미안하다는 내용이었다. 메모 아래에는 날짜만 있고 서명은 없었다.\n\n'
   '대통령은 빈 장을 한참 넘겨 보다가 볼펜을 꺼내 그 장 맨 위에 날짜 하나를 적었다. 무엇을 적을지는 아직 몰랐다. 다만 그 장을 다음 정부에 다시 비워서 넘기지는 않겠다고 비서실장에게 말했다. 그 결정은 이제 자기 몫이었다.',
   '빈 장을 채우기로 한다.', 'add_political_power = 50', '', ''),
}

def build():
    wr('common/scripted_effects/TFRKPHN_woo_hand_scripted_effects.txt', SET)
    wr('common/scripted_localisation/TFRKPHN_woo_hand_scripted_loc.txt', SLOC)
    L = ['l_korean:', ' # [안내] tools/woo_hand/build.py 가 만든다. Claude가 쓴 글.']
    L += [f' {k}:0 "{esc(v)}"' for k, v in HAND.items()]
    trig = {'truth': 'has_country_flag = TFRKPHN_woo_h_truth', 'forget': 'has_country_flag = TFRKPHN_woo_h_forget',
            'none': 'NOT = { has_country_flag = TFRKPHN_woo_h_truth } NOT = { has_country_flag = TFRKPHN_woo_h_forget }'}
    ev = HDR + 'add_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7737\n\ttitle = tfrkphn.7737.t\n'
    for k in D: ev += f'\tdesc = {{ trigger = {{ {trig[k]} }} text = tfrkphn.7737.d_{k} }}\n'
    ev += '\tpicture = GFX_TFRKPHN_ph_7051\n\tis_triggered_only = yes\n'
    for k, (d, opt, eff, hid, tt) in D.items():
        assert len(d) >= 450, (k, len(d))
        ev += (f'\toption = {{\n\t\tname = tfrkphn.7737.{k}\n\t\ttrigger = {{ {trig[k]} }}\n\t\t{eff}\n'
               + (f'\t\tcustom_effect_tooltip = tfrkphn.7737.{k}_tt\n' if tt else '')
               + '\t\tcustom_effect_tooltip = TFRKPHN_woo_hand_rb_tt\n'
               + f'\t\thidden_effect = {{ {hid} {COMMON} }}\n\t}}\n')
        L += [f' tfrkphn.7737.d_{k}:0 "{esc(d)}"', f' tfrkphn.7737.{k}:0 "{esc(opt)}"']
        if tt: L.append(f' tfrkphn.7737.{k}_tt:0 "{tt}"')
    ev += '}\n'
    L += [' tfrkphn.7737.t:0 "인계 문서"',
          ' TFRKPHN_woo_hand_rb_tt:0 "여의도 협약을 넘겨받았으면 재건 기둥 국회 §G+5§!, 일곱 조문까지 넘겨받았으면 §G+5§! 더"']
    wr('events/TFRKPHN_woo_hand_events.txt', ev)
    wr('localisation/korean/TFRKPHN_woo_hand_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('common/on_actions/TFRKPHN_woo_hand_on_actions.txt', HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_woo_ended NOT = { has_country_flag = TFRKPHN_woo_hand_sent } OR = { has_focus_tree = TFRKPHN_kbg_tree has_focus_tree = TFRKPHN_kdy_tree has_focus_tree = TFRKPHN_kms_tree } }
				set_country_flag = TFRKPHN_woo_hand_sent
				country_event = { id = tfrkphn.7737 days = 30 }
			}
		}
	}
}
''')
    # 결말 두 편 끝에 문단 둘 (본문은 그대로)
    loc = {}
    for f in sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml')):
        if '.bak' in f or f.endswith('TFRKP_HN_l_korean.yml') or 'woo_hand' in f: continue
        for m in re.finditer(r'^ (tfrkphn\.705[12]\.d):\d? "(.*)"\s*$', open(f, encoding='utf-8-sig', errors='ignore').read(), re.M): loc[m.group(1)] = m.group(2)
    O = ['l_korean:', ' # [안내] tools/woo_hand/build.py 가 만든다. 결말 본문은 그대로 두고 끝에 넘겨준 것 문단 둘만 붙인다.']
    for k in ('tfrkphn.7051.d', 'tfrkphn.7052.d'):
        O.append(f' {k}:0 "{loc[k]}\\n\\n[TFRKPHN_woo_hand_a] [TFRKPHN_woo_hand_b]"')
    wr('localisation/korean/replace/zzzzzzzzzzzzzzzzzz_TFRKPHN_woo_hand_l_korean.yml', '\n'.join(O) + '\n', bom=True)

def patch():
    p = 'common/national_focus/TFRKPHN_woo_focus.txt'; s = rd(p)
    a = 'hidden_effect = { if = { limit = { TFRKPHN_woo_good = yes } country_event = tfrkphn.7051 }'
    if 'TFRKPHN_woo_hand_set' not in s:
        assert s.count(a) == 1
        s = s.replace(a, 'hidden_effect = { TFRKPHN_woo_hand_set = yes if = { limit = { TFRKPHN_woo_good = yes } country_event = tfrkphn.7051 }')
        wr(p, s)

if __name__ == '__main__':
    build(); patch(); print('ok')
