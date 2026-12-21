# 3김 복선 (사용자 2026-12-19 "이런식으로가고 나중에는 헌정회복연대가 김무성이 과거의 신한민주당 느낌으로").
# 우원식 정부 동안 7917 김부겸 / 7918 김동연 / 7919 김무성 / 7920 세 사람의 저녁, 23대 총선 때 김무성 기반이 크면 7921 「돌풍」.
# 기반 TFRKPHN_sk_bkbg / bkdy / bkms 가 23대 총선 의석에 더해진다. 7061 「새 기수」의 실존 인물 직접 인용을 간접화법으로.
# 당원, 의원, 비서관은 이름 없는 인물. 실존 인물의 말은 간접화법만. 사실: 김부겸 대구 출마 이력, 김동연 청계천·상고·야간대·경제부총리, 김무성 상도동계, 1985년 신한민주당 창당 직후 총선 돌풍.
import re
R = '/home/claude/work/'
B = lambda k, v: f'add_to_variable = {{ TFRKPHN_sk_b{k} = {v} }}'
T = {}
T[7917] = ('대구의 빈집', '''수성구의 옛 민주당 대구시당 사무실은 해산 결정 뒤 여덟 달째 비어 있었다. 현관 유리문에는 법원 집행관이 붙인 봉인 딱지가 반쯤 찢긴 채 남아 있었다. 건물주는 다음 달까지 짐을 빼 달라고 세 번 전화를 걸었다.

김부겸은 월요일 오전 혼자 그 사무실에 왔다. 총리를 지낸 사람이 몰고 올 차는 아니었다. 그는 건물 관리인에게 빌린 커터칼로 봉인을 마저 떼어 냈다. 안에는 지난 총선 때 쓰고 남은 명함 상자가 쌓여 있었다. 명함 속의 그는 지금보다 머리가 덜 희었다.

오후가 되자 사람들이 하나둘 왔다. 해산 뒤 당적을 잃은 구의원 둘과 대학생 당원 하나, 서문시장에서 국밥집을 하는 옛 대의원 하나였다. 국밥집 주인은 솥째 국밥을 들고 왔다. 그는 민주당 당원증을 계산대 옆에 붙여 두었다가 단골을 절반 잃은 사람이었다.

그들은 접이식 탁자에 둘러앉아 국밥을 먹었다. 대학생 당원이 당이 없어졌는데 이제 우리를 뭐라고 불러야 하느냐고 물었다. 김부겸은 숟가락을 내려놓고 한참 있다가, 이름은 나중에 정하고 사람부터 모으자고 했다. 대구에서 몇 번을 떨어져도 다음 선거에 또 나오는 사람이 있어야 한다고 했다.

그날 저녁 청와대의 우원식 대통령에게 국정원 일일 보고가 올라갔다. 해산 정당 출신 인사의 지역 조직 재건 움직임이라는 한 줄이었다. 우원식은 그 줄에 펜으로 선을 긋고, 여백에 앞으로 이런 것은 보고하지 말라고 적었다.''',
 [('a', '해산 정당 출신의 정치 활동을 보장한다', 'add_stability = -0.01 ' + B('kbg', 15), '김부겸 기반 §G+15§!'),
  ('b', '연정의 틀 안에서만 움직이게 한다', 'add_stability = 0.01 ' + B('kbg', 5), '김부겸 기반 §G+5§!')])
T[7918] = ('곳간 열쇠', '''세종청사 기획재정부 장관실의 불은 새벽 2시까지 꺼지지 않았다. 패전 배상금과 전쟁 국채 이자를 더하면 올해 세입의 4분의 1이 사라졌다. 김동연은 그 숫자를 화이트보드에 직접 적었다.

그는 청계천 판잣집에서 자랐다. 상고를 나와 은행에 다니며 야간 대학을 마쳤고, 그 뒤 서른 해를 예산 숫자 속에서 살았다. 숫자는 거짓말을 하지 않는다는 것이 그가 믿는 몇 안 되는 일이었다.

국무회의에 올라간 그의 안은 두 장이었다. 첫 장은 증세였다. 전쟁으로 돈을 번 방산 기업과 고액 자산가에게 특별세를 매기는 안이었다. 둘째 장은 삭감이었다. 연정 의원들이 지역구에 약속해 둔 도로와 청사 예산 3조 원을 지우는 안이었다.

회의실은 조용해졌다. 헌정회복연대 몫의 장관 하나가 지역 민심을 꺼냈다. 김동연은 대답 대신 화이트보드 사진을 화면에 띄웠다. 나라가 이자를 갚지 못하게 되는 날짜가 빨간 글씨로 적혀 있었다. 그 날짜는 다음 총선보다 앞이었다. 장관 둘이 고개를 숙였고, 국무총리는 볼펜 뚜껑을 닫았다.

회의가 끝나고 복도에서 비서관이 물었다. 이 안이 통과되면 연정 의원들 표는 다 잃는 것 아니냐고. 비서관은 물어 놓고도 수첩에서 눈을 떼지 않았다. 김동연은 표는 잃어도 나라는 남는다고 했다. 그는 이튿날 아침 6시, 세종으로 내려가는 첫 차에 올랐다.''',
 [('a', '김동연 안을 그대로 받는다', 'add_stability = -0.02 add_political_power = 50 ' + B('kdy', 15), '김동연 기반 §G+15§!'),
  ('b', '삭감은 빼고 증세만 한다', 'add_stability = 0.01 ' + B('kdy', 5), '김동연 기반 §G+5§!')])
T[7919] = ('무너진 집의 기둥', '''마포의 한 한정식집 2층 방 앞에 신발이 스물세 켤레 놓였다. 국민의힘이 스스로 해산하고 헌정회복연대로 들어간 뒤 흩어졌던 보수 의원들과 원로들이었다. 방 안의 누구도 옛 당의 이름을 입에 올리지 않았다. 지난 이 년 동안 보수라는 말은 여의도의 포성과 함께 땅에 묻혀 있었다.

김무성은 상석에 앉지 않았다. 그는 문 옆 자리에 앉아 들어오는 사람마다 일어나 손을 잡았다. 젊은 날 상도동에서 김영삼을 따랐던 그는 이런 방을 여러 번 겪었다. 1985년 겨울, 창당한 지 한 달도 안 된 신한민주당이 총선에서 제1야당으로 올라서던 때도 시작은 이런 밥상이었다.

술잔이 한 바퀴 돌자 한 원로가 물었다. 연대라는 이름으로 언제까지 남의 집에 세 들어 살 거냐고. 김무성은 대답 대신 양복 안주머니에서 종이 한 장을 꺼냈다. 헌정회복연대를 정당으로 등록하는 신청서였다.

그는 우원식 정부를 흔들지 않겠다고 했다. 대신 다음 총선에는 연대의 이름으로 지역구마다 후보를 내겠다고 했다. 방 안의 의원들은 서로를 보았다. 조원진과 함께 무너진 보수가 다시 일어설 수 있느냐는 물음에 누구도 쉽게 답하지 못했다.

김무성은 볼펜을 꺼내 신청서 맨 위 칸에 자기 이름을 적었다. 그리고 종이를 옆자리로 넘겼다. 종이는 방을 한 바퀴 돌아 그의 앞으로 돌아왔다. 빈칸은 하나도 없었다.''',
 [('a', '연대의 창당을 받아들인다', 'add_stability = 0.01 ' + B('kms', 15), '김무성 기반 §G+15§!\n헌정회복연대가 정당으로 등록합니다.'),
  ('b', '연정 합의 위반이라고 경고한다', 'add_political_power = 25 ' + B('kms', 8), '김무성 기반 §G+8§! (밀어낼수록 동정표가 모입니다)')])
T[7920] = ('세 사람의 저녁', '''국민투표 다음 날, 세 곳에서 같은 시각에 저녁 자리가 열렸다.

대구 서문시장의 국밥집 2층에서 김부겸은 구의원들과 지난 지방선거 득표표를 펴 놓았다. 그의 쪽이 3할을 넘긴 동네에는 빨간 동그라미가 그려져 있었다. 동그라미는 지난번보다 다섯 개 늘어 있었다. 국밥집 주인은 계산대 옆에 새 당원증을 다시 붙였다.

여의도의 한 중식당에서 김동연은 경제 관료 출신 의원 넷과 짜장면을 먹었다. 그는 식탁 위에 나랏빚 상환 계획표를 올려놓았다. 의원들은 계획표 마지막 줄의 연도를 보았다. 다음 대통령의 임기가 끝나는 해였다. 의원 하나가 그해에 자기가 몇 살이 되는지 셈하다가 그만두었다.

마포의 한정식집에서 김무성은 헌정회복연대 지역위원장 서른 명과 잔을 부딪쳤다. 연대의 깃발 아래 총선 공천을 신청한 사람은 벌써 이백 명을 넘었다. 지역위원장 하나가 건배사로 1985년을 꺼냈고, 방 안의 나이 든 사람들이 먼저 웃었다. 그 선거를 직접 치러 본 사람은 방 안에 여섯이었다.

청와대에서 우원식 대통령은 세 저녁 자리의 소식을 한 장짜리 보고서로 받았다. 그는 보고서를 끝까지 읽은 뒤 비서실장을 불렀다. 자신은 다음 선거에 나가지 않는다는 말을 기자들에게 한 번 더 확인해 주라고 했다. 그리고 국민투표 결과표를 액자에 넣어 국무회의실 벽에 걸라고 했다.''',
 [('a', '세 사람 모두에게 공정한 규칙을 약속한다', B('kbg', 5) + ' ' + B('kdy', 5) + ' ' + B('kms', 5), '김부겸, 김동연, 김무성 기반 모두 §G+5§!'),
  ('b', '다음 정부의 일은 다음 정부에게 맡긴다', 'add_political_power = 50', None)])
T[7921] = ('돌풍', '''출구조사 화면이 뜨자 마포의 헌정회복연대 당사에서 함성이 터졌다. 당이 된 지 반년 남짓 된 연대가 수도권과 영남에서 동시에 1위를 달리고 있었다. 방송사 해설위원은 1985년 2월의 신한민주당을 꺼냈다. 창당 한 달도 안 된 야당이 서울에서 돌풍을 일으켰던 그 선거였다.

돌풍의 바닥에는 피로가 있었다. 포성과 해산의 이 년이 지나자 사람들은 싸움을 끝낼 얼굴을 찾았다. 젊은 유권자들은 그를 잘 몰랐고, 그래서 그를 미워할 까닭도 없었다. 김무성은 선거운동 내내 조원진을 탓하지도 우원식을 깎아내리지도 않았다. 그는 유세장마다 무너진 집을 다시 짓자는 말만 되풀이했다. 연설은 짧았고, 연설이 끝나면 그는 단상에서 내려가 맨 앞줄의 노인들과 손을 잡았다.

자정을 넘기자 결과가 굳어졌다. 헌정회복연대는 지난 국회보다 훨씬 많은 의석을 얻었다. 개표가 끝난 지역구마다 연대 후보의 이름 옆에 당선 표시가 붙었다. 같은 시각 신민당 당사에서는 김부겸과 김동연이 같은 화면을 보고 있었다. 둘 가운데 누가 후보가 되든 상대는 이제 김무성이었다. 김동연은 휴대전화 계산기로 의석수를 다시 더했고, 김부겸은 아무 말 없이 화면을 껐다.

김무성은 새벽 1시 당사 단상에 올라 지역위원장들에게 허리를 숙였다. 단상에서 내려온 그는 상도동 시절부터 곁을 지킨 늙은 당직자의 손을 맨 먼저 잡았다.''',
 [('a', '여의도의 판이 다시 짜인다.', '', None)])
NEXT = {}
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
ev = ['# [안내] 3김 복선. tools/sk_seed/build.py 가 만든다.', 'add_namespace = tfrkphn']
L = ['l_korean:', ' # [안내] tools/sk_seed/build.py 가 만든다. Claude 글.']
PIC = {7917: 'GFX_TFRKPHN_ph_7050', 7918: 'GFX_TFRKPHN_ph_7050', 7919: 'GFX_TFRKPHN_ph_7050', 7920: 'GFX_TFRKPHN_ph_7050', 7921: 'GFX_TFRKPHN_ph_7051'}
for eid, (title, body, opts) in T.items():
    ev += ['country_event = {', f'\tid = tfrkphn.{eid}', f'\ttitle = tfrkphn.{eid}.t', f'\tdesc = tfrkphn.{eid}.d', f'\tpicture = {PIC[eid]}', '\tis_triggered_only = yes', '\tfire_only_once = yes']
    for k, name, eff, tt in opts:
        ev += ['\toption = {', f'\t\tname = tfrkphn.{eid}.{k}']
        if tt: ev.append(f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt'); L.append(f' tfrkphn.{eid}.{k}_tt:0 "{esc(tt)}"')
        if eff:
            vs = re.findall(r'add_to_variable = \{ TFRKPHN_sk_b\w+ = \d+ \}', eff); rest = eff
            for v in vs: rest = rest.replace(v, '')
            if rest.strip(): ev.append('\t\t' + rest.strip())
            if vs: ev.append('\t\thidden_effect = { ' + ' '.join(vs) + ' }')
        ev.append('\t}')
    ev.append('}')
    L += [f' tfrkphn.{eid}.t:0 "{esc(title)}"', f' tfrkphn.{eid}.d:0 "{esc(body)}"'] + [f' tfrkphn.{eid}.{k}:0 "{esc(n)}"' for k, n, *_ in opts]
# 7061 새 기수: ppp(24z) 판을 바탕으로 실존 인물 직접 인용만 간접화법으로 (같은 24z에서 ppp 뒤에 읽힘)
src = open(R + 'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_ppp_l_korean.yml', encoding='utf-8-sig').read()
d = re.search(r'^ tfrkphn\.7061\.d:\d? "(.*)"', src, re.M).group(1)
a1 = '김부겸은 정말로 대구 수성못 앞에서 출마를 선언했다.\\n\\n\\"낡은 판은 이미 깨졌습니다. 깨진 자리에 다시 옛 판을 깔지 않겠습니다.\\"'
a2 = '김무성은 출마 회견에서 두 김씨를 먼저 언급했다.\\n\\n\\"두 분 다 좋은 사람입니다. 둘이라서 문제지요.\\"'
assert a1 in d and a2 in d
d = d.replace(a1, '김부겸은 정말로 대구 수성못 앞에서 출마를 선언했다. 그는 낡은 판은 이미 깨졌으니 깨진 자리에 옛 판을 다시 깔지 않겠다고 했다.')
d = d.replace(a2, '김무성은 출마 회견에서 두 김씨를 먼저 언급했다. 그는 두 사람 다 좋은 사람이지만 둘이라는 것이 문제라고 했다.')
d = d.replace('누가 나오느냐뿐이었다', '누가 나오느냐였다')
L.append(f' tfrkphn.7061.d:0 "{d}"')
L.append(' TFRKPHN_sk_seed_tt:0 "김부겸, 김동연, 김무성의 기반이 의석에 더해집니다. (신민당 쪽 §Y[?TFRKPHN_sk_bkbg|0]§!, 김동연계 §Y[?TFRKPHN_sk_bkdy|0]§!, 헌정회복연대 §Y[?TFRKPHN_sk_bkms|0]§!의 절반씩)"')
open(R + 'events/TFRKPHN_sk_seed_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(ev) + '\n')
open(R + 'localisation/korean/TFRKPHN_sk_seed_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(l for l in L if not l.startswith(' tfrkphn.7061')) + '\n')
open(R + 'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_sk_seed_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('l_korean:\n # [안내] tools/sk_seed/build.py. 7061 실존 인물 직접 인용을 간접화법으로 (24z)\n' + [l for l in L if l.startswith(' tfrkphn.7061')][0] + '\n')
# 발동
W = 'has_focus_tree = TFRKPHN_woo_tree NOT = { has_country_flag = TFRKPHN_woo_ended }'
on = ['# [안내] 3김 복선 발동. tools/sk_seed/build.py 가 만든다.', 'on_actions = {', '\ton_weekly_KOR = {', '\t\teffect = {']
for eid, foc, days in ((7917, 'TFRKPHN_woo_01', 10), (7918, 'TFRKPHN_woo_14', 5), (7919, 'TFRKPHN_woo_08', 5), (7920, 'TFRKPHN_woo_19', 2)):
    on.append(f'\t\t\tif = {{ limit = {{ {W} has_completed_focus = {foc} NOT = {{ has_country_flag = TFRKPHN_sk_s{eid} }} }} set_country_flag = TFRKPHN_sk_s{eid} country_event = {{ id = tfrkphn.{eid} days = {days} }} }}')
on += ['\t\t}', '\t}', '}']
open(R + 'common/on_actions/TFRKPHN_sk_seed_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(on) + '\n')
# 23대 총선 의석에 기반 더하기
SE = '''# [안내] 3김 기반을 23대 총선 의석에. tools/sk_seed/build.py 가 만든다.
TFRKPHN_sk_seed_seats = {
	set_temp_variable = { sk_a = TFRKPHN_sk_bkms } divide_temp_variable = { sk_a = 2 } round_temp_variable = sk_a
	set_temp_variable = { sk_b = TFRKPHN_sk_bkbg } divide_temp_variable = { sk_b = 2 } round_temp_variable = sk_b
	set_temp_variable = { sk_c = TFRKPHN_sk_bkdy } divide_temp_variable = { sk_c = 2 } round_temp_variable = sk_c
	add_to_variable = { KOR_NatAsm_PPP_seats = sk_a }
	add_to_variable = { KOR_NatAsm_DP_seats = sk_b }
	add_to_variable = { KOR_NatAsm_PP_seats = sk_c }
	set_temp_variable = { sk_t = sk_a } add_to_temp_variable = { sk_t = sk_b } add_to_temp_variable = { sk_t = sk_c }
	# 무소속에서 먼저(4석은 남김), 모자라면 우리공화당(4석 남김), 그래도 모자라면 진보 정당에서 뺀다
	set_temp_variable = { sk_k = KOR_NatAsm_Ind_seats } subtract_from_temp_variable = { sk_k = 4 } clamp_temp_variable = { var = sk_k min = 0 }
	if = { limit = { check_variable = { sk_k > sk_t } } set_temp_variable = { sk_k = sk_t } }
	subtract_from_variable = { KOR_NatAsm_Ind_seats = sk_k } subtract_from_temp_variable = { sk_t = sk_k }
	set_temp_variable = { sk_k = KOR_NatAsm_ORP_seats } subtract_from_temp_variable = { sk_k = 4 } clamp_temp_variable = { var = sk_k min = 0 }
	if = { limit = { check_variable = { sk_k > sk_t } } set_temp_variable = { sk_k = sk_t } }
	subtract_from_variable = { KOR_NatAsm_ORP_seats = sk_k } subtract_from_temp_variable = { sk_t = sk_k }
	subtract_from_variable = { KOR_NatAsm_JP_seats = sk_t }
	if = { limit = { check_variable = { TFRKPHN_sk_bkms > 14.5 } } country_event = { id = tfrkphn.7921 days = 1 } }
}
'''
open(R + 'common/scripted_effects/TFRKPHN_sk_seed_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(SE)
p = R + 'common/national_focus/TFRKPHN_woo_focus.txt'
raw = open(p, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); s = raw.decode('utf-8-sig')
a = 'hidden_effect = { TFRKPHN_woo_ge28 = yes }'
if 'TFRKPHN_sk_seed_seats' not in s:
    assert s.count(a) == 1
    s = s.replace(a, 'hidden_effect = { TFRKPHN_woo_ge28 = yes TFRKPHN_sk_seed_seats = yes } custom_effect_tooltip = TFRKPHN_sk_seed_tt')
open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))
for e, (t, b, o) in T.items(): print(e, len(b.replace('\n', '')))
