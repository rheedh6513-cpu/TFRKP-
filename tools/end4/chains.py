# -*- coding: utf-8 -*-
# [안내] 「식물 대통령」과 「야인」에 전용 중점 줄기 (사용자 2026-12-09 20시 "1번").
#  전에는 두 엔딩이 「겨울」, 「네 번째 압승」 줄기 첫 칸에서 나오고 뒤 여섯 칸이 원래 이야기대로 이어져 어긋났다.
#  이제 갈림길에서 미리 길을 정한다.
#    「백사십 퍼센트」(7180)에서 버팀을 고를 때 실제 민심이 35 아래면 (광장 덕에만 버틸 때. 2026-12-09 20시 33분 40에서 낮춤) TFRKPHN_kjt_puppet_path
#    대통령제 국민투표(7291)에서 버팀이고 광장 열기가 60 이상이면 TFRKPHN_kmu_yain_path
#  그 길에서는 원래 줄기(eh, kh)가 숨고 세 칸짜리 전용 줄기가 열린다.
#    김진태: pp0 「열흘의 값」(7690) -> pp1 「법제처의 쪽지」(7691) -> pp2 「식물 대통령」(7678, 7일 뒤 7685 「장막 뒤」)
#    김문수: ky0 「공천 심사위원회」(7692) -> ky1 「대통령 없는 국무회의」(7693) -> ky2 「야인」(7680)
#  build.py 가 이 파일의 EV2, FOC2, NEW_TXT 를 가져다 쓴다.

GAW = 'OR = { has_global_flag = PRC_japanese_gaw_victory_global has_country_flag = TFRKPHN_gaw_end_test }'

EV2 = {
 7690: ('열흘의 값', 'GFX_TFRKPHN_chop_7172', '둘째 봉투에 서명한다.', 'add_political_power = -50 add_stability = 0.03', [], '',
  '인터넷이 다시 열린 날 밤, 여당 대표가 원내대표와 사무총장을 데리고 관저를 찾았다. 세 사람은 차를 마다하고 서류 봉투 두 개를 탁자에 올렸다. 첫 봉투에는 그 열흘 동안 탈당계를 쓰려다 마음을 바꾼 의원 마흔한 명의 이름이 있었다. 한 사람씩 전화로, 지역구 사무실로, 새벽 해장국집으로 찾아가 붙잡아 둔 기록이었다.\n\n'
  '둘째 봉투에는 요구가 적혀 있었다. 비서실장과 정무수석은 당에서 보낸다. 법무부와 행정안전부 장관은 당이 추천한다. 매주 월요일 당정 협의를 당사에서 연다. 협의에서 정한 것은 국무회의에 그대로 올린다.\n\n'
  '김진태는 두 봉투를 오래 번갈아 보았다. 검사 시절 그는 조건을 내미는 사람을 여럿 마주했다. 그때는 늘 그가 책상 이쪽에 앉아 있었다. 원내대표가 조용히 말했다. 대통령님, 그 열흘 동안 저희가 아니었으면 지금 이 방에 계시지 못했을 겁니다.\n\n'
  '새벽 두 시, 대통령은 둘째 봉투의 서류 끝에 서명했다. 대표는 서류를 봉투에 다시 넣고 일어서기 전에 휴대전화를 확인했다. 화면에는 문자 한 통이 와 있었다. 대표는 답장하지 않고 고개만 한 번 끄덕였다.'),
 7691: ('법제처의 쪽지', 'GFX_TFRKPHN_chop_7175', '공포안에 서명한다.', 'add_political_power = 25 add_stability = -0.02', [], '',
  '봄 국회에서 여당은 대기업 세무조사를 삼 년 동안 미루는 특례법을 통과시켰다. 전쟁 뒤 공장을 되살리려면 기업의 숨통을 틔워야 한다는 이유였다. 취임식에서 법 앞에서는 재벌도 장관도 대통령도 같다고 말했던 김진태는 그날 밤 거부권 행사 요구서 초안을 직접 썼다. 손으로 쓴 초안은 다섯 장이었다.\n\n'
  '초안은 이튿날 아침 법제처로 내려갔다가 점심이 되기 전에 돌아왔다. 문장은 한 글자도 고쳐지지 않았다. 대신 첫 장 위에 노란 쪽지가 한 장 붙어 있었다. 당정 협의 필요. 쪽지의 글씨는 법제처장의 것도, 비서실장의 것도 아니었다.\n\n'
  '월요일 당정 협의에서 여당 대표는 초안 이야기를 꺼내지 않았다. 회의는 늘 그랬듯 십오 분 멈췄다가 다시 시작됐고, 대표는 특례법 공포 날짜만 확인했다. 김진태는 그 자리에서 아무 말도 하지 않았다.\n\n'
  '공포안은 그 주 목요일 국무회의에 올라왔다. 대통령은 서명란에 이름을 적었다. 다섯 장짜리 초안은 그날 밤 관저 서재의 파쇄기로 들어갔다. 파쇄기 옆 휴지통에는 노란 쪽지만 구겨진 채 남았다.'),
 7692: ('공천 심사위원회', 'GFX_TFRKPHN_hp_7692', '공천은 당의 일이다.', 'add_stability = -0.02 add_war_support = 0.02', [], '',
  '네 번째 총선을 반년 앞두고 여당 전당대회가 열렸다. 대통령이 미는 후보는 노동 운동 시절부터 함께해 온 전직 장관이었다. 맞선 쪽은 광장 단체 출신 의원들이 내세운 후보였다. 그들은 몇 해 동안 대통령이 너무 무르다고 말해 왔다. 노조와 마주 앉고, 야당 대표를 청와대로 부르고, 해임 명단을 한 번 줄여 돌려보낸 일을 두고 하는 말이었다.\n\n'
  '대의원 투표에서 광장 쪽 후보가 열두 표 차로 이겼다. 새 대표는 당선 연설에서 대통령의 이름을 한 번만 불렀다. 연설이 끝나자 대의원석 뒤쪽에서 조원진 전 대통령의 이름을 연호하는 소리가 길게 이어졌다.\n\n'
  '새 대표가 가장 먼저 꾸린 것은 공천 심사위원회였다. 위원 아홉 명 가운데 대통령이 추천한 사람은 한 명이었다. 심사 기준 첫 줄에는 체제 수호 의지라는 말이 들어갔다. 김문수가 추천한 노동 운동가 출신 현역 의원들은 첫 심사에서 절반이 떨어졌다.\n\n'
  '대통령은 위원회에 전화를 걸지 않았다. 비서실장이 묻자 그는 공천은 당의 일이라고만 했다. 그날 저녁 그는 오랜만에 구로의 옛 동료에게 전화를 걸어 밥을 먹자고 했다.'),
 7693: ('대통령 없는 국무회의', 'GFX_TFRKPHN_ph_7286', '보류를 거둔다.', 'add_political_power = -25', [], '',
  '총선에서 여당은 다시 3분의 2를 얻었다. 새 의원 열에 여섯이 광장에서 연설하던 사람들이었다. 새 국회가 열린 첫 주에 여당은 총리 교체를 요구했다. 새 기본법은 국회 다수당이 추천한 총리를 대통령이 거부하기 어렵게 짜여 있었다. 김문수는 당이 보낸 이름에 서명했다.\n\n'
  '새 총리는 취임 이튿날부터 정부서울청사에서 국무회의를 열었다. 대통령이 주재하는 국무회의는 한 달에 한 번으로 줄었고, 나머지 주에는 총리가 같은 자리에서 같은 안건을 처리했다. 결정은 그날 저녁 뉴스로 청와대에 전해졌다.\n\n'
  '김문수는 한 번 버텼다. 최저임금을 묶는 시행령이 올라오자 대통령 주재 회의에서 안건을 보류시켰다. 이튿날 여당은 대통령의 노동 정책을 다시 들여다보는 당내 위원회를 만들었고, 광장 단체들은 청와대 앞에서 대통령이 노조에 끌려다닌다고 외쳤다. 열흘 뒤 시행령은 총리 주재 회의에서 통과됐다.\n\n'
  '그 주 금요일 대통령 일정표에는 공식 일정이 하나도 없었다. 부속실은 기자들에게 대통령이 경기도에 다녀오신다고만 알렸다.'),
}

NEW_TXT = {
 7678: '정권이 버틴 지 한 해가 지났다. 정부가 발표하는 지지율은 여전히 칠십 퍼센트를 넘었고, 시장에서 국밥을 먹는 대통령의 사진도 저녁 뉴스에 계속 나왔다. 다만 사진 속 대통령 옆자리에는 언제나 여당 대표가 앉아 있었다.\n\n'
  '국무회의는 여전히 아침 일곱 시에 열렸다. 장관들은 여전히 한 장짜리 보고서를 올렸다. 그 한 장의 결론은 월요일 당사에서 이미 정해져 있었고, 대통령은 날짜와 담당자를 묻는 대신 서명란에 이름을 적었다. 그해 그가 바꾼 차관은 한 명도 없었다. 그가 거부권을 행사한 법안도 하나도 없었다.\n\n'
  '사람들은 그를 식물 대통령이라고 불렀다. 그 말을 처음 꺼낸 쪽이 야당인지 여당인지는 아무도 기억하지 못했다. 대통령실 대변인은 그 말에 대해 한 번도 논평을 내지 않았다.\n\n'
  '그해 겨울, 당정 협의 회의록을 끝까지 읽은 기자 몇이 이상한 점을 하나 찾아냈다. 여당 대표가 결론을 말하기 전에는 늘 회의가 십오 분씩 멈췄다. 그 십오 분 동안 대표가 누구와 통화했는지는 회의록 어디에도 적혀 있지 않았다.',
 7680: '그 겨울 김문수는 청와대보다 구로에 더 자주 갔다. 대통령 후보로 추대되던 날 밤 떡국을 먹었던 그 공장 식당이었다. 낡은 점퍼를 입고 수행원 둘만 데리고 가서 야간조 노동자들과 밥을 먹었다. 처음 몇 번은 기자들이 따라왔지만, 대통령이 정책 이야기를 하지 않는다는 것을 알고는 더 이상 오지 않았다.\n\n'
  '식당에서 그는 옛날 임금 이야기를 했다. 스무 살 무렵 학력을 숨기고 들어간 공장에서 받던 일당, 노조를 만들다 해고되던 날의 날씨. 젊은 노동자 하나가 요즘 시행령 이야기를 꺼내자 그는 숟가락을 내려놓고 한참 있다가 말했다. 그건 이제 내가 정하는 게 아니야.\n\n'
  '청와대 집무실의 의자는 그대로 있었고 대통령 임기도 아직 두 해가 남아 있었다. 국무회의는 총리가 열었고, 당은 대표가 이끌었고, 광장은 조원진 전 대통령의 이름을 불렀다. 신문들은 그를 청와대의 야인이라고 불렀다.\n\n'
  '공단 사람들은 그를 대통령이라기보다 오래전 공장에서 노조를 만들던 사람으로 대했다. 그가 다녀간 날이면 식당 아주머니는 떡국 한 그릇을 더 끓여 두었다. 그 그릇은 늘 그가 앉던 자리 앞에 놓였다.',
}

# id, 이름, 설명, x, y, 아이콘, 선행, 사건, 길 깃발(첫 칸만)
FOC2 = [
 ('pp0', '열흘의 값', '정권을 지켜 준 여당 지도부가 값을 청구합니다. 비서실장, 장관 자리, 월요일 당정 협의.', 8, 22, 'GFX_goal_generic_political_pressure', 'TFRKPHN_cho_27', 7690, 'TFRKPHN_kjt_puppet_path'),
 ('pp1', '법제처의 쪽지', '대통령이 쓴 거부권 초안에 누군가 노란 쪽지를 붙여 돌려보냅니다.', 8, 23, 'GFX_goal_generic_scales', 'TFRKPHN_cho_pp0', 7691, None),
 ('pp2', '식물 대통령', '정권은 버티지만 대통령은 서명만 합니다. 그리고 회의는 늘 십오 분씩 멈춥니다.', 8, 24, 'GFX_goal_generic_national_unity', 'TFRKPHN_cho_pp1', 7678, None),
 ('ky0', '공천 심사위원회', '광장 쪽 강경파가 전당대회에서 이기고 공천을 쥡니다.', 21, 22, 'GFX_goal_generic_political_pressure', 'TFRKPHN_cho_k27', 7692, 'TFRKPHN_kmu_yain_path'),
 ('ky1', '대통령 없는 국무회의', '강경파 총리가 대통령 없이 국무회의를 엽니다.', 21, 23, 'GFX_goal_generic_scales', 'TFRKPHN_cho_ky0', 7693, None),
 ('ky2', '야인', '대통령 자리는 남았지만 김문수는 구로의 공장 식당으로 갑니다.', 21, 24, 'GFX_goal_generic_national_unity', 'TFRKPHN_cho_ky1', 7680, None),
]

def focus_text():
    out = ''
    for k, n, ds, x, y, ic, pre, eid, flag in FOC2:
        head = ''
        if flag:
            head = (f'\t\tselect_effect = {{ scoped_play_song = "one_minute_of_silence" scoped_play_song = "TFRKP_TFRKPHN_KJT_END" }}\n' if k == 'pp0' else '')
            head += f'\t\tallow_branch = {{ has_country_flag = {flag} {GAW} }}\n\t\tavailable = {{ has_country_flag = {flag} {GAW} }}\n'
        out += (f'\tfocus = {{\t# end4 chains\n\t\tid = TFRKPHN_cho_{k}\n\t\ticon = {ic}\n\t\tx = {x}\n\t\ty = {y}\n{head}\t\tcost = 2\n'
                f'\t\tprerequisite = {{ focus = {pre} }}\n\t\tai_will_do = {{ factor = 1 }}\n\t\tcompletion_reward = {{\n\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.{eid} hours = 6 }} }}\n\t\t}}\n\t}}\n')
    return out

def patch(rd, wr):
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    if 'TFRKPHN_cho_pp0' not in s:
        for fid, flag in (('eh0', 'TFRKPHN_kjt_puppet_path'), ('kh0', 'TFRKPHN_kmu_yain_path')):
            i = s.index(f'\t\tid = TFRKPHN_cho_{fid}\n'); j = s.index('allow_branch = {', i)
            s = s[:j] + f'allow_branch = {{ NOT = {{ has_country_flag = {flag} }} ' + s[j + len('allow_branch = { '):]
            j = s.index('available = {', i)
            s = s[:j] + f'available = {{ NOT = {{ has_country_flag = {flag} }} ' + s[j + len('available = { '):]
        k = s.rindex('}'); s = s[:k] + focus_text() + s[k:]
        wr(p, s)
    p = 'events/TFRKPHN_cho3_events.txt'; s = rd(p)
    a = '\t\tset_country_flag = TFRKPHN_kjt_hold_path\n'
    if 'TFRKPHN_kjt_puppet_path' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + '\t\tif = { limit = { has_variable = TFRKPHN_kp_real check_variable = { TFRKPHN_kp_real < 35 } } set_country_flag = TFRKPHN_kjt_puppet_path }\t# end4 식물 대통령 길\n')
        wr(p, s)
    p = 'events/TFRKPHN_kmu_events.txt'; s = rd(p)
    a = '\t\t\telse = { set_country_flag = TFRKPHN_kmu_fall_path }\n'
    if 'TFRKPHN_kmu_yain_path' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + '\t\t\tif = { limit = { has_country_flag = TFRKPHN_kmu_hold_path NOT = { has_country_flag = TFRKPHN_kmu_ml_path } has_variable = TFRKPHN_cr check_variable = { TFRKPHN_cr > 59.5 } } set_country_flag = TFRKPHN_kmu_yain_path }\t# end4 야인 길\n')
        wr(p, s)
