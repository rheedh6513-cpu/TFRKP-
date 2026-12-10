# -*- coding: utf-8 -*-
# [안내] 오세훈 피습 줄기 (사용자 2026-12-10 19시 40분 "오세훈만 넣자", 이인제는 넣지 않음)
#  본편(대통령 부산 피습 사망 -> 군부)과 반대로: 피습 시도(사용자 19시 44분 "피습시도가 날듯")에서 대통령은 다치지 않고, 그 뒤의 힘을 어디에 쓰느냐로 갈린다.
#  장소는 서울 동대문디자인플라자 (사용자 19시 40분 "오세훈은 서울시장 이니 서울에서"). 부산은 피한다.
#  장면은 포드(1975)와 레이건(1981) 사건의 순서를 따른다 (사용자 19시 47분 "포드, 레이건 사건을 최대한 비슷하게 따라가게"). 범인은 가상 인물. 쓰러진 대통령의 회상 장면(본편 korea.530)은 쓰지 않는다.
#  7797 피습 (2029.9) -> 7798 동정의 날들: 통합(끝) / 권한 -> 7799 경호구역 (90일): 물린다(끝) / 더 나간다 -> 7800 탄핵소추안 (60일)
#  7800 표결: 찬성 = 여당이 아닌 의석 + 여당 이탈표. 이탈표 = (60 - 대결 저울) x 0.8 (0~40). 200 이상이면 가결.
#     부결 7801 / 가결 7802 (헌재 기각, 직무 정지 석 달의 대가)
#  대결 저울 TFRKPHN_riv 은 tools/rival/build.py 와 같은 값.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import R, wr, esc, riv, rtt, WIN
HDR = '# [안내] 오세훈 피습 줄기. tools/rival/attack.py 가 만든다.\n'
OH = f'has_country_flag = TFRKPHN_successor_oh_se_hoon {WIN}'

EV = {}
EV[7797] = ('동대문의 오후', 'GFX_TFRKPHN_hp_7673',
# 1975.9.5 포드 새크라멘토(군중 속 악수 자리에서 무기, 경호원이 손을 움켜쥠)와 1981.3.30 레이건 워싱턴 힐턴(건물 출입구에서 차까지 몇 걸음,
# 경호원이 몸을 펴서 막고 대신 다침, 경호실장이 대통령을 차에 밀어 넣음, 공보비서 부상, 수술실 앞의 '모두 공화당원' 농담)의 순서를 따른다. 농담은 사용자 19시 49분 "우리는 모두 국힘입니다 이렇게"로 우리 정당 이름에 맞춰 옮김.
'서울디자인위크 개막식이 끝난 오후 네 시 십 분, 오세훈 대통령은 동대문디자인플라자 남쪽 출입구로 나왔다. 서울시장 시절 이 건물을 세운 그는 축사에서 이곳이 자기 정치의 출발점이라고 했다. 출입구에서 대기 차량까지는 열다섯 걸음이었다. 경호처는 그 사이에 줄을 쳤고, 줄 뒤에는 시민과 기자 수십 명이 서 있었다.\n\n'
'대통령은 차로 가다 말고 줄 쪽으로 몸을 돌려 손을 내밀었다. 악수를 세 번 했을 때, 회색 점퍼를 입은 남자가 사람들 사이로 팔을 뻗었다. 손에는 접이식 칼이 들려 있었다. 대통령 바로 옆의 경호관 김도윤이 칼을 쥔 손목을 두 손으로 움켜쥐었다. 남자가 팔을 비틀어 빼는 사이 칼날이 한 번 더 앞으로 나왔고, 뒤에 있던 경호관 이상혁이 대통령과 칼 사이로 몸을 펴서 막아섰다. 칼은 그의 왼쪽 옆구리에 박혔다.\n\n'
'경호실장은 대통령의 어깨를 눌러 차 뒷좌석으로 밀어 넣고 그 위에 엎드렸다. 차가 출발하는 동안 줄 쪽에서는 비명이 이어졌다. 대통령을 따라 나오던 의전비서관은 넘어지는 남자에게 부딪혀 팔을 크게 베였다. 경호관 넷이 남자를 바닥에 눕힌 것은 칼이 처음 나온 지 사 초쯤 뒤였다.\n\n'
'차 안에서 경호실장은 대통령의 옷깃과 소매를 들춰 피가 묻은 곳이 없는지 손으로 확인했다. 대통령은 다친 곳이 없었다. 그는 대통령실로 가자는 경호실장의 말을 듣지 않고, 다친 사람들이 실려 가는 서울대병원으로 차를 돌리게 했다.\n\n'
'이상혁 경호관이 수술실로 들어가기 직전, 오세훈은 복도에서 집도의를 불러 세웠다. 「선생님, 여기 계신 분들이 다 국민의힘 지지자였으면 좋겠습니다.」 집도의는 마스크 끈을 고쳐 매며 답했다. 「대통령님, 오늘은 저희 모두 국민의힘입니다.」 경호관은 세 시간 동안 수술을 받고 목숨을 건졌다.\n\n'
'경찰은 범인이 예순한 살의 전직 자영업자라고 밝혔다. 그는 북쪽 재건 예산이 남쪽 사람들 몫을 빼앗는다는 글을 몇 해 동안 인터넷에 올려 왔다. 이재명 민주당 대표는 그날 밤 국회에서 기자들에게 오늘은 정치 이야기를 하지 않겠다고 했다.',
 [('a', '그날 밤 대국민 담화를 한다', 'add_stability = 0.04', riv(6), rtt(6) + ' (동정 여론)')])

EV[7798] = ('동정의 날들', 'GFX_TFRKPHN_hp_7671',
'피습 시도 뒤 열하루 동안 국정 지지도는 열 점 넘게 뛰었다. 다음 주 여론조사에서 대통령을 지지한다는 응답이 다섯 해 임기 가운데 가장 높았다. 민주당은 그 주 국회에서 정부를 비판하는 논평을 한 건도 내지 않았다.\n\n'
'이재명 대표는 사건 다음 날 최고위원회 회의를 짧게 끝냈다.\n\n'
'「칼이 정치를 이기게 둘 수는 없습니다. 당분간 정부를 향한 공세를 멈추겠습니다. 다만 멈추는 동안 정부도 이 일을 핑계로 다른 걸 하지 않기를 바랍니다.」\n\n'
'회의가 끝난 뒤 대표 비서실장이 당 지지율이 일주일 사이 다섯 점 빠졌다는 보고를 들고 따라왔다. 이재명은 걸음을 멈추지 않고 말했다. 「알아요. 그래도 지금 멈춰야 나중에 말할 자격이 생깁니다. 정부가 이걸로 무리를 하면, 그때는 우리가 먼저 멈췄다는 게 무기가 됩니다.」\n\n'
'그 주 금요일 대통령실에서는 두 갈래의 안이 올라왔다. 정무수석의 안은 야당 대표와 공동으로 혐오 정치 추방 선언을 하고, 그 분위기로 미뤄 둔 협치 법안 일곱 건을 한꺼번에 처리하자는 것이었다. 경호처장과 민정수석의 안은 대통령 경호법을 고쳐 경호구역을 넓히고, 대통령 행사장 반경 안의 집회를 제한하며, 북쪽 재건 예산 반대 집회를 연 단체들의 자금 흐름을 들여다보자는 것이었다.\n\n'
'오세훈은 차에 밀려 들어가다 문틀에 부딪힌 어깨의 멍을 신경 쓰지 않고 두 안을 끝까지 읽었다. 이상혁 경호관은 그날 아침 퇴원했다. 첫째 안을 고르면 동정 여론은 법안 몇 건으로 바뀐다. 둘째 안을 고르면 그 여론이 정부의 힘으로 바뀐다. 다만 이재명 대표가 기다리는 것도 둘째 안일 수 있었다.',
 [('a', '야당과 공동 선언을 한다', 'add_stability = 0.05 add_political_power = -50', riv(4), rtt(4) + '\\n협치 법안 일곱 건이 처리됩니다. 이 줄기는 여기서 끝납니다'),
  ('b', '경호법을 고친다', 'add_political_power = 100', riv(6) + ' set_country_flag = TFRKPHN_oh_atk_power', rtt(6) + '\\n§R정부의 힘이 커집니다. 야당은 지켜봅니다§!')])

EV[7799] = ('경호구역', 'GFX_TFRKPHN_hp_7673',
'고친 경호법이 시행된 지 석 달, 경호구역 안의 집회 제한이 처음으로 크게 부딪쳤다. 광주에서 열린 대통령의 지역 순방 일정 반경 이 킬로미터 안에서 북쪽 재건 예산에 반대하는 상인 단체와, 노동시간 연장에 반대하는 노조가 각각 집회를 신고했다. 경찰은 두 신고를 모두 금지했다. 노조는 금지 통고를 받고도 모였고, 경찰은 해산 명령을 세 번 내린 뒤 스물두 명을 연행했다.\n\n'
'그 주 국회 행정안전위원회에서 민주당 의원들은 연행 영상을 틀었다. 이재명 대표는 피습 뒤 처음으로 대통령을 직접 겨냥했다.\n\n'
'「대통령님이 공격받았을 때 저희는 멈췄습니다. 그런데 그 사이에 정부는 국민의 입을 막는 법을 만들었습니다. 칼을 든 사람은 한 명이었는데, 왜 입을 막는 건 수천 명입니까.」\n\n'
'여당 안에서도 흔들림이 시작됐다. 수도권 소장파 의원 몇은 경호법 재개정안을 내겠다고 했다. 민정수석은 오히려 지금 물러서면 정부가 위축됐다는 신호가 된다며 집회 단체의 자금 조사를 예정대로 진행하자고 했다. 경호처장은 대통령의 다음 지역 일정이 다음 주 부산이라고 보고했다.\n\n'
'오세훈은 2011년 시장직을 걸었던 주민투표를 떠올렸다. 그는 그때 물러서지 않았고, 그 결과로 자리를 내려놓았다.',
 [('a', '집회 제한을 되돌린다', 'add_political_power = -75 add_stability = 0.02', riv(-4), rtt(-4) + '\\n이 줄기는 여기서 끝납니다'),
  ('b', '자금 조사까지 밀고 간다', 'add_political_power = 50 add_stability = -0.03', riv(-12) + ' set_country_flag = TFRKPHN_oh_atk_push', rtt(-12) + '\\n§R야당이 탄핵소추를 준비합니다§!')])

EV[7800] = ('탄핵소추안', 'GFX_TFRKPHN_hp_7672',
'민주당은 대통령 탄핵소추안을 발의했다. 소추 사유는 세 가지였다. 경호법을 핑계로 헌법이 보장한 집회의 자유를 침해했다는 것, 정부에 비판적인 단체의 자금을 법적 근거 없이 조사했다는 것, 그리고 국회의 재개정 요구를 거부했다는 것이었다. 탄핵소추에는 재적 의원 삼분의 이, 이백 명의 찬성이 필요했다.\n\n'
'표결 전날 밤 이재명 대표는 의원총회에서 말했다.\n\n'
'「우리만으로는 이백 명이 안 됩니다. 내일 결과는 여당 의원들의 양심에 달렸습니다. 그분들께 대통령을 끌어내리자고 하지 맙시다. 헌법을 지키자고만 합시다.」\n\n'
'여당 원내대표실은 밤새 이탈표를 셌다. 피습 직후 대통령에게 박수를 보냈던 의원들 가운데 일부가 그날 저녁 전화를 받지 않았다. 대통령실 정무수석은 대통령에게 두 가지 길을 보고했다. 표결 전에 대국민 담화로 경호법 재개정을 약속하는 길과, 아무것도 약속하지 않고 표결을 기다리는 길이었다. 담화를 하면 이탈표 일부는 돌아오지만 대통령이 잘못을 인정하는 모양이 된다.\n\n'
'오세훈은 담화 원고를 한 번 읽고, 표결이 끝날 때까지 집무실을 지키겠다고 했다.',
 [('a', '표결 전에 담화로 재개정을 약속한다', 'add_political_power = -100', riv(6) + ' TFRKPHN_oh_atk_vote = yes', rtt(6) + ' 뒤 표결\\n찬성 = 여당이 아닌 의석 + 여당 이탈표 (소장파 35 + 대결 저울이 60보다 낮은 만큼 x 1.5 + 당내 불만). 200표 넘으면 가결'),
  ('b', '그대로 표결을 기다린다', '', 'TFRKPHN_oh_atk_vote = yes', '찬성 = 여당이 아닌 의석 + 여당 이탈표 (소장파 35 + 대결 저울이 60보다 낮은 만큼 x 1.5 + 당내 불만). 200표 넘으면 가결')])

EV[7801] = ('부결', 'GFX_TFRKPHN_hp_7674',
'개표 결과는 찬성 [?TFRKPHN_oh_atk_yes|0]표였다. 이백 표에 못 미쳤다. 국회의장이 부결을 선포하자 여당 의석에서 박수가 나왔지만 길지 않았다. 이탈표를 던진 여당 의원들은 표결이 끝나자마자 본회의장을 빠져나갔다.\n\n'
'이재명 대표는 국회 로텐더홀에서 짧게 말했다.\n\n'
'「오늘 탄핵은 부결됐지만, 경호법은 남았습니다. 다음 국회에서 반드시 고치겠습니다. 국민께서 기억해 주십시오.」\n\n'
'대통령실은 그날 저녁 경호법 시행령을 고쳐 경호구역을 반경 오백 미터로 줄이겠다고 발표했다. 자금 조사는 중단됐다. 오세훈은 국무회의에서 이번 일로 정부가 얻은 것은 없다고 말했다. 피습 뒤 쌓였던 지지도는 표결 전보다 더 낮아졌고, 여당 소장파와 대통령실 사이의 골은 남은 임기 내내 메워지지 않았다. 여당 지도부는 이탈표를 던진 의원들을 징계하지 않겠다고 밝혔다.\n\n'
'다음 날 아침 신문들은 대통령이 칼은 피했지만 그 뒤의 석 달에서는 이기지 못했다고 썼다.',
 [('a', '남은 임기를 다시 짠다', 'add_stability = -0.03', riv(-4), rtt(-4))])

EV[7802] = ('직무 정지', 'GFX_TFRKPHN_hp_7672',
'개표 결과는 찬성 [?TFRKPHN_oh_atk_yes|0]표였다. 국회의장이 가결을 선포했다. 소추 의결서가 헌법재판소와 대통령실에 송달된 오후 여섯 시, 대통령의 직무가 멈췄다. 국무총리가 권한대행을 맡았다.\n\n'
'헌법재판소는 석 달 동안 변론을 열었다. 쟁점은 경호법 개정 자체가 아니라 그 법을 집행한 방식이었다. 대통령 측 대리인단은 피습 직후의 비상한 상황을 내세웠고, 국회 측은 연행 영상과 자금 조사 공문을 증거로 냈다.\n\n'
'선고일, 헌법재판소는 탄핵 심판 청구를 기각했다. 재판관 다수 의견은 집회 제한과 자금 조사에 위법한 부분이 있지만, 대통령을 파면할 만큼 중대한 헌법 위반으로 보기는 어렵다고 했다. 다만 다수 의견은 결정문 끝에 대통령이 국민의 기본권을 지킬 책임을 다시 새겨야 한다는 문장을 덧붙였다.\n\n'
'오세훈은 선고 다음 날 업무에 복귀해 대국민 담화를 했다.\n\n'
'「헌법재판소의 결정을 무겁게 받아들입니다. 저를 노린 칼보다 제가 만든 법이 국민께 더 큰 상처였다면, 그 책임은 남은 임기 동안 갚겠습니다.」\n\n'
'그는 담화 직후 경호법 재개정안에 서명했다. 석 달의 직무 정지 동안 미뤄진 예산과 법안이 책상 위에 쌓여 있었다.',
 [('a', '업무에 복귀한다', 'add_stability = -0.08 add_political_power = -150', 'set_variable = { TFRKPHN_riv = 32 }', '대결 저울이 §R32§!로 떨어집니다\\n석 달의 직무 정지로 미뤄진 일들')])

SE = '''# [안내] 오세훈 피습 시도 줄기의 탄핵 표결. tools/rival/attack.py 가 만든다.
# 찬성 = (300 - 여당 의석) + 여당 이탈표. 이탈표 = 35 (경호구역 연행으로 돌아선 소장파) + (60 - 대결 저울) x 1.5 + 당내 불만 x 0.3, 0~90.
# 사용자 2026-12-10 19시 45분 "피습은 너무 동정이 커질거같아서 탄핵이 아예 안될듯": 피습 시도로 바꾸고, 무리하면 탄핵이 실제로 가능하게 맞춤.
TFRKPHN_oh_atk_vote = {
	set_variable = { TFRKPHN_oh_atk_yes = 300 }
	if = { limit = { has_variable = KOR_NatAsm_PPP_seats } subtract_from_variable = { TFRKPHN_oh_atk_yes = KOR_NatAsm_PPP_seats } }
	else = { subtract_from_variable = { TFRKPHN_oh_atk_yes = 170 } }
	set_temp_variable = { oa_d = 60 }
	if = { limit = { has_variable = TFRKPHN_riv } subtract_from_temp_variable = { oa_d = TFRKPHN_riv } }
	multiply_temp_variable = { oa_d = 1.5 }
	add_to_temp_variable = { oa_d = 35 }
	if = { limit = { has_variable = TFRKPHN_hg_rift } set_temp_variable = { oa_r = TFRKPHN_hg_rift } multiply_temp_variable = { oa_r = 0.3 } add_to_temp_variable = { oa_d = oa_r } }
	clamp_temp_variable = { var = oa_d min = 0 max = 90 }
	add_to_variable = { TFRKPHN_oh_atk_yes = oa_d }
	round_variable = TFRKPHN_oh_atk_yes
	if = { limit = { check_variable = { TFRKPHN_oh_atk_yes > 199.5 } } country_event = { id = tfrkphn.7802 days = 1 } }
	else = { country_event = { id = tfrkphn.7801 days = 1 } }
}
'''

ON = f'''on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ {OH} date > 2029.9.15 date < 2029.11.1 NOT = {{ has_country_flag = TFRKPHN_oh_atk }} }}
				set_country_flag = TFRKPHN_oh_atk
				if = {{ limit = {{ NOT = {{ has_variable = TFRKPHN_riv }} }} set_variable = {{ TFRKPHN_riv = 50 }} }}
				country_event = {{ id = tfrkphn.7797 }}
				country_event = {{ id = tfrkphn.7798 days = 11 }}
			}}
			if = {{ limit = {{ has_country_flag = TFRKPHN_oh_atk_power NOT = {{ has_country_flag = TFRKPHN_oh_atk_s2 }} }}
				set_country_flag = TFRKPHN_oh_atk_s2 country_event = {{ id = tfrkphn.7799 days = 90 }}
			}}
			if = {{ limit = {{ has_country_flag = TFRKPHN_oh_atk_push NOT = {{ has_country_flag = TFRKPHN_oh_atk_s3 }} }}
				set_country_flag = TFRKPHN_oh_atk_s3 country_event = {{ id = tfrkphn.7800 days = 45 }}
			}}
		}}
	}}
}}
'''

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/rival/attack.py 가 만든다. Claude가 쓴 글. 오세훈 피습 줄기.']
    for eid, (t, pic, d, opts) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, hid, tt in opts:
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n' + (f'\t\t{eff}\n' if eff else '')
                   + f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n' + (f'\t\thidden_effect = {{ {hid} }}\n' if hid else '') + '\t}\n')
            L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
        ev += '}\n'
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
    wr('events/TFRKPHN_oh_attack_events.txt', ev)
    wr('localisation/korean/TFRKPHN_oh_attack_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('common/on_actions/TFRKPHN_oh_attack_on_actions.txt', HDR + ON)
    wr('common/scripted_effects/TFRKPHN_oh_attack_scripted_effects.txt', SE)

if __name__ == '__main__':
    build(); print('ok')
