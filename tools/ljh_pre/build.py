# 이정현 이야기(7337) 앞 이야기: 이낙연 정부 대만전쟁 참전 패전 뒤 아홉 사건 (사용자 2026-12-05 1시 5분~17분).
# 기준(claude/이낙연_루트_설계.md): 실명 정당(민중민주당)은 국가의 강압 조치까지. 숙청과 국회 폭발의 손은 본편의 가상 세력
# 유신회(본편처럼 청년 장교가 주축, 이 세계에서는 패전 뒤 극좌로 돌아섬)가 맡는다. 이낙연에게 지어낸 죄를 씌우지 않는다.
# 남영신(실존)에게 지어낸 범죄를 씌우지 않는다. 우공 루트의 국회 포격은 건드리지 않는다.
# 흐름과 관문 (막으면 7476 버텨 낸 공화국):
#   패전(본편 깃발 KOR_lee_taiwan_war_defeat_supported) -> 7466 -> 40일 7467 -> 60일 뒤 관문1(민생 25 미만)
#   -> 7468 붉은 유신 -> 20일 뒤 관문2(정부 지지율 25 미만) -> 7469 마지막 국무회의 -> 11일 뒤 관문3(안정도 30% 미만)
#   -> 7470 국가비상위원회 -> 14일 7471 두 번째 명단 -> 2일 7472 불이 번지는 밤 -> 30일 7473 여의도의 밤
#   -> 5일 7480 작전 회의(남영신 온건, 윤의철 강경: 주택가 송신소 포격, 사흘 돌파, 한강 다리 봉쇄) -> 7474 북진 -> 30일 7475 혁명 다음 날 -> 10일 7337 이정현 이야기
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
HDR = '# [안내] 이정현 이야기 앞 이야기 (이낙연 정부 패전 뒤). tools/ljh_pre/build.py 가 만든다.\n'

T = {}
T[7466] = ('해협에서 돌아온 배', 'GFX_TFRKPHN_angry_rally',
 "해군 상륙함이 부산 해군작전사령부 부두에 닿은 것은 새벽 다섯 시였다. 갑판에서 내려온 병사들은 줄을 맞추지 않았다. 몇몇은 들것에 실려 내려왔고, 몇몇은 동료의 어깨에 기대어 걸었다. 부두 끝에서 기다리던 가족들은 이름을 부르다가, 대답이 없는 이름 앞에서 목소리를 낮췄다.\n\n"
 "국방부가 전날 밤 내놓은 발표문은 두 장이었다. 첫 장에는 대만 해협에서의 작전이 종료되었다는 문장이 있었고, 둘째 장에는 숫자가 있었다. 전사, 실종, 부상. 기자들은 둘째 장만 사진으로 찍어 올렸다. 아침 뉴스는 그 숫자로 시작했다.\n\n"
 "대통령은 오전 아홉 시에 춘추관에 섰다. 그는 원고를 보지 않고 말했다. 참전을 결정한 것은 자신이며, 그 결정의 무게도 자신이 지겠다고 했다. 문장은 길고 정확했다. 그러나 그날 저녁 광화문에 모인 사람들은 그 문장을 다시 읽지 않았다. 그들이 손에 든 것은 전사자의 사진이었다.\n\n"
 "여당 의원들의 휴대전화는 하루 종일 울렸다. 지역구 사무실에는 유가족과 참전 반대 단체가 번갈아 찾아왔다. 다음 날 아침 리얼미터는 대통령 지지율이 일주일 만에 스무 포인트 넘게 빠졌다고 발표했다. 정무수석은 그 숫자를 보고서 맨 위에 올리지 않았다. 대통령이 이미 알고 있으리라는 것을 그도 알았다.\n\n"
 "부산 부두의 가족 대기실은 그 뒤로도 사흘 동안 불이 꺼지지 않았다.",
 [('책임은 내가 진다.', 'add_stability = -0.05', -15, -5), ('전사자 예우부터 챙긴다.', 'add_political_power = -50', -10, -5)])
T[7467] = ('광장의 두 깃발', 'GFX_TFRKPHN_angry_rally',
 "패전 한 달째, 토요일의 광화문은 둘로 갈라졌다. 세종대왕상 앞에는 전사자 유족과 참전 반대 단체가 모였고, 청계광장 쪽에는 해협을 버린 정부를 규탄하는 사람들이 태극기를 들고 섰다. 경찰 버스 두 줄이 그 사이를 막았다.\n\n"
 "그런데 그 두 광장보다 빨리 커진 것은 세 번째 무리였다. 민중민주당은 패전 다음 주부터 국회 앞에 천막을 치고 전쟁을 결정한 자들을 심판하라는 현수막을 걸었다. 지난 총선에서 득표율이 일 퍼센트를 넘지 못했던 당이었다. 그러나 이번에는 천막 앞에 줄이 섰다. 해고된 조선소 노동자들이 왔고, 군대에서 막 돌아온 청년들이 왔다. 당원 가입서는 사흘 만에 동이 났다.\n\n"
 "정부는 집회를 막지 않았다. 막을 명분도, 막을 힘도 없었다. 여당은 의원총회를 세 번 열었지만, 당 대표가 물러나야 하는지를 두고 결론을 내지 못했다. 야당은 대통령의 사과만으로는 부족하다고 했다.\n\n"
 "그 주 여론조사에서 민중민주당 지지율은 처음으로 두 자릿수를 찍었다. 신문들은 그 숫자를 1면에 싣지 않았다. 다음 주에는 실었다.",
 [('여야 원탁회의를 연다.', 'add_political_power = -50', 5, 0), ('민생 대책부터 내놓는다.', 'add_political_power = -30', 0, 5)])
T[7468] = ('붉은 유신', 'GFX_TFRKPHN_angry_rally',
 "국방부 별관 지하의 회의실은 원래 장교 친목회가 쓰던 방이었다. 벽에는 아직 옛 대통령의 휘호 액자가 걸려 있었다. 그 아래 모인 것은 중위와 대위, 소령 몇이었다. 가장 계급이 높은 사람도 서른다섯을 넘지 않았다. 대부분 해협에서 소대와 중대를 잃고 돌아온 사람들이었다. 군 안에서 유신회라고 불리던 모임이었다.\n\n"
 "그들은 장군들을 믿지 않았다. 참전을 받아 적은 것도 장군들이었고, 휴전 협상장에서 고개를 숙인 것도 장군들이었다. 그리고 그 뒤에는 재벌과 남의 나라가 있었다. 전쟁 물자로 배를 불린 그룹들은 패전 다음 날 주가를 지켰다. 동맹이라던 나라들은 협상장에서 한국 대표의 자리를 비워 두었다. 근대화의 주인은 처음부터 국가여야 했다고 그들은 말했다. 국가가 공장을 갖고, 국가가 은행을 갖고, 국가가 사람을 길러야 했다고.\n\n"
 "누군가 그것은 국회 앞 천막 사람들이 하는 말과 같지 않으냐고 물었다. 대답한 것은 해협에서 중대원 절반을 잃은 대위였다. 같은 말이라면 같은 편이 되면 된다고 했다. 다만 깃발을 드는 것은 저들이고, 총을 드는 것은 우리라고 했다. 그는 그 말을 하면서 웃지 않았다.\n\n"
 "이튿날 새벽, 국회 앞 천막에 군용 트럭 두 대가 섰다. 내린 장교들은 계급장을 떼고 있었다. 그들은 민중민주당 대표단에게 경례하지 않고 악수했다. 그날 오후부터 천막 둘레의 경비는 경찰이 아니라 그들이 섰다. 그들의 상관들은 그 소식을 뉴스로 들었다.\n\n"
 "휘호 액자는 그 방에 그대로 걸려 있었다. 떼어 내자는 사람은 없었다.",
 [('군이 둘로 갈라지고 있다.', 'add_stability = -0.05', -5, 0)])
T[7469] = ('마지막 국무회의', 'GFX_TFRKPHN_imp_gavel',
 "대통령은 그날 아침 국무회의를 평소보다 이십 분 일찍 열었다. 안건은 하나였고, 국무위원들은 회의실에 들어오기 전부터 그것이 무엇인지 알고 있었다.\n\n"
 "그는 준비한 글을 읽었다. 기자 시절부터 그는 글을 쓰고 나서야 말을 했다. 참전을 결정한 사람으로서 그 결과에 책임을 지겠다는 문장이 있었고, 헌법이 정한 절차에 따라 국무총리에게 직무를 넘기겠다는 문장이 있었다. 마지막 문장은 국민에게 드리는 사과였다. 그는 그 문장을 두 번 읽었다.\n\n"
 "국무위원 가운데 아무도 만류하지 않았다. 만류할 수 있는 시간은 이미 지나 있었다. 총리는 자리에서 일어나 고개를 숙였고, 대통령은 그의 어깨를 한 번 짚고 회의실을 나갔다.\n\n"
 "그날 오후 대통령은 관저를 떠났다. 경호차 두 대가 따라붙었고, 차는 남쪽으로 내려갔다. 권한대행이 된 총리는 저녁 담화에서 국정을 안정시키겠다고 했다. 그 담화를 끝까지 본 사람은 많지 않았다. 같은 시각, 국회 앞 천막에서는 민중민주당이 과도 내각 불신임 서명을 받고 있었다. 천막 둘레에는 계급장 없는 군복들이 서 있었다.",
 [('권한대행 체제로 넘어간다.', 'add_stability = -0.05', 0, 0)])
T[7470] = ('국가비상위원회', 'GFX_TFRKPHN_imp_gavel',
 "과도 내각이 무너진 지 열하루째, 민중민주당은 국회 앞 천막을 걷고 정부종합청사로 들어갔다. 막아서는 사람은 없었다. 경찰 지휘부는 전날 밤 이미 사표를 냈고, 청사 정문은 계급장 없는 군복을 입은 젊은 장교들이 열어 주었다.\n\n"
 "그날 오후 당 대표단은 국가비상위원회 구성을 발표했다. 위원회는 패전의 책임을 묻고 나라를 다시 세울 때까지 비상 통치를 하겠다고 했다. 무엇을 멈추고 누구를 부를지는 아직 말하지 않았다. 저녁 뉴스는 위원회 대변인의 얼굴로 시작했다. 대변인 뒤에는 유신회 장교 둘이 서 있었다.\n\n"
 "국회는 그대로 두었다. 의원들은 이튿날에도 출근했고, 본회의장 문도 열려 있었다. 다만 의장실 열쇠는 그날 밤 위원회 사무처로 넘어갔다. 의원들 가운데 그 열쇠가 무슨 뜻인지 아는 사람은 많지 않았다.\n\n"
 "광장에는 두 종류의 사람이 남았다. 붉은 조끼를 입고 위원회의 발표를 환호하는 사람들과, 아무 말 없이 지하철역으로 걸어가는 사람들이었다. 두 번째 무리가 훨씬 많았다. 그러나 그들은 아무것도 들고 있지 않았다.",
 [('위원회의 시대가 열렸다.', 'add_stability = -0.05 custom_effect_tooltip = TFRKPHN_ljh_nec_tt hidden_effect = { TFRKPHN_ljh_nec_rule = yes }', -5, -5)])
T[7471] = ('두 번째 명단', 'GFX_TFRKPHN_imp_gavel',
 "계룡대 지휘통제실의 팩스가 새벽 두 시에 울렸다. 위원회의 두 번째 명단이었다. 당직 장교는 종이를 끝까지 읽기도 전에 참모총장실로 뛰었다. 명단 맨 위에는 합참의장의 이름이 있었고, 그 아래로 군단장과 사단장 열일곱 명의 이름이 이어졌다. 이유는 한 줄이었다. 패전 책임자 조사. 명단 맨 아래에 서명한 사람은 유신회의 소령이었다. 몇 해 전까지 계룡에서 참모 장교로 일하던 사람이었다.\n\n"
 "첫 명단에 올랐던 사람들 가운데 연행된 뒤 소식이 들린 사람은 아무도 없었다. 장교들은 그걸 알았다.\n\n"
 "오전 여섯 시, 남영신은 지휘통제실에 장성들을 불러 모았다. 그는 명단을 탁자 위에 올려놓고 오래 말이 없었다. 누군가 서울로 올라가 조사에 응하자고 했다. 법이 아직 남아 있다면 해명할 기회가 있을 것이라고 했다. 그 말이 끝나기도 전에 윤의철이 웃었다. 저 애들은 우리가 가르친 애들이라고 했다. 법보다 총이 빠르다는 것도 우리가 가르쳤다고 했다.\n\n"
 "정오가 되기 전에 계룡대의 탄약고가 열렸다. 오후에는 영관 장교들이 유서를 썼다. 부대마다 이발병 앞에 줄이 섰다. 아무도 명령하지 않았는데 다들 머리를 밀었다.\n\n"
 "저녁 여섯 시, 계룡의 방송 차량이 첫 성명을 읽었다. 대한민국 헌정을 지키기 위해 구국군을 결성한다는 내용이었다. 성명을 쓴 중령은 방송이 끝나자 담배를 물고 말했다. 헌정이라는 말은 그럴듯하지 않느냐고. 사실은 다들 끌려가기 싫었던 것뿐이라고. 그 말을 들은 장교들 가운데 웃은 사람은 없었다. 다들 알고 있었기 때문이다.",
 [('서서 죽는다.', 'add_war_support = 0.05 custom_effect_tooltip = TFRKPHN_ljh_cw_tt hidden_effect = { TFRKPHN_ljh_cw_start = yes }', 0, 0), ('아직 끌려가지 않았다.', 'add_manpower = 5000 custom_effect_tooltip = TFRKPHN_ljh_cw_tt hidden_effect = { TFRKPHN_ljh_cw_start = yes }', 0, 0), ('위원회의 편에 선다.', 'custom_effect_tooltip = TFRKPHN_ljh_pick_nec_tt hidden_effect = { set_global_flag = TFRKPHN_ljh_play_nec TFRKPHN_ljh_cw_start = yes ROK = { change_tag_from = KOR } }', 0, 0)])
T[7472] = ('불이 번지는 밤', 'GFX_TFRKPHN_angry_rally',
 "계룡의 첫 성명은 이 분 십 초짜리였다. 위원회는 그 방송을 막지 못했다. 방송 차량이 쓴 것은 예비군 훈련용 주파수였고, 그 주파수를 아는 사람은 전국에 수십만 명이 있었다.\n\n"
 "창원 공단에서 먼저 움직였다. 석 달째 월급이 밀린 공장 노동자들이 예비군 동원 훈련장의 무기고 앞에 모였다. 무기고를 지키던 병사 둘은 총을 내려놓고 함께 줄을 섰다. 거제에서는 조선소 크레인에 누군가 태극기를 걸었다. 광주에서는 대학생들이 도청 앞 분수대에 모였다. 그들은 계룡의 장군들을 좋아하지 않았다. 다만 위원회를 더 싫어했다.\n\n"
 "부대 안에서도 불이 붙었다. 유신회 소속 위관들이 대대장과 연대장을 사무실에 가두고 부대를 위원회 쪽으로 돌리려 했다. 어떤 부대에서는 부사관들이 그 위관들을 막았고, 어떤 부대에서는 막지 못했다. 같은 막사에서 자던 사람들이 다음 날 아침 서로 다른 깃발 아래 섰다.\n\n"
 "장군 가운데에도 돌아오지 못한 사람이 있었다. 철원의 3사단에서는 손식 장군이 부대를 위원회에 넘기라는 요구를 거절했다. 인제의 과학화전투훈련단에서는 박재열 장군이 같은 대답을 했다. 이튿날 새벽 유신회 위관들이 두 사람을 차에 태워 갔고, 그 뒤로 그들을 본 사람은 없었다. 특전사의 김현태 장군은 707특수임무단을 이끌고 남쪽으로 빠져나가려 했다. 한강 다리 앞에서 유신회 부대가 길을 막았고, 밤새 이어진 교전 끝에 부대원 대부분은 다리를 건넜다. 그는 건너지 못했다. 인천의 17사단장 곽종근 장군은 배를 구해 바다로 나가려다 부두에서 총에 맞았다.\n\n"
 "양구의 장광선, 홍천의 강신철, 그리고 기갑여단의 이진우 장군은 각자의 사령부에 갇혔다. 유신회는 그들을 아직 데려가지 않았다. 계룡의 장교들은 그 이유를 알았다. 전쟁이 시작되는 날 데려갈 것이었다.\n\n"
 "아무도 이들을 지휘하지 않았다. 구국군은 이틀 동안 계룡 밖으로 한 발짝도 나가지 않았다. 도청마다 자치 위원회가 섰고, 위원회마다 요구가 달랐다. 어떤 곳은 헌법을 돌려 달라고 했고, 어떤 곳은 밀린 월급부터 달라고 했다.\n\n"
 "사흘째 아침, 계룡의 작전참모는 상황판에 붉은 핀을 꽂다가 손을 멈췄다. 핀이 모자랐다. 그는 남영신에게 보고했다. 우리가 시작한 일이 아닙니다. 남영신은 상황판을 오래 보다가 대답했다. 이제는 우리가 끝내야 하는 일이다.",
 [('모두 우리 깃발 아래로 부른다.', 'add_political_power = 50', 0, 0), ('따로 싸우게 둔다.', 'add_stability = 0.03', 0, 0)])
T[7473] = ('여의도의 밤', 'GFX_TFRKPHN_imp_gavel',
 "위원회가 국회를 다시 소집한 것은 스무 달 만이었다. 안건은 하나였다. 위원회에 입법권을 넘기는 특별법이었다. 의원들은 표결에 나오라는 통지를 받았고, 나오지 않은 의원의 이름은 다음 날 신문에 실린다는 말이 돌았다. 그날 본회의장에는 넉 달 동안 보이지 않던 얼굴들까지 대부분 나와 있었다. 본회의장 출입문은 계급장 없는 젊은 장교들이 지켰다.\n\n"
 "폭발이 일어난 것은 표결이 시작되고 십일 분 뒤였다. 국회 돔이 안쪽으로 내려앉는 장면은 생중계 카메라 한 대에만 잡혔고, 그 화면은 삼십 초 뒤에 끊겼다.\n\n"
 "위원회는 그날 밤 계룡의 반동 세력이 저지른 테러라고 발표했다. 이튿날 아침에는 가스 설비 사고라고 고쳤다. 사흘 뒤에는 아무 발표도 하지 않았다. 여의도의 잔해를 치운 것은 공병대였고, 현장에 들어간 기자는 한 명도 없었다. 진상 조사 위원회는 만들어지지 않았다.\n\n"
 "그날 본회의장에 있었던 삼백 명 가운데 살아서 나온 사람은 손으로 셀 만큼이었다. 살아남은 사람들 가운데 몇은 그 주가 가기 전에 서울을 떠났다. 남쪽으로 내려간 사람도 있었고, 바다를 건넌 사람도 있었다. 한 사람은 전라도의 고향 집으로 돌아갔다.",
 [('여의도가 무너졌다.', 'add_stability = -0.1', 0, 0)])
T[7480] = ('작전 회의', 'GFX_TFRKPHN_imp_gavel',
 "여의도가 무너진 지 닷새째, 천안의 임시 사령부에서 북진 작전 회의가 열렸다. 상황판에는 서울로 가는 길이 세 갈래로 그려져 있었고, 갈래마다 유신회가 장악한 부대의 표시가 붙어 있었다.\n\n"
 "윤의철이 먼저 지휘봉을 들었다. 위원회의 방송은 아직 남산 아래 송신소에서 나가고 있었다. 송신소 둘레는 빽빽한 주택가였다. 그는 포병으로 송신소를 치자고 했다. 저 방송이 하루 더 나갈 때마다 우리 편이 될 사람이 하루씩 줄어든다고 했다. 남영신은 고개를 저었다. 보병이 들어가 직접 점령하라고 했다. 시간이 걸리더라도 포탄은 주택가 위로 보내지 않는다고 했다.\n\n"
 "윤의철은 물러서지 않았다. 열흘 걸릴 진군을 사흘에 끝내자고 했다. 유신회가 숨을 고를 틈을 주면 안 된다고 했다. 남영신은 행렬 뒤를 따르는 사람들을 떠올리라고 했다. 우리 병사 절반은 예비군 훈련복을 입은 노동자들이다. 그렇게 밀면 그들부터 죽는다.\n\n"
 "마지막 안건은 한강 다리였다. 윤의철은 다리를 모두 막아 위원회 쪽 사람이 섞여 내려오지 못하게 하자고 했다. 남영신은 지도 위의 다리들을 한참 내려다보았다. 그러면 서울 사람들이 갇힌다고 했다. 우리가 구하러 가는 사람들이 바로 그들이라고 했다.\n\n"
 "회의실은 조용해졌다. 대량살상무기는 어떤 경우에도 쓰지 않는다. 그것만은 둘 다 처음부터 같은 생각이었다. 나머지는 사령관이 정해야 했다.",
 [('사람을 지키며 간다.', 'add_dynamic_modifier = { modifier = TFRKPHN_ljh_careful days = 180 } set_country_flag = TFRKPHN_ljh_meet', 0, 0), ('빨리, 세게 간다.', 'add_war_support = 0.05 add_dynamic_modifier = { modifier = TFRKPHN_ljh_rush days = 120 } set_country_flag = TFRKPHN_ljh_meet', 0, 0)])
T[7474] = ('북진', 'GFX_TFRKPHN_angry_rally',
 "[TFRKPHN_ljh_hq]에서 출발한 행렬은 하루에 이십 킬로미터를 넘지 못했다. 맨 앞에는 구국군의 전차 넉 대가 섰고, 그 뒤로 트럭과 버스와 경운기가 따랐다. 군복을 입은 사람보다 입지 않은 사람이 많았다. 누가 누구의 명령을 듣는지는 아무도 몰랐다. 평택에서 하루를 묵을지는 창원에서 올라온 노동자 대표와 사단 참모가 길바닥에서 언성을 높여 정했다.\n\n"
 "위원회의 부대는 수원 남쪽에서 한 번 버텼다. 반나절이었다. 그 뒤로는 버티는 부대가 없었다. 버려진 공병 대대 막사에서 구국군 정보장교가 서류철 하나를 들고 나왔다. 폭약 반출 대장이었다. 여의도가 무너지기 사흘 전, 고성능 폭약 열두 상자가 반출되었다. 반출을 승인한 서명은 유신회 소속 중위의 것이었다. 그 중위는 어디에서도 찾을 수 없었다.\n\n"
 "행렬이 한강 남쪽 둑에 닿은 것은 열하루째 저녁이었다. 맨 앞 전차의 해치가 열리고 소대장이 고개를 내밀었다. 그는 강 건너를 한참 보다가 무전기를 들었다. 보고할 말을 찾지 못했다.\n\n"
 "여의도에는 돔이 없었다. 국회의사당이 있던 자리에는 검게 그을린 기둥 몇 개와 무너진 계단만 남아 있었다. 잔해 사이를 걷는 사람들이 있었지만, 행렬을 보고도 손을 흔들지 않았다. 그들은 무언가를 찾고 있었다. 이름이나 얼굴이나, 둘 중 하나였다.",
 [('여의도로 건너간다.', 'add_war_support = 0.05', 0, 0)])
T[7475] = ('혁명 다음 날', 'GFX_TFRKPHN_imp_gavel',
 "승리를 선포한 사람은 없었다. 선포할 사람이 정해지지 않았기 때문이다.\n\n"
 "계룡 지휘통제실의 긴 탁자에는 세 무리가 앉았다. 한쪽에는 구국군 장성들이, 다른 쪽에는 각 도의 자치 위원회 대표들이, 끝자리에는 살아남은 의원 넷이 앉았다. 의원 넷은 거의 말을 하지 않았다. 자기들이 국회를 대표한다고 말할 수 없다는 것을 알았다.\n\n"
 "윤의철이 먼저 일어섰다. 그는 지금 필요한 것은 질서이며, 질서를 세울 수 있는 것은 군뿐이라고 했다. 선거는 나라가 다시 서고 나서 해도 늦지 않다고 했다. 창원에서 온 대표가 책상을 쳤다. 군이 나라를 개조하겠다던 사람들이 바로 여의도를 날렸다고 했다. 우리는 장군들에게 나라를 바치려고 무기고를 연 게 아니라고 했다. 탁자 위로 권총집이 보이는 사람이 셋, 보이지 않는 사람이 더 있었다.\n\n"
 "남영신은 끝까지 앉아 있었다. 회의가 결론 없이 끝나자 그는 부관을 불러 차를 준비하라고 했다. 행선지를 묻자 그는 전라도라고 했다. 거기 아직 정치를 하던 사람이 하나 살아 있다고 했다. 군이 이 자리에 앉는 순간 위원회와 다를 게 없어진다. 그러니 누군가는 군 바깥에서 와야 했다.\n\n"
 "그날 밤 부관은 일지에 한 줄을 적었다. 사령관이 처음으로 총 대신 사람을 찾으러 갔다.",
 [('전라도로 간다.', 'add_stability = 0.05', 0, 0)])
T[7476] = ('버텨 낸 공화국', 'GFX_TFRKPHN_angry_rally',
 "고비는 넘어갔다. 그렇다고 아무것도 끝난 것은 아니었다.\n\n"
 "국회 앞 천막은 여전히 서 있었지만 줄은 짧아졌다. 밀린 월급이 들어온 공단에서는 토요일 집회에 나가는 사람이 반으로 줄었다. 유가족 단체는 정부와 처음으로 같은 탁자에 앉았다. 탁자 위에는 전사자 예우법 초안이 놓였다. 첫 회의는 고성으로 끝났지만, 두 번째 회의 날짜는 정해졌다.\n\n"
 "국방부는 지하 친목회 방을 잠갔다. 그 방을 쓰던 젊은 장교들은 전방 부대로 흩어졌다. 몇은 전역서를 냈고, 몇은 냈다가 돌려받았다. 휘호 액자는 그날 떼어져 창고로 갔다.\n\n"
 "대통령의 지지율은 바닥에서 몇 포인트 올라왔다. 신문들은 그 숫자를 회복이라고 부르지 않았다. 버티기라고 불렀다. 대통령은 그 낱말이 틀리지 않았다고 생각했다. 그는 그날 밤에도 다음 날 아침에 읽을 글을 썼다.",
 [('아직 끝나지 않았다.', 'add_stability = 0.05', 5, 5)])

def esc(t): return t.replace('\n', '\\n').replace('"', '\\"')
HIT = ('if = {{ limit = {{ NOT = {{ has_variable = TFRKPHN_nak_gov }} }} set_variable = {{ TFRKPHN_nak_gov = 50 }} }} '
       'if = {{ limit = {{ NOT = {{ has_variable = TFRKPHN_nak_ms }} }} set_variable = {{ TFRKPHN_nak_ms = 50 }} }} '
       'add_to_variable = {{ TFRKPHN_nak_gov = {g} }} add_to_variable = {{ TFRKPHN_nak_ms = {m} }} TFRKPHN_nak_ms_refresh = yes')
NEXT = {7466: 'country_event = { id = tfrkphn.7467 days = 40 }',
        7467: 'country_event = { id = tfrkphn.7477 days = 60 }',   # 관문1
        7468: 'country_event = { id = tfrkphn.7478 days = 20 }',   # 관문2
        7469: 'country_event = { id = tfrkphn.7479 days = 11 }',   # 관문3
        7470: '',	# 7471은 위원회 중점 「두 번째 명단」이나 2028.4.25 (tools/nec_tree)
        7471: 'country_event = { id = tfrkphn.7472 days = 2 }',
        7472: 'country_event = { id = tfrkphn.7473 days = 30 }',
        7473: 'country_event = { id = tfrkphn.7480 days = 5 } country_event = { id = tfrkphn.7509 days = 8 } if = { limit = { country_exists = ROK } ROK = { country_event = { id = tfrkphn.7509 days = 8 } } }',	# 7509 박수 (tools/nec_tree, 사용자 14시 20분)
        7480: '',	# 북진은 서울(1041)을 되찾은 날 (TFRKPHN_ljh_cw_on_actions)
        7474: '',	# 혁명 다음 날은 내전이 끝난 뒤
        7475: 'country_event = { id = tfrkphn.7337 days = 10 }',
        7476: ''}
GATES = {7477: ('OR = { NOT = { has_variable = TFRKPHN_nak_ms } check_variable = { TFRKPHN_nak_ms < 25 } }', 7468),
         7478: ('OR = { NOT = { has_variable = TFRKPHN_nak_gov } check_variable = { TFRKPHN_nak_gov < 25 } }', 7469),
         7479: ('has_stability < 0.3', 7470)}

if __name__ == '__main__':
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] 이정현 이야기 앞 이야기. tools/ljh_pre/build.py 가 만든다.']
    for i, (t, pic, d, opts) in T.items():
        ev += f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n\tdesc = tfrkphn.{i}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, (nm, eff, g, m) in enumerate(opts):
            o = 'abcd'[k]
            ev += f'\toption = {{\n\t\tname = tfrkphn.{i}.{o}\n\t\t{eff}\n'
            if g or m: ev += f'\t\tcustom_effect_tooltip = tfrkphn.{i}.{o}.tt\n\t\thidden_effect = {{ {HIT.format(g=g, m=m)} }}\n'
            nx = NEXT[i]
            if nx: ev += f'\t\thidden_effect = {{ {nx} }}\n'
            if i == 7476: ev += '\t\thidden_effect = { set_country_flag = TFRKPHN_ljh_pre_held }\n'
            ev += '\t}\n'
            L.append(f' tfrkphn.{i}.{o}:0 "{nm}"')
            if g or m:
                parts = []
                if g: parts.append(f'정부 지지율 {"§G+" if g > 0 else "§R"}{g}§!')
                if m: parts.append(f'민생 지지율 {"§G+" if m > 0 else "§R"}{m}§!')
                L.append(f' tfrkphn.{i}.{o}.tt:0 "{", ".join(parts)}"')
        ev += '}\n'
        L += [f' tfrkphn.{i}.t:0 "{t}"', f' tfrkphn.{i}.d:0 "{esc(d)}"']
    for g, (cond, nxt) in GATES.items():
        ev += (f'country_event = {{\n\tid = tfrkphn.{g}\n\thidden = yes\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
               f'\timmediate = {{ if = {{ limit = {{ {cond} }} country_event = {{ id = tfrkphn.{nxt} }} }} else = {{ country_event = {{ id = tfrkphn.7476 }} }} }}\n}}\n')
    open(R + 'events/TFRKPHN_ljh_pre_events.txt', 'w', encoding='utf-8', newline='\n').write(ev)
    open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
    # 문: 이낙연 정부가 대만전쟁에 참전했다가 지면 7466부터 (이전의 최악 조건 문은 관문 셋이 맡는다)
    open(R + 'common/scripted_triggers/TFRKPHN_ljh_gate_scripted_triggers.txt', 'w', encoding='utf-8', newline='\n').write(
        '# [안내] 이정현 이야기 앞 이야기의 문. tools/ljh_pre/build.py 가 만든다.\n# 최악의 상황은 사건 사이의 관문 셋이 가른다 (민생 25 미만, 정부 지지율 25 미만, 안정도 30% 미만).\n'
        'TFRKPHN_ljh_worst_case = {\n\thas_country_flag = TFRKP_HN_DPK_lee_nakyeon\n\thas_country_flag = KOR_lee_taiwan_war_defeat_supported\n}\n')
    open(R + 'common/on_actions/TFRKPHN_ljh_gate_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(
        '# [안내] 이정현 이야기 앞 이야기의 문 (매일 확인, 한 번만). tools/ljh_pre/build.py 가 만든다.\n'
        'on_actions = {\n\ton_daily_KOR = { effect = { if = { limit = { NOT = { has_country_flag = TFRKPHN_ljh_worst } TFRKPHN_ljh_worst_case = yes } '
        'set_country_flag = TFRKPHN_ljh_worst country_event = { id = tfrkphn.7466 days = 3 } } } }\n}\n')
    p = R + 'events/TFRKPHN_ljh_events.txt'; s = open(p, encoding='utf-8', newline='').read()
    s = s.replace('이낙연 정부 최악의 상황(대만전쟁 참전 패전, 정부와 민생 지지율 25 미만, 안정도 30% 미만)에서만 뜬다 (tools/ljh_gate/build.py).',
                  '이낙연 정부 패전 뒤 아홉 사건(7466~7475, 관문 셋)을 거쳐 최악의 상황에서만 뜬다 (tools/ljh_pre/build.py).')
    open(p, 'w', encoding='utf-8', newline='').write(s)
    for i, (t, pic, d, o) in T.items(): print(i, t, len(d))

# 내전 (사용자 2026-12-05 1시 24분 "이게 내전 루트니 나라를 2개로 나누면 좋을거같아"):
# 「두 번째 명단」에서 구국군이 일어나면 나라가 둘로 갈린다. 플레이어(KOR)는 구국군 쪽 대한민국으로 남고 수도를 임시수도 부산(1409)으로 옮긴다.
# 수도권(1041)은 국가비상위원회(전용 국가코드 ROK, 이념 totalitarian_socialist, 집권당 민중민주당)로 넘어간다. 내전 끝 = ROK가 사라짐.
# 「북진」은 서울(1041)을 되찾은 날, 「혁명 다음 날」은 내전이 끝난 뒤에 뜬다.
from PIL import Image as _I, ImageDraw as _D
CW = ('# [안내] 이정현 이야기 앞 이야기의 내전. 위원회는 전용 국가코드 ROK (기본 내전의 동적 코드와 꼬이지 않게, 사용자 1시 28분). tools/ljh_pre/build.py 가 만든다.\n'
      'TFRKPHN_ljh_cw_start = {\n'
      '\tif = { limit = { NOT = { has_country_flag = TFRKPHN_ljh_cw } }\n'
      '\t\tset_country_flag = TFRKPHN_ljh_cw\n'
      '\t\tset_capital = { state = 1409 }\n'
      '\t\tROK = { add_state_core = 1041 add_state_core = 871 }\n'
      '\t\t1041 = { if = { limit = { is_owned_by = KOR } ROK = { transfer_state = 1041 } } }\n'
      '\t\t871 = { if = { limit = { is_owned_by = KOR } ROK = { transfer_state = 871 } } }\t# 강원도 위원회 (사용자 2시 2분)\n'
      '\t\ttransfer_units_fraction = { target = ROK size = 0.4 stockpile_ratio = 0.4 army_ratio = 0.4 navy_ratio = 0.2 air_ratio = 0.4 }\t# 사단 60:40, 해군 80:20 (장성과 주요 해군 기지는 대한민국 쪽, 사용자 2시 10분)\n'
      '\t\tif = { limit = { has_country_flag = TFRKPHN_nec_officers } transfer_units_fraction = { target = ROK size = 0.05 army_ratio = 0.05 } }\t# 위원회 중점 「위관에서 영관으로」\n'
      '\t\tif = { limit = { has_country_flag = TFRKPHN_nec_yusin_up } transfer_units_fraction = { target = ROK size = 0.05 army_ratio = 0.05 } }\t# 위원회 중점 「청년 장교들」\n'
      '\t\tROK = {\n'
      '\t\t\tinherit_technology = KOR\n'
      '\t\t\tset_politics = { ruling_party = totalitarian_socialist elections_allowed = no }\n'
      '\t\t\tset_popularities = { totalitarian_socialist = 60 nationalist = 25 social_democrat = 15 }\n'
      '\t\t\tset_capital = { state = 1041 }\n'
      '\t\t\tadd_manpower = 40000\n'
      '\t\t\tdivision_template = { name = "Yusinhoe Bobyeong Yeondae" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } } }\n'
      '\t\t\t1041 = { create_unit = { division = "division_template = \\"Yusinhoe Bobyeong Yeondae\\" start_experience_factor = 0.4 start_equipment_factor = 0.8" owner = ROK count = 4 } }\n'
      '\t\t\tdeclare_war_on = { target = KOR type = civil_war }\n'
      '\t\t}\n'
      '\t}\n}\n')
open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(CW)
open(R + 'common/on_actions/TFRKPHN_ljh_cw_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 내전: 서울을 되찾으면 북진, 내전이 끝나면 혁명 다음 날. tools/ljh_pre/build.py 가 만든다.\n'
    'on_actions = {\n\ton_daily_KOR = { effect = {\n'
    '\t\tif = { limit = { has_country_flag = TFRKPHN_ljh_cw has_country_flag = TFRKPHN_ljh_meet NOT = { has_country_flag = TFRKPHN_ljh_seoul } controls_state = 1041 } set_country_flag = TFRKPHN_ljh_seoul country_event = { id = tfrkphn.7474 days = 1 } }\n'
    '\t\tif = { limit = { has_country_flag = TFRKPHN_ljh_seoul NOT = { has_country_flag = TFRKPHN_ljh_cw_won } NOT = { country_exists = ROK } } set_country_flag = TFRKPHN_ljh_cw_won country_event = { id = tfrkphn.7475 days = 7 } }\n'
    '\t} }\n}\n')
open(R + 'common/dynamic_modifiers/TFRKPHN_ljh_cw_dynamic_modifiers.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 작전 회의의 두 길. tools/ljh_pre/build.py 가 만든다.\n'
    'TFRKPHN_ljh_careful = {\n\ticon = GFX_idea_TFRKP_placehold_idea\n\tstability_factor = 0.03\n\tarmy_defence_factor = 0.10\n}\n'
    'TFRKPHN_ljh_rush = {\n\ticon = GFX_idea_TFRKP_placehold_idea\n\tstability_factor = -0.05\n\tarmy_attack_factor = 0.15\n\tarmy_speed_factor = 0.10\n}\n')
# 위원회 깃발: 짙은 붉은 바탕에 흰 가로띠와 흰 원 (특정 나라 깃발을 닮지 않게)
def flag(w, h):
    im = _I.new('RGBA', (w, h), (140, 20, 25, 255)); d = _D.Draw(im)
    d.rectangle((0, int(h * 0.42), w, int(h * 0.58)), fill=(240, 240, 235, 255))
    r = int(h * 0.22); cx, cy = int(w * 0.28), h // 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(240, 240, 235, 255), outline=(140, 20, 25, 255), width=max(1, h // 26))
    return im
for sub, (w, h) in (('', (82, 52)), ('medium/', (41, 26)), ('small/', (10, 7))):
    flag(w, h).save(R + f'gfx/flags/{sub}ROK.tga')
open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'a', encoding='utf-8', newline='\n').write(
    ' TFRKPHN_ljh_nec_tt:0 "§R한국은 국가비상위원회의 나라가 됩니다.§! 집권당은 민중민주당입니다.\\n결정 탭 §Y위원회의 통치§!가 열립니다."\n ROK:0 "국가비상위원회"\n ROK_DEF:0 "국가비상위원회"\n ROK_ADJ:0 "위원회"\n ROK_totalitarian_socialist_party:0 "민중민주당"\n ROK_totalitarian_socialist_party_long:0 "민중민주당"\n'
    ' TFRKPHN_nec_party:0 "민중민주당"\n TFRKPHN_nec_party_long:0 "민중민주당"\n'
    ' TFRKPHN_ljh_careful:0 "사람을 지키는 진군"\n TFRKPHN_ljh_rush:0 "강행 돌파"\n'
    ' TFRKPHN_ljh_cw_tt:0 "§R나라가 둘로 갈라집니다.§! 우리는 구국군 쪽 대한민국이 되어 PDTO에 들고, 수도는 임시수도 부산으로 옮깁니다. 수도권과 강원은 §Y국가비상위원회§!로 넘어가 동아시아 방위조약에 듭니다.\\n§R마흔닷새 뒤 전쟁이 시작되고 대아대전이 터집니다.§!"\n')

# 전용 국가코드 ROK 등록 (CPK와 같은 방식)
_t = R + 'common/country_tags/TFRKPHN_countries.txt'; _s = open(_t, encoding='utf-8', newline='').read()
if '\nROK = ' not in _s:
    _nl = '\r\n' if '\r\n' in _s else '\n'
    _s = _s.rstrip('\r\n') + _nl + 'ROK = "countries/TFRKPHN_National_Emergency_Committee.txt"' + _nl
    open(_t, 'w', encoding='utf-8', newline='').write(_s)
open(R + 'common/countries/TFRKPHN_National_Emergency_Committee.txt', 'w', encoding='utf-8', newline='\n').write(
    'graphical_culture = asian_gfx\ngraphical_culture_2d = asian_2d\n\ncolor = { 150 30 35 }\n')
open(R + 'history/countries/ROK - National Emergency Committee.txt', 'w', encoding='utf-8', newline='\n').write(
    '# 국가비상위원회 (이정현 이야기 앞 이야기의 내전 때 생김, tools/ljh_pre/build.py)\ncapital = 1041\n\nset_research_slots = 3\nset_stability = 0.4\nset_war_support = 0.7\n\n'
    'set_politics = {\n\truling_party = totalitarian_socialist\n\tlast_election = "2020.1.1"\n\telection_frequency = 48\n\telections_allowed = no\n}\n'
    'set_popularities = {\n\ttotalitarian_socialist = 60\n\tnationalist = 25\n\tsocial_democrat = 15\n}\n')

# ── 1번 (사용자 1시 34분 "1번으로가"): 위원회 정권을 플레이어가 다스린다 ──
# 7470 국가비상위원회 때 한국이 극좌 위원회 정부가 된다. 결정 탭 「위원회의 통치」로 다스리다가,
# 「두 번째 명단을 준비한다」를 누르거나 150일이 지나면 7471 두 번째 명단 -> 나라가 갈린다.
# 갈리는 날: 플레이어(KOR)는 구국군 쪽 대한민국(민족주의 군정, 당 이름 구국군)이 되어 PDTO에 들고, 위원회는 ROK로 떨어져 나가 EADI에 든다.
# 45일 동안 서로 끌어오기 (결정 탭 「마흔닷새」, 위원회는 10일과 25일에 EADI 지원을 받는다) -> 45일째 위원회가 선전포고, 대아대전이 터진다.
NEC = ('# [안내] 위원회 정권과 마흔닷새. tools/ljh_pre/build.py 가 만든다.\n'
       'TFRKPHN_ljh_nec_rule = {\n'
       '\tset_country_flag = TFRKPHN_ljh_nec_rule\n'
       '\tset_party_name = { ideology = totalitarian_socialist name = TFRKPHN_nec_party long_name = TFRKPHN_nec_party_long }\n'
       '\tset_politics = { ruling_party = totalitarian_socialist elections_allowed = no }\n'
       '\tset_popularities = { totalitarian_socialist = 45 nationalist = 20 social_liberal = 15 conservative = 10 social_democrat = 10 }\n'
       '\tif = { limit = { NOT = { has_character = KOR_lee_sang_hoon_char } } recruit_character = KOR_lee_sang_hoon_char }\n'
       '\tpromote_character = { character = KOR_lee_sang_hoon_char ideology = jucheism }\t# 본편 민중민주당 지도자 이상훈, 주체사상 (사용자 2026-12-05 20시 17분)\n'
       '\tload_focus_tree = { tree = TFRKPHN_nec_tree keep_completed = no }\t# 위원회 중점 트리 (tools/nec_tree/build.py). 7471 은 마지막 중점이나 2028.4.25 에 (사용자 2026-12-05 "28중반으로해")\n'
       '\tmark_focus_tree_layout_dirty = yes\n'
       '}\n'
       'TFRKPHN_ljh_gaw_start = {\n'
       '\tif = { limit = { NOT = { has_global_flag = TFRKP_GAW_is_started_flag } }\n'
       '\t\tset_global_flag = TFRKP_GAW_is_started_flag\n'
       '\t\tnews_event = { id = tfrkphn.253 }\n'
       '\t\tset_country_flag = KOR_great_asia_war\n'
       '\t\tmark_focus_tree_layout_dirty = yes\n'
       '\t\tPRC = { unlock_national_focus = PRC_support_the_korean_way unlock_national_focus = PRC_finilize_korean_revolution remove_mission = PRC_korean_war_joining country_event = { id = china.1008 hours = 6 } '
       'if = { limit = { country_exists = JAP NOT = { has_war_with = JAP } } declare_war_on = { target = JAP type = annex_everything } } PRC_gaw_start = yes }\n'
       '\t}\n}\n')
open(R + 'common/scripted_effects/TFRKPHN_ljh_nec_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(NEC)
# 갈리는 날: 전쟁 없이 갈라서 각자 동맹에 든다
cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
cw = cw.replace('\t\t\tdeclare_war_on = { target = KOR type = civil_war }\n',
    '\t\t\tcreate_country_leader = { name = KOR_lee_sang_hoon_char desc = KOR_lee_sang_hoon_char_desc picture = "gfx/leaders/KOR/KOR_lee_sang_hoon.png" expire = "2070.1.1" ideology = jucheism }\n'
    '\t\t\tif = { limit = { country_exists = PRC PRC = { OR = { is_faction_leader = yes is_in_faction = no } } } PRC = { add_to_faction = ROK } set_country_flag = eadi_member }\n')
cw = cw.replace('\t\tset_capital = { state = 1409 }\n',
    '\t\tset_capital = { state = 1409 }\n'
    '\t\tclr_country_flag = TFRKPHN_ljh_nec_rule\n'
    '\t\tset_party_name = { ideology = nationalist name = TFRKPHN_ggg_party long_name = TFRKPHN_ggg_party_long }\n'
    '\t\tset_politics = { ruling_party = nationalist elections_allowed = no }\n'
    '\t\tif = { limit = { has_character = KOR_lee_sang_hoon_char } KOR_lee_sang_hoon_char = { remove_country_leader_role = { ideology = jucheism } } }\n'
    '\t\tif = { limit = { NOT = { has_character = KOR_nam_young_sin_char } } recruit_character = KOR_nam_young_sin_char }\n'
    '\t\tKOR_nam_young_sin_char = { add_country_leader_role = { country_leader = { ideology = military_junta expire = "2070.1.1" } promote_leader = yes } }\n'
    '\t\tset_popularities = { nationalist = 40 conservative = 25 social_liberal = 20 social_democrat = 10 totalitarian_socialist = 5 }\n'
    '\t\tif = { limit = { country_exists = JAP JAP = { is_faction_leader = yes } NOT = { is_in_faction_with = JAP } }\n'
    '\t\t\tif = { limit = { is_in_faction = yes } leave_faction = yes }\n\t\t\tJAP = { add_to_faction = KOR }\n\t\t\tKOR_add_to_pdto_effect = yes\n\t\t}\n'
    '\t\tset_country_flag = TFRKPHN_ljh_standoff\n'
    '\t\tactivate_mission = TFRKPHN_ljh_standoff_m\n'
    '\t\tcountry_event = { id = tfrkphn.7481 days = 10 }\n\t\tcountry_event = { id = tfrkphn.7482 days = 25 }\n')
open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(cw)
# 결정 둘: 위원회의 통치 / 마흔닷새
TT = {}
def dec(key, pp, eff, tt, extra_vis='', once=True, days=None):
    TT[key] = tt
    s = f'\t{key} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\n'
    if once: s += '\t\tfire_only_once = yes\n'
    if days: s += f'\t\tdays_re_enable = {days}\n'
    s += f'\t\tvisible = {{ {extra_vis} }}\n\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = {key}_tt\n\t\t\thidden_effect = {{ {eff} }}\n\t\t}}\n\t\tai_will_do = {{ factor = 0 }}\n\t}}\n'
    return s
D = HDR + 'TFRKPHN_ljh_nec_category = {\n'
D += dec('TFRKPHN_ljh_nec_chaebol', 50, 'set_temp_variable = { income_var_temp = 30 } add_income_with_inflation = yes add_stability = -0.05', '재벌 그룹의 자산을 위원회가 몰수합니다.\\n유동성 §G+30§!, 안정도 §R-5%§!')
D += dec('TFRKPHN_ljh_nec_media', 30, 'add_war_support = 0.05 add_stability = 0.03', '방송사마다 위원회 감독관이 앉습니다.\\n전쟁 지지도 §G+5%§!, 안정도 §G+3%§!')
D += dec('TFRKPHN_ljh_nec_yusin', 40, 'add_manpower = -10000 army_experience = 30', '유신회 청년 장교들에게 부대를 맡깁니다.\\n인력 §R-10000§!, 육군 경험치 §G+30§!')
D += dec('TFRKPHN_ljh_nec_list', 50, 'country_event = { id = tfrkphn.7471 days = 14 }', '§R두 번째 명단을 계룡으로 보냅니다.§!\\n14일 뒤 장성들이 들고일어나고 나라가 둘로 갈라집니다.', 'always = no')	# 중점 「두 번째 명단」으로 옮겨 숨김 (tools/nec_tree)
D += '}\nTFRKPHN_ljh_standoff_category = {\n'
D += ('\tTFRKPHN_ljh_standoff_m = {\n\t\ticon = generic_military\n\t\tallowed = { original_tag = KOR }\n\t\tactivation = { always = no }\n\t\tis_good = no\n\t\tdays_mission_timeout = 45\n'
      '\t\tavailable = { always = no }\n\t\ttimeout_effect = { custom_effect_tooltip = TFRKPHN_ljh_standoff_end_tt hidden_effect = { country_event = { id = tfrkphn.7483 } } }\n\t}\n')
D += dec('TFRKPHN_ljh_so_arsenal', 25, 'add_manpower = 20000 add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = KOR }', '예비군 무기고를 엽니다.\\n인력 §G+20000§!, 보병 장비 §G+3000§!', 'has_country_flag = TFRKPHN_ljh_standoff')
D += dec('TFRKPHN_ljh_so_pdto', 50, 'add_war_support = 0.03 add_equipment_to_stockpile = { type = infantry_equipment amount = 2000 producer = JAP } add_equipment_to_stockpile = { type = artillery_equipment amount = 200 producer = JAP }', 'PDTO에 지원을 요청합니다.\\n보병 장비 §G+2000§!, 포 §G+200§!, 전쟁 지지도 §G+3%§!', 'has_country_flag = TFRKPHN_ljh_standoff')
D += dec('TFRKPHN_ljh_so_shake', 50, 'ROK = { add_manpower = -15000 add_stability = -0.05 }', '유신회 장교들 사이에 이탈을 부추깁니다.\\n위원회 인력 §G-15000§!, 위원회 안정도 §G-5%§!', 'has_country_flag = TFRKPHN_ljh_standoff')
D += dec('TFRKPHN_ljh_so_rail', 40, 'add_dynamic_modifier = { modifier = TFRKPHN_ljh_rail days = 180 }', '경부선 철도와 역을 먼저 장악합니다.\\n180일 동안 소모 §G-10%§!, 보급 소모 §G-10%§!', 'has_country_flag = TFRKPHN_ljh_standoff')
D += dec('TFRKPHN_ljh_so_units', 75, 'ROK = { transfer_units_fraction = { target = KOR size = 0.1 army_ratio = 0.12 } }', '한강 이남에 있는 위원회 쪽 부대를 설득해 끌어옵니다.\\n위원회 육군의 §G12%§!가 넘어옵니다.', 'has_country_flag = TFRKPHN_ljh_standoff')
D += dec('TFRKPHN_ljh_so_road', 30, 'add_stability = 0.03 add_manpower = 5000', '서울 시민에게 남쪽으로 내려오는 길을 엽니다.\\n안정도 §G+3%§!, 인력 §G+5000§!', 'has_country_flag = TFRKPHN_ljh_standoff')
D += '}\n'
open(R + 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', 'w', encoding='utf-8', newline='\n').write(D)
open(R + 'common/decisions/categories/TFRKPHN_ljh_nec_category.txt', 'w', encoding='utf-8', newline='\n').write(HDR +
    'TFRKPHN_ljh_nec_category = {\n\ticon = generic_political_actions\n\tpriority = 232\n\tallowed = { original_tag = KOR }\n\tvisible = { has_country_flag = TFRKPHN_ljh_nec_rule }\n}\n'
    'TFRKPHN_ljh_standoff_category = {\n\ticon = generic_military\n\tpriority = 233\n\tscripted_gui = TFRKPHN_ljh_front_gui\n\tvisible_when_empty = yes\n\tallowed = { original_tag = KOR }\n\tvisible = { has_country_flag = TFRKPHN_ljh_standoff }\n}\n')
dm = open(R + 'common/dynamic_modifiers/TFRKPHN_ljh_cw_dynamic_modifiers.txt', encoding='utf-8').read()
if 'TFRKPHN_ljh_rail' not in dm:
    dm += 'TFRKPHN_ljh_rail = {\n\ticon = GFX_idea_TFRKP_placehold_idea\n\tattrition = -0.1\n\tsupply_consumption_factor = -0.1\n}\n'
    open(R + 'common/dynamic_modifiers/TFRKPHN_ljh_cw_dynamic_modifiers.txt', 'w', encoding='utf-8', newline='\n').write(dm)
# 숨은 사건: 위원회가 받는 EADI 지원 둘, 45일째 전쟁과 대아대전
EV2 = (HDR + 'add_namespace = tfrkphn\n'
  'country_event = { id = tfrkphn.7481 hidden = yes is_triggered_only = yes fire_only_once = yes\n'
  '\timmediate = { if = { limit = { country_exists = ROK } ROK = { add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = PRC } add_equipment_to_stockpile = { type = artillery_equipment amount = 300 producer = PRC } add_manpower = 15000 } } }\n}\n'
  'country_event = { id = tfrkphn.7482 hidden = yes is_triggered_only = yes fire_only_once = yes\n'
  '\timmediate = { if = { limit = { country_exists = ROK } transfer_units_fraction = { target = ROK size = 0.05 army_ratio = 0.06 } ROK = { add_stability = 0.05 } } }\n}\n'
  'country_event = { id = tfrkphn.7483 hidden = yes is_triggered_only = yes fire_only_once = yes\n'
  '\timmediate = { clr_country_flag = TFRKPHN_ljh_standoff if = { limit = { country_exists = ROK } ROK = { declare_war_on = { target = KOR type = annex_everything } } TFRKPHN_ljh_gaw_start = yes } }\n}\n')
open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(EV2)
LL = [' TFRKPHN_ljh_nec_category:0 "위원회의 통치"',
      ' TFRKPHN_ljh_nec_category_desc:0 "국가비상위원회가 나라를 쥐었습니다. 헌법 몇 조항은 멈췄고, 방송에는 감독관이 앉았습니다. 계룡의 장성들은 아직 움직이지 않았습니다. 두 번째 명단이 그들에게 닿는 날, 나라는 둘로 갈라집니다."',
      ' TFRKPHN_ljh_standoff_category:0 "마흔닷새"',
      ' TFRKPHN_ljh_standoff_category_desc:0 "나라가 둘로 갈라졌습니다. 서울의 위원회는 동아시아 방위조약에, 부산의 대한민국은 태평양방위조약기구에 들었습니다. 아직 총성은 없습니다. §R마흔닷새가 지나면 위원회가 선전포고를 하고 대아대전이 터집니다.§! 그때까지 하나라도 더 끌어와야 합니다."',
      ' TFRKPHN_ljh_standoff_m:0 "전쟁까지"', ' TFRKPHN_ljh_standoff_m_desc:0 "마흔닷새가 지나면 위원회가 선전포고를 하고 대아대전이 터집니다."',
      ' TFRKPHN_ljh_standoff_end_tt:0 "§R위원회가 선전포고를 하고 대아대전이 터집니다.§!"',
      ' TFRKPHN_rok_kwon:0 "이상훈"', ' TFRKPHN_ggg_party:0 "구국군"', ' TFRKPHN_ggg_party_long:0 "구국군 비상지휘부"', ' TFRKPHN_ljh_rail:0 "경부선 장악"']
NM = {'TFRKPHN_ljh_nec_chaebol': '재벌 자산을 몰수한다', 'TFRKPHN_ljh_nec_media': '방송에 감독관을 앉힌다', 'TFRKPHN_ljh_nec_yusin': '유신회에 부대를 맡긴다',
      'TFRKPHN_ljh_nec_list': '두 번째 명단을 준비한다', 'TFRKPHN_ljh_so_arsenal': '예비군 무기고를 연다', 'TFRKPHN_ljh_so_pdto': 'PDTO에 지원을 요청한다',
      'TFRKPHN_ljh_so_shake': '유신회를 흔든다', 'TFRKPHN_ljh_so_rail': '경부선을 먼저 잡는다', 'TFRKPHN_ljh_so_units': '한강 이남 부대를 끌어온다', 'TFRKPHN_ljh_so_road': '남쪽으로 내려오는 길을 연다'}
for k, tt in TT.items(): LL += [f' {k}:0 "{NM[k]}"', f' {k}_tt:0 "{tt}"']
open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'a', encoding='utf-8', newline='\n').write('\n'.join(LL) + '\n')

# 구국군 쪽 지도자 (사용자 1시 38분 "처음에는 남영신 이후 이정현"): 갈라질 때 남영신, 7337 이정현 이야기에서 이정현으로 바뀐다.
open(R + 'common/characters/TFRKPHN_ljh_lee_characters.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 이정현 (본편에 없는 인물). 초상화는 지선 판에서 쓰던 그림. tools/ljh_pre/build.py 가 만든다.\ncharacters = {\n'
    '\tKOR_TFRKPHN_lee_jung_hyun_char = {\n\t\tname = KOR_TFRKPHN_lee_jung_hyun_char\n'
    '\t\tportraits = { civilian = { large = "gfx/leaders/KOR/TFRKPHN_lee_jung_hyun.png" } }\n\t}\n}\n')
open(R + 'common/scripted_effects/TFRKPHN_ljh_lead_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 이정현이 구국군 쪽 대한민국의 지도자가 된다 (7337). tools/ljh_pre/build.py 가 만든다.\n'
    'TFRKPHN_ljh_lead = {\n'
    '\tif = { limit = { has_character = KOR_nam_young_sin_char } KOR_nam_young_sin_char = { remove_country_leader_role = { ideology = military_junta } } }\n'
    '\tif = { limit = { NOT = { has_character = KOR_TFRKPHN_lee_jung_hyun_char } } recruit_character = KOR_TFRKPHN_lee_jung_hyun_char }\n'
    '\tset_politics = { ruling_party = conservative elections_allowed = no }\n'
    '\tKOR_TFRKPHN_lee_jung_hyun_char = { add_country_leader_role = { country_leader = { ideology = constitutionalist desc = KOR_TFRKPHN_lee_jung_hyun_desc expire = "2070.1.1" } promote_leader = yes } }\n'
    '}\n')
p = R + 'events/TFRKPHN_ljh_events.txt'; s = open(p, encoding='utf-8', newline='').read()
a = 'set_country_flag = TFRKPHN_ljh_route'
if 'TFRKPHN_ljh_lead = yes' not in s:
    s = s.replace(a, a + ' TFRKPHN_ljh_lead = yes', 1); open(p, 'w', encoding='utf-8', newline='').write(s)
open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'a', encoding='utf-8', newline='\n').write(
    ' KOR_TFRKPHN_lee_jung_hyun_char:0 "이정현"\n'
    ' KOR_TFRKPHN_lee_jung_hyun_desc:0 "출생: 1958년 대한민국 전라남도 곡성\\n\\n이력: 대한민국의 대통령\\n이정현은 박근혜 정부에서 청와대 정무수석과 홍보수석을 지냈습니다. 2014년 보궐선거에서 전라남도 순천 곡성에 보수정당 후보로 당선되어 지역주의의 벽을 넘었고, 2016년 다시 당선된 뒤 새누리당 대표가 되었습니다.\\n\\n여의도가 무너진 뒤 남영신이 그를 찾아왔습니다. 그는 자기가 이런 큰일에 어울리지 않는다는 것을 압니다. 그래도 그가 하지 않으면 맡을 사람이 없습니다."\n')

# 플레이어가 고른다 (사용자 1시 49분 "플레이어가 위원회 아니면 구국군중 선택할수있게"):
# 「두 번째 명단」의 셋째 선택지 「위원회의 편에 선다」를 고르면 나라가 갈린 뒤 플레이어가 위원회(ROK)를 맡는다.
# 위원회 쪽 결정 탭 「마흔닷새 (위원회)」, 플레이어가 위원회면 대한민국(AI)도 PDTO 지원을 받는다, 위원회가 이기면 7484 「붉은 반도」.
T2 = {7484: ('붉은 반도', 'GFX_TFRKPHN_imp_gavel',
 "부산항의 마지막 배가 떠난 것은 새벽 네 시였다. 구국군 장성 몇과 가족들, 그리고 끝까지 남았던 사단 참모들이 일본으로 가는 화물선에 올랐다. 부두에 남은 병사들은 총을 내려놓고 줄을 섰다. 그들을 맞은 것은 계급장 없는 군복의 젊은 장교들이었다.\n\n"
 "위원회는 그날 정오 전쟁이 끝났다고 발표했다. 발표문에는 승리라는 낱말이 세 번 나왔다. 광장에는 붉은 조끼를 입은 사람들이 모였지만, 지난해 토요일만큼 많지는 않았다. 사람들은 이제 무엇을 들고 나가야 하는지 알지 못했다.\n\n"
 "한 달 뒤 위원회는 새 헌법 초안을 내놓았다. 국회는 없었다. 초안을 검토한 것은 위원회 상임위원들이었고, 그 뒤에는 유신회 장교들이 앉아 있었다. 그들은 이제 서른을 갓 넘긴 대령이었다.\n\n"
 "부산의 임시 청사였던 건물에는 위원회의 붉은 깃발이 올라갔다. 건물 앞을 지나던 사람들은 고개를 들지 않았다. 나라는 하나로 돌아왔다. 다만 그것이 누구의 나라인지는 아무도 소리 내어 묻지 않았다.",
 [('나라는 하나가 되었다.', 'add_stability = 0.05', 0, 0)])}
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
for i, (t, pic, d, opts) in T2.items():
    if f'id = tfrkphn.{i}' not in _ev:
        _ev += f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n\tdesc = tfrkphn.{i}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{i}.a {opts[0][1]} }}\n}}\n'
# 플레이어가 위원회면 대한민국(AI)도 PDTO 지원을 받는다 (10일, 25일)
_ev = _ev.replace("country_event = { id = tfrkphn.7481 hidden = yes is_triggered_only = yes fire_only_once = yes\n\timmediate = {",
                  "country_event = { id = tfrkphn.7481 hidden = yes is_triggered_only = yes fire_only_once = yes\n\timmediate = { if = { limit = { has_global_flag = TFRKPHN_ljh_play_nec } add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = JAP } add_manpower = 15000 }", 1)
open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)
_oa = open(R + 'common/on_actions/TFRKPHN_ljh_cw_on_actions.txt', encoding='utf-8').read()
if 'on_daily_ROK' not in _oa:
    _oa = _oa.rstrip().rstrip('}') + ('\ton_daily_ROK = { effect = { if = { limit = { has_global_flag = TFRKPHN_ljh_play_nec NOT = { has_global_flag = TFRKPHN_ljh_nec_won } NOT = { country_exists = KOR } } '
                                     'set_global_flag = TFRKPHN_ljh_nec_won country_event = { id = tfrkphn.7484 days = 3 } } } }\n}\n')
    open(R + 'common/on_actions/TFRKPHN_ljh_cw_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(_oa)
# 위원회 쪽 마흔닷새
TT2 = {}
def dec2(key, pp, eff, tt):
    TT2[key] = tt
    return (f'\t{key} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\n\t\tfire_only_once = yes\n\t\tvisible = {{ OR = {{ has_global_flag = TFRKPHN_ljh_play_nec is_ai = no }} }}\n'
            f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = {key}_tt\n\t\t\thidden_effect = {{ {eff} }}\n\t\t}}\n\t\tai_will_do = {{ factor = 0 }}\n\t}}\n')
D2 = HDR + 'TFRKPHN_ljh_nec_so_category = {\n'
D2 += dec2('TFRKPHN_ljh_ns_eadi', 50, 'add_war_support = 0.03 add_equipment_to_stockpile = { type = infantry_equipment amount = 2000 producer = PRC } add_equipment_to_stockpile = { type = artillery_equipment amount = 200 producer = PRC }', 'EADI에 지원을 요청합니다.\\n보병 장비 §G+2000§!, 포 §G+200§!, 전쟁 지지도 §G+3%§!')
D2 += dec2('TFRKPHN_ljh_ns_mob', 25, 'add_manpower = 30000 add_stability = -0.05', '수도권에 총동원령을 내립니다.\\n인력 §G+30000§!, 안정도 §R-5%§!')
D2 += dec2('TFRKPHN_ljh_ns_yusin', 40, 'army_experience = 30 add_dynamic_modifier = { modifier = TFRKPHN_ljh_rush days = 120 }', '유신회 청년 장교들에게 돌격 부대를 맡깁니다.\\n육군 경험치 §G+30§!, 120일 동안 공격 §G+15%§!, 이동 속도 §G+10%§!, 안정도 §R-5%§!')
D2 += dec2('TFRKPHN_ljh_ns_shake', 50, 'KOR = { add_manpower = -15000 add_stability = -0.05 }', '부산의 장성들 사이에 이탈을 부추깁니다.\\n대한민국 인력 §G-15000§!, 대한민국 안정도 §G-5%§!')
D2 += dec2('TFRKPHN_ljh_ns_units', 75, 'KOR = { transfer_units_fraction = { target = ROK size = 0.1 army_ratio = 0.12 } }', '한강 이남에 남은 부대를 설득해 끌어옵니다.\\n대한민국 육군의 §G12%§!가 넘어옵니다.')
D2 += '}\n'
open(R + 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', 'w', encoding='utf-8', newline='\n').write(D2)
open(R + 'common/decisions/categories/TFRKPHN_ljh_nec_so_category.txt', 'w', encoding='utf-8', newline='\n').write(HDR +
    'TFRKPHN_ljh_nec_so_category = {\n\ticon = generic_military\n\tpriority = 233\n\tscripted_gui = TFRKPHN_ljh_front_gui\n\tvisible_when_empty = yes\n\tallowed = { original_tag = ROK }\n\tvisible = { OR = { has_global_flag = TFRKPHN_ljh_play_nec is_ai = no } country_exists = KOR KOR = { has_country_flag = TFRKPHN_ljh_standoff } }\n}\n')
NM2 = {'TFRKPHN_ljh_ns_eadi': 'EADI에 지원을 요청한다', 'TFRKPHN_ljh_ns_mob': '수도권 총동원령', 'TFRKPHN_ljh_ns_yusin': '유신회에 돌격 부대를 맡긴다', 'TFRKPHN_ljh_ns_shake': '부산을 흔든다', 'TFRKPHN_ljh_ns_units': '한강 이남 부대를 끌어온다'}
L2 = [' TFRKPHN_ljh_nec_so_category:0 "마흔닷새 (위원회)"',
      ' TFRKPHN_ljh_nec_so_category_desc:0 "나라가 둘로 갈라졌습니다. 우리는 서울의 국가비상위원회이고, 동아시아 방위조약에 들었습니다. 부산의 반동 장성들은 태평양방위조약기구에 매달렸습니다. §R마흔닷새가 지나면 선전포고를 하고 대아대전이 터집니다.§!"',
      ' TFRKPHN_ljh_pick_nec_tt:0 "§R나라가 둘로 갈라지고, 우리는 위원회(서울)를 맡습니다.§! 지도자는 이상훈, 동아시아 방위조약에 듭니다.\\n결정 탭 §Y마흔닷새 (위원회)§!가 열리고, 마흔닷새 뒤 대아대전이 터집니다."']
for k, tt in TT2.items(): L2 += [f' {k}:0 "{NM2[k]}"', f' {k}_tt:0 "{tt}"']
for i, (t, pic, d, opts) in T2.items(): L2 += [f' tfrkphn.{i}.t:0 "{t}"', f' tfrkphn.{i}.d:0 "{esc(d)}"', f' tfrkphn.{i}.a:0 "{opts[0][0]}"']
open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'a', encoding='utf-8', newline='\n').write('\n'.join(L2) + '\n')

# 충청 쟁탈 (사용자 1시 51분 "45일간의 기간중 충청도를 두고 서로 교전하는 디시전, 기간은 30일로 하고 더 디시전 누른쪽이 가져가도록"):
# 갈리는 날부터 30일 동안 양쪽이 충청 결정을 누를 때마다 점수가 쌓인다 (전역 변수 TFRKPHN_cc_k 대한민국, TFRKPHN_cc_r 위원회).
# AI 쪽은 사흘마다 1점씩 저절로 쌓인다. 30일째 위원회 점수가 더 높으면 충청(525)이 위원회로 넘어간다. 같으면 지금 가진 쪽(대한민국)이 지킨다.
CC_START = ('\t\tset_global_variable = { TFRKPHN_cc_k = 0 }\n\t\tset_global_variable = { TFRKPHN_cc_r = 0 }\n\t\tset_global_flag = TFRKPHN_cc_open\n'
            '\t\tcountry_event = { id = tfrkphn.7485 days = 30 }\n')
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
if 'TFRKPHN_cc_open' not in _cw:
    _cw = _cw.replace('\t\tset_country_flag = TFRKPHN_ljh_standoff\n', '\t\tset_country_flag = TFRKPHN_ljh_standoff\n' + CC_START, 1)
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)
def ccdec(key, side, pp, pts, cd, tt):
    var = 'TFRKPHN_cc_k' if side == 'k' else 'TFRKPHN_cc_r'
    vis = 'has_global_flag = TFRKPHN_cc_open' + ('' if side == 'k' else ' OR = { has_global_flag = TFRKPHN_ljh_play_nec is_ai = no }')
    return (f'\t{key} = {{\n\t\ticon = GFX_decision_generic_military\n\t\tcost = {pp}\n\t\tdays_re_enable = {cd}\n\t\tvisible = {{ {vis} }}\n'
            f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = {key}_tt\n\t\t\thidden_effect = {{ add_to_global_variable = {{ {var} = {pts} }} }}\n\t\t}}\n\t\tai_will_do = {{ factor = 0 }}\n\t}}\n')
CCK = ccdec('TFRKPHN_cc_k1', 'k', 15, 1, 3, '충청 전선에 부대를 보냅니다.\\n충청 쟁탈 §G+1§! (사흘마다 다시)') + ccdec('TFRKPHN_cc_k2', 'k', 25, 2, 7, '대전과 청주의 시민을 설득합니다.\\n충청 쟁탈 §G+2§! (이레마다 다시)')
CCR = ccdec('TFRKPHN_cc_r1', 'r', 15, 1, 3, '충청 전선에 유신회 부대를 보냅니다.\\n충청 쟁탈 §G+1§! (사흘마다 다시)') + ccdec('TFRKPHN_cc_r2', 'r', 25, 2, 7, '대전과 청주에 위원회 선전대를 보냅니다.\\n충청 쟁탈 §G+2§! (이레마다 다시)')
_d = open(R + 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', encoding='utf-8').read()
if 'TFRKPHN_cc_k1' not in _d:
    _d = _d.replace('TFRKPHN_ljh_standoff_category = {\n', 'TFRKPHN_ljh_standoff_category = {\n' + CCK, 1)
    open(R + 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', 'w', encoding='utf-8', newline='\n').write(_d)
_d = open(R + 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', encoding='utf-8').read()
if 'TFRKPHN_cc_r1' not in _d:
    _d = _d.replace('TFRKPHN_ljh_nec_so_category = {\n', 'TFRKPHN_ljh_nec_so_category = {\n' + CCR, 1)
    open(R + 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', 'w', encoding='utf-8', newline='\n').write(_d)
# AI 쪽 점수
_oa = open(R + 'common/on_actions/TFRKPHN_ljh_cw_on_actions.txt', encoding='utf-8').read()
if 'TFRKPHN_cc_ai' not in _oa:
    _oa = _oa.replace('\ton_daily_KOR = { effect = {\n', '\ton_daily_KOR = { effect = {\n'
        '\t\tif = { limit = { is_ai = yes has_global_flag = TFRKPHN_cc_open NOT = { has_country_flag = TFRKPHN_cc_ai } } set_country_flag = { flag = TFRKPHN_cc_ai days = 3 value = 1 } add_to_global_variable = { TFRKPHN_cc_k = 1 } }\n', 1)
    _oa = _oa.replace('\ton_daily_ROK = { effect = { ', '\ton_daily_ROK = { effect = { '
        'if = { limit = { is_ai = yes has_global_flag = TFRKPHN_cc_open NOT = { has_country_flag = TFRKPHN_cc_ai } } set_country_flag = { flag = TFRKPHN_cc_ai days = 3 value = 1 } add_to_global_variable = { TFRKPHN_cc_r = 1 } } ', 1)
    open(R + 'common/on_actions/TFRKPHN_ljh_cw_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(_oa)
# 30일째 판가름 (KOR 범위에서 뜬다)
T3 = {7486: ('충청을 지켰다', 'GFX_TFRKPHN_angry_rally',
  "서른 날 동안 충청은 주인이 없었다. 대전역 광장에는 낮에는 구국군의 태극기가, 밤에는 위원회의 붉은 깃발이 걸렸다. 청주의 도청 앞에서는 두 쪽 선전 차량이 같은 시각에 확성기를 틀었다.\\n\\n"
  "서른하루째 아침, 대전 둔산의 위원회 선전대 사무실은 비어 있었다. 유신회 부대는 밤사이 천안 북쪽으로 물러났다. 계룡에서 내려온 구국군 연대가 대전 시청에 들어갔을 때, 시청 직원들은 평소처럼 출근해 있었다. 그들은 어느 쪽이 들어오든 출근하기로 이미 마음먹고 있었다.\\n\\n"
  "충청은 대한민국에 남았다. 계룡의 상황판에서 붉은 핀 몇 개가 빠졌다."),
  7487: ('충청을 잃었다', 'GFX_TFRKPHN_angry_rally',
  "서른 날 동안 충청은 주인이 없었다. 대전역 광장에는 낮에는 구국군의 태극기가, 밤에는 위원회의 붉은 깃발이 걸렸다. 청주의 도청 앞에서는 두 쪽 선전 차량이 같은 시각에 확성기를 틀었다.\\n\\n"
  "서른하루째 새벽, 계룡의 사령부는 짐을 쌌다. 충청 전선의 연대들은 차례로 대구 쪽으로 물러났다. 대전 시청에는 위원회의 감독관이 들어왔고, 시청 직원들은 평소처럼 출근해 있었다. 그들은 어느 쪽이 들어오든 출근하기로 이미 마음먹고 있었다.\\n\\n"
  "충청은 위원회로 넘어갔다. 구국군은 계룡을 잃었고, 지휘부는 부산으로 내려갔다.")}
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
if 'id = tfrkphn.7485' not in _ev:
    _ev += ('country_event = { id = tfrkphn.7485 hidden = yes is_triggered_only = yes fire_only_once = yes\n'
            '\timmediate = { clr_global_flag = TFRKPHN_cc_open\n'
            '\t\tif = { limit = { check_variable = { global.TFRKPHN_cc_r > global.TFRKPHN_cc_k } country_exists = ROK 525 = { is_owned_by = KOR } } ROK = { transfer_state = 525 } set_global_flag = TFRKPHN_ljh_cc_lost country_event = { id = tfrkphn.7487 } if = { limit = { country_exists = ROK } ROK = { country_event = { id = tfrkphn.7487 } } } }\n'
            '\t\telse = { country_event = { id = tfrkphn.7486 } if = { limit = { country_exists = ROK } ROK = { country_event = { id = tfrkphn.7486 } } } }\n'
            '\t}\n}\n')
    for i, (t, pic, d) in T3.items():
        _ev += f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n\tdesc = tfrkphn.{i}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\toption = {{ name = tfrkphn.{i}.a }}\n}}\n'
    open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)
L3 = [' TFRKPHN_cc_k1:0 "충청 전선에 부대를 보낸다"', ' TFRKPHN_cc_k2:0 "대전과 청주의 시민을 설득한다"',
      ' TFRKPHN_cc_r1:0 "충청 전선에 유신회 부대를 보낸다"', ' TFRKPHN_cc_r2:0 "대전과 청주에 선전대를 보낸다"',
      ' TFRKPHN_cc_k1_tt:0 "충청 전선에 부대를 보냅니다.\\n충청 쟁탈 §G+1§! (사흘마다 다시)\\n지금 대한민국 §Y[?global.TFRKPHN_cc_k|0]§! 대 위원회 §R[?global.TFRKPHN_cc_r|0]§!"',
      ' TFRKPHN_cc_k2_tt:0 "대전과 청주의 시민을 설득합니다.\\n충청 쟁탈 §G+2§! (이레마다 다시)\\n지금 대한민국 §Y[?global.TFRKPHN_cc_k|0]§! 대 위원회 §R[?global.TFRKPHN_cc_r|0]§!"',
      ' TFRKPHN_cc_r1_tt:0 "충청 전선에 유신회 부대를 보냅니다.\\n충청 쟁탈 §G+1§! (사흘마다 다시)\\n지금 위원회 §Y[?global.TFRKPHN_cc_r|0]§! 대 대한민국 §R[?global.TFRKPHN_cc_k|0]§!"',
      ' TFRKPHN_cc_r2_tt:0 "대전과 청주에 위원회 선전대를 보냅니다.\\n충청 쟁탈 §G+2§! (이레마다 다시)\\n지금 위원회 §Y[?global.TFRKPHN_cc_r|0]§! 대 대한민국 §R[?global.TFRKPHN_cc_k|0]§!"']
for i, (t, pic, d) in T3.items(): L3 += [f' tfrkphn.{i}.t:0 "{t}"', f' tfrkphn.{i}.d:0 "{d}"', f' tfrkphn.{i}.a:0 "알겠다."']
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
_l = '\n'.join(x for x in _l.split('\n') if not x.startswith((' TFRKPHN_cc_k1_tt', ' TFRKPHN_cc_k2_tt', ' TFRKPHN_cc_r1_tt', ' TFRKPHN_cc_r2_tt')))
open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n' + '\n'.join(L3) + '\n')

# 충청 쟁탈 결정 더 (사용자 1시 53분 "pdto eadi 공군의 지원을 받는다, 지하 봉기를 조직한다 이런 거"):
def ccdec2(key, side, pp, pts, cd, extra, tt, need=''):
    var = 'TFRKPHN_cc_k' if side == 'k' else 'TFRKPHN_cc_r'
    vis = 'has_global_flag = TFRKPHN_cc_open' + ('' if side == 'k' else ' OR = { has_global_flag = TFRKPHN_ljh_play_nec is_ai = no }')
    return (f'\t{key} = {{\n\t\ticon = GFX_decision_generic_military\n\t\tcost = {pp}\n\t\tdays_re_enable = {cd}\n\t\tvisible = {{ {vis} }}\n\t\tavailable = {{ {need} }}\n'
            f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = {key}_tt\n\t\t\t{extra}\n\t\t\thidden_effect = {{ add_to_global_variable = {{ {var} = {pts} }} }}\n\t\t}}\n\t\tai_will_do = {{ factor = 0 }}\n\t}}\n')
CC2 = {  # 키: (쪽, 이름, 정치력, 점수, 다시, 덧효과, 설명, 조건)
 'TFRKPHN_cc_k3': ('k', 'PDTO 공군의 지원을 받는다', 40, 3, 10, '', '오키나와와 규슈에서 뜬 PDTO 전투기가 충청 상공을 지킵니다.', 'country_exists = JAP'),
 'TFRKPHN_cc_k4': ('k', '지하 봉기를 조직한다', 30, 2, 10, 'add_stability = -0.01', '위원회가 쥔 마을마다 구국군과 내통하는 사람들을 묶습니다.\\n안정도 §R-1%§!', ''),
 'TFRKPHN_cc_k5': ('k', '예비군을 소집한다', 20, 1, 5, 'add_manpower = -2000', '충청의 예비군 동원 훈련장을 엽니다.\\n인력 §R-2000§!', ''),
 'TFRKPHN_cc_k6': ('k', '경부선에 장갑열차를 띄운다', 35, 2, 10, '', '조치원과 대전 사이 철길에 철판을 덧댄 열차를 오가게 합니다.', ''),
 'TFRKPHN_cc_r3': ('r', 'EADI 공군의 지원을 받는다', 40, 3, 10, '', '산둥에서 뜬 EADI 폭격기가 충청 전선의 구국군 진지를 칩니다.', 'country_exists = PRC'),
 'TFRKPHN_cc_r4': ('r', '지하 세포를 깨운다', 30, 2, 10, 'add_stability = -0.01', '대전과 청주에 숨어 있던 위원회 세포들에게 봉기 신호를 보냅니다.\\n안정도 §R-1%§!', ''),
 'TFRKPHN_cc_r5': ('r', '청년 돌격대를 보낸다', 20, 1, 5, 'add_manpower = -2000', '수도권의 청년 돌격대를 남쪽으로 내려보냅니다.\\n인력 §R-2000§!', ''),
 'TFRKPHN_cc_r6': ('r', '유신회 특공대를 침투시킨다', 35, 2, 10, '', '계룡 뒤쪽으로 유신회 특공대를 들여보내 보급로를 끊습니다.', ''),
}
for side, fn, cat in (('k', 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', 'TFRKPHN_ljh_standoff_category = {\n'),
                      ('r', 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', 'TFRKPHN_ljh_nec_so_category = {\n')):
    _d = open(R + fn, encoding='utf-8').read()
    add = ''.join(ccdec2(k, *v[:1], v[2], v[3], v[4], v[5], v[6], v[7]) for k, v in CC2.items() if v[0] == side and f'\t{k} = {{' not in _d)
    if add: _d = _d.replace(cat, cat + add, 1); open(R + fn, 'w', encoding='utf-8', newline='\n').write(_d)
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
L4 = []
for k, (side, nm, pp, pts, cd, ex, desc, need) in CC2.items():
    if f' {k}:0' in _l: continue
    me, you = (('대한민국', 'TFRKPHN_cc_k'), ('위원회', 'TFRKPHN_cc_r')) if side == 'k' else (('위원회', 'TFRKPHN_cc_r'), ('대한민국', 'TFRKPHN_cc_k'))
    L4 += [f' {k}:0 "{nm}"', f' {k}_tt:0 "{desc}\\n충청 쟁탈 §G+{pts}§! ({cd}일마다 다시)\\n지금 {me[0]} §Y[?global.{me[1]}|0]§! 대 {you[0]} §R[?global.{you[1]}|0]§!"']
if L4: open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n' + '\n'.join(L4) + '\n')

# 함대 쟁탈과 한국은행 금고 (사용자 1시 58분 "1번과 3번도"), 북한은 무조건 끼어든다 ("북한은 무조건 끼어들게").
# 두 쟁탈도 갈린 날부터 30일, 충청과 같은 방식 (전역 변수 TFRKPHN_nv_k/r 함대, TFRKPHN_gd_k/r 금고). 30일째 7488이 가른다.
# 함대: 이긴 쪽이 진 쪽 해군의 60%를 가져온다. 금고: 이긴 쪽 유동성 +60, 진 쪽 -30 (같으면 대한민국).
# 북한: 45일째 선전포고 때 북한이 있으면 반드시 대한민국에 선전포고한다 (위원회와는 싸우지 않는다). 양쪽에 7489 「휴전선이 열렸다」.
CC3 = {
 'TFRKPHN_nv_k1': ('k', 'nv', '진해 함대 사령부를 찾아간다', 30, 2, 7, '', '진해의 해군작전사령부 지휘관들을 직접 만납니다.', ''),
 'TFRKPHN_nv_k2': ('k', 'nv', 'PDTO 함대와 연합 훈련을 연다', 40, 3, 10, '', '대한해협에서 PDTO 함대와 연합 훈련을 엽니다. 함장들은 누가 진짜 동맹인지 봅니다.', 'country_exists = JAP'),
 'TFRKPHN_nv_k3': ('k', 'nv', '수병들에게 밀린 봉급을 준다', 20, 1, 5, 'set_temp_variable = { income_var_temp = -10 } add_income_with_inflation = yes', '밀린 봉급을 부산에서 먼저 줍니다.\\n유동성 §R-10§!', ''),
 'TFRKPHN_nv_r1': ('r', 'nv', '평택 2함대를 찾아간다', 30, 2, 7, '', '평택의 2함대 지휘관들을 위원회로 부릅니다.', ''),
 'TFRKPHN_nv_r2': ('r', 'nv', 'EADI 함대와 연합 훈련을 연다', 40, 3, 10, '', '서해에서 EADI 함대와 연합 훈련을 엽니다.', 'country_exists = PRC'),
 'TFRKPHN_nv_r3': ('r', 'nv', '함정마다 정치 장교를 태운다', 20, 1, 5, 'add_stability = -0.01', '유신회 위관들을 함정마다 정치 장교로 태웁니다.\\n안정도 §R-1%§!', ''),
 'TFRKPHN_gd_k1': ('k', 'gd', '해외 예치금 동결을 요청한다', 40, 3, 10, '', '도쿄와 싱가포르에 맡긴 외환을 서울이 꺼내지 못하게 PDTO 나라들에 동결을 요청합니다.', 'country_exists = JAP'),
 'TFRKPHN_gd_k2': ('k', 'gd', '부산 지점을 본점으로 선포한다', 30, 2, 7, '', '한국은행 부산 지점을 임시 본점으로 선포하고 새 지폐 인쇄를 준비합니다.', ''),
 'TFRKPHN_gd_k3': ('k', 'gd', '시중 은행 전산을 끊는다', 20, 1, 5, 'add_stability = -0.01', '서울 본점과 연결된 시중 은행 전산을 끊습니다.\\n안정도 §R-1%§!', ''),
 'TFRKPHN_gd_r1': ('r', 'gd', '본점 금고를 연다', 30, 2, 7, '', '서울 본점 지하 금고를 위원회가 직접 엽니다.', ''),
 'TFRKPHN_gd_r2': ('r', 'gd', 'EADI에 외환을 맡긴다', 40, 3, 10, '', '동결되기 전에 외환을 EADI 나라 은행으로 옮깁니다.', 'country_exists = PRC'),
 'TFRKPHN_gd_r3': ('r', 'gd', '예금 인출을 막는다', 20, 1, 5, 'add_stability = -0.01', '시중 은행 예금 인출을 막고 위원회 채권으로 바꿉니다.\\n안정도 §R-1%§!', ''),
}
NAME3 = {'nv': '함대 쟁탈', 'gd': '금고 쟁탈'}
def ccdec3(key, side, kind, pp, pts, cd, extra, need):
    var = f'TFRKPHN_{kind}_{side}'
    vis = 'has_global_flag = TFRKPHN_cc_open' + ('' if side == 'k' else ' OR = { has_global_flag = TFRKPHN_ljh_play_nec is_ai = no }')
    return (f'\t{key} = {{\n\t\ticon = GFX_decision_generic_military\n\t\tcost = {pp}\n\t\tdays_re_enable = {cd}\n\t\tvisible = {{ {vis} }}\n\t\tavailable = {{ {need} }}\n'
            f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = {key}_tt\n\t\t\t{extra}\n\t\t\thidden_effect = {{ add_to_global_variable = {{ {var} = {pts} }} }}\n\t\t}}\n\t\tai_will_do = {{ factor = 0 }}\n\t}}\n')
for side, fn, cat in (('k', 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', 'TFRKPHN_ljh_standoff_category = {\n'),
                      ('r', 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', 'TFRKPHN_ljh_nec_so_category = {\n')):
    _d = open(R + fn, encoding='utf-8').read()
    add = ''.join(ccdec3(k, v[0], v[1], v[3], v[4], v[5], v[6], v[8]) for k, v in CC3.items() if v[0] == side and f'\t{k} = {{' not in _d)
    if add: _d = _d.replace(cat, cat + add, 1); open(R + fn, 'w', encoding='utf-8', newline='\n').write(_d)
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
if 'TFRKPHN_nv_k' not in _cw:
    _cw = _cw.replace('\t\tset_global_flag = TFRKPHN_cc_open\n', '\t\tset_global_flag = TFRKPHN_cc_open\n'
        '\t\tset_global_variable = { TFRKPHN_nv_k = 0 }\n\t\tset_global_variable = { TFRKPHN_nv_r = 0 }\n\t\tset_global_variable = { TFRKPHN_gd_k = 0 }\n\t\tset_global_variable = { TFRKPHN_gd_r = 0 }\n'
        '\t\tcountry_event = { id = tfrkphn.7488 days = 30 }\n', 1)
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)
_oa = open(R + 'common/on_actions/TFRKPHN_ljh_cw_on_actions.txt', encoding='utf-8').read()
_oa = _oa.replace('add_to_global_variable = { TFRKPHN_cc_k = 1 } }', 'add_to_global_variable = { TFRKPHN_cc_k = 1 } add_to_global_variable = { TFRKPHN_nv_k = 1 } add_to_global_variable = { TFRKPHN_gd_k = 1 } }')
_oa = _oa.replace('add_to_global_variable = { TFRKPHN_cc_r = 1 } }', 'add_to_global_variable = { TFRKPHN_cc_r = 1 } add_to_global_variable = { TFRKPHN_nv_r = 1 } add_to_global_variable = { TFRKPHN_gd_r = 1 } }')
open(R + 'common/on_actions/TFRKPHN_ljh_cw_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(_oa)
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
if 'id = tfrkphn.7488' not in _ev:
    _ev += ('country_event = { id = tfrkphn.7488 hidden = yes is_triggered_only = yes fire_only_once = yes\n\timmediate = {\n'
            '\t\tif = { limit = { country_exists = ROK }\n'
            '\t\t\tif = { limit = { check_variable = { global.TFRKPHN_nv_r > global.TFRKPHN_nv_k } } set_global_flag = TFRKPHN_nv_rok transfer_units_fraction = { target = ROK size = 0.01 stockpile_ratio = 0 army_ratio = 0 air_ratio = 0 navy_ratio = 0.6 } }\n'
            '\t\t\telse = { ROK = { transfer_units_fraction = { target = KOR size = 0.01 stockpile_ratio = 0 army_ratio = 0 air_ratio = 0 navy_ratio = 0.6 } } }\n'
            '\t\t\tif = { limit = { check_variable = { global.TFRKPHN_gd_r > global.TFRKPHN_gd_k } } set_global_flag = TFRKPHN_gd_rok ROK = { set_temp_variable = { income_var_temp = 60 } add_income_with_inflation = yes } set_temp_variable = { income_var_temp = -30 } add_income_with_inflation = yes }\n'
            '\t\t\telse = { set_temp_variable = { income_var_temp = 60 } add_income_with_inflation = yes ROK = { set_temp_variable = { income_var_temp = -30 } add_income_with_inflation = yes } }\n'
            '\t\t\tcountry_event = { id = tfrkphn.7490 } ROK = { country_event = { id = tfrkphn.7490 } }\n'
            '\t\t}\n\t}\n}\n')
    _ev += ('country_event = {\n\tid = tfrkphn.7490\n\ttitle = tfrkphn.7490.t\n\tdesc = { trigger = { has_global_flag = TFRKPHN_nv_rok has_global_flag = TFRKPHN_gd_rok } text = tfrkphn.7490.d_rr }\n'
            '\tdesc = { trigger = { has_global_flag = TFRKPHN_nv_rok NOT = { has_global_flag = TFRKPHN_gd_rok } } text = tfrkphn.7490.d_rk }\n'
            '\tdesc = { trigger = { NOT = { has_global_flag = TFRKPHN_nv_rok } has_global_flag = TFRKPHN_gd_rok } text = tfrkphn.7490.d_kr }\n'
            '\tdesc = { trigger = { NOT = { has_global_flag = TFRKPHN_nv_rok } NOT = { has_global_flag = TFRKPHN_gd_rok } } text = tfrkphn.7490.d_kk }\n'
            '\tpicture = GFX_TFRKPHN_imp_gavel\n\tis_triggered_only = yes\n\toption = { name = tfrkphn.7490.a }\n}\n')
    _ev += ('country_event = {\n\tid = tfrkphn.7489\n\ttitle = tfrkphn.7489.t\n\tdesc = tfrkphn.7489.d\n\tpicture = GFX_TFRKPHN_angry_rally\n\tis_triggered_only = yes\n\toption = { name = tfrkphn.7489.a }\n}\n')
    # 45일째: 북한은 반드시 대한민국에 선전포고
    _ev = _ev.replace('ROK = { declare_war_on = { target = KOR type = annex_everything } } TFRKPHN_ljh_gaw_start = yes',
        'ROK = { declare_war_on = { target = KOR type = annex_everything } } TFRKPHN_ljh_gaw_start = yes '
        'if = { limit = { country_exists = PRK NOT = { has_war_with = PRK } } PRK = { declare_war_on = { target = KOR type = annex_everything } } } '
        'country_event = { id = tfrkphn.7489 days = 1 } ROK = { country_event = { id = tfrkphn.7489 days = 1 } }')
    open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
L5 = []
for k, (side, kind, nm, pp, pts, cd, ex, desc, need) in CC3.items():
    if f' {k}:0' in _l: continue
    me, you = ('대한민국', '위원회') if side == 'k' else ('위원회', '대한민국')
    ov = 'r' if side == 'k' else 'k'
    L5 += [f' {k}:0 "{nm}"', f' {k}_tt:0 "{desc}\\n{NAME3[kind]} §G+{pts}§! ({cd}일마다 다시)\\n지금 {me} §Y[?global.TFRKPHN_{kind}_{side}|0]§! 대 {you} §R[?global.TFRKPHN_{kind}_{ov}|0]§!"']
if ' tfrkphn.7489.t:0' not in _l:
    L5 += [' tfrkphn.7489.t:0 "휴전선이 열렸다"',
      ' tfrkphn.7489.d:0 "부산과 서울이 서로에게 선전포고를 한 이튿날 새벽, 휴전선 너머에서 포성이 울렸다. 북쪽은 성명을 내지 않았다. 대신 개성과 철원 쪽에서 전차 행렬이 내려오기 시작했다.\\n\\n남쪽 사람들은 그 순간을 오래 기다려 왔다고 생각했다. 그러나 그 순간이 이런 모습일 줄은 몰랐다. 휴전선을 지키던 사단 절반은 이미 충청과 경상으로 내려가 있었고, 남은 절반은 어느 편인지 스스로도 확실히 말하지 못했다.\\n\\n서울의 위원회는 북쪽의 움직임에 대해 아무 말도 하지 않았다. 부산의 방송은 북쪽이 서울과 손을 잡았다고 했다. 서울의 방송은 그 말을 부인하지 않았다. 바다 건너에서는 해협을 사이에 둔 두 동맹이 서로에게 총구를 돌렸다. 반도의 전쟁은 더 이상 반도만의 전쟁이 아니었다."',
      ' tfrkphn.7489.a:0 "세 갈래의 전쟁이다."',
      ' tfrkphn.7490.t:0 "배와 금고"',
      ' tfrkphn.7490.d_kk:0 "서른 날이 지났다. 진해와 평택의 함장들은 대부분 부산의 깃발을 달았다. 평택에 남은 것은 작은 경비정 몇 척뿐이었다. 한국은행의 해외 예치금은 도쿄와 싱가포르에서 동결되었고, 부산 지점은 새 지폐를 찍기 시작했다. 서울 본점 금고에는 금괴가 남아 있었지만, 그것으로 살 수 있는 물건은 하루하루 줄어들었다."',
      ' tfrkphn.7490.d_rk:0 "서른 날이 지났다. 평택의 2함대는 위원회의 붉은 깃발을 달았고, 진해의 함정 절반도 밤사이 북쪽으로 올라갔다. 부산에 남은 함대는 항구를 지키기에도 빠듯했다. 다만 돈줄은 부산이 쥐었다. 해외 예치금은 동결되었고, 위원회가 찍은 채권은 시장에서 반값에 돌았다."',
      ' tfrkphn.7490.d_kr:0 "서른 날이 지났다. 진해와 평택의 함장들은 대부분 부산의 깃발을 달았다. 바다는 부산의 것이었다. 그러나 돈은 서울에 있었다. 외환은 동결되기 전에 EADI 나라 은행으로 옮겨졌고, 부산 지점의 새 지폐는 아무도 받으려 하지 않았다."',
      ' tfrkphn.7490.d_rr:0 "서른 날이 지났다. 평택의 2함대는 위원회의 붉은 깃발을 달았고, 진해의 함정 절반도 밤사이 북쪽으로 올라갔다. 외환은 동결되기 전에 EADI 나라 은행으로 옮겨졌다. 부산에는 배도 돈도 남지 않았다. 남은 것은 사람들뿐이었다."',
      ' tfrkphn.7490.a:0 "알겠다."']
if L5: open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n' + '\n'.join(L5) + '\n')

# 위원회 쪽 북한 결정 (사용자 2시 "한국이 넘 유리한거 같으니 위원회쪽에 북한관련 디시전추가").
# 플레이어가 위원회면 결정으로, 위원회가 AI면 갈린 지 15일째 7491이 북한 지원을 한꺼번에 준다 (플레이어 대한민국이 상대할 때 균형).
NK = {
 'TFRKPHN_nk_r1': ('북쪽에 특사를 보낸다', 50, 0, 'set_global_flag = TFRKPHN_nk_talk ROK = { add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = PRK } add_equipment_to_stockpile = { type = artillery_equipment amount = 300 producer = PRK } add_stability = -0.03 }',
                   '판문점을 거쳐 평양에 특사를 보냅니다. 당 원로들은 등을 돌립니다.\\n보병 장비 §G+3000§!, 포 §G+300§!, 안정도 §R-3%§!', 'country_exists = PRK'),
 'TFRKPHN_nk_r2': ('북한 군사 고문단을 받는다', 50, 0, 'ROK = { army_experience = 40 add_dynamic_modifier = { modifier = TFRKPHN_nk_adv days = 180 } }',
                   '북쪽의 군사 고문단이 유신회 부대에 들어옵니다.\\n육군 경험치 §G+40§!, 180일 동안 공격 §G+10%§!, 조직력 §G+5%§!', 'has_global_flag = TFRKPHN_nk_talk'),
 'TFRKPHN_nk_r3': ('개성으로 물자를 들인다', 30, 10, 'ROK = { add_equipment_to_stockpile = { type = infantry_equipment amount = 1500 producer = PRK } set_temp_variable = { income_var_temp = 10 } add_income_with_inflation = yes }',
                   '개성을 거쳐 북쪽 물자가 서울로 들어옵니다.\\n보병 장비 §G+1500§!, 유동성 §G+10§! (10일마다 다시)', 'has_global_flag = TFRKPHN_nk_talk'),
 'TFRKPHN_nk_r4': ('북쪽 특수부대를 충청에 들인다', 40, 10, 'add_to_global_variable = { TFRKPHN_cc_r = 3 }',
                   '북쪽 특수부대가 위원회 군복을 입고 충청 전선에 들어갑니다.\\n충청 쟁탈 §G+3§! (10일마다 다시)', 'has_global_flag = TFRKPHN_nk_talk has_global_flag = TFRKPHN_cc_open'),
 'TFRKPHN_nk_r5': ('휴전선을 흔들어 달라고 한다', 60, 0, 'KOR = { add_stability = -0.05 add_manpower = -10000 }',
                   '북쪽이 휴전선에서 포 사격 훈련을 벌입니다. 부산은 휴전선에 부대를 붙잡아 둬야 합니다.\\n대한민국 안정도 §G-5%§!, 대한민국 인력 §G-10000§!', 'has_global_flag = TFRKPHN_nk_talk'),
}
def nkdec(key, nm, pp, cd, eff, tt, need):
    s = f'\t{key} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\n'
    s += f'\t\tdays_re_enable = {cd}\n' if cd else '\t\tfire_only_once = yes\n'
    return s + (f'\t\tvisible = {{ OR = {{ has_global_flag = TFRKPHN_ljh_play_nec is_ai = no }} }}\n\t\tavailable = {{ {need} }}\n'
                f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = {key}_tt\n\t\t\thidden_effect = {{ {eff} }}\n\t\t}}\n\t\tai_will_do = {{ factor = 0 }}\n\t}}\n')
_d = open(R + 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', encoding='utf-8').read()
add = ''.join(nkdec(k, *v) for k, v in NK.items() if f'\t{k} = {{' not in _d)
if add:
    _d = _d.replace('TFRKPHN_ljh_nec_so_category = {\n', 'TFRKPHN_ljh_nec_so_category = {\n' + add, 1)
    open(R + 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', 'w', encoding='utf-8', newline='\n').write(_d)
dm = open(R + 'common/dynamic_modifiers/TFRKPHN_ljh_cw_dynamic_modifiers.txt', encoding='utf-8').read()
if 'TFRKPHN_nk_adv' not in dm:
    dm += 'TFRKPHN_nk_adv = {\n\ticon = GFX_idea_TFRKP_placehold_idea\n\tarmy_attack_factor = 0.10\n\tarmy_org_factor = 0.05\n}\n'
    open(R + 'common/dynamic_modifiers/TFRKPHN_ljh_cw_dynamic_modifiers.txt', 'w', encoding='utf-8', newline='\n').write(dm)
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
if 'tfrkphn.7491' not in _cw:
    _cw = _cw.replace('\t\tcountry_event = { id = tfrkphn.7488 days = 30 }\n', '\t\tcountry_event = { id = tfrkphn.7488 days = 30 }\n\t\tcountry_event = { id = tfrkphn.7491 days = 15 }\n', 1)
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
if 'id = tfrkphn.7491' not in _ev:
    _ev += ('country_event = { id = tfrkphn.7491 hidden = yes is_triggered_only = yes fire_only_once = yes\n'
            '\timmediate = { if = { limit = { country_exists = ROK country_exists = PRK ROK = { is_ai = yes } }\n'
            '\t\tset_global_flag = TFRKPHN_nk_talk\n'
            '\t\tROK = { add_equipment_to_stockpile = { type = infantry_equipment amount = 4500 producer = PRK } add_equipment_to_stockpile = { type = artillery_equipment amount = 300 producer = PRK } army_experience = 40 add_dynamic_modifier = { modifier = TFRKPHN_nk_adv days = 180 } }\n'
            '\t\tif = { limit = { has_global_flag = TFRKPHN_cc_open } add_to_global_variable = { TFRKPHN_cc_r = 6 } }\n'
            '\t\tadd_stability = -0.05 add_manpower = -10000\n'
            '\t\tcountry_event = { id = tfrkphn.7492 }\n'
            '\t} }\n}\n'
            'country_event = {\n\tid = tfrkphn.7492\n\ttitle = tfrkphn.7492.t\n\tdesc = tfrkphn.7492.d\n\tpicture = GFX_TFRKPHN_angry_rally\n\tis_triggered_only = yes\n\toption = { name = tfrkphn.7492.a }\n}\n')
    open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
L6 = []
for k, (nm, pp, cd, eff, tt, need) in NK.items():
    if f' {k}:0' not in _l: L6 += [f' {k}:0 "{nm}"', f' {k}_tt:0 "{tt}"']
if ' TFRKPHN_nk_adv:0' not in _l:
    L6 += [' TFRKPHN_nk_adv:0 "북쪽 고문단"',
           ' tfrkphn.7492.t:0 "판문점의 손님"',
           ' tfrkphn.7492.d:0 "보름째 되던 날, 정보사령부는 판문점을 넘어온 차량 세 대를 놓쳤다. 이틀 뒤 서울의 위원회 청사 앞에서 낯선 군복을 입은 장교들이 사진에 찍혔다. 위원회는 그들이 누구인지 밝히지 않았다.\\n\\n그 주에 개성 쪽에서 화물 열차가 다시 다니기 시작했다. 휴전선의 북쪽 포병은 밤마다 사격 훈련을 벌였고, 부산은 남쪽으로 내려보내려던 사단 둘을 휴전선에 붙잡아 둬야 했다. 충청 전선에는 위원회 군복을 입었지만 말씨가 다른 병사들이 나타났다.\\n\\n부산의 방송은 서울이 북쪽에 나라를 팔았다고 했다. 서울의 방송은 그 말에 답하지 않았다."',
           ' tfrkphn.7492.a:0 "북쪽이 서울의 손을 잡았다."']
if L6: open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n' + '\n'.join(L6) + '\n')

# 원정군 (사용자 2시 5분 "45일 동안 이미 서로 세력에 가입해 있음, 그래서 서로의 중국 일본 군대가 한반도에 있음"):
# 갈리는 날 일본(PDTO)은 부산에, 중국(EADI)은 서울에 원정 사단을 여섯씩 둔다. 동맹이라 통행권이 있다.
EXP = ('\t\tif = { limit = { country_exists = JAP is_in_faction_with = JAP } JAP = {\n'
       '\t\t\tdivision_template = { name = "PDTO Hanbando Wonjeong Sadan" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { artillery = { x = 0 y = 0 } } }\n'
       '\t\t\t1409 = { create_unit = { division = "division_template = \\"PDTO Hanbando Wonjeong Sadan\\" start_experience_factor = 0.4 start_equipment_factor = 1" owner = JAP count = 6 } }\n'
       '\t\t} }\n'
       '\t\tif = { limit = { country_exists = PRC ROK = { is_in_faction_with = PRC } } PRC = {\n'
       '\t\t\tdivision_template = { name = "EADI Hanbando Wonjeong Sadan" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } infantry = { x = 1 y = 1 } infantry = { x = 1 y = 2 } } support = { artillery = { x = 0 y = 0 } } }\n'
       '\t\t\t1041 = { create_unit = { division = "division_template = \\"EADI Hanbando Wonjeong Sadan\\" start_experience_factor = 0.4 start_equipment_factor = 1" owner = PRC count = 6 } }\n'
       '\t\t} }\n')
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
if 'PDTO Hanbando' not in _cw:
    # 동맹 가입이 끝난 뒤(파일 끝의 ROK 블록 닫힘 다음)에 둔다
    i = _cw.rindex('\t}\n}\n')
    _cw = _cw[:i] + EXP + _cw[i:]
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
_l = _l.replace('§R마흔닷새 뒤 전쟁이 시작되고 대아대전이 터집니다.§!"', '일본 원정군이 부산에, 중국 원정군이 서울에 들어옵니다.\\n§R마흔닷새 뒤 전쟁이 시작되고 대아대전이 터집니다.§!"')
open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l)

# 북한도 EADI (사용자 2시 8분 "위원회랑 북한이 같은 eadi 소속 맞지"): 45일째 북한이 선전포고하기 전에 EADI(중국 동맹)에 넣는다.
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
a = 'if = { limit = { country_exists = PRK NOT = { has_war_with = PRK } } PRK = { declare_war_on = { target = KOR type = annex_everything } } }'
b = ('if = { limit = { country_exists = PRK country_exists = PRC PRC = { is_faction_leader = yes } NOT = { PRK = { is_in_faction_with = PRC } } } '
     'PRK = { if = { limit = { is_in_faction = yes } leave_faction = yes } } PRC = { add_to_faction = PRK } } ' + a)
if b not in _ev:
    _ev = _ev.replace(a, b, 1); open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)

# 대한민국 결정 더 (사용자 2시 10분 "디시전도 좀 추가하고"): 장성과 해군 기지를 쥔 쪽의 강점.
KD = {
 'TFRKPHN_ljh_so_generals': ('장성들을 전선에 세운다', 40, 'army_experience = 30 add_dynamic_modifier = { modifier = TFRKPHN_ljh_generals days = 180 }', '계룡에서 내려온 군단장과 사단장들이 직접 전선 지휘를 맡습니다.\\n육군 경험치 §G+30§!, 180일 동안 계획 속도 §G+15%§!, 방어 §G+10%§!'),
 'TFRKPHN_ljh_so_reserve': ('예비역 장교를 소집한다', 25, 'army_experience = 20 add_manpower = 10000', '전역한 영관과 위관 장교들을 다시 부릅니다.\\n육군 경험치 §G+20§!, 인력 §G+10000§!'),
 'TFRKPHN_ljh_so_marine': ('해병대를 부산으로 모은다', 35, 'division_template = { name = "Guguk Haebyeong Sadan" regiments = { marine = { x = 0 y = 0 } marine = { x = 0 y = 1 } marine = { x = 0 y = 2 } marine = { x = 1 y = 0 } marine = { x = 1 y = 1 } } } 1409 = { create_unit = { division = "division_template = \\"Guguk Haebyeong Sadan\\" start_experience_factor = 0.5 start_equipment_factor = 0.9" owner = KOR count = 2 } }', '포항과 김포에서 빠져나온 해병대를 부산에 모읍니다.\\n해병 사단 §G2개§!'),
 'TFRKPHN_ljh_so_blockade': ('인천항을 봉쇄한다', 50, 'ROK = { add_stability = -0.05 set_temp_variable = { income_var_temp = -20 } add_income_with_inflation = yes } add_to_global_variable = { TFRKPHN_nv_k = 2 }', '진해와 목포의 함정이 인천항 앞바다를 막습니다.\\n위원회 안정도 §G-5%§!, 위원회 유동성 §G-20§!, 함대 쟁탈 §G+2§!'),
 'TFRKPHN_ljh_so_westsea': ('동해 함대를 서해로 돌린다', 40, 'add_war_support = 0.03 add_to_global_variable = { TFRKPHN_nv_k = 3 }', '동해의 1함대를 서해로 돌려 평택 앞바다를 누릅니다.\\n전쟁 지지도 §G+3%§!, 함대 쟁탈 §G+3%§!'.replace('§G+3%§!', '§G+3§!', 1) if False else '동해의 1함대를 서해로 돌려 평택 앞바다를 누릅니다.\\n전쟁 지지도 §G+3%§!, 함대 쟁탈 §G+3§!'),
}
_d = open(R + 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', encoding='utf-8').read()
add = ''
for k, (nm, pp, eff, tt) in KD.items():
    if f'\t{k} = {{' in _d: continue
    add += (f'\t{k} = {{\n\t\ticon = GFX_decision_generic_military\n\t\tcost = {pp}\n\t\tfire_only_once = yes\n\t\tvisible = {{ has_country_flag = TFRKPHN_ljh_standoff }}\n'
            f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = {k}_tt\n\t\t\thidden_effect = {{ {eff} }}\n\t\t}}\n\t\tai_will_do = {{ factor = 0 }}\n\t}}\n')
if add:
    _d = _d.replace('TFRKPHN_ljh_standoff_category = {\n', 'TFRKPHN_ljh_standoff_category = {\n' + add, 1)
    open(R + 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', 'w', encoding='utf-8', newline='\n').write(_d)
dm = open(R + 'common/dynamic_modifiers/TFRKPHN_ljh_cw_dynamic_modifiers.txt', encoding='utf-8').read()
if 'TFRKPHN_ljh_generals' not in dm:
    dm += 'TFRKPHN_ljh_generals = {\n\ticon = GFX_idea_TFRKP_placehold_idea\n\tplanning_speed = 0.15\n\tarmy_defence_factor = 0.10\n}\n'
    open(R + 'common/dynamic_modifiers/TFRKPHN_ljh_cw_dynamic_modifiers.txt', 'w', encoding='utf-8', newline='\n').write(dm)
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
L7 = []
for k, (nm, pp, eff, tt) in KD.items():
    if f' {k}:0' not in _l: L7 += [f' {k}:0 "{nm}"', f' {k}_tt:0 "{tt}"']
if ' TFRKPHN_ljh_generals:0' not in _l: L7.append(' TFRKPHN_ljh_generals:0 "장성들의 전선"')
if L7: open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n' + '\n'.join(L7) + '\n')

# 위원회 장군 (사용자 2시 13분~14분 "장군은 대한민국 쪽이 더 많이", "북한쪽 장군", "최대한 실존 인물들로"):
# 본편 한국 장군은 모두 대한민국에 남는다. 위원회는 갈리는 날 유신회 대표(가상 인물 강태오) 하나로 시작하고,
# 북한 고문단이 들어오는 날(결정 「북한 군사 고문단을 받는다」나 AI 위원회의 15일째 7491) 조선인민군 장성 다섯이 위원회군을 맡는다.
# 직책 확인: 총참모장 박정천(2019.9~2021.9, 원수), 림광일(2021.9~2022.6), 리태섭(2022.6~2022.12), 리영길(2018~2019, 2023~),
# 국방상 강순남(2022~2024). 초상화는 사용자가 보낸 사진(tools/hmp/photos/src_pjc 등)을 보라 배경으로 바꾼 것.
UNK = 'gfx/leaders/leader_unknown.dds'
NKG = [  # 키, 이름, 원수?, 능력(기술, 공, 방, 계, 보), 특성
 ('pak_jong_chon', '박정천', True, (4, 4, 3, 3, 3), 'career_officer'),
 ('ri_yong_gil', '리영길', False, (4, 3, 4, 3, 3), 'career_officer'),
 ('rim_kwang_il', '림광일', False, (3, 3, 2, 3, 2), 'commando'),
 ('ri_thae_sop', '리태섭', False, (3, 3, 3, 2, 3), 'career_officer'),
 ('kang_sun_nam', '강순남', False, (3, 2, 3, 3, 3), 'career_officer'),
]
def mk(key, nm, fm, sk, tr):
    kind = 'create_field_marshal' if fm else 'create_corps_commander'
    return (f'{kind} = {{ name = TFRKPHN_rokg_{key} picture = "gfx/leaders/KOR/TFRKPHN_rokg_{key}.png" traits = {{ {tr} }} skill = {sk[0]} attack_skill = {sk[1]} defense_skill = {sk[2]} planning_skill = {sk[3]} logistics_skill = {sk[4]} }} ')
# 2026-12-05 19시 53분: 장군과 조언관을 함께 가진 인물로 바꿔 recruit_character 로 들인다 (tools/ljh_adv/build.py, nk_eff.txt)
import subprocess as _sp3, sys as _sys3
_sp3.run([_sys3.executable, R + 'tools/ljh_adv/build.py'], check=True, stdout=_sp3.DEVNULL)
NKG_EFF = ('TFRKPHN_rok_nk_generals = {\n\tif = { limit = { country_exists = ROK NOT = { has_global_flag = TFRKPHN_rok_nkg } } set_global_flag = TFRKPHN_rok_nkg\n\t\tROK = { '
           + open(R + 'tools/ljh_adv/nk_eff.txt', encoding='utf-8').read() + ' }\n\t}\n}\n')
_se = open(R + 'common/scripted_effects/TFRKPHN_ljh_nec_scripted_effects.txt', encoding='utf-8').read()
import re as _re2
_se = _re2.sub(r'TFRKPHN_rok_nk_generals = \{\n.*?\n\}\n', '', _se, flags=_re2.S)
if 'TFRKPHN_rok_nk_generals' not in _se:
    _se += NKG_EFF; open(R + 'common/scripted_effects/TFRKPHN_ljh_nec_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_se)
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
if False and 'TFRKPHN_rokg_kang_tae_o' not in _cw:	# 가상 인물은 뺀다 (사용자 2시 16분)
    _cw = _cw.replace('\t\t\tcreate_country_leader = { name = TFRKPHN_rok_kwon',
        f'\t\t\tcreate_corps_commander = {{ name = TFRKPHN_rokg_kang_tae_o picture = "{UNK}" traits = {{ trait_reckless }} skill = 3 attack_skill = 4 defense_skill = 1 planning_skill = 2 logistics_skill = 1 }}\t# 유신회 대표 (가상 인물)\n'
        '\t\t\tcreate_country_leader = { name = TFRKPHN_rok_kwon', 1)
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)
_d = open(R + 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', encoding='utf-8').read()
_d = _d.replace("hidden_effect = { ROK = { army_experience = 40 add_dynamic_modifier = { modifier = TFRKPHN_nk_adv days = 180 } } }",
                "hidden_effect = { ROK = { army_experience = 40 add_dynamic_modifier = { modifier = TFRKPHN_nk_adv days = 180 } } TFRKPHN_rok_nk_generals = yes }")
open(R + 'common/decisions/TFRKPHN_ljh_nec_so_decisions.txt', 'w', encoding='utf-8', newline='\n').write(_d)
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
_ev = _ev.replace("\t\tset_global_flag = TFRKPHN_nk_talk\n\t\tROK = {", "\t\tset_global_flag = TFRKPHN_nk_talk\n\t\tTFRKPHN_rok_nk_generals = yes\n\t\tROK = {", 1)
open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
L8 = [f' TFRKPHN_rokg_{k}:0 "{n}"' for k, n, *_ in NKG if f' TFRKPHN_rokg_{k}:0' not in _l]
pass
_l = _l.replace('북쪽의 군사 고문단이 유신회 부대에 들어옵니다.', '북쪽의 군사 고문단이 유신회 부대에 들어옵니다. 조선인민군 장성 다섯이 위원회군을 맡습니다.')
open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + ('\n' + '\n'.join(L8) if L8 else '') + '\n')

# 본편 한국 장군 9명은 위원회(유신회 쪽)로 (사용자 "31명 모두 대한민국에 남기지 말고 7,8명 정도는 유신회에 넘겨", "실제 행적들 조사해서 어울리는 사람으로"):
# 본편 설명(2021년 무렵 보직) 기준으로 서울, 경기 북부, 강원에 있던 장군을 고른다. 갈리는 날 그 부대가 위원회 땅에 있다.
#   김도균 수도방위사령관(서울), 강호필 합참 작전1처장(서울, 수방사 1경비단장 출신), 전동진 3군단장(강원),
#   박정환 2군단장(강원 춘천), 안준석 5군단장(경기 북부), 엄용진 5사단장(연천, 수방사 참모장 출신),
#   이두희 28사단장(연천), 이규준 17사단장(인천, 연합사 작전참모차장),
#   정진팔 합참 전략기획부장(서울) (사용자 "이세계에선 계엄 없으니", "정진팔을 더해 9명으로").
# 남영신, 윤의철, 12.3 계엄에 얽힌 장성 가운데 남쪽 보직인 박안수, 문상호, 여인형은 남긴다.
# 넘어간 장군은 지휘만 맡고 숙청과 폭발 사건 글에는 이름이 나오지 않는다.
# 숙청과 전사 (사용자 "숙청,전사하고 디시전으로 탈출할수있게"): 박재열(인제) 손식(철원 3사단) 숙청, 김현태(707) 곽종근(인천 17사단) 전사.
DEAD = ['KOR_park_jae_yeol_char', 'KOR_kim_heun_tee_char', 'KOR_son_sik_char', 'KOR_kuak_jong_kun_char']
# 갇힌 셋: 갈리는 날 위원회 손에 들어가고, 대한민국 결정으로 빼낼 수 있다. 45일째 전쟁이 터질 때 남아 있으면 숙청된다.
HELD = [('KOR_chang_kwang_sun_char', 'chang', '장광선을 양구에서 빼낸다', '양구의 사단 사령부에 갇힌 장광선 장군을 빼냅니다.', 'add_manpower = 5000'),
        ('KOR_kang_shin_cheol_char', 'kang', '강신철을 홍천에서 빼낸다', '홍천의 기계화사단 사령부에 갇힌 강신철 장군을 빼냅니다. 그를 따르는 기계화 부대 일부도 함께 내려옵니다.', 'army_experience = 15'),
        ('KOR_lee_jin_woo_char', 'lee', '이진우를 기갑여단에서 빼낸다', '기갑여단 사령부에 갇힌 이진우 장군을 빼냅니다.', 'add_manpower = 3000 army_experience = 5')]
# 안준석과 이두희는 조언관도 맡아서 위원회용 인물로 바꿔 들인다 (tools/ljh_adv, 사용자 19시 49분). 그래서 여기서는 뺀다.
TO_ROK = ['KOR_kim_do_gyun_char', 'KOR_kang_Ho_pill_char', 'KOR_jeon_dong_jin_char', 'KOR_park_jeong_hwan_char',
          'KOR_eom_yong_jin_char', 'KOR_lee_gu_jun_char',
          'KOR_jung_jin_pal_char']
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
import re as _re
_cw = _re.sub(r'\t\tif = \{ limit = \{ has_character = KOR_\w+ \} (KOR_\w+ = \{ set_nationality = ROK \}|retire_character = KOR_\w+) \}\n', '', _cw)
_cw = _re.sub(r'\t\tif = \{ limit = \{ has_character = KOR_\w+ \} retire_character = KOR_\w+ \} ROK = \{ recruit_character = ROK_TFRKPHN_\w+ \}\n', '', _cw)
if 'set_nationality = ROK' not in _cw:
    mv = ''.join(f'\t\tif = {{ limit = {{ has_character = {c} }} {c} = {{ set_nationality = ROK }} }}\n' for c in TO_ROK)
    # 박재열은 유신회에 끌려가 숙청, 김현태는 한강 다리에서 전사 (사용자 "박재열과 김현태는 그럼 숙청이나 전사한걸로", 7472 글)
    mv += ''.join(f'\t\tif = {{ limit = {{ has_character = {c} }} retire_character = {c} }}\n' for c in DEAD)
    mv += ''.join(f'\t\tif = {{ limit = {{ has_character = {c} }} {c} = {{ set_nationality = ROK }} }}\n' for c, *_ in HELD)
    import subprocess as _sp2, sys as _sys2
    _sp2.run([_sys2.executable, R + 'tools/ljh_adv/build.py'], check=True, stdout=_sp2.DEVNULL)
    mv += open(R + 'tools/ljh_adv/eff.txt', encoding='utf-8').read()	# 위원회 군 조언관 여섯
    i = _cw.rindex('\t}\n}\n')
    _cw = _cw[:i] + mv + _cw[i:]
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)

# 갇힌 장군 빼내기 결정 (대한민국, 마흔닷새 탭). 7일 걸리는 작전, 끝나면 대한민국으로 돌아온다.
_d = open(R + 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', encoding='utf-8').read()
add = ''
for c, k, nm, tt, bonus in HELD:
    key = f'TFRKPHN_ljh_esc_{k}'
    if f'\t{key} = {{' in _d: continue
    add += (f'\t{key} = {{\n\t\ticon = GFX_decision_generic_military\n\t\tcost = 30\n\t\tfire_only_once = yes\n\t\tdays_remove = 7\n'
            f'\t\tvisible = {{ has_country_flag = TFRKPHN_ljh_standoff country_exists = ROK ROK = {{ has_character = {c} }} }}\n'
            f'\t\tcomplete_effect = {{ custom_effect_tooltip = {key}_tt }}\n'
            f'\t\tremove_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_ljh_esc_done_tt\n\t\t\thidden_effect = {{ if = {{ limit = {{ country_exists = ROK ROK = {{ has_character = {c} }} }} {c} = {{ set_nationality = KOR }} {bonus} }} }}\n\t\t}}\n'
            f'\t\tai_will_do = {{ factor = 5 }}\n\t}}\n')
if add:
    _d = _d.replace('TFRKPHN_ljh_standoff_category = {\n', 'TFRKPHN_ljh_standoff_category = {\n' + add, 1)
    open(R + 'common/decisions/TFRKPHN_ljh_nec_decisions.txt', 'w', encoding='utf-8', newline='\n').write(_d)
# 45일째(7483) 빠져나오지 못한 장군은 숙청
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
purge = ' '.join(f'if = {{ limit = {{ has_character = {c} }} retire_character = {c} }}' for c, *_ in HELD)
a = 'immediate = { clr_country_flag = TFRKPHN_ljh_standoff '
if purge not in _ev:
    _ev = _ev.replace(a, a + f'if = {{ limit = {{ country_exists = ROK }} ROK = {{ {purge} }} }} ', 1)
    open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
L9 = []
for c, k, nm, tt, bonus in HELD:
    key = f'TFRKPHN_ljh_esc_{k}'
    if f' {key}:0' not in _l:
        L9 += [f' {key}:0 "{nm}"', f' {key}_tt:0 "{tt}\\n7일 뒤 장군이 §G대한민국군으로 돌아옵니다§!.\\n§R전쟁이 터지는 날까지 빼내지 못하면 유신회에 숙청됩니다.§!"']
if ' TFRKPHN_ljh_esc_done_tt:0' not in _l: L9.append(' TFRKPHN_ljh_esc_done_tt:0 "장군이 남쪽으로 빠져나왔습니다."')
if L9: open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n' + '\n'.join(L9) + '\n')

# 예비역 소집 7493 (사용자 "대한민국쪽이 설정상 장군들이 한건데 사람적으니 예비역을 추가하자"):
# 갈리고 사흘 뒤 대한민국(구국군)에 예비역 장군 여덟이 들어온다. 인물은 tools/hmp/ljh_gen.py 가 만든다.
RSV = ['KOR_TFRKPHN_lee_soon_jin', 'KOR_TFRKPHN_jang_jun_gyu', 'KOR_TFRKPHN_suh_wook', 'KOR_TFRKPHN_kim_yo_hwan',
       'KOR_TFRKPHN_chun_in_bum', 'KOR_TFRKPHN_kim_hyun_jip', 'KOR_TFRKPHN_eom_ki_hak', 'KOR_TFRKPHN_park_han_ki']
_ev = open(R + 'events/TFRKPHN_ljh_cw_events.txt', encoding='utf-8').read()
if 'tfrkphn.7493' not in _ev:
    rec = ' '.join(f'if = {{ limit = {{ NOT = {{ has_character = {c} }} }} recruit_character = {c} }}' for c in RSV)
    _ev += ('country_event = {\n\tid = tfrkphn.7493\n\ttitle = tfrkphn.7493.t\n\tdesc = tfrkphn.7493.d\n\tpicture = GFX_TFRKPHN_hmpp_gyeryong\n'
            '\tis_triggered_only = yes\n\tfire_only_once = yes\n'
            f'\toption = {{\n\t\tname = tfrkphn.7493.a\n\t\tcustom_effect_tooltip = TFRKPHN_ljh_rsv_tt\n\t\thidden_effect = {{ set_country_flag = TFRKPHN_ljh_cw_reserve {rec} }}\n\t}}\n}}\n')
    open(R + 'events/TFRKPHN_ljh_cw_events.txt', 'w', encoding='utf-8', newline='\n').write(_ev)
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
if 'tfrkphn.7493' not in _cw:
    i = _cw.rindex('\t}\n}\n')
    _cw = _cw[:i] + '\t\tcountry_event = { id = tfrkphn.7493 days = 3 }\n' + _cw[i:]
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)
D93 = """남영신의 부관이 들고 온 것은 낡은 연락처 철이었다. 육군본부 인사참모부가 해마다 고쳐 쓰던 예비역 장성 명단이었다. 현역 장군 가운데 넷은 돌아오지 못했고, 셋은 위원회의 사령부에 갇혀 있었고, 아홉은 위원회 쪽 부대에 그대로 남았다. 계룡의 상황판에는 군단장 자리마다 빈칸이 있었다.

남영신은 철을 펴고 직접 전화를 걸었다. 처음 전화를 받은 사람은 전 육군참모총장 김요환이었다. 그는 몇 시까지 가면 되느냐고만 물었다. 전 합참의장 이순진과 박한기, 전 육군참모총장 장준규, 전 국방부 장관 서욱이 차례로 전화를 받았다. 김현집과 엄기학은 이튿날 아침 계룡 정문 앞에 와 있었다. 전 특전사령관 전인범은 전화를 받기 전에 이미 내려오는 길이었다.

그들 가운데 옛 군복이 맞는 사람은 많지 않았다. 보급대는 창고에서 가장 큰 치수의 전투복을 찾아냈고, 계급장은 전역할 때의 것을 그대로 달았다. 누군가 예비역을 다시 부르면 군이 또 정치 한가운데로 들어간다고 했다. 남영신은 대답하지 않았다. 군은 이미 그 한가운데에 있었다."""
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
if ' tfrkphn.7493.t:0' not in _l:
    L10 = [' tfrkphn.7493.t:0 "빈칸을 메우는 사람들"', ' tfrkphn.7493.d:0 "' + D93.replace('"', '\\"').replace('\n', '\\n') + '"',
           ' tfrkphn.7493.a:0 "계급장은 전역할 때의 것을 단다."',
           ' TFRKPHN_ljh_rsv_tt:0 "예비역 장군 여덟이 구국군에 들어옵니다.\\n원수: §G이순진, 장준규§!\\n군단장: §G서욱, 김요환, 전인범, 김현집, 엄기학, 박한기§!"']
    open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n' + '\n'.join(L10) + '\n')

# 충청을 잃은 판에서 북진(7474)의 출발지를 대구로 (사용자 2026-12-05 "다 고쳐봐", 서사 점검 6번)
open(R + 'common/scripted_localisation/TFRKPHN_ljh_hq_scripted_localisation.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 북진 출발지. 충청을 잃었으면(7487, TFRKPHN_ljh_cc_lost) 대구, 아니면 천안. tools/ljh_pre/build.py 가 만든다.\n'
    'defined_text = {\n\tname = TFRKPHN_ljh_hq\n\ttext = { trigger = { has_global_flag = TFRKPHN_ljh_cc_lost } localization_key = TFRKPHN_ljh_hq_daegu }\n'
    '\ttext = { localization_key = TFRKPHN_ljh_hq_cheonan }\n}\n')
_l = open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', encoding='utf-8-sig').read()
if ' TFRKPHN_ljh_hq_daegu:0' not in _l:
    open(R + 'localisation/korean/TFRKPHN_ljh_pre_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(_l.rstrip('\n') + '\n TFRKPHN_ljh_hq_daegu:0 "대구"\n TFRKPHN_ljh_hq_cheonan:0 "천안"\n')

# 위원회 대아대전 중점 「제2차 조국해방전쟁」 (tools/rok_gaw/build.py, 사용자 2026-12-05 20시 23분)
import subprocess as _sp
_sp.run(['python3', R + 'tools/rok_gaw/build.py'], check=True)
_cw = open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', encoding='utf-8').read()
if 'TFRKPHN_rok_gaw_tree' not in _cw:
    _a = '\t\t\tcreate_country_leader = { name = KOR_lee_sang_hoon_char'
    assert _a in _cw
    _cw = _cw.replace(_a, '\t\t\tload_focus_tree = { tree = TFRKPHN_rok_gaw_tree keep_completed = no }\n' + _a, 1)
    open(R + 'common/scripted_effects/TFRKPHN_ljh_cw_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(_cw)
