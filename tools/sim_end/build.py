# -*- coding: utf-8 -*-
# [안내] 심상정 루트 결말 넷 (사용자 2026-12-09 16시 2분 "범진보 성공 실패 / 단독 성공 실패로").
#  2028 총선 7643 「4월 12일」의 선택지가 TFRKPHN_sim_end_go 를 부른다.
#   과반(TFRKPHN_sim_ge28_win) + 범진보 명부(TFRKPHN_sim_pan): 150일 뒤 7650 「여섯 개의 이름」   범진보 성공
#   과반 + 단독 명부:                                        150일 뒤 7651 「세 당의 서명」     단독 성공
#   과반 미달 + 범진보 명부:                                  60일 뒤 7652 「흩어진 명부」      범진보 실패
#   과반 미달 + 단독 명부:                                    60일 뒤 7653 「다음 국회」        단독 실패
#  결말 본문은 합니다체 (글쓰기_기준: 엔딩은 합니다체). Claude가 쓴 글. 그림은 있는 것을 빌려 씀.
#  다시 돌려도 된다. 7643 안의 호출은 sim_le26 이벤트 파일과 tools/sim_le26/build.py 에 함께 넣는다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 심상정 루트 결말 넷. tools/sim_end/build.py 가 만든다.\n'

EFF = HDR + '''TFRKPHN_sim_end_go = {
	if = { limit = { has_country_flag = TFRKPHN_sim_ge28_win has_country_flag = TFRKPHN_sim_pan } country_event = { id = tfrkphn.7650 days = 150 } }
	else_if = { limit = { has_country_flag = TFRKPHN_sim_ge28_win } country_event = { id = tfrkphn.7651 days = 150 } }
	else_if = { limit = { has_country_flag = TFRKPHN_sim_pan } country_event = { id = tfrkphn.7652 days = 60 } }
	else = { country_event = { id = tfrkphn.7653 days = 60 } }
}
'''

EV = {
 7650: ('여섯 개의 이름', 'GFX_TFRKPHN_sim_inaug', 0.10, '바위가 꼭대기에 닿았습니다.',
  '2028년 9월 국민투표에서 개헌안이 통과되었습니다. 찬성은 쉰여섯 퍼센트였습니다. 대한민국은 의원내각제 나라가 되었습니다.\n\n'
  '개표가 끝난 밤, 국회 본청 앞 계단에는 여섯 개의 당 깃발이 나란히 섰습니다. 정의당, 진보당, 기본소득당, 노동당, 그리고 범진보 명부에 이름을 올렸던 작은 당 둘이었습니다. 지난 70년 동안 이 계단에 진보 정당의 깃발이 이렇게 많이 선 날은 없었습니다. 용혜인 대표는 깃발 끝을 쥔 채 한참 내려놓지 않았습니다. 강성희 의원은 울산에서 올라온 조합원들과 사진을 찍었습니다.\n\n'
  '새 헌법에 따라 국회가 첫 국무총리를 뽑았습니다. 장혜영이 과반 표를 얻었습니다. 국민의당은 연합을 떠난 뒤 야당 자리에 앉았고, 민주당은 의석 절반을 내주고 처음으로 원내 둘째 당이 되었습니다. 민주당 원내대표는 축하 인사 끝에 이번 정부가 얼마나 버티는지 보겠다고 덧붙였습니다.\n\n'
  '심상정 대통령은 남은 임기 동안 나라를 대표하는 자리에만 앉았습니다. 국무회의 주재석은 총리의 몫이 되었습니다. 퇴임하는 날 그는 청와대 집무실 책상에 시지프스 그림엽서 한 장을 두고 나왔습니다. 엽서 뒷면에는 한 줄이 적혀 있었습니다. 바위는 다시 굴러떨어질 수 있다. 그래도 이번에는 여럿이 밀었다.\n\n'
  '진보 연정은 처음부터 좁은 다수였습니다. 노동 법안마다 여섯 당이 따로 회의를 열었고, 기본소득 재원을 두고 두 번 무너질 뻔했습니다. 그래도 한국 정치에서 거대 양당 가운데 어느 쪽도 정부를 쥐지 못한 첫 4년이 그렇게 시작되었습니다.'),
 7651: ('세 당의 서명', 'GFX_TFRKPHN_ph_7030', 0.08, '양당의 시대가 끝났습니다.',
  '2028년 9월 국민투표에서 개헌안이 통과되었습니다. 찬성은 쉰아홉 퍼센트였습니다. 대한민국은 의원내각제 나라가 되었습니다.\n\n'
  '국민투표 이틀 전, 국회 사랑재에서 세 당 대표가 연정 합의문에 서명했습니다. 정의당, 민주당, 국민의당이었습니다. 합의문은 열두 쪽이었습니다. 선거제도, 노동, 과학기술, 재정 규칙이 한 장씩 들어갔습니다. 세 당 정책위의장은 한 달 동안 매일 밤 같은 방에서 그 열두 쪽을 고쳤습니다. 마지막 날 국민의당 쪽 위원이 과학기술 장 끝에 한 줄을 더 적었고, 정의당 쪽 위원은 노동 장 끝에 한 줄을 더 적었습니다.\n\n'
  '새 헌법에 따라 국회가 첫 국무총리를 뽑았습니다. 장혜영이었습니다. 부총리 자리 둘은 민주당과 국민의당 몫이 되었습니다. 정의당은 단독 명부로 치른 총선에서 창당 이래 가장 많은 의석을 얻었고, 그 의석으로 연정의 맨 앞자리에 앉았습니다.\n\n'
  '심상정 대통령은 남은 임기 동안 나라를 대표하는 자리에만 앉았습니다. 퇴임하는 날 그는 집무실 책상에 시지프스 그림엽서 한 장을 두고 나왔습니다. 엽서 뒷면에는 이렇게 적혀 있었습니다. 혼자서는 꼭대기에 닿지 못했다. 그래서 다행이다.\n\n'
  '세 당 연정은 넓었지만 느렸습니다. 법안 하나가 세 당 의원총회를 모두 거쳐야 했습니다. 그러나 그 느림이 새 국회의 습관이 되었습니다. 다수는 선거 날 정해지지 않고 법안마다 다시 만들어졌습니다. 정의당이 처음 국회에 들어온 날 꿈꾸던 정치가 그런 모습이었습니다.'),
 7652: ('흩어진 명부', 'GFX_TFRKPHN_sk_7253', -0.05, '깃발을 하나씩 접었습니다.',
  '2028년 총선이 끝나고 두 달이 지났습니다. 개헌안은 국회 본회의에 오르지 못했습니다. 발의에 필요한 표가 모이지 않았기 때문입니다.\n\n'
  '범진보 명부는 진보 정당 역사에서 가장 많은 표를 모았습니다. 그러나 국민의당은 명부가 발표된 날 연합을 떠났고, 민주당은 진보 표를 빼앗겼다며 개혁 법안 협상을 멈췄습니다. 정의당과 함께 명부를 낸 당들의 의석을 다 더해도 과반에는 한참 모자랐습니다.\n\n'
  '여섯 당은 총선 다음 달 공동 원내 모임을 만들었지만 오래가지 못했습니다. 첫 안건부터 갈렸습니다. 기본소득당은 기본소득을, 진보당은 노동 법안을 맨 앞에 두자고 했습니다. 정의당 의원총회는 세 번 열렸고 세 번 모두 결론 없이 끝났습니다. 가을이 오기 전에 공동 모임의 간판이 내려갔습니다. 각 당은 자기 깃발을 다시 따로 들었습니다.\n\n'
  '민주당이 원내 1당으로 국회를 이끌었습니다. 개혁 법안 몇 개는 민주당 안으로 바뀌어 통과되었습니다. 이름도 조문도 처음과 달랐습니다.\n\n'
  '심상정 대통령은 남은 임기를 거부권 없이 보냈습니다. 이듬해 대선에서는 민주당 정청래 후보가 이겼습니다. 퇴임하는 날 심상정은 집무실 책상의 시지프스 그림엽서를 챙겨 나왔습니다. 바위는 비탈 중간에 멈춰 있었습니다. 굴러떨어지지는 않았습니다. 다음에 밀 사람들이 어느 깃발 아래 모일지는 아무도 정하지 못했습니다.'),
 7653: ('다음 국회', 'GFX_TFRKPHN_ph_7105', -0.03, '다음 국회를 기다립니다.',
  '2028년 총선이 끝나고 두 달이 지났습니다. 개헌안은 국회 본회의에 오르지 못했습니다. 민주당 원내대표는 축하 전화에서 했던 말을 지켰습니다. 개헌은 다음 국회에서 다시 이야기하자는 말이었습니다.\n\n'
  '정의당은 단독 명부로 창당 이래 손꼽히는 의석을 얻었습니다. 국민의당과의 연합도 깨지지 않았습니다. 그러나 세 당을 다 더해도 과반에는 조금 모자랐습니다. 그 조금이 4년이었습니다.\n\n'
  '정의당은 그 4년 동안 다른 당이 되어 갔습니다. 상임위원장 자리 둘을 맡았고, 예산 협상에서 지역구 사업을 챙기는 의원이 늘었습니다. 당 대변인은 이제 거리 집회보다 국회 정론관에 더 자주 섰습니다. 당원 게시판에는 우리도 기성 정당이 되었다는 글과, 그래서 법이 바뀌고 있다는 글이 번갈아 올라왔습니다. 두 글 모두 틀리지 않았습니다.\n\n'
  '심상정 대통령은 남은 임기 동안 개혁 법안 몇 개를 민주당과 함께 통과시켰습니다. 선거제도는 절반만 바뀌었습니다. 다음 총선은 지난번보다 조금 덜 거대 양당의 선거가 될 것이었습니다.\n\n'
  '이듬해 대선에서는 민주당 정청래 후보가 이겼습니다. 퇴임하는 날 심상정은 집무실 책상에 시지프스 그림엽서를 두고 나왔습니다. 엽서 뒷면에는 아무것도 적지 않았습니다. 다음 사람이 적을 자리였습니다.'),
}
 
# 결말 뒤 지도자 (2026-12-18 사용자 "그래"): 성공 둘은 장혜영 총리(본편 인물 KOR_jang_hye_young_char), 실패 둘은 정청래 대통령 (안철수 원점과 같은 방식).
JHY = ('\t\tif = { limit = { has_idea = TFRKPHN_sim_jang_hye_young_HM } remove_ideas = TFRKPHN_sim_jang_hye_young_HM }\n'
       '\t\tset_politics = { ruling_party = social_democrat elections_allowed = yes }\n'
       '\t\tif = { limit = { NOT = { has_character = KOR_jang_hye_young_char } } recruit_character = KOR_jang_hye_young_char }\n'
       '\t\tKOR_jang_hye_young_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_sim_jhy_pm_desc traits = { } ideology = dreaming_realism } promote_leader = yes } }\n')
JCR = ('\t\tTFRKPHN_clear_all_ministers = yes\n'
       '\t\tset_politics = { ruling_party = social_liberal elections_allowed = yes election_frequency = 60 }\n'
       '\t\tif = { limit = { NOT = { has_character = KOR_jeong_chung_rae_char } } recruit_character = KOR_jeong_chung_rae_char }\n'
       '\t\tKOR_jeong_chung_rae_char = { add_country_leader_role = { country_leader = { desc = KOR_jeong_chung_rae_char_desc traits = { } ideology = korean_social_liberal } promote_leader = yes } }\n')
EXTRA = {7650: JHY, 7651: JHY, 7652: JCR, 7653: JCR}
JHY_DESC = '장혜영은 대한민국 첫 의원내각제 정부의 국무총리입니다. 다큐멘터리 감독으로 일하다 심상정의 영입으로 정의당에 들어왔고, 심상정 정부에서 정부수반을 맡았습니다. 2028년 9월 개헌 국민투표가 끝난 뒤 국회가 그를 첫 총리로 뽑았습니다. 이제 대통령은 의전을 맡고, 나라 살림은 국회의 과반이 고른 총리가 꾸립니다.'

def build():
    wr('common/scripted_effects/TFRKPHN_sim_end_scripted_effects.txt', EFF)
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/sim_end/build.py 가 만든다. Claude가 쓴 결말 글 (합니다체).']
    for eid, (t, pic, st, opt, d) in EV.items():
        ev += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
               f'\toption = {{\n\t\tname = tfrkphn.{eid}.a\n\t\tadd_stability = {st}\n\t\tset_country_flag = TFRKPHN_sim_end_{eid}\n\t\tset_global_flag = TFRKPHN_sim_ended\n' + EXTRA.get(eid, '') + '\t}\n}\n')
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"', f' tfrkphn.{eid}.a:0 "{esc(opt)}"']
        assert len(d) >= 450, (eid, len(d))
    L += [f' TFRKPHN_sim_jhy_pm_desc:0 "{esc(JHY_DESC)}"']
    wr('events/TFRKPHN_sim_end_events.txt', ev)
    wr('localisation/korean/TFRKPHN_sim_end_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    # 7643 두 선택지의 TFRKPHN_sim_end_go 호출은 2026-12-09 events/TFRKPHN_sim_le26_events.txt 와 tools/sim_le26/build.py 에 직접 넣었다.

if __name__ == '__main__':
    build(); print('ok')
