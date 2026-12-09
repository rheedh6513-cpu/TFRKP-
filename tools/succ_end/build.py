# -*- coding: utf-8 -*-
# [안내] 이인제·오세훈 결말을 성적으로 가르기 (사용자 2026-12-09 17시 45분 "2번예시", 17시 53분 "서울 공화국이 들어가게").
#  기존 결말(이인제 「백두에서 한라를 걷네」, 오세훈 「미래」/「끝까지」)은 그대로 나오고, 그 다음 날 임기 성적표 결말이 2x2로 하나 나온다.
#  이인제 (마지막 중점 lee_in_je_g4, 홍문표 판 제외): 2028 총선 180석 이상(압승) x 전쟁 국채(남은 몫이 처음의 25% 아래면 갚음)
#    7663 「완주」 / 7664 「빚진 통일」 / 7665 「장부만 남은 대통령」 / 7666 「멈춘 시계」
#    (이인제 루트는 최소 160석이라 과반은 늘 넘는다. 그래서 압승 180을 문턱으로 쓴다.)
#  오세훈 (마지막 중점 oh_se_hoon_g2 또는 w4): 2028 총선 과반 x 지방 메가시티(서울·수도권 밖 네 권역 단계 합 10 이상이면 균형)
#    7667 「서울처럼 운영한 나라」 / 7668 「서울 공화국」 / 7669 「여의도의 벽」 / 7670 「두 번째 주민투표」
#  결말 본문은 합니다체. Claude가 쓴 글.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 이인제·오세훈 임기 성적표 결말. tools/succ_end/build.py 가 만든다.\n'

LEE_WIN = 'has_variable = TFRKPHN_lge28 check_variable = { TFRKPHN_lge28 > 179.5 }'
OH_WIN = 'has_variable = TFRKPHN_ge28 check_variable = { TFRKPHN_ge28 > 150.5 }'

EFF = HDR + '''TFRKPHN_succ_end_calc = {
	clr_country_flag = TFRKPHN_se_paid
	if = { limit = { OR = { NOT = { has_variable = TFRKPHN_wd_left } check_variable = { TFRKPHN_wd_left < 0.5 } } } set_country_flag = TFRKPHN_se_paid }
	else_if = { limit = { has_variable = TFRKPHN_wd_total check_variable = { TFRKPHN_wd_total > 0.5 } }
		set_temp_variable = { se_t = TFRKPHN_wd_left } divide_temp_variable = { se_t = TFRKPHN_wd_total }
		if = { limit = { check_variable = { se_t < 0.25 } } set_country_flag = TFRKPHN_se_paid }
	}
	clr_country_flag = TFRKPHN_se_even
	set_temp_variable = { se_m = 0 }
	if = { limit = { has_variable = TFRKPHN_mega_total } set_temp_variable = { se_m = TFRKPHN_mega_total } }
	if = { limit = { has_variable = TFRKPHN_mega_s1 } subtract_from_temp_variable = { se_m = TFRKPHN_mega_s1 } }
	if = { limit = { OR = { check_variable = { se_m > 9.5 } has_country_flag = TFRKPHN_mega_all_done } } set_country_flag = TFRKPHN_se_even }
}
'''

LEE = {
 7663: ('완주', f'{LEE_WIN} has_country_flag = TFRKPHN_se_paid', 0.05, '결승선을 지나 걷는다.',
  '전쟁 국채의 마지막 회차가 상환되던 날, 이인제 대통령은 한국은행 본관 금고 앞에 섰습니다. 기자들이 마지막 상환 증서에 서명하는 그의 손을 찍었습니다. 개전 이듬해에 처음 찍은 국채 증서에는 홍준표 전 대통령의 서명이 있었습니다. 두 서명 사이에 여섯 해가 있었습니다.\n\n'
  '2028년 총선에서 국민의힘은 백팔십 석을 넘겼습니다. 야당은 국회를 막을 수 없었고, 대통령은 남은 임기 동안 북쪽 군정을 민정으로 넘기는 법을 차례로 통과시켰습니다. 평양 군정 사무소의 장부는 한 가지 화폐 단위로 다시 적혔습니다.\n\n'
  '퇴임하는 날 그는 청와대 정문까지 걸어서 나왔습니다. 여든을 넘긴 대통령이 계단을 내려가는 동안 경호원들은 몇 번이나 팔을 내밀었고, 그는 한 번도 그 팔을 잡지 않았습니다. 정문 앞에서 그는 짧게 말했습니다. 늦게 출발했지만 완주는 했다는 말이었습니다. 불사조라는 별명이 그날 처음으로 칭찬처럼 들렸습니다.'),
 7664: ('빚진 통일', f'{LEE_WIN} NOT = {{ has_country_flag = TFRKPHN_se_paid }}', 0.02, '청구서를 다음 사람에게 넘긴다.',
  '한반도는 하나가 되었고, 2028년 총선에서 국민의힘은 백팔십 석을 넘겼습니다. 국회는 대통령이 내는 법안을 모두 통과시켰습니다. 통일세 법안도, 북쪽 재건 특별법도, 군정을 늘리는 법도 그랬습니다.\n\n'
  '전쟁 국채는 갚지 못했습니다. 북쪽 재건 예산이 해마다 늘었고, 상환 계획표의 날짜는 해마다 한 줄씩 뒤로 밀렸습니다. 재정 당국은 국채 이자가 국방 예산을 넘어섰다는 보고서를 냈습니다. 대통령은 그 보고서를 받은 날 국무회의에서 말했습니다. 통일은 빚을 내서라도 해야 하는 일이었다는 말이었습니다. 그 말에 반대한 장관은 없었습니다.\n\n'
  '이인제 대통령은 퇴임 날 후임자에게 두꺼운 서류철 하나를 넘겼습니다. 표지에는 남은 국채의 액수와 상환 일정이 적혀 있었습니다. 후임자는 서류철을 받아 들고 무게를 가늠하듯 한 번 들어 보았습니다. 통일의 첫 세대는 그 청구서를 물려받았습니다. 그날 저녁 뉴스는 퇴임식보다 국채 금리를 먼저 전했습니다.'),
 7665: ('장부만 남은 대통령', f'NOT = {{ {LEE_WIN} }} has_country_flag = TFRKPHN_se_paid', -0.02, '장부를 덮는다.',
  '전쟁 국채는 다 갚았습니다. 수출로 벌고, 예산을 깎고, 동맹국과 이자를 다시 협상한 끝이었습니다. 재정 당국은 상환 완료 보고서를 냈고, 이인제 대통령은 그 보고서를 집무실 책상 맨 위에 올려 두었습니다.\n\n'
  '다만 2028년 총선에서 국민의힘은 백팔십 석에 미치지 못했습니다. 과반은 지켰지만 야당은 법안마다 소위원회에서 시간을 끌었습니다. 재벌 개혁 법안은 반쪽만 통과했고, 북쪽 민정 이양법은 임기 안에 본회의에 오르지 못했습니다. 평양의 군정 사무소는 그대로 남았습니다.\n\n'
  '퇴임 기자회견에서 한 기자가 물었습니다. 빚은 갚았는데 무엇이 남았느냐고. 대통령은 상환 완료 보고서를 들어 보였습니다. 장부는 깨끗합니다, 라고만 답했습니다. 기자들은 그 짧은 대답을 두고 저녁 뉴스에서 오래 이야기했습니다. 장부가 깨끗한 것과 나라가 달라진 것은 같은 말이 아니었습니다. 그래도 다음 정부는 빚 없이 출발했습니다.'),
 7666: ('멈춘 시계', f'NOT = {{ {LEE_WIN} }} NOT = {{ has_country_flag = TFRKPHN_se_paid }}', -0.05, '시계를 멈춘다.',
  '2028년 총선에서 국민의힘은 백팔십 석에 미치지 못했고, 전쟁 국채는 절반도 갚지 못했습니다. 통일 뒤 북쪽 재건 비용이 늘어나는 사이 상환 계획표는 세 번 다시 쓰였습니다. 국회는 통일세 인상안을 두 번 부결했습니다.\n\n'
  '대통령의 일정표는 갈수록 짧아졌습니다. 오전 회의가 오후로 밀렸고, 지방 순방은 화상 회의로 바뀌었습니다. 비서실은 대통령의 건강에 관한 질문에 같은 대답만 했습니다. 일정을 조정하고 계실 뿐이라는 대답이었습니다.\n\n'
  '다음 대선에서 국민의힘 후보는 이인제 정부와 거리를 두었습니다. 선거 포스터에 대통령의 사진은 없었습니다. 퇴임하는 날 이인제 대통령은 집무실 벽시계의 건전지를 직접 뺐습니다. 비서관이 왜 그러시느냐고 묻자 그는 다음 사람이 자기 시계를 걸 것이라고만 말했습니다. 멈춘 시계는 그날 오후 상자에 담겨 대통령기록관으로 갔습니다. 시계 바늘은 오전 열한 시를 조금 넘긴 자리에 서 있었습니다.'),
}
OH = {
 7667: ('서울처럼 운영한 나라', f'{OH_WIN} has_country_flag = TFRKPHN_se_even', 0.05, '다음 시장에게 넘긴다.',
  '2028년 총선에서 국민의힘은 과반을 지켰습니다. 서울만이 아니었습니다. 충청과 부울경과 호남의 메가시티에서도 여당 후보가 고르게 표를 얻었습니다. 광역 교통망이 놓인 도시마다 출퇴근 시간이 줄었고, 그 줄어든 시간이 표가 되었습니다.\n\n'
  '오세훈 대통령은 나라를 서울시처럼 운영했다는 말을 들었습니다. 칭찬으로도, 비판으로도 쓰이는 말이었습니다. 국무회의는 시청 간부회의처럼 짧고 숫자가 많았습니다. 장관들은 보고서 첫 장에 지표를 붙여 왔고, 지표가 나쁘면 다음 주에 다시 왔습니다.\n\n'
  '퇴임 무렵 대전의 한 신문은 사설에서 이렇게 썼습니다. 서울 공화국이라는 말을 들으며 시작한 정부가 그 말을 지우고 떠난다. 대통령은 그 사설을 오려 집무실 책상 유리 밑에 끼워 두었습니다. 다음 대통령이 그 책상을 쓰게 되면 가장 먼저 그 사설을 보게 될 것이었습니다. 유리 밑에는 그 사설 하나만 있었습니다. 다른 신문 기사는 모두 서랍 안에 들어갔습니다.'),
 7668: ('서울 공화국', f'{OH_WIN} NOT = {{ has_country_flag = TFRKPHN_se_even }}', 0.0, '대한민국은 서울시가 아니다.',
  '2028년 총선에서 국민의힘은 과반을 지켰습니다. 서울과 경기의 마흔여덟 개 지역구 가운데 서른아홉 곳에서 이겼습니다. 오세훈 대통령은 개표 방송을 청와대가 아니라 서울시청 옛 집무실에서 보았습니다.\n\n'
  '이튿날 아침 시도지사 협의회가 공동 성명을 냈습니다. 서명한 열세 명 가운데 여당 소속이 다섯이었습니다. 메가시티 예산의 절반이 한강 남북에 쓰이는 동안, 부산과 대구와 광주의 청년 인구는 해마다 줄었습니다. 성명의 제목은 한 줄이었습니다. 대한민국은 서울 공화국이 아닙니다.\n\n'
  '그 뒤로 서울 공화국이라는 말은 이 정부의 별명이 되었습니다. 야당은 국회 본회의장에서, 지방 언론은 사설에서, 여당의 영남 의원들은 비공개 의원총회에서 그 말을 썼습니다. 오 대통령은 남은 임기 동안 지방 순방을 서른 번 다녔습니다. 순방 일정표의 첫 줄은 늘 서울역 출발이었습니다. 마지막 줄은 늘 서울역 도착이었습니다.'),
 7669: ('여의도의 벽', f'NOT = {{ {OH_WIN} }} has_country_flag = TFRKPHN_se_even', -0.02, '벽 앞에서 임기를 채운다.',
  '지방 메가시티는 자리를 잡았습니다. 충청권 광역철도가 개통했고, 부울경의 조선소에는 다시 주문이 들어왔습니다. 서울 공화국이라는 말은 임기 중반을 지나며 신문에서 드물어졌습니다.\n\n'
  '그러나 2028년 총선에서 국민의힘은 과반을 잃었습니다. 여의도의 다수는 야당이었고, 대통령이 내는 법안은 상임위원회에서 멈췄습니다. 메가시티 특별법의 마지막 개정안은 세 번 상정되고 세 번 미뤄졌습니다. 오세훈 대통령은 국회를 설득하려고 야당 원내대표를 네 번 찾아갔고, 네 번 모두 사진만 남았습니다.\n\n'
  '퇴임 날 그는 광역철도 개통식에서 받은 기념 승차권을 집무실 서랍에서 꺼내 주머니에 넣었습니다. 지방에서는 이긴 정부였고 여의도에서는 진 정부였습니다. 그는 그 둘 가운데 어느 쪽이 더 오래 기억될지 알지 못했습니다. 다만 철도는 국회가 바뀌어도 그 자리에 남을 것이었습니다. 그는 그것으로 충분하다고 믿기로 했습니다.'),
 7670: ('두 번째 주민투표', f'NOT = {{ {OH_WIN} }} NOT = {{ has_country_flag = TFRKPHN_se_even }}', -0.05, '투표율을 본다.',
  '2028년 총선에서 국민의힘은 과반을 잃었습니다. 지방에서 크게 졌습니다. 야당은 이 정부를 서울 공화국이라고 불렀고, 그 말은 선거 기간 내내 현수막마다 걸렸습니다. 수도권 밖의 여당 후보들은 대통령의 유세 지원을 사양했습니다.\n\n'
  '국회에 막힌 대통령은 승부수를 띄웠습니다. 수도권 광역 행정 통합을 국민투표에 부치고, 부결되면 책임지겠다고 했습니다. 2011년 여름이 떠오른다는 기사가 다음 날 쏟아졌습니다. 그때도 그는 투표에 자리를 걸었습니다.\n\n'
  '투표 날 저녁, 청와대 상황실의 화면에는 투표율이 오 분마다 새로 떴습니다. 수도권의 숫자는 높았고 지방의 숫자는 낮았습니다. 마감 한 시간 전 투표율은 개표 기준선에 한참 모자랐습니다. 대통령은 화면을 끄라고 했습니다. 서울 공화국이라는 별명은 그날 밤 투표함과 함께 정부의 마지막 이름이 되었습니다. 열일곱 해 전과 같은 여름밤이었습니다. 그때처럼 그는 이틀 뒤 기자회견을 열었습니다.'),
}

PIC_OVR = {7668: 'GFX_TFRKPHN_hp_7668', 7670: 'GFX_TFRKPHN_hp_7670', 7663: 'GFX_TFRKPHN_hp_7663', 7666: 'GFX_TFRKPHN_hp_7663', 7667: 'GFX_TFRKPHN_hp_7669', 7669: 'GFX_TFRKPHN_hp_7669'}  # 사용자 사진 (tools/hong_pics)
def build():
    wr('common/scripted_effects/TFRKPHN_succ_end_scripted_effects.txt', EFF)
    wr('common/on_actions/TFRKPHN_succ_end_on_actions.txt', HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_completed_focus = TFRKPHN_lee_in_je_g4 NOT = { has_country_flag = TFRKPHN_hmp_pres } NOT = { has_country_flag = TFRKPHN_se_done } }
				set_country_flag = TFRKPHN_se_done
				TFRKPHN_succ_end_calc = yes
				if = { limit = { ''' + LEE[7663][1] + ''' } country_event = { id = tfrkphn.7663 days = 1 } }
				else_if = { limit = { ''' + LEE[7664][1] + ''' } country_event = { id = tfrkphn.7664 days = 1 } }
				else_if = { limit = { ''' + LEE[7665][1] + ''' } country_event = { id = tfrkphn.7665 days = 1 } }
				else = { country_event = { id = tfrkphn.7666 days = 1 } }
			}
			if = { limit = { OR = { has_completed_focus = TFRKPHN_oh_se_hoon_g2 has_completed_focus = TFRKPHN_oh_se_hoon_w4 } NOT = { has_country_flag = TFRKPHN_se_done } }
				set_country_flag = TFRKPHN_se_done
				TFRKPHN_succ_end_calc = yes
				if = { limit = { ''' + OH[7667][1] + ''' } country_event = { id = tfrkphn.7667 days = 1 } }
				else_if = { limit = { ''' + OH[7668][1] + ''' } country_event = { id = tfrkphn.7668 days = 1 } }
				else_if = { limit = { ''' + OH[7669][1] + ''' } country_event = { id = tfrkphn.7669 days = 1 } }
				else = { country_event = { id = tfrkphn.7670 days = 1 } }
			}
		}
	}
}
''')
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/succ_end/build.py 가 만든다. Claude가 쓴 결말 글 (합니다체).']
    for who, D, pic in (('lee', LEE, 'GFX_TFRKPHN_lee_temp'), ('oh', OH, 'GFX_TFRKPHN_ohend_6786')):
        for eid, (t, cond, st, opt, d) in D.items():
            assert len(d) >= 450, (eid, len(d))
            ev += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {PIC_OVR.get(eid, pic)}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
                   f'\toption = {{\n\t\tname = tfrkphn.{eid}.a\n' + (f'\t\tadd_stability = {st}\n' if st else '') +
                   f'\t\tset_country_flag = TFRKPHN_se_{eid}\n\t}}\n}}\n')
            L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"', f' tfrkphn.{eid}.a:0 "{esc(opt)}"']
    wr('events/TFRKPHN_succ_end_events.txt', ev)
    wr('localisation/korean/TFRKPHN_succ_end_l_korean.yml', '\n'.join(L) + '\n', bom=True)

if __name__ == '__main__':
    build(); print('ok')

# ---------- 퇴임 조갑제 칼럼이 성적표 결말을 안다 (사용자 2026-12-09 18시 3분 "1,3부터") ----------
#  tools/cho_gj/hong3.py 의 7589(이인제)에는 끝에서 둘째 문단으로, 7590(오세훈)에는 마지막 문단 자리에 [TFRKPHN_cgj_se_lee] / [TFRKPHN_cgj_se_oh].
#  조갑제 2024년 이후 문체 (-다 단정, 짧게 끊기, 처방형 맺음).
CGJ = {
 'lee': [(7663, LEE[7663][1], '그는 빚을 남기지 않았다. 마지막 국채 증서에 그가 서명했고, 백팔십 석을 넘긴 국회가 그 뒤를 받쳤다. 불사조라는 별명은 이제 비아냥이 아니다. 늦게 출발한 사람이 완주했다는 뜻이다.'),
         (7664, LEE[7664][1], '그는 통일을 남겼고 빚도 남겼다. 국채 이자가 국방 예산을 넘었다. 통일은 빚을 내서라도 해야 한다는 말은 옳다. 다만 누가 갚는지 말하지 않은 통일은 다음 세대에게 보내는 청구서다.'),
         (7665, LEE[7665][1], '그는 빚을 다 갚았다. 그러나 국회를 얻지 못했다. 장부가 깨끗한 것과 나라가 바뀐 것은 다른 일이다. 평양의 군정 사무소가 그대로 남은 것이 그 증거다.'),
         (7666, LEE[7666][1], '그는 빚도 국회도 놓쳤다. 일정표는 짧아졌고 국무회의는 오후로 밀렸다. 나이는 핑계가 될 수 없다. 대통령의 시간은 국민의 시간이다. 멈춘 것은 그의 시계가 아니라 나라의 시계였다.')],
 'oh': [(7667, OH[7667][1], '다음 정부의 숙제는 많지 않다. 그는 서울 밖에서도 이겼다. 서울 공화국이라는 말을 지운 보수 대통령은 그가 처음이다. 이 기록을 이어받지 못하면 보수는 다시 영남과 강남의 당으로 줄어들 것이다.'),
        (7668, OH[7668][1], '다음 정부의 숙제는 서울 밖이다. 그의 정부는 서울 공화국이라는 별명을 얻었다. 수도권에서 이긴 보수가 지방을 잃으면 그것은 승리가 아니라 유예다. 서울을 키우는 데 쓴 숫자 감각을 서울 밖에 쓰지 못하면, 보수는 다음 선거에서 수도권을 얻고 나라를 잃을 것이다.'),
        (7669, OH[7669][1], '그는 지방에서 이기고 여의도에서 졌다. 철도는 남고 법은 남지 않았다. 국회를 설득하지 못한 대통령의 정책은 다음 국회가 지운다. 다음 정부의 숙제는 서울 밖이 아니라 여의도다.'),
        (7670, OH[7670][1], '그는 같은 실수를 두 번 했다. 2011년에도 그는 투표에 자리를 걸었다. 정치는 도박이 아니다. 서울 공화국이라는 말을 듣는 정부가 수도권 통합을 국민투표에 부친 것부터 셈이 틀렸다. 보수는 이 실패를 오래 기억해야 한다.')],
}
CGJ_DEF = {'lee': '', 'oh': '다음 정부의 숙제는 서울 밖이다. 서울을 키우는 데 쓴 숫자 감각을 서울 밖에 쓰지 못하면, 보수는 다음 선거에서 수도권을 얻고 나라를 잃을 것이다.'}
def cgj():
    sl = HDR
    L = []
    for who, rows in CGJ.items():
        sl += f'defined_text = {{\n\tname = TFRKPHN_cgj_se_{who}\n'
        for eid, cond, txt in rows:
            sl += f'\ttext = {{ trigger = {{ {cond} }} localization_key = TFRKPHN_cgj_se_{eid} }}\n'
            L.append(f' TFRKPHN_cgj_se_{eid}:0 "{esc(txt)}"')
        sl += f'\ttext = {{ localization_key = TFRKPHN_cgj_se_{who}_def }}\n}}\n'
        L.append(f' TFRKPHN_cgj_se_{who}_def:0 "{esc(CGJ_DEF[who])}"')
    wr('common/scripted_localisation/TFRKPHN_succ_end_scripted_loc.txt', sl)
    p = R + 'localisation/korean/TFRKPHN_succ_end_l_korean.yml'; s = open(p, encoding='utf-8-sig').read()
    s = ''.join(l for l in s.splitlines(True) if 'TFRKPHN_cgj_se_' not in l) + '\n'.join(L) + '\n'
    open(p, 'w', encoding='utf-8-sig', newline='\n').write(s)
    p = R + 'tools/cho_gj/hong3.py'; s = open(p, encoding='utf-8').read()
    if '[TFRKPHN_cgj_se_lee]' not in s:
        a = "   '통일은 북쪽 주민이 처음으로 자유선거에서 표를 던지는 날 끝난다."
        assert s.count(a) == 1; s = s.replace(a, "   '[TFRKPHN_cgj_se_lee]',\n" + a)
        a = "   '다음 정부의 숙제는 서울 밖이다. 서울을 키우는 데 쓴 숫자 감각을 서울 밖에 쓰지 못하면, 보수는 다음 선거에서 수도권을 얻고 나라를 잃을 것이다.'],"
        assert s.count(a) == 1; s = s.replace(a, "   '[TFRKPHN_cgj_se_oh]'],\t# 성적표 결말에 따라 (tools/succ_end/build.py)")
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    cgj(); print('cgj ok')
