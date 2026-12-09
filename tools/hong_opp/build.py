# -*- coding: utf-8 -*-
# [안내] 홍준표 승전 줄기: 야당 지도자와 맞서는 줄거리 넷 (사용자 2026-12-09 18시 3분 "1,3부터하고").
#  승전 정부(홍준표 대통령 + 대만 해협 승전)에서 민주당이 이름을 가진 상대로 나온다. 실존 인물의 지어낸 말은 정치 발언만.
#  7671 「영수회담」 (승전 45일 뒤): 청구서를 함께 나눈다(협조, 깃발 TFRKPHN_dp_coop) / 정부가 쓴다(냉전, TFRKPHN_dp_cold)
#  7672 「대정부 질문」 (영수회담 150일 뒤): 총리가 숫자로 답한다(수도권 지지도+) / 대통령이 페이스북으로 받아친다(영남+, 수도권-)
#  7673 「두 개의 광장」 (2026.3.1, 지선 전): 맞불 집회 / 대화 제의 / 무시 -> 지역 지지도가 2026 지선 숫자로 들어간다
#  7674 「마지막 원내 협상」 (2028.2.1, 이인제·오세훈 정부): 민생 법안 합의 / 정면 대결 -> 2028 총선 의석 TFRKPHN_dp_arc
#  글은 Claude가 쓴 해라체.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 홍준표 승전 줄기의 야당. tools/hong_opp/build.py 가 만든다.\n'
WIN = 'OR = { has_country_flag = KOR_lee_taiwan_war_victory has_country_flag = KOR_lee_taiwan_war_victory_supported }'
HONG = 'has_country_flag = TFRKP_HN_hong_president'
SUCC = 'OR = { has_country_flag = TFRKPHN_successor_lee_in_je has_country_flag = TFRKPHN_successor_oh_se_hoon }'
def sup(reg, n):
    return (f'add_to_variable = {{ TFRKPHN_support_{reg} = {n} }} clamp_variable = {{ var = TFRKPHN_support_{reg} min = 0 max = 100 }}')

EV = {
 7671: ('영수회담', 'GFX_TFRKPHN_ph_7105',
  '승전 기념식 한 달 반 뒤, 청와대 상춘재에 찻잔 두 개가 놓였다. 대통령 홍준표와 더불어민주당 대표 이재명이 마주 앉았다. 배석자는 비서실장과 야당 비서실장 둘뿐이었다. 공개된 사진은 악수하는 장면 한 장이었다.\n\n'
  '이재명은 서류 한 장을 탁자 위로 밀었다. 전쟁 빚 상환 계획에 대한 민주당 안이었다. 국채 상환을 세금 인상으로 메우지 말고, 전쟁 특수를 본 기업의 초과 이윤에서 먼저 걷자는 내용이었다. 보훈 예산은 지금의 두 배로 하자고 적혀 있었다.\n\n'
  '「이긴 전쟁입니다. 이긴 전쟁의 빚을 서민이 갚으면 그건 진 겁니다.」\n\n'
  '대통령은 서류를 한참 읽다가 안경을 벗었다. 「빚은 내가 졌으니 내가 갚는 기 맞지요. 근데 갚는 방법까지 야당이 정해 주면, 그다음에 국회에서 또 뭘 내놓으실라꼬요.」 회담은 예정보다 사십 분 길어졌다. 나오는 길에 기자들이 합의가 있었느냐고 물었다. 두 사람은 같은 대답을 했다. 대통령이 정하실 일입니다, 와 제가 정할 일입니다.',
  [('a', '청구서를 함께 나눈다', 'add_political_power = -50 add_stability = 0.03', '민주당과 §G협조§! 관계가 됩니다 (뒤의 국회 사건에 이어짐)\\n수도권 지지도 §G+2§!',
    f'set_country_flag = TFRKPHN_dp_coop {sup("seoul", 2)} {sup("gyeonggi", 2)}'),
   ('b', '청구서는 정부가 쓴다', 'add_political_power = 50 add_stability = -0.02', '민주당과 §R냉전§! 관계가 됩니다 (뒤의 국회 사건에 이어짐)',
    'set_country_flag = TFRKPHN_dp_cold')]),
 7672: ('대정부 질문', 'GFX_TFRKPHN_ph_7155',
  '대정부 질문 첫날, 본회의장 맨 앞줄에 국무총리 이인제가 앉았다. 질문자 명단 첫 줄은 민주당 원내대표 박홍근이었다. 그는 연단에 표 한 장을 걸었다. 전쟁 국채 이자와 보훈 예산을 해마다 나란히 그린 막대였다. 이자 막대가 보훈 막대를 넘어서는 해에 빨간 줄이 그어져 있었다.\n\n'
  '「총리님, 이 빨간 줄은 몇 년도입니까.」\n\n'
  '이인제는 서류를 넘기지 않았다. 그는 숫자를 외워 왔다. 문제는 숫자가 아니라 숫자를 말하는 방식이었다. 청와대 정무수석실은 전날 밤 두 가지 대본을 보냈다. 하나는 총리가 연도와 액수를 그대로 답하고 상환 계획을 설명하는 대본이었다. 다른 하나는 대통령이 같은 시각 페이스북에 직접 글을 올려 야당이 승전을 깎아내린다고 받아치는 대본이었다.\n\n'
  '본회의장 방청석에는 보훈 단체 사람들이 앉아 있었다. 그들은 연단의 빨간 줄과 국무위원석의 총리를 번갈아 보았다. 대통령의 휴대폰은 집무실 책상 위에서 화면이 켜진 채 놓여 있었다.',
  [('a', '총리가 숫자로 답한다', 'add_political_power = -25', '수도권 지지도 §G+2§! (협조 관계면 §G+3§!)',
    f'{sup("seoul", 2)} {sup("gyeonggi", 2)} if = {{ limit = {{ has_country_flag = TFRKPHN_dp_coop }} {sup("seoul", 1)} {sup("gyeonggi", 1)} }}'),
   ('b', '대통령이 페이스북으로 받아친다', 'add_political_power = 25', '영남 지지도 §G+2§!, 수도권 지지도 §R-2§!',
    f'{sup("gyeongbuk", 2)} {sup("gyeongnam", 2)} {sup("seoul", -2)} {sup("gyeonggi", -2)}')]),
 7673: ('두 개의 광장', 'GFX_TFRKPHN_sk_7253',
  '지방선거를 석 달 앞둔 토요일, 민주당은 광화문에서 장외 집회를 열었다. 무대 위 현수막에는 한 줄이 적혀 있었다. 이긴 전쟁, 진 민생. 이재명 대표는 연설 첫머리에서 전쟁 국채 이자를 하루치로 나눈 숫자를 불렀다. 광장에 모인 사람들이 그 숫자를 따라 외쳤다.\n\n'
  '같은 시각 청와대 정무수석실에는 전화가 세 통 걸려 왔다. 첫 번째는 보수 단체 대표였다. 다음 주 토요일 같은 자리에서 승전 기념 집회를 열겠다는 전화였다. 두 번째는 국민의힘 수도권 의원이었다. 광장에서 광장으로 맞서면 서울을 잃는다는 전화였다. 세 번째는 민주당 비서실장이었다. 대표가 집회 뒤에 대통령과 통화하고 싶어 한다는 전화였다.\n\n'
  '정무수석은 세 통의 메모를 대통령 책상에 나란히 놓았다. 대통령은 메모를 순서대로 읽었다. 창밖 광화문에서는 확성기 소리가 청와대 담장까지 들렸다. 지방선거 판세표는 그날 아침에 새로 나온 것이었다.',
  [('a', '맞불 집회를 허락한다', '', '영남 지지도 §G+2§!, 수도권 지지도 §R-3§!\\n국민의힘 수도권 불만 §R+5§!',
    f'{sup("gyeongbuk", 2)} {sup("gyeongnam", 2)} {sup("seoul", -3)} {sup("gyeonggi", -3)} if = {{ limit = {{ has_variable = TFRKPHN_hg_rift }} add_to_variable = {{ TFRKPHN_hg_rift = 5 }} }} else = {{ set_variable = {{ TFRKPHN_hg_rift = 25 }} }}'),
   ('b', '이재명 대표의 전화를 받는다', 'add_political_power = -50', '수도권 지지도 §G+2§! (냉전 관계면 §G+1§!)',
    f'if = {{ limit = {{ has_country_flag = TFRKPHN_dp_cold }} {sup("seoul", 1)} {sup("gyeonggi", 1)} }} else = {{ {sup("seoul", 2)} {sup("gyeonggi", 2)} }}'),
   ('c', '광장은 광장에 맡긴다', 'add_stability = 0.01', '아무 쪽에도 손대지 않습니다', '')]),
 7674: ('마지막 원내 협상', 'GFX_TFRKPHN_ph_7105',
  '총선을 두 달 앞둔 2월, 국회 사랑재에서 여야 원내대표가 마주 앉았다. 민주당 원내대표 박찬대는 민생 법안 열두 건의 목록을 가져왔다. 전기 요금, 전세 사기 피해, 보훈 연금이었다. 총선 전에 처리하면 두 당 모두 지역구에서 할 말이 생기는 법안들이었다.\n\n'
  '「대통령께서 결심하시면 다음 주 본회의에서 끝낼 수 있습니다. 총선은 총선이고, 이건 이겁니다.」\n\n'
  '여당 원내대표는 목록을 청와대로 보냈다. 새 대통령의 정무수석은 목록을 두 번 읽었다. 열두 건을 처리하면 야당도 공을 나눠 가진다. 처리하지 않으면 야당은 총선 내내 여당이 민생을 막았다고 말할 것이었다. 지난 정부에서 이어진 영수회담과 대정부 질문의 기억이 이 목록 위에 겹쳐 있었다. 민주당은 그때 정부가 어떻게 대답했는지를 잊지 않았다.\n\n'
  '정무수석은 보고서 맨 아래에 두 줄을 적었다. 합의하면 선거는 조용해진다. 거절하면 선거는 시끄러워진다. 어느 쪽이 의석에 유리한지는 적지 않았다.',
  [('a', '열두 건을 함께 처리한다', 'add_political_power = -50 add_stability = 0.02', '2028 총선에서 여당 §G+3석§! (조용한 선거)',
    'set_variable = { TFRKPHN_dp_arc = 3 }'),
   ('b', '정면으로 맞선다', 'add_political_power = 25', '2028 총선에서 여당 §G+2석§! / 앞서 민주당과 냉전이었으면 §R-4석§!',
    'if = { limit = { has_country_flag = TFRKPHN_dp_cold } set_variable = { TFRKPHN_dp_arc = -4 } } else = { set_variable = { TFRKPHN_dp_arc = 2 } }')]),
}
ON = {7671: None, 7672: None}

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/hong_opp/build.py 가 만든다. Claude가 쓴 글.']
    for eid, (t, pic, d, opts) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, tt, hid in opts:
            extra = ' TFRKPHN_hong_update_support_display = yes' if 'support' in hid else ''
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n' + (f'\t\t{eff}\n' if eff else '') + f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n'
                   + (f'\t\thidden_effect = {{ {hid}{extra} }}\n' if hid else '') + '\t}\n')
            L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
        ev += '}\n'
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
    wr('events/TFRKPHN_hong_opp_events.txt', ev)
    wr('localisation/korean/TFRKPHN_hong_opp_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('common/on_actions/TFRKPHN_hong_opp_on_actions.txt', HDR + f'''on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ {HONG} {WIN} NOT = {{ has_country_flag = TFRKPHN_dp_7671 }} }}
				set_country_flag = TFRKPHN_dp_7671
				country_event = {{ id = tfrkphn.7671 days = 45 }}
				country_event = {{ id = tfrkphn.7672 days = 195 }}
			}}
			if = {{ limit = {{ {HONG} {WIN} date > 2026.2.28 date < 2026.5.1 NOT = {{ has_country_flag = TFRKPHN_l6_done }} NOT = {{ has_country_flag = TFRKPHN_dp_7673 }} }}
				set_country_flag = TFRKPHN_dp_7673
				country_event = {{ id = tfrkphn.7673 }}
			}}
			if = {{ limit = {{ {SUCC} {WIN} date > 2028.1.31 date < 2028.4.10 NOT = {{ has_country_flag = TFRKPHN_dp_7674 }} }}
				set_country_flag = TFRKPHN_dp_7674
				country_event = {{ id = tfrkphn.7674 }}
			}}
		}}
	}}
}}
''')
    # 2028 총선 의석에 더한다 (hong_le26 의 hg_ge_calc, 그 원본에도)
    p = R + 'tools/hong_le26/build.py'; s = open(p, encoding='utf-8').read()
    a = '\tround_variable = {V}ge\n'
    if 'hong_opp 마지막 원내 협상' not in s:
        assert s.count(a) == 1
        s = s.replace(a, '\tif = {{ limit = {{ has_variable = TFRKPHN_dp_arc }} add_to_variable = {{ {V}ge = TFRKPHN_dp_arc }} }}\t# hong_opp 마지막 원내 협상\n' + a)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    build(); print('ok')
