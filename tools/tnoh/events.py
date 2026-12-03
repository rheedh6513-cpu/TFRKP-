# 사건 7380~7393 과 글 (tnoh)
import os
R = '/home/claude/work'
def W(p, s, bom=False):
    open(os.path.join(R, p), 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
HDR = '# [안내] 홍준표 승전 루트 TNO식 장치의 사건 (2026-12-03). 글은 Claude 가 쓴 글. tnoh/events.py 가 만든다.\n'

def ev(i, pic, opts, desc=None, extra='', once=True, immediate=''):
    d = desc or f'\tdesc = tfrkphn.{i}.d\n'
    s = f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n{d}\tpicture = {pic}\n\tis_triggered_only = yes\n'
    if once: s += '\tfire_only_once = yes\n'
    if immediate: s += f'\timmediate = {{ {immediate} }}\n'
    for k, body in opts:
        s += f'\toption = {{\n\t\tname = tfrkphn.{i}.{k}\n{body}\t}}\n'
    return s + extra + '}\n'

E = HDR + 'add_namespace = tfrkphn\n'
E += ev(7380, 'GFX_TFRKPHN_cabinet', [('a', '\t\tcustom_effect_tooltip = TFRKPHN_tnoh_bill_tt\n')])
E += ev(7381, 'GFX_TFRKPHN_lee_in_je', [
    ('a', '\t\tadd_stability = -0.02\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_lee_out_tt\n\t\tremove_ideas = TFRKPHN_lee_in_je_HM\n\t\thidden_effect = { set_country_flag = TFRKPHN_pq_lee_out clr_country_flag = TFRKPHN_pq_on remove_dynamic_modifier = { modifier = TFRKPHN_pq_mod } }\n'),
    ('b', '\t\tadd_political_power = -100\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_pq_r30b10_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_pq_rel = 30 } add_to_variable = { TFRKPHN_pq_bal = 10 } TFRKPHN_pq_refresh = yes }\n')])
E += ev(7382, 'GFX_TFRKPHN_hong_press', [
    ('a', '\t\tcustom_effect_tooltip = TFRKPHN_tnoh_lee_heir_tt\n\t\thidden_effect = { set_country_flag = TFRKPHN_pq_lee_heir add_to_variable = { TFRKPHN_pq_rel = 10 } TFRKPHN_pq_refresh = yes }\n'),
    ('b', '\t\tadd_political_power = 50\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_pq_b20r15_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_pq_bal = -20 } add_to_variable = { TFRKPHN_pq_rel = -15 } TFRKPHN_pq_refresh = yes }\n')])
E += ev(7383, 'GFX_TFRKPHN_amend_assembly', [
    ('a', '\t\tadd_political_power = -50\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_pq_b20_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_pq_bal = 20 } TFRKPHN_pq_refresh = yes }\n'),
    ('b', '\t\tadd_stability = 0.01\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_pq_r10_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_pq_rel = -10 } TFRKPHN_pq_refresh = yes }\n')])
E += ev(7384, 'GFX_TFRKPHN_assembly_vote', [('a', '\t\tadd_political_power = -25\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_bl_fail_tt\n\t\tTFRKPHN_bl_resolve_fail = yes\n')], once=False)
E += ev(7385, 'GFX_TFRKPHN_assembly_vote', [('a', '\t\tTFRKPHN_bl_resolve_pass = yes\n')], once=False)
E += ev(7386, 'GFX_TFRKPHN_g7', [('a', '\t\tadd_stability = 0.02\n\t\tadd_political_power = 50\n')])
E += ev(7387, 'GFX_TFRKPHN_prod_plan', [('a', '\t\tadd_political_power = 25\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_debt_m10_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_vb_debt = -10 } TFRKPHN_vb_refresh = yes }\n')])
E += ev(7388, 'GFX_TFRKPHN_general_strike', [('a', '\t\tcustom_effect_tooltip = TFRKPHN_tnoh_gs_start_tt\n')],
        immediate='hidden_effect = { set_country_flag = TFRKPHN_gs_on set_variable = { TFRKPHN_gs_power = 60 } set_variable = { TFRKPHN_gs_heat = 55 } set_variable = { TFRKPHN_gs_days = 0 } set_variable = { TFRKPHN_gs_tick = 0 } add_dynamic_modifier = { modifier = TFRKPHN_gs_mod } TFRKPHN_gs_refresh = yes }')
E += ev(7389, 'GFX_TFRKPHN_ulsan_factory', [('a', '\t\tadd_stability = 0.05\n\t\tadd_political_power = 50\n\t\tadd_dynamic_modifier = { modifier = TFRKPHN_gs_deal days = 365 }\n')])
E += ev(7390, 'GFX_TFRKPHN_ulsan_factory', [('a', '\t\tadd_stability = -0.05\n\t\tadd_dynamic_modifier = { modifier = TFRKPHN_gs_stall days = 365 }\n\t\tif = { limit = { has_country_flag = TFRKPHN_vb_on } custom_effect_tooltip = TFRKPHN_tnoh_debt_p10_tt hidden_effect = { add_to_variable = { TFRKPHN_vb_debt = 10 } TFRKPHN_vb_refresh = yes } }\n')])
E += ev(7391, 'GFX_TFRKPHN_angry_rally', [
    ('a', '\t\ttrigger = { check_variable = { TFRKPHN_gs_heat < 59.5 } }\n\t\tadd_political_power = 75\n'),
    ('b', '\t\ttrigger = { check_variable = { TFRKPHN_gs_heat > 59.5 } }\n\t\tadd_stability = -0.03\n\t\tadd_dynamic_modifier = { modifier = TFRKPHN_gs_scar days = 365 }\n')],
    desc='\tdesc = { text = tfrkphn.7391.d_scar trigger = { check_variable = { TFRKPHN_gs_heat > 59.5 } } }\n\tdesc = { text = tfrkphn.7391.d trigger = { check_variable = { TFRKPHN_gs_heat < 59.5 } } }\n')
E += ev(7392, 'GFX_TFRKPHN_veterans', [
    ('a', '\t\tadd_stability = 0.02\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_gn_up5_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_gn_voice = 5 } TFRKPHN_gn_refresh = yes }\n'),
    ('b', '\t\tadd_war_support = -0.03\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_gn_m10_tt\n\t\thidden_effect = { add_to_variable = { TFRKPHN_gn_voice = -10 } TFRKPHN_gn_refresh = yes }\n')])
E += ev(7393, 'GFX_TFRKPHN_army_after', [
    ('a', '\t\tadd_war_support = 0.05\n\t\tadd_stability = -0.02\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_gn_ppp_tt\n\t\thidden_effect = { set_country_flag = TFRKPHN_gn_in_ppp set_temp_variable = { TFRKPHN_pq_d = -10 } TFRKPHN_pq_shift = yes }\n'),
    ('b', '\t\tadd_stability = -0.03\n\t\tcustom_effect_tooltip = TFRKPHN_tnoh_gn_party_tt\n\t\thidden_effect = { set_country_flag = TFRKPHN_gn_party }\n')])
W('events/TFRKPHN_tnoh_events.txt', E)

T = {
'7380.t': '청구서',
'7380.d': '승전 기념식이 끝나고 이틀이 지난 아침, 기획재정부 예산실장이 두꺼운 서류철을 들고 대통령 집무실에 들어왔다. 표지에는 전후 재정 소요 추계라는 제목만 적혀 있었다.\\n\\n전쟁 동안 찍은 국채의 이자 고지서가 다음 달부터 돌아온다. 국가보훈부는 전사자 유족 연금과 부상 장병 치료비를 따로 올렸는데, 그 숫자만으로 올해 국방 예산이 늘어난 몫을 넘었다. 타이베이는 재건 회의에 한국 대표단 자리를 마련해 두었다며 분담금 이야기를 꺼냈고, 베이징은 한국산 반도체와 화장품의 통관을 하루아침에 멈췄다. 실장은 맨 뒷장에 물가 전망 그래프를 붙여 두었다.\\n\\n"이긴 전쟁도 값은 치러야 합니다. 한꺼번에 낼지 나눠서 낼지는 고르실 수 있습니다."\\n\\n대통령은 서류철을 끝까지 넘긴 뒤 귀퉁이를 접었다. 그리고 비서실장을 불러 내일 국무회의 첫 안건을 승전 기념사업에서 이 서류철로 바꾸라고 일렀다.',
'7380.a': '기념사업은 다음 달로 미룬다',
'7381.t': '총리의 사표',
'7381.d': '총리실에서 봉투 하나가 올라왔다. 비서관은 봉투를 책상 위에 내려놓고 한 발 물러섰다. 겉봉에는 아무 글자도 없었지만 집무실 사람들은 무엇인지 알았다.\\n\\n지난 석 달 동안 이인제 총리는 주례 회동에 세 번 나오지 않았고, 그 자리는 경제수석이 채웠다. 총리실 결재 서류가 총리를 거치지 않고 대통령실로 바로 올라간다는 말이 세종 청사에 돌았다. 신문들은 이른바 식물 총리라는 말을 쓰기 시작했다.\\n\\n정무수석이 조심스럽게 입을 열었다. "총리가 나가면 다음 대선 구도도 같이 흔들립니다. 당에서는 벌써 오세훈 시장 쪽으로 사람이 모인다는 이야기가 나옵니다."\\n\\n대통령은 봉투를 책상 서랍에 넣었다가 다시 꺼냈다.',
'7381.a': '사표를 받는다',
'7381.b': '공관으로 직접 찾아간다',
'7382.t': '실세 총리',
'7382.d': '한 경제지가 1면 머리기사 제목을 실세 총리로 달았다. 기사 옆에는 지난 반년 동안 나온 경제 대책이 어디서 먼저 발표되었는지 정리한 표가 붙어 있었는데, 열한 건 가운데 아홉 건이 총리공관 브리핑이었다.\\n\\n여당 의원들의 단체 대화방에는 그날 오후 내내 그 기사가 돌았고, 다음 대선 이야기를 꺼내는 의원도 있었다. 총리실은 대통령과 총리는 한 몸이라는 짧은 입장을 냈다.\\n\\n대변인이 기사를 오려 집무실에 가져왔다. 대통령은 표를 한참 들여다보다가, 열한 건 가운데 자기가 먼저 꺼낸 정책이 몇 건이었는지 물었다. 대변인은 대답하기 전에 숨을 한 번 골랐다.',
'7382.a': '총리에게 힘을 실어 준다',
'7382.b': '선을 긋는다',
'7383.t': '대정부 질문',
'7383.d': '대정부 질문 사흘째, 야당 원내대표가 총리에게 물었다. 이번 추경안에서 총리가 직접 결정한 항목을 하나만 말해 달라는 질문이었다. 이인제 총리는 서류를 몇 장 넘기다가 국정은 대통령과 총리가 함께 책임진다고 답했다. 야당 의석에서 웃음이 터졌다.\\n\\n그 장면은 저녁 뉴스에 세 번 나왔다. 다음 날 아침 여론조사 회사들은 총리 역할을 묻는 문항을 새로 넣었고, 총리실 직원들은 점심을 구내식당에서 먹지 않았다.\\n\\n정무수석은 총리 몫을 조금 떼어 주자고 건의했다. 비서실장은 지금 힘을 나누면 남은 임기 동안 아무 일도 못 한다고 맞섰다.',
'7383.a': '총리 몫을 떼어 준다',
'7383.b': '대통령이 책임지는 정치다',
'7384.t': '부결',
'7384.d': '본회의장 전광판에 숫자가 떴다. [TFRKPHN_bl_name]은 찬성 [?TFRKPHN_bl_yes|0]표로 가결에 필요한 [?TFRKPHN_bl_need|0]표에 닿지 못했다. 의장이 부결을 선포하자 야당 의석에서 박수가 나왔고, 여당 원내대표는 자리에서 일어나지 않았다.\\n\\n원내수석은 복도에서 기자들에게 둘러싸였다. 믿었던 의원 몇이 기권 버튼을 눌렀다는 말이 그의 입에서 나왔다가 곧바로 기사 제목이 되었다. 대통령실은 다음 회기에 법안을 다시 올리겠다고 밝혔다.\\n\\n정무수석은 그날 밤 의원회관을 돌며 기권한 의원들의 방문을 두드렸다. 불이 켜진 방은 두 곳뿐이었다.',
'7384.a': '다음 회기에 다시 올린다',
'7385.t': '가결',
'7385.d': '본회의장 전광판에 찬성 [?TFRKPHN_bl_yes|0]이라는 숫자가 뜨자 여당 의석에서 짧은 박수가 나왔다. [TFRKPHN_bl_name]은 가결에 필요한 [?TFRKPHN_bl_need|0]표를 넘겼다. 반대 토론에 나섰던 야당 의원은 의장석을 향해 한마디를 던지고 퇴장했다.\\n\\n법안이 정부로 넘어오기까지 사흘이 걸렸다. 법제처는 시행령 초안을 서둘렀고, 담당 부처 과장들은 설명 자료를 다시 썼다. 표결 전날 밤까지 의원들에게 전화를 돌렸던 정무수석은 공포안에 대통령 서명이 들어간 것을 보고 나서야 퇴근했다.',
'7385.a': '공포한다',
'7386.t': 'G7의 문턱',
'7386.d': '정상회의 초청장은 올해도 확대 회의 몫으로 왔다. 외교부는 본회의 자리를 얻으려고 반년 동안 공을 들였지만, 의장국은 한국의 전후 재정과 물가를 짚은 보고서를 회원국들에 돌렸다. 같은 주에 통계청은 생활 물가가 석 달째 오르고 있다고 발표했다.\\n\\n외교부는 이번에는 참관국 자리로 가고 다음 회의를 노리자고 보고했다. 대통령은 보고서를 덮고 수행단 명단을 반으로 줄이라고 했다. 출국하는 날 공항에서 기자가 소감을 묻자, 대통령은 아직 갚을 빚이 남은 나라라고 짧게 답했다.',
'7386.a': '참관국 자리라도 간다',
'7387.t': '빚은 남았다',
'7387.d': '경남지사 시절 채무 제로를 선언했던 대통령은 이번에도 같은 말을 하고 싶어 했다. 기획재정부가 올린 보고서는 그 말을 할 수 없다는 쪽이었다. 전쟁 국채의 이자를 갚고 나면 원금은 한 해에 조금씩밖에 줄지 않았다.\\n\\n예산실장은 상환 일정표를 두 가지로 만들어 왔다. 하나는 임기 안에 빚을 크게 줄이는 대신 복지와 지방 교부금을 깎는 안이었고, 다른 하나는 다음 정부로 상환을 넘기는 안이었다. 두 안의 표지에는 같은 그래프가 그려져 있었다.\\n\\n대통령은 발표문의 채무 제로라는 낱말에 줄을 긋고 그 위에 채무 감축이라고 고쳐 썼다.',
'7387.a': '채무 감축으로 고쳐 발표한다',
'7388.t': '멈춘 라인',
'7388.d': '울산의 자동차 공장에서 첫 라인이 멈춘 것은 노동개혁 3법이 공포되고 스무 날째 되는 아침이었다. 오전 아홉 시가 되자 조선소와 제철소, 화물 터미널에서도 작업복 입은 사람들이 공장 밖으로 걸어 나왔다.\\n\\n노동계는 전쟁 동안 임금 인상을 미루고 특근을 받아들였는데, 승전 뒤에 돌아온 것은 해고를 쉽게 하는 법이었다고 노조 위원장은 집회 연단에서 말했다. 광장에는 전쟁 때 군수 공장에서 일했다는 명찰을 단 조끼가 많이 보였다.\\n\\n고용노동부 차관이 상황실 화면을 넘기며 보고했다. "부산항 하역이 오후부터 멈춥니다. 오래 가면 수출 물량이 밀립니다."',
'7388.a': '상황실은 밤에도 불을 켜 둔다',
'7389.t': '새벽 네 시의 합의',
'7389.d': '노사정 대표가 마지막 협상을 끝낸 것은 새벽 네 시였다. 정부는 전쟁 동안 묶었던 임금의 일부를 세금 공제로 돌려주기로 했고, 노동계는 바뀐 해고 요건을 두 해 동안 지켜보기로 했다. 합의문 맨 아래에 서명 세 개가 나란히 들어갔다.\\n\\n아침 뉴스는 파업 철회 소식을 머리기사로 올렸다. 울산의 공장들은 오후부터 라인을 다시 돌렸고, 부산항 앞바다에는 밀렸던 컨테이너선이 줄을 섰다.\\n\\n대통령은 서명한 사람들을 청와대로 불러 점심을 함께했다. 노조 위원장은 식사 내내 수저를 거의 들지 않았지만, 자리를 뜨기 전에 대통령과 악수를 했다.',
'7389.a': '합의문을 액자에 넣어 둔다',
'7390.t': '멈춰 선 공장',
'7390.d': '파업이 여섯 달을 넘기자 공장 밖보다 공장 안이 더 조용해졌다. 부품을 받지 못한 협력 업체 몇 곳이 문을 닫았고, 해외 바이어들은 납기를 넘긴 계약을 하나씩 거둬 갔다. 노조도 지쳐 있었다. 파업 기금은 넉 달째 바닥이었다.\\n\\n어느 쪽도 이겼다고 말하지 않았다. 노동계는 조합원 절반이 일터로 돌아간 뒤 투쟁 방식을 바꾸겠다고 발표했고, 정부는 개정법 시행을 그대로 밀고 갔다. 경제 부처들은 올해 성장률 전망을 다시 내렸다.\\n\\n대통령은 국무회의에서 이번 파업으로 잃은 것을 숫자로 정리해 오라고 했다. 보고서가 올라오기까지 열흘이 걸렸다.',
'7390.a': '공장을 다시 돌린다',
'7391.t': '파업 해산',
'7391.d': '집회 금지 통고와 업무 복귀 명령이 이어지자 파업 대열은 주마다 얇아졌다. 마지막까지 남은 사업장은 울산의 한 조선소였다. 그곳 노조 지도부가 기자회견을 열고 현장으로 돌아가겠다고 밝히면서 파업은 끝났다.\\n\\n정부는 파업 참가자 징계를 각 회사에 맡겼고, 대부분의 회사가 경고로 끝냈다. 다음 달 공장 가동률은 파업 전으로 돌아왔다.\\n\\n고용노동부가 이번 파업의 손실을 집계해 올렸다. 대통령은 보고서 끝에 이제 임금 이야기를 시작하라고 적어 돌려보냈다.',
'7391.d_scar': '경찰이 조선소 정문 안으로 들어간 것은 새벽이었다. 크레인 위에서 농성하던 조합원들이 내려오는 데 반나절이 걸렸고, 그날 저녁 파업 지도부는 해산을 발표했다.\\n\\n공장은 다시 돌았지만 분위기는 돌아오지 않았다. 퇴근 시간 공단 앞 식당에서는 정부 이야기가 나오면 사람들이 말을 아꼈다. 대학가에는 진압 장면을 담은 대자보가 붙었고 야당은 국정조사를 요구했다.\\n\\n대통령은 원칙대로 대응했다는 담화를 냈다. 다음 주 여론조사에서 지지율은 보수층에서 올랐고 수도권 이십 대에서 크게 떨어졌다.',
'7391.a': '일터로 돌아온 걸 반긴다',
'7391.b': '담화문을 낸다',
'7392.t': '예비역 장성 성명',
'7392.d': '예비역 장성 백여 명이 이름을 올린 성명이 일간지 광고면 한 면을 채웠다. 성명은 승전의 의미를 지키라며 세 가지를 요구했다. 중국과의 무역 협상을 멈출 것, 감군 계획을 거둘 것, 보훈 예산을 국방 예산과 따로 세울 것이었다.\\n\\n서명자 명단 맨 위에는 양안전쟁 때 해상 수송을 지휘했던 퇴역 제독의 이름이 있었다. 그는 방송 인터뷰에서 정치에 나설 생각은 없다고 했고, 전우들이 피 흘려 얻은 것을 지키고 싶을 뿐이라고 덧붙였다.\\n\\n국방부는 현역 부대에 동요가 없다고 보고했다. 정무수석은 서명한 장성 가운데 열댓 명이 다음 총선 공천을 노린다는 이야기를 덧붙였다.',
'7392.a': '성명의 뜻을 새기겠다',
'7392.b': '군은 정치에서 물러나 있어야 한다',
'7393.t': '제복의 정치',
'7393.d': '예비역 장성들이 꾸린 모임이 정치 결사로 이름을 바꾸었다. 창립 대회는 전쟁기념관 앞마당에서 열렸고, 참석자들은 군복 대신 같은 색 점퍼를 맞춰 입었다. 연단 현수막에는 승리를 지키는 사람들이라는 글귀가 걸렸다.\\n\\n결사는 다음 총선과 대선에 후보를 내겠다고 밝혔다. 여당 안에서는 이들을 품어야 보수가 갈라지지 않는다는 쪽과, 군복 입은 정치가 돌아오면 당이 감당하지 못한다는 쪽이 갈렸다. 야당은 군사정권 시절의 기억을 꺼내 들었다.\\n\\n당 대표가 청와대로 와서 대통령의 뜻을 물었다. 대통령은 결사의 창립 선언문을 끝까지 읽은 뒤 대답했다.',
'7393.a': '당이 품는다',
'7393.b': '따로 가게 둔다',
}
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import tno_text
for _k, _v in tno_text.NEW.items(): T[_k[len('tfrkphn.'):]] = tno_text.yml(_v)
L = ['l_korean:', ' # [안내] 홍준표 승전 루트 TNO식 장치 (2026-12-03). 사건 글과 설명은 Claude 가 쓴 글. tnoh/events.py 가 만든다.']
for k, v in T.items(): L.append(f' tfrkphn.{k}:0 "{v}"')
X = {
'TFRKPHN_vb_category': '승리의 청구서',
'TFRKPHN_vb_category_desc': '전쟁에서 이겼지만 청구서가 남았습니다. 다섯 항목은 0에서 100까지이고 낮을수록 좋습니다.\\n\\n§Y전쟁 빚§! [?TFRKPHN_vb_debt|0]: 소비재 공장이 늘어납니다. 이자 때문에 다달이 1씩 늘어납니다.\\n§Y보훈 부담§! [?TFRKPHN_vb_vet|0]: 정치력 획득이 줄어듭니다. 50을 넘으면 예비역 장성들의 목소리가 다달이 커집니다.\\n§Y대만 재건 약속§! [?TFRKPHN_vb_tw|0]: 일일 정치력이 줄어듭니다.\\n§Y중국의 보복§! [?TFRKPHN_vb_cn|0]: 공장 생산량이 줄어듭니다. 다달이 1씩 풀립니다.\\n§Y물가§! [?TFRKPHN_vb_price|0]: 30을 넘으면 안정도가 깎입니다. 빚이 60을 넘으면 다달이 오르고 30 아래면 내립니다.\\n\\n§Y예비역 장성들의 목소리§! [?TFRKPHN_gn_voice|0]: 높을수록 전쟁 지지도는 오르고 안정도는 내려갑니다.\\n\\n중점 §Y채무 제로§!와 §YG7 선진국§!은 청구서가 많이 남아 있으면 반쪽 성과로 끝납니다.',
'TFRKPHN_pq_category': '청와대와 총리공관',
'TFRKPHN_pq_category_desc': '승전 뒤의 정부는 둘로 나뉘어 있습니다. §Y홍준표 대통령§!은 승전을 이끈 사람으로 기억되고 싶어 하고, 경제 부처를 쥔 §Y이인제 총리§!는 전쟁 빚을 갚는 일이 다음 대선까지 이어질 자기 몫이라고 믿습니다. 두 사람은 함께 일하겠다고 거듭 말했지만, 청와대와 총리공관 사이의 길은 날마다 조금씩 멀어지고 있습니다.\\n\\n[TFRKPHN_pq_status]\\n[TFRKPHN_pq_dom]\\n\\n§Y힘의 균형§! [?TFRKPHN_pq_bal|0] (0이면 대통령, 100이면 총리)\\n§Y관계§! [?TFRKPHN_pq_rel|0]\\n\\n관계가 50보다 좋으면 정치력이 더 들어오고, 나쁘면 덜 들어옵니다. 균형이 총리 쪽이면 안정도가, 대통령 쪽이면 전쟁 지지도가 오릅니다. 균형이 25 아래나 75 위로 기울면 다달이 관계가 닳습니다.\\n\\n관계가 20 아래로 떨어지면 총리가 사표를 냅니다. 균형이 총리 쪽일수록 2027년 전당대회에서 이인제가 후보가 되기 쉽습니다.',
'TFRKPHN_bl_category': '국회 본회의',
'TFRKPHN_bl_category_desc': '승전 정부의 큰 법안은 국회를 넘어야 효력이 생깁니다. 중점이 법안을 발의하면 법안은 하나씩 45일 동안 토론한 뒤 표결합니다. 먼저 올라온 법안이 끝나야 다음 법안의 토론이 시작됩니다.\\n\\n지금 법안: §Y[TFRKPHN_bl_name]§!\\n표결까지: [?TFRKPHN_bl_days|0]일\\n찬성 예상: §Y[?TFRKPHN_bl_yes|0]§!석 (가결에 [?TFRKPHN_bl_need|0]석)\\n\\n찬성 예상은 정당마다 의석에 찬성 비율을 곱해 더한 값입니다. 부결된 법안은 90일 뒤 다시 발의할 수 있습니다.',
'TFRKPHN_gs_category': '총파업',
'TFRKPHN_gs_category_desc': '§Y노동계의 힘§! [?TFRKPHN_gs_power|0]: 높을수록 공장 생산량이 줄어듭니다.\\n§Y투쟁 열기§! [?TFRKPHN_gs_heat|0]: 높을수록 안정도가 깎입니다.\\n파업 [?TFRKPHN_gs_days|0]일째\\n\\n열기가 50을 넘으면 노동계의 힘이 주마다 커지고, 힘이 60을 넘으면 열기가 주마다 오릅니다.\\n\\n열기를 15 아래로 낮추면 §G대타협§!으로 끝납니다. 힘을 20 아래로 꺾어도 파업은 끝나지만, 그때 열기가 60을 넘으면 상처가 남습니다. 180일이 지나면 §R멈춰 선 공장§!으로 끝납니다.',
'TFRKPHN_vb_d_refi': '국채 차환 발행', 'TFRKPHN_vb_d_refi_desc': '만기가 돌아온 전쟁 국채를 이자가 낮은 새 국채로 바꿉니다. 시중에 돈이 풀립니다.', 'TFRKPHN_vb_d_refi_tt': '전쟁 빚 §G-12§!, 물가 §R+4§!',
'TFRKPHN_vb_d_repay': '추경으로 국채 상환', 'TFRKPHN_vb_d_repay_desc': '추가경정예산을 짜서 전쟁 국채의 원금을 갚습니다.', 'TFRKPHN_vb_d_repay_tt': '유동성 §Y20§!을 씁니다.\\n전쟁 빚 §G-15§!',
'TFRKPHN_vb_d_vet': '보훈 예산 증액', 'TFRKPHN_vb_d_vet_desc': '전사자 유족 연금과 부상 장병 치료비를 늘립니다.', 'TFRKPHN_vb_d_vet_tt': '보훈 부담 §G-15§!, 전쟁 빚 §R+4§!, 예비역 장성들의 목소리 §G-3§!',
'TFRKPHN_vb_d_tw': '대만 재건 분담금', 'TFRKPHN_vb_d_tw_desc': '전쟁 때 한 약속대로 대만 재건 기금에 분담금을 냅니다.', 'TFRKPHN_vb_d_tw_tt': '대만 재건 약속 §G-15§!, 전쟁 빚 §R+5§!',
'TFRKPHN_vb_d_cn': '베이징과 무역 협상', 'TFRKPHN_vb_d_cn_desc': '통관을 멈춘 중국과 무역 협상을 엽니다. 지지층과 예비역들은 반발합니다.', 'TFRKPHN_vb_d_cn_tt': '중국의 보복 §G-20§!\\n힘의 균형 총리 쪽으로 §Y5§!\\n예비역 장성들의 목소리 §R+4§!',
'TFRKPHN_vb_d_rate': '기준금리 인상', 'TFRKPHN_vb_d_rate_desc': '한국은행과 협의해 금리를 올려 물가를 잡습니다. 나라 빚의 이자도 함께 오릅니다.', 'TFRKPHN_vb_d_rate_tt': '물가 §G-12§!, 전쟁 빚 §R+3§!',
'TFRKPHN_gn_d_rule': '장성 인사 원칙을 지킨다', 'TFRKPHN_gn_d_rule_desc': '전공보다 원칙대로 장성 인사를 합니다. 승전 지휘관들은 서운해합니다.', 'TFRKPHN_gn_d_rule_tt': '예비역 장성들의 목소리 §G-10§!',
'TFRKPHN_gn_d_dinner': '보훈 단체와 만찬', 'TFRKPHN_gn_d_dinner_desc': '보훈 단체 대표들을 불러 요구를 듣습니다.', 'TFRKPHN_gn_d_dinner_tt': '예비역 장성들의 목소리 §G-5§!, 보훈 부담 §G-5§!',
'TFRKPHN_gn_d_nominate': '승전 장성을 공천한다', 'TFRKPHN_gn_d_nominate_desc': '이름난 승전 지휘관들을 여당 후보로 세웁니다. 대통령 쪽 세력이 커집니다.', 'TFRKPHN_gn_d_nominate_tt': '예비역 장성들의 목소리 §R+10§!\\n힘의 균형 대통령 쪽으로 §Y5§!',
'TFRKPHN_pq_d_meet': '[TFRKPHN_pq_rot1_t]', 'TFRKPHN_pq_d_meet_desc': '[TFRKPHN_pq_rot1_d]', 'TFRKPHN_pq_d_meet_tt': '관계 §G+8§!',
'TFRKPHN_pq_d_delegate': '[TFRKPHN_pq_rot2_t]', 'TFRKPHN_pq_d_delegate_desc': '[TFRKPHN_pq_rot2_d]', 'TFRKPHN_pq_d_delegate_tt': '힘의 균형 총리 쪽으로 §Y12§!, 관계 §G+5§!',
'TFRKPHN_pq_d_direct': '[TFRKPHN_pq_rot3_t]', 'TFRKPHN_pq_d_direct_desc': '[TFRKPHN_pq_rot3_d]', 'TFRKPHN_pq_d_direct_tt': '힘의 균형 대통령 쪽으로 §Y12§!, 관계 §R-6§!',
'TFRKPHN_pq_d_staff': '총리실 인사에 손댄다', 'TFRKPHN_pq_d_staff_desc': '총리실 간부를 대통령실 출신으로 바꿉니다.', 'TFRKPHN_pq_d_staff_tt': '힘의 균형 대통령 쪽으로 §Y15§!, 관계 §R-12§!',
'TFRKPHN_bl_d_info': '표결 현황', 'TFRKPHN_bl_d_info_desc': '지금 토론 중인 법안의 표 계산입니다.', 'TFRKPHN_bl_d_info_tt': '§Y[TFRKPHN_bl_name]§!: 찬성 예상 §Y[?TFRKPHN_bl_yes|0]§!석, 가결에 [?TFRKPHN_bl_need|0]석. 표결까지 [?TFRKPHN_bl_days|0]일.',
'TFRKPHN_bl_d_whip': '여당 의원 단속', 'TFRKPHN_bl_d_whip_desc': '원내대표가 이탈하려는 여당 의원들을 한 사람씩 만납니다.', 'TFRKPHN_bl_d_whip_tt': '국민의힘 찬성 비율 §G+8%§!',
'TFRKPHN_bl_d_dp': '민주당 원내대표와 협상', 'TFRKPHN_bl_d_dp_desc': '법안 일부를 양보하고 민주당 표를 얻습니다. 지지층은 야합이라고 반발합니다.', 'TFRKPHN_bl_d_dp_tt': '민주당 찬성 비율 §G+12%§!',
'TFRKPHN_bl_d_small': '군소 정당과 무소속 설득', 'TFRKPHN_bl_d_small_desc': '군소 정당과 무소속 의원들의 지역 예산 요구를 들어줍니다.', 'TFRKPHN_bl_d_small_tt': '국민의힘과 민주당을 뺀 정당과 무소속의 찬성 비율 §G+12%§!',
'TFRKPHN_bl_d_pm': '총리를 국회로 보낸다', 'TFRKPHN_bl_d_pm_desc': '이인제 총리가 의원들을 직접 설득합니다.', 'TFRKPHN_bl_d_pm_tt': '모든 정당의 찬성 비율 §G+4%§!\\n힘의 균형 총리 쪽으로 §Y4§!',
'TFRKPHN_bl_need_rel_tt': '총리와의 관계 §Y40§! 이상',
'TFRKPHN_bl_d_tv': '대국민 담화', 'TFRKPHN_bl_d_tv_desc': '대통령이 텔레비전에 나와 법안의 필요를 설명합니다.', 'TFRKPHN_bl_d_tv_tt': '모든 정당의 찬성 비율 §G+5%§!',
'TFRKPHN_gs_d_talk': '노사정 대화', 'TFRKPHN_gs_d_talk_desc': '노동계와 경영계 대표를 한자리에 부릅니다.', 'TFRKPHN_gs_d_talk_tt': '투쟁 열기 §G-10§!, 노동계의 힘 §R+2§!',
'TFRKPHN_gs_d_media': '언론에 호소', 'TFRKPHN_gs_d_media_desc': '파업으로 생긴 수출 손실을 연일 알립니다.', 'TFRKPHN_gs_d_media_tt': '노동계의 힘 §G-5§!, 투쟁 열기 §R+3§!',
'TFRKPHN_gs_d_ban': '집회 금지 통고', 'TFRKPHN_gs_d_ban_desc': '도심 대규모 집회를 금지합니다.', 'TFRKPHN_gs_d_ban_tt': '노동계의 힘 §G-10§!, 투쟁 열기 §R+10§!',
'TFRKPHN_gs_d_wage': '전시 임금 일부 보전', 'TFRKPHN_gs_d_wage_desc': '전쟁 동안 묶었던 임금의 일부를 세금 공제로 돌려줍니다.', 'TFRKPHN_gs_d_wage_tt': '유동성 §Y15§!를 씁니다.\\n투쟁 열기 §G-12§!, 전쟁 빚 §R+4§!',
'TFRKPHN_gs_d_police': '공권력 투입', 'TFRKPHN_gs_d_police_desc': '점거 농성 중인 사업장에 경찰을 들여보냅니다.', 'TFRKPHN_gs_d_police_tt': '노동계의 힘 §G-20§!, 투쟁 열기 §R+15§!',
'TFRKPHN_vb_mod': '승리의 청구서', 'TFRKPHN_pq_mod': '청와대와 총리공관', 'TFRKPHN_gn_mod': '예비역 장성들', 'TFRKPHN_gs_mod': '총파업',
'TFRKPHN_gs_scar': '가라앉지 않은 분노', 'TFRKPHN_gs_stall': '멈춰 선 공장', 'TFRKPHN_gs_deal': '노사정 대타협',
'TFRKPHN_tnoh_start_tt': '결정 탭 §Y승리의 청구서§!, §Y청와대와 총리공관§!, §Y국회 본회의§!이 열립니다.',
'TFRKPHN_tnoh_bill_tt': '전쟁 빚, 보훈 부담, 대만 재건 약속, 중국의 보복, 물가가 §Y승리의 청구서§! 탭에 남습니다.',
'TFRKPHN_tnoh_gs_warn_tt': '§R노동계가 반발합니다.§!',
'TFRKPHN_tnoh_gs_start_tt': '결정 탭 §Y총파업§!이 열립니다.',
'TFRKPHN_tnoh_gn_up5_tt': '예비역 장성들의 목소리 §R+5§!',
'TFRKPHN_tnoh_gn_m10_tt': '예비역 장성들의 목소리 §G-10§!',
'TFRKPHN_tnoh_gn_ppp_tt': '예비역 장성들이 여당에 들어옵니다.\\n힘의 균형 대통령 쪽으로 §Y10§!',
'TFRKPHN_tnoh_gn_party_tt': '예비역 장성들이 따로 정치 결사를 꾸립니다.',
'TFRKPHN_tnoh_pq_p5_tt': '힘의 균형 총리 쪽으로 §Y5§!',
'TFRKPHN_tnoh_pq_m5_tt': '힘의 균형 대통령 쪽으로 §Y5§!',
'TFRKPHN_tnoh_lee_out_tt': '§R이인제 총리가 물러납니다.§! 2027년 전당대회에서 이인제는 후보가 될 수 없습니다.',
'TFRKPHN_tnoh_lee_heir_tt': '2027년 전당대회에서 이인제가 후보가 되기 쉬워집니다.\\n관계 §G+10§!',
'TFRKPHN_tnoh_pq_r30b10_tt': '관계 §G+30§!, 힘의 균형 총리 쪽으로 §Y10§!',
'TFRKPHN_tnoh_pq_b20r15_tt': '힘의 균형 대통령 쪽으로 §Y20§!, 관계 §R-15§!',
'TFRKPHN_tnoh_pq_b20_tt': '힘의 균형 총리 쪽으로 §Y20§!',
'TFRKPHN_tnoh_pq_r10_tt': '관계 §R-10§!',
'TFRKPHN_tnoh_bl_fail_tt': '이 법안은 결정 탭 §Y국회 본회의§!에서 90일 뒤 다시 발의할 수 있습니다.',
'TFRKPHN_tnoh_debt_m10_tt': '전쟁 빚 §G-10§!',
'TFRKPHN_tnoh_debt_p10_tt': '전쟁 빚 §R+10§!',
'TFRKPHN_tnoh_g7_tt': '전쟁 빚, 물가, 중국의 보복이 모두 §Y40§! 아래면 §GG7 선진국§!, 아니면 §RG7의 문턱§!에 그칩니다.',
'TFRKPHN_tnoh_zero_tt': '전쟁 빚이 §Y15§! 아래면 §G채무 제로§!, 아니면 §R빚은 남았다§!에 그칩니다.',
'TFRKPHN_bl_name_0': '없음', 'TFRKPHN_bl_name_1': '노동개혁 3법', 'TFRKPHN_bl_name_2': '병역법 개정안', 'TFRKPHN_bl_name_3': '법인세법 개정안', 'TFRKPHN_bl_name_4': '토지임대부 주택 특별법', 'TFRKPHN_bl_name_5': '군 가산점 부활법',
}
names = {1: '노동개혁 3법', 2: '병역법 개정안', 3: '법인세법 개정안', 4: '토지임대부 주택 특별법', 5: '군 가산점 부활법'}
for n, nm in names.items():
    X[f'TFRKPHN_bl_submit_{n}_tt'] = f'§Y{nm}§!을 국회에 발의합니다. 아래 효과는 본회의에서 가결되어야 생깁니다.'
    X[f'TFRKPHN_bl_d_re{n}'] = f'{nm} 재발의'
    X[f'TFRKPHN_bl_d_re{n}_desc'] = f'부결된 {nm}을 고쳐 다시 올립니다.'
X.update({'TFRKPHN_pq_status_1': '두 사람의 관계: §G굳건함§!', 'TFRKPHN_pq_status_2': '두 사람의 관계: §B협력적§!', 'TFRKPHN_pq_status_3': '두 사람의 관계: §W그럭저럭§!', 'TFRKPHN_pq_status_4': '두 사람의 관계: §Y팽팽함§!', 'TFRKPHN_pq_status_5': '두 사람의 관계: §O위태로움§!', 'TFRKPHN_pq_status_6': '두 사람의 관계: §R무너짐§!', 'TFRKPHN_pq_dom_hong': '지금은 §Y홍준표 대통령§!이 국정을 쥐고 있습니다.', 'TFRKPHN_pq_dom_lee': '지금은 §Y이인제 총리§!가 국정을 쥐고 있습니다.', 'TFRKPHN_pq_dom_mid': '국정의 주도권은 §Y다투는 중§!입니다.', 'TFRKPHN_pq_crisis': '지도부의 위기', 'TFRKPHN_pq_crisis_desc': '대통령과 총리 사이가 무너졌습니다. 60일 안에 관계를 되살리지 못하면 총리가 사표를 냅니다.', 'TFRKPHN_pq_crisis_ok_tt': '관계 §Y35§! 이상', 'TFRKPHN_pq_crisis_good_tt': '두 사람이 §G다시 손을 잡습니다§!.', 'TFRKPHN_pq_crisis_fail_tt': '§R이인제 총리가 사표를 냅니다.§!', 'TFRKPHN_pq_rot1_0_t': '주례 회동', 'TFRKPHN_pq_rot1_0_d': '대통령과 총리가 매주 한 번 만나 국정을 나눕니다.', 'TFRKPHN_pq_rot1_1_t': '함께 해외 정상을 맞는다', 'TFRKPHN_pq_rot1_1_d': '방한한 정상의 만찬에 대통령과 총리가 나란히 앉습니다.', 'TFRKPHN_pq_rot1_2_t': '시도지사 간담회', 'TFRKPHN_pq_rot1_2_d': '대통령과 총리가 함께 시도지사들의 요구를 듣습니다.', 'TFRKPHN_pq_rot1_3_t': '공동 기자회견', 'TFRKPHN_pq_rot1_3_d': '두 사람이 한 연단에 서서 남은 임기의 국정 과제를 밝힙니다.', 'TFRKPHN_pq_rot2_0_t': '책임총리에게 맡긴다', 'TFRKPHN_pq_rot2_0_d': '경제 부처 운영을 총리에게 맡기고 대통령은 외교와 안보에 힘을 쏟습니다.', 'TFRKPHN_pq_rot2_1_t': '총리가 경제 장관 회의를 연다', 'TFRKPHN_pq_rot2_1_d': '물가와 국채 대책을 총리가 직접 정리해 발표합니다.', 'TFRKPHN_pq_rot2_2_t': '총리가 재계를 만난다', 'TFRKPHN_pq_rot2_2_d': '총리가 경제단체장들을 공관으로 불러 투자 계획을 묻습니다.', 'TFRKPHN_pq_rot2_3_t': '총리가 충청을 돈다', 'TFRKPHN_pq_rot2_3_d': '총리가 고향 충청의 공단과 시장을 돌며 민심을 듣습니다.', 'TFRKPHN_pq_rot3_0_t': '대통령이 직접 챙긴다', 'TFRKPHN_pq_rot3_0_d': '대통령이 경제 장관 회의를 직접 주재합니다.', 'TFRKPHN_pq_rot3_1_t': '대통령의 국정 연설', 'TFRKPHN_pq_rot3_1_d': '대통령이 국회 연단에서 승전 뒤의 국정 방향을 밝힙니다. 총리는 객석에 앉습니다.', 'TFRKPHN_pq_rot3_2_t': '참전 부대 순방', 'TFRKPHN_pq_rot3_2_d': '대통령이 승전 부대를 찾아가 장병들과 식사를 합니다.', 'TFRKPHN_pq_rot3_3_t': '여당 지도부와 만찬', 'TFRKPHN_pq_rot3_3_d': '대통령이 여당 지도부를 불러 다음 국회 일정을 직접 짭니다.'})
X['TFRKPHN_tnoh_inh_more_tt']='승리의 청구서에 전쟁 빚이 많이 남아 갚을 국채 §R+20§!'
X['TFRKPHN_tnoh_inh_less_tt']='승리의 청구서의 전쟁 빚을 많이 갚아 갚을 국채 §G-20§!'
for k, v in X.items(): L.append(f' {k}:0 "{v}"')
W('localisation/korean/TFRKPHN_tnoh_l_korean.yml', '\n'.join(L) + '\n', bom=True)
print('ok')
