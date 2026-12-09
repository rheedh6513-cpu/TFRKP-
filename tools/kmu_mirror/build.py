# -*- coding: utf-8 -*-
# [안내] 김문수 쪽 거울 인물과 최악의 엔딩 둘 (사용자 2026-12-09 20시 8분, 20시 10분).
#  거울 인물은 김문수의 지난 이상을 상징한다.
#   레흐 바웬사 = 노동자의 연대. 1980년 그단스크 파업과 연대노조. 같은 해 김문수는 구로공단 노조위원장으로 처음 구속.
#     1981년 계엄 때 연행, 1990년 대통령, 1995년 지지율 십 퍼센트 남짓에서 옛 공산당 각료 출신 후보에게 결선 패배.
#   살리 베리샤 = 전향과 반공 자유민주주의. 노동당(공산당) 당원이던 심장 전문의가 1990년 12월 학생 시위 첫날 합류, 민주당의 얼굴,
#     1992년 첫 비공산계 대통령. 1997년 피라미드 금융 붕괴, 이른 비상사태 선포, 무기고 약탈, 그해 7월 퇴임.
#     김문수는 1990년 민중당, 1992년 총선 참패, 동구권 붕괴를 보며 전향, 1994년 "혁명의 시대는 갔다"며 민자당 입당.
#  거울 사건 (김문수 정부 동안)
#   7694 그단스크에서 온 손님 (120일 뒤)  7695 티라나에서 온 의사 (나랏빚 40 이상)  7696 서랍 속의 계획 (노동자 지지 40 아래)
#  대통령제 국민투표(7291)에서 길을 정한다. 우선순위: 폴란드식 > 알바니아식 > 야인 > 기존.
#   폴란드식 계엄 TFRKPHN_kmu_ml_path: 노동자 지지 30 아래이고 광장 열기 60 이상, 또는 계엄안에 서명했고 노동자 지지 40 아래
#     km0 총파업(7700) -> km1 십이월 십삼일(7701) -> km2 겨울 공장(7702, 엔딩. 정권은 남는다)
#   알바니아식 붕괴 TFRKPHN_kmu_alb_path: 국민투표에서 지고 나랏빚 80 이상
#     ka0 우체국 앞의 줄(7697) -> ka1 비상사태(7698) -> ka2 티라나처럼(7699, 엔딩. 우원식 과도 정부)
#  실존 인물에게 범죄를 지우지 않는다. 바웬사와 베리샤의 말은 꾸민 대사이고, 그들이 실제로 겪은 일만 이야기한다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rd(p): return open(R + p, encoding='utf-8').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 김문수 쪽 거울 인물(바웬사, 베리샤)과 최악의 엔딩 둘. tools/kmu_mirror/build.py 가 만든다.\n'
GAW = 'OR = { has_global_flag = PRC_japanese_gaw_victory_global has_country_flag = TFRKPHN_gaw_end_test }'
def lab(n): return f'add_to_variable = {{ TFRKPHN_kv_labor = {n} }} clamp_variable = {{ var = TFRKPHN_kv_labor min = 0 max = 100 }}'
def cr(n): return f'if = {{ limit = {{ has_variable = TFRKPHN_cr }} add_to_variable = {{ TFRKPHN_cr = {n} }} clamp_variable = {{ var = TFRKPHN_cr min = 0 max = 100 }} }}'
def debt(n): return f'add_to_variable = {{ TFRKPHN_kb_debt = {n} }} clamp_variable = {{ var = TFRKPHN_kb_debt min = 0 max = 200 }}'
REF = 'if = { limit = { has_country_flag = TFRKPHN_kv_init } TFRKPHN_kv_refresh = yes } if = { limit = { has_variable = TFRKPHN_cr } TFRKPHN_cr_refresh = yes }'
FALL = ('hidden_effect = { set_country_flag = TFRKPHN_cho2_end set_country_flag = TFRKPHN_kjt_fallen set_country_flag = TFRKPHN_kmu_alb_end clr_country_flag = TFRKPHN_kmu_pres '
        'if = { limit = { NOT = { has_character = KOR_TFRKPHN_woo_won_shik_char } } recruit_character = KOR_TFRKPHN_woo_won_shik_char } '
        'set_politics = { ruling_party = social_liberal elections_allowed = yes } KOR_TFRKPHN_woo_won_shik_char = { promote_character = cooperative_democracy_liberal } '
        'clr_country_flag = TFRKPHN_kjt_pres TFRKPHN_hjr_coalition_set = yes TFRKPHN_hjr_coalition_partners = yes }')
TRIG = 'trigger = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_cho2_end } }'

# id: (제목, 그림, 본문, [(선택지 이름, 효과, 숨은 효과, 툴팁)], 조건 줄)
EV = {
 7694: ('그단스크에서 온 손님', 'GFX_TFRKPHN_ph_7287',
  '1980년 여름, 그단스크 조선소의 전기공 레흐 바웬사가 파업을 이끌어 공산 국가 안에 처음으로 독립 노조를 세웠다. 같은 해 서울에서는 구로공단에서 노조위원장을 하던 서른 살의 김문수가 처음 구속됐다. 감옥에서 나온 뒤 그는 야학 칠판 귀퉁이에 연대라는 두 글자를 써 두곤 했다. 노동자가 스스로 뭉치면 국가도 물러선다는 것을 그 먼 나라의 조선소가 보여 주었다고 그는 믿었다.\n\n'
  '그 바웬사가 봄에 서울에 왔다. 여든을 훌쩍 넘긴 그는 지팡이를 짚고 공항 계단을 내려왔다. 김문수는 그를 청와대가 아니라 구로의 공장 식당으로 데려갔다. 노동자 출신 대통령 두 사람이 식판을 앞에 두고 마주 앉은 사진이 이튿날 신문 1면에 실렸다.\n\n'
  '바웬사는 대통령이 된 뒤의 이야기를 했다. 1995년 다시 선거에 나섰을 때 그의 지지율은 십 퍼센트 남짓까지 떨어져 있었다. 실업은 늘었고, 함께 싸웠던 동지들은 여러 정당으로 갈라져 서로를 탓했다. 그는 결선에서 옛 공산당 각료 출신의 젊은 후보에게 졌다.\n\n'
  '「노조를 만든 사람이 대통령이 되면, 노조가 제일 먼저 등을 돌립니다. 그다음은 같이 싸웠던 동지들이고요. 그래도 칠판에 썼던 그 두 글자는 지우지 마십시오. 대통령은 한 번이지만 그 글자는 평생입니다.」',
  [('칠판의 두 글자를 지키겠다고 답한다.', '', f'set_country_flag = TFRKPHN_kmu_chalk {lab(6)} {cr(3)}', '노동자 지지 §G+6§!\\n광장 열기 §R+3§! (강경파가 반발합니다)'),
   ('대통령은 다르다고 답한다.', '', f'{lab(-4)} {cr(-2)}', '노동자 지지 §R-4§!\\n광장 열기 §G-2§!')]),
 7695: ('티라나에서 온 의사', 'GFX_TFRKPHN_ph_7289',
  '1990년 12월, 알바니아 티라나의 대학가에서 학생 시위가 시작된 첫날, 심장 전문의 살리 베리샤가 그 대열에 섰다. 그는 스무 해 가까이 노동당, 그러니까 그 나라 공산당의 당원이었다. 그는 곧 새로 세워진 민주당의 얼굴이 되었고, 1992년 알바니아의 첫 비공산계 대통령이 되었다.\n\n'
  '같은 무렵 김문수는 민중당을 세웠다가 총선에서 참패했다. 소련과 동유럽이 무너지는 것을 지켜보던 그는 1994년 혁명의 시대는 갔다는 말을 남기고 보수 정당에 들어갔다. 그 시절 그는 공산당원에서 자유의 투사가 된 유럽 끝 작은 나라의 의사 이야기를 신문에서 오려 두었다. 사람은 생각을 바꿀 수 있고, 바꾼 생각으로 나라를 세울 수 있다는 증거 같았다.\n\n'
  '그 베리샤가 서울의 경제 포럼에 연사로 왔다. 김문수는 포럼이 끝난 뒤 그를 따로 만났다. 탁자 위에는 정부가 그해 내놓은 재건 채권 안내서가 놓여 있었다. 다리와 공항과 반값 아파트를 지을 돈을 국민에게서 직접 빌리는 채권이었고, 이자는 은행 예금의 세 배였다.\n\n'
  '베리샤는 이자율 위에 손가락을 올려놓고 1997년 이야기를 했다. 한 달에 원금의 곱절 가까운 이자를 약속하던 투자 회사들이 줄줄이 무너졌고, 국민 절반 넘게 돈을 잃었다. 그는 서둘러 비상사태를 선포했고, 남부의 무기고가 털렸고, 그해 여름 대통령 자리에서 내려왔다. 「그때 사람들은 제가 너무 빨리 군대를 불렀다고 했습니다. 지금도 그 말을 생각합니다.」',
  [('채권 판매를 멈춘다.', 'add_political_power = -75 add_stability = -0.02', debt(-10), '나랏빚 §G-10§!'),
   ('판매를 늘린다.', 'add_stability = 0.03', debt(10), '나랏빚 §R+10§! (80을 넘긴 채 국민투표에서 지면 §R알바니아식 붕괴§!)')]),
 7696: ('서랍 속의 계획', 'GFX_TFRKPHN_ph_7290',
  '금속노조가 다음 달 총파업 날짜를 발표한 날, 국무총리가 국방부 장관과 함께 청와대를 찾았다. 두 사람이 내민 서류의 제목은 국가 비상 대비 계획이었다. 첫 장에는 비상계엄이라는 말이 한 번도 나오지 않았지만, 셋째 장부터는 모든 문장이 그 말을 피해 가며 바로 그것을 설명하고 있었다.\n\n'
  '계획은 꼼꼼했다. 총파업 전날 자정에 방송을 내보낸다. 노조 간부 명단은 이미 정리돼 있다. 공단으로 들어가는 도로에는 장갑차를 세운다. 전화와 인터넷은 공단 지역부터 끊는다. 김문수는 명단 첫 장에서 이름 몇 개를 알아보았다. 젊은 날 같은 공장에서 일하던 사람들의 아들딸이었다.\n\n'
  '그날 밤 그는 서재에서 바웬사가 두고 간 책을 꺼냈다. 1981년 12월 13일 새벽, 폴란드 텔레비전에서 장군 한 사람이 계엄을 선포하던 장면이 사진으로 실려 있었다. 그 밤 연대노조 사람 수천 명이 집에서 끌려나갔고, 바웬사도 그 가운데 하나였다. 사흘 뒤 한 탄광에서는 파업하던 광부 아홉 명이 총에 맞아 숨졌다.\n\n'
  '총리는 서명을 미리 받아 두고 싶어 했다. 쓰지 않을 수도 있는 서명이라고 했다.',
  [('서랍에 넣고 서명하지 않는다.', '', f'{lab(4)} {cr(2)}', '노동자 지지 §G+4§!\\n광장 열기 §R+2§!'),
   ('서명해 둔다.', '', f'set_country_flag = TFRKPHN_kmu_ml_signed {lab(-6)} {cr(5)}', '노동자 지지 §R-6§!\\n광장 열기 §R+5§!\\n§R노동자 지지가 40 아래로 내려가면 계엄으로 갑니다.§!')]),
 7697: ('우체국 앞의 줄', 'GFX_TFRKPHN_ph_7299',
  '국민투표가 끝나고 한 달 뒤, 재건 채권의 석 달 치 이자가 제날짜에 나가지 않았다. 재정경제부는 전산 문제라고 발표했다. 그다음 주에는 원금 상환이 미뤄졌다. 지방 우체국 앞에 다시 줄이 섰다. 이번에는 채권을 사려는 줄이 아니라 돈을 돌려받으려는 줄이었다.\n\n'
  '채권은 생각보다 넓게 퍼져 있었다. 공단의 노동자들은 퇴직금을, 시장 상인들은 가게 보증금을, 전역병들은 정착금을 넣었다. 정부는 망하지 않는다는 문장이 안내서 첫 장에 적혀 있었고, 사람들은 그 문장을 믿었다.\n\n'
  '은행은 하루 인출 한도를 정했다. 우체국 창구는 오후 두 시면 닫혔다. 사흘째 되는 날 창원의 한 우체국 유리문이 깨졌고, 나흘째에는 여수와 목포의 시청 앞에 사람들이 모였다. 국민투표에서 진 정부는 그 줄 앞에서 무엇을 약속해야 할지 몰랐다.\n\n'
  '김문수는 텔레비전에서 줄 서 있는 사람들의 얼굴을 오래 보았다. 그 얼굴들은 몇 해 전 공장 식당에서 떡국을 같이 먹던 얼굴들과 다르지 않았다. 그는 서랍에서 오래전에 오려 둔 신문 기사를 꺼냈다가 다시 넣었다.',
  [('인출 한도를 정한다.', 'add_stability = -0.05', '', '')]),
 7698: ('비상사태', 'GFX_TFRKPHN_ph_7306',
  '시위는 남쪽에서 북쪽으로 올라왔다. 여수와 목포, 통영과 거제의 시청이 차례로 불탔다. 사흘 만에 남해안 도시의 경찰서 여러 곳이 비었다. 경찰관들은 제복을 벗고 집으로 갔다. 정부는 국가비상사태를 선포했다.\n\n'
  '비상사태가 선포된 그날 밤, 남해안의 예비군 무기고 열한 곳이 털렸다. 경비병들은 문을 막지 않았다. 이튿날 아침 어촌 마을의 청년들이 소총을 메고 국도에 검문소를 세웠다. 그들은 정부 편도 시위대 편도 아니었다. 채권 돈을 돌려받을 때까지 길을 막겠다고 했다.\n\n'
  '외국 대사관들은 자국민에게 철수를 권고했다. 부산과 여수 앞바다에 외국 군함이 떠서 헬기로 사람들을 실어 날랐다. 저녁 뉴스는 그 헬기 장면을 내보내지 않았지만 사람들은 휴대전화로 그것을 보았다.\n\n'
  '국무회의에서 강경파 총리는 군을 남쪽으로 내려보내자고 했다. 김문수는 베리샤가 탁자 위 이자율에 손가락을 올려놓던 장면을 떠올렸다. 사람들은 제가 너무 빨리 군대를 불렀다고 했습니다.',
  [('군을 내려보내지 않는다.', 'add_stability = -0.08', '', '')]),
 7699: ('티라나처럼', 'GFX_TFRKPHN_ph_7304',
  '김문수는 사임 담화에서 채권 이야기를 맨 먼저 했다. 정부가 국민에게 한 약속을 지키지 못했다고 했다. 정부는 망하지 않는다는 문장을 안내서에 넣으라고 한 것은 자신이었다고 했다. 담화는 칠 분이었다. 그는 담화를 마치고 청와대를 나와 경기도의 옛집으로 내려갔다.\n\n'
  '국회는 여야를 가리지 않고 거국 내각을 꾸렸다. 과도 총리는 우원식 전 국회의장이 맡았다. 과도 정부는 석 달 안에 총선을 치르겠다고 발표했고, 채권 상환 일정을 다시 짜는 협상을 시작했다. 남해안의 검문소는 그 뒤로도 여름 내내 남아 있었다.\n\n'
  '털린 소총은 일만 정이 넘었다. 과도 정부는 소총을 반납하면 쌀 한 가마를 주겠다고 했다. 첫 달에 돌아온 소총은 천 정이 안 됐다. 어촌의 청년들은 소총을 창고에 넣어 두고 다시 배를 탔다. 다음에 또 약속이 깨지면 꺼내겠다고 했다.\n\n'
  '옛집에 내려간 첫날 밤 김문수는 서랍에서 오래된 신문 기사 한 장을 꺼냈다. 공산당원이던 의사가 자유의 투사가 되었다는 기사였다. 그는 그것을 오래 읽다가 찢지 않고 다시 접어 넣었다. 외신들은 이 일을 아드리아해 끝의 작은 나라에 빗댔고, 기사 끝에는 대개 같은 문장이 붙었다. 약속이 무너지는 데는 사흘이면 충분했다.',
  [('옛집으로 내려간다.', 'add_stability = -0.10', FALL, '§R나라가 무너지고, 우원식 과도 정부가 들어섭니다.§!')]),
 7700: ('총파업', 'GFX_TFRKPHN_ph_7302',
  '금속노조가 총파업을 시작한 날 아침, 울산과 창원과 거제의 공장 굴뚝에서 연기가 멈췄다. 조선소 노동자들은 도크 위에 현수막을 걸었다. 우리는 김문수를 믿었다. 현수막 귀퉁이에는 그가 젊은 날 야학 칠판에 쓰던 두 글자, 연대가 작게 적혀 있었다.\n\n'
  '파업은 사흘 만에 화물과 철도로 번졌다. 항구에 컨테이너가 쌓였고 편의점 진열대가 비기 시작했다. 광장 단체들은 청와대 앞에서 파업을 끝내라고 외쳤고, 강경파 의원들은 국회에서 대통령이 결단하지 않으면 당이 결단하겠다고 말했다.\n\n'
  '김문수는 노조 위원장에게 전화를 걸었다. 위원장은 받지 않았다. 대신 위원장이 그날 오후 도크 위에서 한 연설이 저녁 뉴스에 나왔다. 대통령은 우리 편이었던 적이 있다. 지금 그는 누구 편인가.\n\n'
  '그날 밤 총리가 서랍 속의 계획을 다시 가져왔다. 이번에는 첫 장에 날짜가 적혀 있었다. 십이월 십삼일. 김문수는 그 날짜를 오래 들여다보았다. 바웬사가 두고 간 책에 실린 날짜와 같았다.',
  [('서류를 받는다.', 'add_stability = -0.05', '', '')]),
 7701: ('십이월 십삼일', 'GFX_TFRKPHN_ph_7290',
  '자정에 모든 방송사의 화면이 한꺼번에 바뀌었다. 국무총리가 군복 차림의 국방부 장관 옆에 서서 비상계엄을 선포했다. 이어 대통령의 서명이 담긴 문서가 화면에 비쳤다. 공단 지역의 전화와 인터넷은 그보다 십 분 먼저 끊겨 있었다.\n\n'
  '새벽 사이 노조 간부 사천여 명이 집에서 연행됐다. 체육관과 연수원이 임시 수용소가 되었다. 아침이 되자 울산과 거제로 들어가는 도로마다 장갑차가 섰고, 조선소 도크 위의 현수막은 군인들이 걷어 냈다. 사흘 뒤 창원의 한 공장에서 농성하던 노동자들과 진압 부대가 맞섰고, 그날 저녁 여러 사람이 병원으로 실려 갔다.\n\n'
  '김문수는 그 사흘 동안 청와대 밖으로 나가지 않았다. 담화도 내지 않았다. 국무회의는 총리가 열었고, 계엄사령관이 매일 아침 브리핑을 했다. 대통령 일정표에는 아무것도 적혀 있지 않았다.\n\n'
  '나흘째 되는 날 폴란드에서 짧은 편지가 한 통 왔다. 보낸 사람은 레흐 바웬사였다. 편지에는 날짜 하나와 문장 하나만 적혀 있었다. 1981년 12월 13일. 저는 그날 밤 끌려간 쪽이었습니다.',
  [('편지를 서랍에 넣는다.', 'add_stability = -0.05 add_war_support = 0.05', '', '')]),
 7702: ('겨울 공장', 'GFX_TFRKPHN_ph_7303',
  '계엄은 두 해 가까이 이어졌다. 공장은 다시 돌았지만 노조는 없어졌다. 해산된 노조의 간부들은 풀려난 뒤에도 공장으로 돌아가지 못했다. 그들은 교회 지하실과 대학 동아리방에서 소식지를 찍었다. 소식지 맨 위에는 매번 같은 두 글자가 들어갔다. 연대.\n\n'
  '김문수는 임기를 마쳤다. 계엄을 거두는 날 그는 짧은 담화에서 나라가 무너지는 것을 막았다고 했다. 같은 날 구로의 공장 식당에는 그가 앉던 자리에 아무도 앉지 않았다. 식당 아주머니는 그날 떡국을 끓이지 않았다.\n\n'
  '외신은 이 일을 오래전 폴란드에 빗댔다. 노동자의 이름으로 다스리겠다던 정부가 노동자에게 군대를 보낸 일이었다. 폴란드에서는 그로부터 여덟 해 뒤에 정부와 노조가 둥근 탁자에 마주 앉았다. 한국에서 그 탁자가 언제 놓일지는 아무도 몰랐다.\n\n'
  '그해 겨울 어느 야학의 칠판 귀퉁이에 누군가 두 글자를 써 놓았다. 다음 날 아침 그 글자는 지워져 있었다. 그다음 날 아침에는 다시 적혀 있었다.',
  [('계엄을 거둔다.', 'add_stability = -0.08 add_war_support = 0.05 add_political_power = -50',
    'hidden_effect = { set_country_flag = TFRKPHN_cho2_end set_country_flag = TFRKPHN_kmu_ml_end }', '§R정권은 남지만 노조는 사라집니다.§!')]),
}
FIRE = {7694: 'days = 120', 7695: None, 7696: None}
FOC = [  # id, 이름, 설명, x, y, 선행, 사건, 길(첫 칸)
 ('km0', '총파업', '노동자 지지가 바닥나고 강경파가 광장을 쥐었습니다. 금속노조가 총파업에 들어갑니다.', 21, 22, 'TFRKPHN_cho_k27', 7700, 'TFRKPHN_kmu_ml_path'),
 ('km1', '십이월 십삼일', '자정에 계엄이 선포됩니다. 1981년 폴란드처럼.', 21, 23, 'TFRKPHN_cho_km0', 7701, None),
 ('km2', '겨울 공장', '정권은 남고, 노조는 사라집니다. 칠판의 두 글자만 남습니다.', 21, 24, 'TFRKPHN_cho_km1', 7702, None),
 ('ka0', '우체국 앞의 줄', '국민투표에서 졌고 나랏빚은 감당할 수 없습니다. 재건 채권 이자가 멈춥니다.', 26, 22, 'TFRKPHN_cho_k27', 7697, 'TFRKPHN_kmu_alb_path'),
 ('ka1', '비상사태', '남해안의 무기고가 털리고 외국 군함이 자국민을 실어 갑니다. 1997년 알바니아처럼.', 26, 23, 'TFRKPHN_cho_ka0', 7698, None),
 ('ka2', '티라나처럼', '김문수가 물러나고 거국 내각이 들어섭니다.', 26, 24, 'TFRKPHN_cho_ka1', 7699, None),
]

# ---- 이상을 되찾는 엔딩 (사용자 2026-12-09 20시 20분, 22분 "다로 하고 엔딩으로") ----
#  조건: 「그단스크에서 온 손님」에서 칠판을 지킨다고 답했고, 계엄안에 서명하지 않았고, 노동자 지지 60 이상, 나랏빚 60 미만.
#  국민투표 결과와 상관없이 다른 모든 길보다 먼저 온다.
#  kd0 칠판 앞으로(7703) -> kd1 둥근 탁자(7704) -> kd2 자유로운 선거: 노동자 지지 70 이상이면 7705 「자유로운 선거」(김문수가 이겨 민주 정부)
#  아니면 7706 「그단스크처럼」(바웬사처럼 근소하게 지고 정권이 평화롭게 넘어간다). 둘 다 엔딩.
DEM_WIN = ('hidden_effect = { set_country_flag = TFRKPHN_cho2_end set_country_flag = TFRKPHN_kmu_dem_end set_country_flag = TFRKPHN_kmu_dem_win '
           'set_politics = { ruling_party = conservative elections_allowed = yes } '
           'KOR_kim_moon_soo_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_kmu_desc ideology = korean_neoconservatism traits = { TFRKPHN_trait_leader_kmu } } promote_leader = yes } } }')
DEM_LOSE = ('hidden_effect = { set_country_flag = TFRKPHN_cho2_end set_country_flag = TFRKPHN_kmu_dem_end set_country_flag = TFRKPHN_kmu_dem_lose clr_country_flag = TFRKPHN_kmu_pres '
            'if = { limit = { NOT = { has_character = KOR_TFRKPHN_woo_won_shik_char } } recruit_character = KOR_TFRKPHN_woo_won_shik_char } '
            'set_politics = { ruling_party = social_liberal elections_allowed = yes } KOR_TFRKPHN_woo_won_shik_char = { promote_character = cooperative_democracy_liberal } }')
EV.update({
 7703: ('칠판 앞으로', 'GFX_TFRKPHN_ph_7284',
  '국민투표 결과가 나온 밤, 김문수는 청와대에 있지 않았다. 그는 수행원 한 명만 데리고 구로의 옛 야학 건물을 찾았다. 건물은 지금 동네 공부방으로 쓰이고 있었다. 불 꺼진 교실 칠판 귀퉁이에 누군가 분필로 써 둔 두 글자가 남아 있었다. 연대. 아이들이 장난으로 쓴 것인지, 오래전부터 지워지지 않고 이어져 온 것인지는 알 수 없었다.\n\n'
  '그는 교실 맨 뒷자리에 한 시간을 앉아 있었다. 바웬사가 공장 식당에서 한 말을 떠올렸고, 서랍 속에 넣어 둔 베리샤의 기사를 떠올렸다. 생각을 바꿔 나라를 세울 수 있다면, 다시 한 번 바꿀 수도 있을 것이었다.\n\n'
  '이튿날 아침 그는 국무회의를 직접 열었다. 첫 안건은 국무총리 해임이었다. 강경파 총리는 의결 정족수를 따졌고, 대통령은 기본법 조문을 읽었다. 대통령이 총리를 해임할 권한은 기본법을 만든 강경파가 남겨 둔 것이었다. 그들은 그 조항을 쓸 대통령이 나오리라고 생각하지 않았다.\n\n'
  '그날 오후 광장 단체들이 청와대 앞에 모였다. 확성기에서 한 단어가 되풀이됐다. 배신자. 김문수는 집무실 창으로 그 소리를 들었다. 전향하던 해 운동권의 옛 동지들에게서 처음 들었던 그 말이, 이번에는 반대편에서 들려왔다. 그는 그때도 지금도 대꾸하지 않았다.',
  [('총리를 해임한다.', 'add_stability = -0.05 add_political_power = 50', '', '')]),
 7704: ('둥근 탁자', 'GFX_TFRKPHN_ph_7286',
  '한 달 뒤 정부서울청사 대회의실에 둥근 탁자가 놓였다. 모서리가 없는 탁자는 가구 공방 세 곳에서 나눠 짜 맞춘 것이었다. 노조 대표, 야당 대표, 기본법 아래 해산됐던 정당의 옛 당직자, 해직 언론인, 대학 총장이 탁자에 둘러앉았다. 정부 쪽에는 대통령과 법무부 장관만 앉았다.\n\n'
  '회의는 석 달 동안 이어졌다. 기본법의 비상 명령 조항을 없애는 데 두 주, 해임 명단을 되돌리는 데 한 달, 방송사 주인을 바꾸는 법을 고치는 데 또 한 달이 걸렸다. 회의가 끝날 때마다 합의문 한 장이 나왔고, 저녁 뉴스는 그 한 장을 그대로 읽었다. 방송사들이 정부 발표문이 아닌 문서를 그대로 읽은 것은 몇 해 만이었다.\n\n'
  '탁자 밖에서는 다른 싸움이 있었다. 광장 단체들은 청사 앞에서 밤샘 농성을 벌였고, 강경파 의원들은 탄핵소추안을 준비했다. 계룡대의 조원진 전 대통령은 아무 말도 하지 않았다. 그 침묵이 더 무섭다고 쓴 신문이 있었다.\n\n'
  '마지막 주에 법무부 장관이 대통령에게 물었다. 강경파에게도 탁자에 자리 하나를 내주시겠습니까. 그들을 빼면 합의는 빨라지지만, 그들은 끝까지 이 탁자를 인정하지 않을 것입니다.',
  [('강경파의 자리는 없다.', 'add_stability = -0.05', f'{lab(6)}', '노동자 지지 §G+6§!\\n§Y노동자 지지가 70 이상이면 선거에서 이깁니다.§!'),
   ('강경파에게도 자리를 낸다.', 'add_stability = 0.05', f'{lab(-6)}', '노동자 지지 §R-6§!\\n§Y노동자 지지가 70 이상이면 선거에서 이깁니다.§!')]),
 7705: ('자유로운 선거', 'GFX_TFRKPHN_ph_7285',
  '기본법 아래 처음으로 공정한 선거가 치러졌다. 방송 토론은 세 번 열렸고, 해산됐던 정당들이 다시 후보를 냈다. 외국 선거 감시단은 보고서에 이번에는 자유롭고 공정했다는 문장을 넣었다. 보고서 끝에 단서 한 줄이 붙지 않은 것은 처음이었다.\n\n'
  '김문수는 오십일 퍼센트를 얻어 이겼다. 공단 지역과 경기도가 그를 다시 뽑았고, 대도시 청년들의 표는 여러 후보로 갈렸다. 그의 당은 국회 과반에 못 미쳤다. 그는 당선 소감에서 투표함 안의 혁명이라는 말을 다시 쓰지 않았다. 대신 이번 선거는 내가 이긴 선거가 아니라 탁자가 이긴 선거라고 했다.\n\n'
  '광장 단체 일부는 당을 떠나 새 당을 만들었다. 강경파 의원 마흔 명이 그리로 갔다. 그 당은 다음 지방선거에서 대구와 경북 몇 곳을 가져갔다. 민주주의는 그들에게도 자리를 내주었다.\n\n'
  '취임식 날 아침 폴란드에서 편지가 한 통 왔다. 보낸 사람은 레흐 바웬사였다. 편지에는 문장이 하나뿐이었다. 저도 그 탁자에 앉았던 쪽이었습니다. 김문수는 그 편지를 서랍이 아니라 집무실 벽에 걸었다.',
  [('탁자가 이긴 선거다.', 'add_stability = 0.10 add_political_power = 100', DEM_WIN, '§G나라가 민주 정부로 돌아오고, 김문수가 다시 대통령이 됩니다.§!')]),
 7706: ('그단스크처럼', 'GFX_TFRKPHN_ph_7305',
  '기본법 아래 처음으로 공정한 선거가 치러졌다. 방송 토론은 세 번 열렸고, 해산됐던 정당들이 다시 후보를 냈다. 외국 선거 감시단은 보고서에 이번에는 자유롭고 공정했다는 문장을 넣었다.\n\n'
  '김문수는 졌다. 강경파가 새 당을 만들어 따로 후보를 냈고, 그쪽으로 간 표가 승패를 갈랐다. 탁자에 앉았던 우원식 전 국회의장이 근소한 차이로 이겼다. 개표가 끝난 새벽, 김문수는 상대에게 전화를 걸어 축하한다고 했다. 기본법 아래에서 현직 대통령이 선거에 지고 축하 전화를 건 것은 처음이었다.\n\n'
  '바웬사도 1995년 결선에서 근소한 차이로 졌다. 누가 그의 것을 빼앗아 간 것이 아니라, 그가 연 문으로 다른 사람이 걸어 들어온 것이었다. 공장 식당에서 그 이야기를 들었을 때 김문수는 쓸쓸하다고 생각했다. 지금은 그렇게 생각하지 않았다.\n\n'
  '그는 경기도의 옛집으로 내려갔다. 이삿짐 상자 맨 위에는 오려 둔 신문 기사 한 장과 바웬사가 두고 간 책이 있었다. 그해 겨울 구로의 공부방 칠판 귀퉁이에는 여전히 두 글자가 적혀 있었다. 이번에는 아무도 그것을 지우지 않았다.',
  [('축하 전화를 건다.', 'add_stability = 0.10', DEM_LOSE, '§G정권이 선거로 평화롭게 넘어갑니다. 우원식이 대통령이 됩니다.§!')]),
})
FOC += [
 ('kd0', '칠판 앞으로', '김문수가 지난 이상을 되찾습니다. 강경파 총리를 해임합니다.', 21, 22, 'TFRKPHN_cho_k27', 7703, 'TFRKPHN_kmu_dem_path'),
 ('kd1', '둥근 탁자', '노조, 야당, 해직 언론인과 한 탁자에 앉아 기본법을 고칩니다. 1989년 폴란드처럼.', 21, 23, 'TFRKPHN_cho_kd0', 7704, None),
 ('kd2', '자유로운 선거', '처음으로 공정한 선거를 치릅니다. 노동자 지지가 70 이상이면 이기고, 아니면 바웬사처럼 집니다.', 21, 24, 'TFRKPHN_cho_kd1', 0, None),
]

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/kmu_mirror/build.py 가 만든다. Claude가 쓴 글.']
    for eid, (t, pic, d, opts) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        assert '·' not in d and '×' not in d
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n'
        if eid in FIRE: ev += f'\t{TRIG}\n'
        for n, (nm, eff, hid, tt) in enumerate(opts):
            k = 'abc'[n]
            ev += f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n'
            if eff: ev += f'\t\t{eff}\n'
            if tt: ev += f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n'; L.append(f' tfrkphn.{eid}.{k}_tt:0 "{tt}"')
            if hid: ev += f'\t\t{hid if hid.startswith("hidden_effect") else "hidden_effect = { " + hid + " " + REF + " }"}\n'
            ev += '\t}\n'
            L.append(f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"')
        ev += '}\n'
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
    for k, n, ds, *_ in FOC:
        L += [f' TFRKPHN_cho_{k}:0 "{esc(n)}"', f' TFRKPHN_cho_{k}_desc:0 "{esc(ds)}"']
    L.append(' TFRKPHN_km7_tt:0 "그단스크에서 온 손님 사건에서 칠판을 지킨다고 답했고, 계엄안에 서명하지 않았고, 노동자 지지 §Y60§! 이상, 나랏빚 §Y60§! 아래면 §G이상을 되찾는 길§!이 다른 모든 길보다 먼저 열립니다."')
    L.append(' TFRKPHN_km6_tt:0 "노동자 지지가 §Y30§! 아래이고 광장 열기가 §Y60§! 이상이면(계엄안에 서명했다면 노동자 지지 §Y40§! 아래) §R폴란드식 계엄§!으로 갑니다. 국민투표에서 지고 나랏빚이 §Y80§!을 넘으면 §R알바니아식 붕괴§!로 갑니다."')
    wr('events/TFRKPHN_kmu_mirror_events.txt', ev)
    wr('localisation/korean/TFRKPHN_kmu_mirror_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('common/on_actions/TFRKPHN_kmu_mirror_on_actions.txt', HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_cho2_end } NOT = { has_country_flag = TFRKPHN_km_7694 } }
				set_country_flag = TFRKPHN_km_7694 country_event = { id = tfrkphn.7694 days = 120 }
			}
			if = { limit = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_cho2_end } NOT = { has_country_flag = TFRKPHN_km_7695 } has_variable = TFRKPHN_kb_debt check_variable = { TFRKPHN_kb_debt > 39.5 } }
				set_country_flag = TFRKPHN_km_7695 country_event = { id = tfrkphn.7695 days = 7 }
			}
			if = { limit = { has_country_flag = TFRKPHN_kmu_pres NOT = { has_country_flag = TFRKPHN_cho2_end } NOT = { has_country_flag = TFRKPHN_km_7696 } has_variable = TFRKPHN_kv_labor check_variable = { TFRKPHN_kv_labor < 40 } }
				set_country_flag = TFRKPHN_km_7696 country_event = { id = tfrkphn.7696 days = 7 }
			}
		}
	}
}
''')

def rew(eid):
    if eid: return f'hidden_effect = {{ country_event = {{ id = tfrkphn.{eid} hours = 6 }} }}'
    return 'hidden_effect = { if = { limit = { check_variable = { TFRKPHN_kv_labor > 69.5 } } country_event = { id = tfrkphn.7705 hours = 6 } } else = { country_event = { id = tfrkphn.7706 hours = 6 } } }'

def focus_text(only=None):
    out = ''
    for k, n, ds, x, y, pre, eid, flag in FOC:
        if only and k not in only: continue
        if not only and k.startswith('kd'): continue
        head = f'\t\tallow_branch = {{ has_country_flag = {flag} {GAW} }}\n\t\tavailable = {{ has_country_flag = {flag} {GAW} }}\n' if flag else ''
        out += (f'\tfocus = {{\t# kmu_mirror\n\t\tid = TFRKPHN_cho_{k}\n\t\ticon = GFX_goal_generic_political_pressure\n\t\tx = {x}\n\t\ty = {y}\n{head}\t\tcost = 2\n'
                f'\t\tprerequisite = {{ focus = {pre} }}\n\t\tai_will_do = {{ factor = 1 }}\n\t\tcompletion_reward = {{\n\t\t\t{rew(eid)}\n\t\t}}\n\t}}\n')
    return out

def patch():
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    if 'TFRKPHN_cho_km0' not in s:
        for fid, flags in (('kh0', ['TFRKPHN_kmu_ml_path']), ('kf0', ['TFRKPHN_kmu_ml_path', 'TFRKPHN_kmu_alb_path'])):
            nots = ' '.join(f'NOT = {{ has_country_flag = {f} }}' for f in flags) + ' '
            i = s.index(f'\t\tid = TFRKPHN_cho_{fid}\n')
            for key in ('allow_branch = { ', 'available = { '):
                j = s.index(key, i); s = s[:j + len(key)] + nots + s[j + len(key):]
        k = s.rindex('}'); s = s[:k] + focus_text() + s[k:]
        wr(p, s)
    p = 'events/TFRKPHN_kmu_events.txt'; s = rd(p)
    if 'TFRKPHN_kmu_ml_path' not in s:
        a = '\t\t\telse = { set_country_flag = TFRKPHN_kmu_fall_path }\n'; assert s.count(a) == 1
        s = s.replace(a, a + '\t\t\tif = { limit = { has_variable = TFRKPHN_kv_labor OR = { AND = { check_variable = { TFRKPHN_kv_labor < 30 } has_variable = TFRKPHN_cr check_variable = { TFRKPHN_cr > 59.5 } } AND = { has_country_flag = TFRKPHN_kmu_ml_signed check_variable = { TFRKPHN_kv_labor < 40 } } } } set_country_flag = TFRKPHN_kmu_ml_path }\t# kmu_mirror 폴란드식\n'
                             '\t\t\tif = { limit = { NOT = { has_country_flag = TFRKPHN_kmu_ml_path } has_country_flag = TFRKPHN_kmu_fall_path has_variable = TFRKPHN_kb_debt check_variable = { TFRKPHN_kb_debt > 79.5 } } set_country_flag = TFRKPHN_kmu_alb_path }\t# kmu_mirror 알바니아식\n')
        b = 'has_country_flag = TFRKPHN_kmu_hold_path has_variable = TFRKPHN_cr check_variable = { TFRKPHN_cr > 59.5 } }'
        assert s.count(b) == 1
        s = s.replace(b, 'has_country_flag = TFRKPHN_kmu_hold_path NOT = { has_country_flag = TFRKPHN_kmu_ml_path } has_variable = TFRKPHN_cr check_variable = { TFRKPHN_cr > 59.5 } }')
        a = '\t\tcustom_effect_tooltip = TFRKPHN_e4_kmu_tt\t# end4\n'; assert s.count(a) == 1
        s = s.replace(a, a + '\t\tcustom_effect_tooltip = TFRKPHN_km6_tt\t# kmu_mirror\n')
        wr(p, s)
    p = 'events/TFRKPHN_kmu_events.txt'; s = rd(p)
    if 'TFRKPHN_kmu_dem_path' not in s:
        a = '\t\t\tmark_focus_tree_layout_dirty = yes\n'
        i = s.index('id = tfrkphn.7291'); j = s.index(a, i)
        s = s[:j] + '\t\t\tif = { limit = { has_country_flag = TFRKPHN_kmu_chalk NOT = { has_country_flag = TFRKPHN_kmu_ml_signed } has_variable = TFRKPHN_kv_labor check_variable = { TFRKPHN_kv_labor > 59.5 } has_variable = TFRKPHN_kb_debt check_variable = { TFRKPHN_kb_debt < 60 } } set_country_flag = TFRKPHN_kmu_dem_path clr_country_flag = TFRKPHN_kmu_ml_path clr_country_flag = TFRKPHN_kmu_alb_path clr_country_flag = TFRKPHN_kmu_yain_path }\t# kmu_mirror 이상을 되찾는 길\n' + s[j:]
        a = '\t\tcustom_effect_tooltip = TFRKPHN_km6_tt\t# kmu_mirror\n'
        s = s.replace(a, a + '\t\tcustom_effect_tooltip = TFRKPHN_km7_tt\t# kmu_mirror\n')
        wr(p, s)
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    if 'TFRKPHN_cho_kd0' not in s:
        for fid in ('kh0', 'kf0'):
            i = s.index(f'\t\tid = TFRKPHN_cho_{fid}\n')
            for key in ('allow_branch = { ', 'available = { '):
                j = s.index(key, i); s = s[:j + len(key)] + 'NOT = { has_country_flag = TFRKPHN_kmu_dem_path } ' + s[j + len(key):]
        k = s.rindex('}'); s = s[:k] + focus_text(only=('kd0', 'kd1', 'kd2')) + s[k:]
        wr(p, s)
    # chains.py 의 야인 조건도 같게 (다시 돌려도 맞도록)
    p = 'tools/end4/chains.py'; s = rd(p)
    if 'kmu_ml_path' not in s:
        s = s.replace("has_country_flag = TFRKPHN_kmu_hold_path has_variable = TFRKPHN_cr", "has_country_flag = TFRKPHN_kmu_hold_path NOT = { has_country_flag = TFRKPHN_kmu_ml_path } has_variable = TFRKPHN_cr"); wr(p, s)

if __name__ == '__main__':
    build(); patch(); print('ok')
