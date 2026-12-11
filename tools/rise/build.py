# -*- coding: utf-8 -*-
# [안내] 극우가 자라는 과정 사건 7편 (사용자 2026-12-11 "예시 보여주고 이벤트로만", "그래").
# 글은 out/광장의_분노_예시.md 초안을 그대로 쓴다 (tools/rise/text.md 로 복사해 둠).
# 만드는 것: events/TFRKPHN_rise_events.txt, common/on_actions/TFRKPHN_rise_on_actions.txt, localisation/korean/TFRKPHN_rise_l_korean.yml
import re
R = '/home/claude/work/'
md = open(R + 'tools/rise/text.md', encoding='utf-8').read()
secs = re.split(r'\n## ', md)[1:]
EV = []  # (key, id, title, body, opts, pic)
MAP = {'1.': (7810, 'GFX_TFRKPHN_taegukgi'), '2.': (7811, 'GFX_TFRKPHN_yeouido_rally'), '3.': (7812, 'GFX_TFRKPHN_hong_memorial'),
       '4.': (7813, 'GFX_TFRKPHN_angry_rally'), '4-1.': (7814, 'GFX_TFRKPHN_gwanghwamun_night'), '5.': (7815, 'GFX_TFRKPHN_ppp_convention'),
       '6.': (7816, 'GFX_TFRKPHN_gwanghwamun_rally')}
for sec in secs:
    head, rest = sec.split('\n', 1)
    num, title = head.split(' ', 1)
    if num not in MAP: continue
    rest = rest.split('\n---')[0]
    lines = [l for l in rest.strip().split('\n') if not l.startswith('**뜨는 때**')]
    opt_line = [l for l in lines if l.startswith('**선택지**')][0]
    body = '\n'.join(l for l in lines if not l.startswith('**선택지**')).strip()
    opts = re.findall(r'"([^"]+)"', opt_line)
    EV.append((MAP[num][0], title.strip(), body, opts, MAP[num][1]))
def esc(t): return t.replace('"', '\\"').replace('「', '\\"').replace('」', '\\"').replace('\n', '\\n')
loc = ['l_korean:', ' # [안내] tools/rise/build.py 가 만든다.']
for i, t, b, o, p in EV:
    b = re.sub(r'\n{3,}', '\n\n', b)
    loc.append(' tfrkphn.%d.t:0 "%s"' % (i, t)); loc.append(' tfrkphn.%d.d:0 "%s"' % (i, esc(b)))
    for k, x in zip('ab', o): loc.append(' tfrkphn.%d.%s:0 "%s"' % (i, k, x))
open(R + 'localisation/korean/TFRKPHN_rise_l_korean.yml', 'w', encoding='utf-8-sig').write('\n'.join(loc) + '\n')
EFF = {7810: ('add_stability = 0.01', 'add_political_power = 15'),
       7811: ('add_political_power = -10 add_stability = 0.01', 'add_war_support = 0.02'),
       7812: ('add_stability = 0.02 add_political_power = -15', 'add_war_support = 0.03 add_stability = -0.01'),
       7813: ('add_political_power = -20 add_stability = 0.01', 'add_stability = 0.02 add_political_power = -30'),
       7814: ('add_war_support = 0.02', 'add_political_power = 10'),
       7815: ('add_political_power = -25 add_stability = 0.01', 'add_stability = 0.02 add_war_support = 0.02'),
       7816: ('add_stability = 0.01', 'add_political_power = 15 add_stability = -0.01')}
ev = ['# [안내] tools/rise/build.py 가 만든다. 극우가 자라는 과정 (문재인 정부 말기 ~ 탄핵 국면).', 'add_namespace = tfrkphn', '']
for i, t, b, o, p in EV:
    imm = ''
    if i == 7813: imm = '\timmediate = { hidden_effect = { country_event = { id = tfrkphn.7814 days = 15 } country_event = { id = tfrkphn.7815 days = 45 } } }\n'
    ev.append('country_event = {\n\tid = tfrkphn.%d\n\ttitle = tfrkphn.%d.t\n\tdesc = tfrkphn.%d.d\n\tpicture = %s\n\tis_triggered_only = yes\n%s' % (i, i, i, p, imm))
    for k, eff in zip('ab', EFF[i]):
        ev.append('\toption = { name = tfrkphn.%d.%s %s }' % (i, k, eff))
    ev.append('}\n')
open(R + 'events/TFRKPHN_rise_events.txt', 'w', encoding='utf-8').write('\n'.join(ev))
oa = '''# [안내] tools/rise/build.py 가 만든다. 극우가 자라는 과정 사건을 때맞춰 부른다.
on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { NOT = { has_country_flag = TFRKPHN_rise1 } has_country_flag = TFRKPHN_uscw_begun date < 2022.5.1 NOT = { has_completed_focus = TFRKPHN_hong_b02_01 } }	# 2026-12-11: 미국 내전(korea.64 미국 내전발 금융위기) 뒤에만
				set_country_flag = TFRKPHN_rise1 country_event = { id = tfrkphn.7810 days = 14 } }
			if = { limit = { NOT = { has_country_flag = TFRKPHN_rise2 } has_completed_focus = TFRKPHN_hong_b02_01 NOT = { has_completed_focus = TFRKPHN_hong_b02_02 } }
				set_country_flag = TFRKPHN_rise2 country_event = { id = tfrkphn.7811 days = 11 } }
			if = { limit = { NOT = { has_country_flag = TFRKPHN_rise3 } has_completed_focus = TFRKPHN_hong_b02_02 NOT = { has_global_flag = PRC_taiwan_war_won } }
				set_country_flag = TFRKPHN_rise3 country_event = { id = tfrkphn.7812 days = 60 } }
			if = { limit = { NOT = { has_country_flag = TFRKPHN_rise4 } has_completed_focus = TFRKPHN_hong_b02_02 has_global_flag = PRC_taiwan_war_won }
				set_country_flag = TFRKPHN_rise4 country_event = { id = tfrkphn.7813 days = 10 } }
			if = { limit = { NOT = { has_country_flag = TFRKPHN_rise6 } check_variable = { TFRKPHN_imp_tick > 0.5 } }
				set_country_flag = TFRKPHN_rise6 country_event = { id = tfrkphn.7816 days = 1 } }
		}
	}
}
'''
open(R + 'common/on_actions/TFRKPHN_rise_on_actions.txt', 'w', encoding='utf-8').write(oa)
for i, t, b, o, p in EV: print(i, t, len(re.sub(r'\s', '', b)), o)
