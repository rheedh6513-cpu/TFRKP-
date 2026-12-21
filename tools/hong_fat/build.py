# 승전 홍준표 정부: 너무 강경한 보수개혁에 국민이 지치고(염증), 그 사이 오세훈(소장파)이 자란다 (사용자 2026-12-20).
# 2026-12-20 사용자 "장치대신 이벤트 서사로만": 수치와 경선 판세 반영 없이, 승전 뒤 26/52/78주에 7928 광장의 피로 / 7929 서울시장의 다른 말 / 7930 소장파의 밤. 이재명 방탄 줄기(7913~)는 승전 판에서 끔.
# 시민, 의원, 정무부시장은 이름 없는 인물. 홍준표·오세훈의 말은 간접화법만. 여론조사 숫자는 가상.
import re
R = '/home/claude/work/'
HARD = ['b01_03', 'b01_04', 'b01_07', 'b01_08', 'b03_04', 'b03_05', 'b03_06', 'b03_20', 'b03_29', 'b03_37']
VIC = 'OR = { has_country_flag = KOR_lee_taiwan_war_victory has_country_flag = KOR_lee_taiwan_war_victory_supported }'
HONG = 'has_country_leader = { character = KOR_hong_joon_pyo_char ruling_only = yes }'
ADJ = lambda v: f'add_to_variable = {{ TFRKPHN_hfat_adj = {v} }}'
T = {}
T[7928] = ('숨이 찬 승전국', '''토요일 오후, 여의도 방송사 앞 도로에 사람들이 모였다. 정부의 공영방송 법안과 노동시간 법안이 같은 주에 국회를 넘은 뒤였다. 깃발에는 정당 이름이 없었다. 유모차를 끄는 부부와 넥타이를 느슨하게 푼 회사원들이 섞여 있었다. 경찰은 예상 인원을 3천 명으로 잡았다가 오후 4시에 2만 명으로 고쳐 적었다.

연단에 오른 사람들은 대부분 전쟁 때 정부를 응원했다고 먼저 밝혔다. 한 중년 남성은 아들이 해병대에서 돌아왔다고 했다. 그는 이긴 것은 고맙지만 이긴 뒤에도 매주 새 법이 쏟아지니 숨이 차다고 했다. 박수가 길게 이어졌고, 몇몇은 손에 든 태극기를 흔들었다.

월요일 아침 여론조사가 나왔다. 대통령 직무 지지율은 여전히 61%였다. 같은 조사에서 정부가 너무 빠르다는 응답이 54%였다. 승전의 박수와 정책의 피로가 한 장의 표 안에 함께 찍혀 있었다. 국민의힘 지지층 안에서도 셋 가운데 하나가 속도 조절을 골랐다.

청와대 수석회의에서 정무수석은 집회 사진을 화면에 띄웠다. 친홍계 출신 비서관 하나가 저 사람들도 결국 다음 선거에서 우리를 찍을 거라고 했다. 정무수석은 대답 대신 사진 한 장을 넘겼다. 피켓에 해병대 전역증 사본이 붙어 있었다.

홍준표 대통령은 그 사진을 한참 보았다. 그리고 비서실장에게 이번 주 국무회의 안건표를 가져오라고 했다.''',
 [('a', '속도를 늦춘다', 'add_political_power = -50 add_stability = 0.02', '정치력 §R-50§!  안정도 §G+2%§!'),
  ('b', '이긴 정부는 멈추지 않는다', 'add_political_power = 50 add_stability = -0.02', '정치력 §G+50§!  안정도 §R-2%§!')])
T[7929] = ('서울시장의 다른 말', '''서울시청 기자간담회는 원래 지하철 요금 이야기로 잡혀 있었다. 질문이 다섯 개쯤 지나자 한 기자가 정부의 노동시간 법안을 물었다. 오세훈 시장은 잠깐 물을 마신 뒤 대답했다.

그는 법의 방향에는 동의하지만 속도는 현장의 숨을 보아 가며 조절해야 한다고 했다. 공영방송 문제도 국민의 동의를 먼저 얻는 것이 순서라고 했다. 대통령의 이름은 한 번도 꺼내지 않았다. 그 대신 서울의 젊은 직장인들이 요즘 무엇에 지쳐 있는지를 길게 이야기했다.

다음 질문은 정해져 있었다. 차기를 생각하고 하는 말이냐는 물음에 그는 웃으며 서울시 일만 하겠다고 했다. 그날 오후 그 장면은 짧은 영상으로 잘려 국민의힘 초선 의원들의 단체방을 돌았다. 몇몇은 영상 밑에 아무 말 없이 엄지 이모티콘만 달았다.

친홍계 중진 하나는 저녁 뉴스 인터뷰에서 전쟁 중에 한 일이 무엇이냐고 서울시장을 몰아붙였다. 그 인터뷰 영상의 조회수는 오세훈의 간담회 영상의 절반에 그쳤다. 댓글창에서는 서울시장 편을 드는 글이 위로 올라갔다. 그 글 가운데 상당수는 전쟁 때 정부를 응원했다는 말로 시작했다.

청와대 정무수석실은 두 영상을 한 화면에 붙여 편집하지 않았다. 대신 간담회 영상만 잘라 대통령에게 올렸다. 홍준표 대통령은 영상을 끝까지 보고 나서, 서울시장과의 다음 주 오찬 일정을 비서실에 확인했다.''',
 [('a', '서울시장에게 공개적으로 선을 긋는다', 'add_political_power = 25 add_stability = -0.01', '정치력 §G+25§!  안정도 §R-1%§!'),
  ('b', '오찬에서 조용히 듣는다', 'add_stability = 0.01', '안정도 §G+1%§!')])
T[7930] = ('소장파의 밤', '''여의도의 한 중식당 2층 방에 국민의힘 초선과 재선 의원 스물아홉 명이 모였다. 방 앞에 놓인 신발들 사이로 서울시 정무부시장의 구두가 보였다. 그는 상석 대신 문 옆 자리에 앉아 아무 말도 하지 않았다.

의원들 앞에는 성명서 초안이 한 장씩 놓여 있었다. 제목은 속도 조절이었다. 초안은 정부의 승리를 먼저 치하했다. 그리고 국민이 지쳐 있다는 문장을 세 번 고쳐 쓴 흔적이 남아 있었다. 마지막 줄에는 당이 청와대의 출장소가 되어서는 안 된다는 문장이 붙어 있었다.

밤 10시가 넘자 휴대전화가 하나둘 울렸다. 친홍계 중진들의 전화였다. 몇몇 의원은 전화를 받으러 복도로 나갔다가 돌아와 이름을 지워 달라고 했다. 처음 서른네 명이던 서명은 스물아홉 명에서 멈췄다. 남은 사람들은 서로의 이름을 확인하며 술잔을 비웠다. 정무부시장은 자정 무렵 조용히 일어나 계산을 마치고 먼저 나갔다.

성명서는 다음 날 아침 9시에 공개됐다. 신문들은 이 모임에 소장파라는 이름을 붙였다. 2027년 경선을 앞둔 당내 지도가 그날부터 다시 그려졌다. 오세훈 시장은 출근길 질문에 당의 일은 당에서 할 일이라고만 하고 차에 올랐다.

청와대에서 홍준표 대통령은 스물아홉 명의 명단을 받았다. 그는 명단을 끝까지 읽고 친홍계 원내대표에게 전화를 걸었다.''',
 [('a', '쇄신 요구를 받아들인다', 'add_stability = 0.02 add_political_power = -50', '정치력 §R-50§!  안정도 §G+2%§!\n소장파가 당의 한 축이 됩니다.'),
  ('b', '친홍계로 누른다', 'add_stability = -0.02 add_political_power = 50', '정치력 §G+50§!  안정도 §R-2%§!')])
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
ev = ['# [안내] 승전 홍준표 정부의 보수 피로. tools/hong_fat/build.py 가 만든다.', 'add_namespace = tfrkphn']
L = ['l_korean:', ' # [안내] tools/hong_fat/build.py 가 만든다. Claude 글.']
PIC = {7928: 'GFX_TFRKPHN_angry_rally', 7929: 'GFX_TFRKPHN_oh_podium', 7930: 'GFX_TFRKPHN_oh_party'}
for eid, (title, body, opts) in T.items():
    ev += ['country_event = {', f'\tid = tfrkphn.{eid}', f'\ttitle = tfrkphn.{eid}.t', f'\tdesc = tfrkphn.{eid}.d', f'\tpicture = {PIC[eid]}', '\tis_triggered_only = yes', '\tfire_only_once = yes']
    for k, n, eff, tt in opts:
        ev += ['\toption = {', f'\t\tname = tfrkphn.{eid}.{k}', f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt', '\t\thidden_effect = { ' + eff + ' }', '\t}']
        L.append(f' tfrkphn.{eid}.{k}_tt:0 "{esc(tt)}"')
    ev.append('}')
    L += [f' tfrkphn.{eid}.t:0 "{esc(title)}"', f' tfrkphn.{eid}.d:0 "{esc(body)}"'] + [f' tfrkphn.{eid}.{k}:0 "{esc(n)}"' for k, n, *_ in opts]
open(R + 'events/TFRKPHN_hong_fat_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(ev) + '\n')
open(R + 'localisation/korean/TFRKPHN_hong_fat_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
on = f'''# [안내] 보수 피로 서사 시간표 (승전 뒤 26 / 52 / 78 주). tools/hong_fat/build.py 가 만든다. 경선 판세에는 손대지 않는다.
on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ original_tag = KOR {VIC} {HONG} }}
				add_to_variable = {{ TFRKPHN_hfat_w = 1 }}
				if = {{ limit = {{ check_variable = {{ TFRKPHN_hfat_w > 25.5 }} NOT = {{ has_country_flag = TFRKPHN_hfat1 }} }} set_country_flag = TFRKPHN_hfat1 country_event = {{ id = tfrkphn.7928 days = 3 }} }}
				if = {{ limit = {{ check_variable = {{ TFRKPHN_hfat_w > 51.5 }} NOT = {{ has_country_flag = TFRKPHN_hfat2 }} }} set_country_flag = TFRKPHN_hfat2 country_event = {{ id = tfrkphn.7929 days = 3 }} }}
				if = {{ limit = {{ check_variable = {{ TFRKPHN_hfat_w > 77.5 }} NOT = {{ has_country_flag = TFRKPHN_hfat3 }} }} set_country_flag = TFRKPHN_hfat3 country_event = {{ id = tfrkphn.7930 days = 3 }} }}
			}}
		}}
	}}
}}
'''
open(R + 'common/on_actions/TFRKPHN_hong_fat_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(on)
# 2027 경선 판세에 넣었던 줄은 뺀다 (사용자 2026-12-20 "이벤트 서사로만, 이인제가 당선 안될수있으니")
p = R + 'common/scripted_effects/TFRKPHN_hong_succ_scripted_effects.txt'; s2 = open(p, encoding='utf-8').read()
s2 = re.sub(r'\t[^\n]*# hong_fat[^\n]*\n', '', s2); open(p, 'w', encoding='utf-8').write(s2)
# 이재명 방탄 줄기는 승전 판에서 끔 (파일은 남김)
q = R + 'tools/dp_bt/build.py'; t = open(q, encoding='utf-8').read()
t = t.replace("if = {{ limit = {{ original_tag = KOR {HONG} date > 2024.9.30", "if = {{ limit = {{ always = no original_tag = KOR {HONG} date > 2024.9.30")
t = t.replace("# 홍준표 정부가 대만전쟁에서 이긴 판,", "# 2026-12-20 사용자: 승전 판에서는 방탄 대신 보수 피로 줄기(tools/hong_fat). always = no 로 꺼 둠. 홍준표 정부가 대만전쟁에서 이긴 판,")
open(q, 'w', encoding='utf-8').write(t)
for e, (a1, b1, c1) in T.items(): print(e, len(b1.replace('\n', '')))

# 2027 전당대회(tfrkphn.89): 소장파의 밤(7930)까지 갔으면 '역대 가장 치열한 전당대회' 문단을 앞에 붙인 판 (사용자 2026-12-20)
# 두 판이 같은 경선 본문을 읽고 7930을 거친 판에만 도입 문단을 붙인다.
story = '''국민의힘 제21대 대통령 후보 선출 전당대회가 열린 고양 킨텍스. 당원 1만 명이 객석을 가득 메웠다.

한 달 전 서울시장직을 내놓으면서 서울에서 배운 걸 나라로 가져가겠다던 오세훈은 연단 아래서 이인제의 연설을 기다렸다.

이인제가 대만 해협에서 우리가 이겼다고 하자 객석의 절반이 일어섰다. 이인제는 박수가 잦아들기를 기다렸다가 물러간 적룡이 돌아오면 그때도 이길 수 있겠느냐고 물었다.

전쟁을 치르느라 국민에게 손을 벌린 사람이 빚 갚을 때가 됐다고 남한테 그 일을 떠넘겨서야 되겠느냐는 말에 또 박수가 터졌다. 이인제는 전쟁 국채 상환 계획을 펴 들고 홍준표 정부가 벌인 일을 자기가 마무리하겠다고 했다.

오세훈도 우리가 전쟁에서 이겼다는 말로 연설을 시작했다. 이인제 쪽에서도 박수가 나오자 오세훈은 그러면 이긴 나라 국민이 어째서 좀처럼 웃지를 못하느냐고 물었다.

아들이 아직 군에서 돌아오지 못한 집에 가서 언제까지 이긴 얘기만 할 셈이냐고 했다. 서울시장으로 일하면서 집값 좀 잡아 달라는 소리는 숱하게 들었는데 요새는 장 보러 가기가 겁난다는 소리를 그보다 더 자주 듣는다며, 그 살림부터 펴 주겠다고 했다.

당원 투표와 국민 여론조사 결과를 합산하는 동안 두 후보의 순위가 몇 번이나 바뀌었다. 사회자가 봉투를 건네받자 오세훈이 자리에서 일어섰고, 이인제도 일어나 오세훈의 손을 잡았다.'''
assert len(story.replace('\n', '')) >= 630
with open(R + 'localisation/korean/replace/' + 'z' * 24 + '_TFRKPHN_hong_fat_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n') as f:
    f.write('l_korean:\n # [안내] tools/hong_fat/build.py. 국민의힘 전당대회 공통 본문.\n')
    f.write(' tfrkphn.89.story:0 "' + esc(story) + '"\n')
HF = ('이번 전당대회는 국민의힘 역사에서 가장 치열한 전당대회로 기록되었다. 방송사 앞 집회와 소장파의 성명을 지나며 당은 반으로 갈라져 있었다. '
      '친홍계는 이긴 정부를 그대로 잇자고 했고, 소장파는 이긴 뒤의 속도를 바꾸자고 했다. 선거인단 등록은 역대 가장 많았다. '
      '투표 전날 밤까지 두 캠프는 상대의 연설문 초안을 구해 읽었고, 지역 당원협의회마다 버스가 새로 대절되었다.\\n\\n')
with open(R + 'localisation/korean/TFRKPHN_hong_fat_l_korean.yml', 'a', encoding='utf-8') as f:
    f.write(' tfrkphn.89.story_hf:0 "' + HF + '$tfrkphn.89.story$"\n')
e = R + 'events/TFRKP_HN_events.txt'; raw = open(e, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); u = raw.decode('utf-8-sig')
a = '\tid = tfrkphn.89\r\n\ttitle = tfrkphn.89.t\r\n\tdesc = tfrkphn.89.story\r\n' if '\r\n' in u else '\tid = tfrkphn.89\n\ttitle = tfrkphn.89.t\n\tdesc = tfrkphn.89.story\n'
nl = '\r\n' if '\r\n' in u else '\n'
if 'tfrkphn.89.story_hf' not in u:
    assert a in u
    u = u.replace(a, a.replace('\tdesc = tfrkphn.89.story' + nl, '\tdesc = { text = tfrkphn.89.story_hf trigger = { has_country_flag = TFRKPHN_hfat3 } }\t# hong_fat' + nl + '\tdesc = { text = tfrkphn.89.story trigger = { NOT = { has_country_flag = TFRKPHN_hfat3 } } }' + nl))
    open(e, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + u.encode('utf-8'))
