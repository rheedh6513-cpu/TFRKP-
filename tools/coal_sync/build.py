# -*- coding: utf-8 -*-
# 제3지대 연합 유지도 규칙 맞추기 (2026-12-09 사용자 "1,3").
# 심상정 루트의 국민의당과의 연합(TFRKPHN_sim_ahn)과 안철수 루트의 정의당과의 연합(TFRKPHN_ahn_net)을 같은 규칙으로 둔다.
#   시작 60, 매주 -0.25, 60 이상 안정 / 30 이상 흔들림 / 30 아래 위험,
#   처음 30 아래로 내려가면 경고 사건, 0 이 되면 연합이 깨지고 안정도 -5%.
# 안철수 루트: 경고 7585 (두 계통), 연합 계통에서 0 이 되면 7586 (통합 계통은 기존 7571).
# 심상정 루트: 탭 설명에 안정/흔들림/위험 표시를 더한다.
import os
R = '/home/claude/work/'

def wr(p, s, bom=False):
    os.makedirs(os.path.dirname(R + p), exist_ok=True)
    with open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n') as f:
        f.write(s)

HDR = '# [안내] 제3지대 연합 유지도 규칙 맞추기. tools/coal_sync/build.py 가 만든다.\n'
OPEN = 'has_focus_tree = TFRKPHN_ahn_cheol_soo_tree has_country_flag = TFRKPHN_ahn_sec_open NOT = { has_country_flag = TFRKPHN_ahn_coal_ended } NOT = { has_country_flag = TFRKPHN_ahn_jp_left }'

ON = HDR + f'''on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ {OPEN} check_variable = {{ TFRKPHN_ahn_net < 30 }} NOT = {{ has_country_flag = TFRKPHN_ahn_net_warned }} }}
				set_country_flag = TFRKPHN_ahn_net_warned
				country_event = {{ id = tfrkphn.7585 days = 1 }}
			}}
			if = {{ limit = {{ {OPEN} has_country_flag = TFRKPHN_ahn_line_coal check_variable = {{ TFRKPHN_ahn_net < 0.5 }} }}
				set_country_flag = TFRKPHN_ahn_coal_ended
				country_event = {{ id = tfrkphn.7586 days = 1 }}
			}}
		}}
	}}
}}
'''

EV = {
 7585: ('흔들리는 연합',
  '정의당 상무위원회 회의록이 오후 늦게 대통령실 정무비서관실로 들어왔다. 공개 발언 첫머리부터 연합이라는 말이 세 번 나왔다. 세 번 모두 앞에 \\"이대로의\\"가 붙어 있었다.\n\n'
  '이태규 비서실장은 회의록을 두 번 읽고 정의당과 맺은 합의문 사본을 꺼냈다. 극우만은 안 된다는 첫 줄 아래로 지켜진 항목과 미뤄진 항목이 섞여 있었다. 미뤄진 항목 옆에 연필로 날짜를 적어 나갔다. 생각보다 오래된 날짜가 많았다.\n\n'
  '저녁에 권은희 원내대표가 전화를 걸어 왔다. 정의당 의원 몇이 다음 주 의원총회에서 연합 문제를 정식 안건으로 올리자고 했다는 것이었다. 비서실장은 수첩에 다음 연합 회의 날짜를 적고 그 옆에 동그라미를 쳤다.',
  '연합 유지도가 바닥나면 §R연합이 깨집니다§!. 결정 탭 §Y국정 백신 센터§!의 §Y연합 회의§!로 붙잡을 수 있습니다.',
  '합의문을 다시 펼친다.'),
 7586: ('합의문 없는 해소',
  '정의당은 의원총회를 마치고 짧은 보도자료를 냈다. 제3지대 연합에서 물러나며, 정의당 몫으로 내각에 들어간 두 사람도 오늘 사표를 낸다는 내용이었다. 이태규 비서실장이 정의당 사무총장과 다듬던 해소 합의문은 초안으로 남았다.\n\n'
  '오후에 이정미 장관과 김종대 원장이 차례로 대통령 집무실을 찾았다. 둘 다 사표를 내밀며 같은 말을 했다. 함께 일한 시간은 후회하지 않지만 당의 결정은 따르겠다고. 대통령은 두 사람의 손을 오래 잡았다.\n\n'
  '그날 밤 국정 백신 센터의 네트워크 칸이 빨갛게 바뀌었다. 행정관은 로그 맨 위에 한 줄을 적었다. 연결이 끊어졌습니다.',
  '§R정의당이 연합을 떠났습니다.§! 정의당 몫 장관 둘(이정미, 김종대)이 물러나고 금태섭, 박지원이 돌아옵니다.\n§Y국정 백신 센터§!: 연합 유지도 §R0§!, 정치 위험도 §R+5§!\n중점 §Y악수§!는 아무 일 없이 지나갑니다.',
  '연결이 끊어졌습니다.'),
}

def events():
    out = HDR + 'add_namespace = tfrkphn\n'
    for eid, (t, d, tt, a) in EV.items():
        if eid == 7586:
            eff = ('add_stability = -0.05\n\t\tTFRKPHN_ahn_cabinet_jp_leave = yes\n'
                   '\t\thidden_effect = { set_country_flag = TFRKPHN_ahn_coal_ended set_country_flag = TFRKPHN_ahn_jp_left '
                   'set_variable = { TFRKPHN_ahn_net = 0 } add_to_variable = { TFRKPHN_ahn_v3 = 5 } TFRKPHN_ahn_sec_refresh = yes }\n\t\t')
        else:
            eff = ''
        out += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = GFX_TFRKPHN_ph_7030\n'
                f'\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{\n\t\tname = tfrkphn.{eid}.a\n\t\t{eff}custom_effect_tooltip = tfrkphn.{eid}.a_tt\n\t}}\n}}\n')
    wr('events/TFRKPHN_coal_sync_events.txt', out)

SLOC = HDR + '''defined_text = {
	name = TFRKPHN_sim_ahn_state
	text = { trigger = { check_variable = { TFRKPHN_sim_ahn < 30 } } localization_key = TFRKPHN_coal_state_3 }
	text = { trigger = { check_variable = { TFRKPHN_sim_ahn < 60 } } localization_key = TFRKPHN_coal_state_2 }
	text = { localization_key = TFRKPHN_coal_state_1 }
}
'''

def loc():
    L = ['l_korean:', ' # [안내] tools/coal_sync/build.py 가 만든다. Claude가 쓴 글.']
    for eid, (t, d, tt, a) in EV.items():
        d, tt = d.replace('\n', '\\n'), tt.replace('\n', '\\n')
        L += [f' tfrkphn.{eid}.t:0 "{t}"', f' tfrkphn.{eid}.d:0 "{d}"', f' tfrkphn.{eid}.a:0 "{a}"', f' tfrkphn.{eid}.a_tt:0 "{tt}"']
    L += [' TFRKPHN_coal_state_1:0 "§W안정§!"', ' TFRKPHN_coal_state_2:0 "§Y흔들림§!"', ' TFRKPHN_coal_state_3:0 "§R위험§!"']
    wr('localisation/korean/TFRKPHN_coal_sync_l_korean.yml', '\n'.join(L) + '\n', bom=True)

def sim_desc():
    old = '연합 유지도 §Y[?TFRKPHN_sim_ahn|0]§! / 100   확보 의석'
    new = '연합 유지도 §Y[?TFRKPHN_sim_ahn|0]§! / 100  [TFRKPHN_sim_ahn_state]   확보 의석'
    add = '60 이상 안정, 30 이상 흔들림, 그 아래는 위험입니다. '
    for p, o, n in [('localisation/korean/TFRKPHN_sim_ahn_l_korean.yml', old, new),
                    ('tools/sim_ahn/build.py', '연합 유지도 §Y[?{A}|0]§! / 100   확보 의석', '연합 유지도 §Y[?{A}|0]§! / 100  [TFRKPHN_sim_ahn_state]   확보 의석')]:
        raw = open(R + p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf')
        s = raw.decode('utf-8-sig')
        if '[TFRKPHN_sim_ahn_state]' not in s:
            assert s.count(o) == 1, p
            s = s.replace(o, n)
            s = s.replace('바닥나면 연합이 깨집니다.', '바닥나면 연합이 깨집니다. ' + add.strip(), 1)
        open(R + p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.encode())

if __name__ == '__main__':
    wr('common/on_actions/TFRKPHN_coal_sync_on_actions.txt', ON)
    events(); loc(); sim_desc()
    wr('common/scripted_localisation/TFRKPHN_coal_sync_scripted_loc.txt', SLOC)
    print('ok')
