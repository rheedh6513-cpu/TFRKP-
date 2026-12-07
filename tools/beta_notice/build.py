# 베타 안내 (10시 48분 선택지 「좆까」와 그 툴팁 추가, 사용자 글):
# 베타 안내: 대선에서 이낙연을 골라 들어가면 한 번 뜬다 (사용자 2026-12-07 10시 47분, 글은 사용자 것 [사람이 씀], 띄어쓰기와 맞춤법만 다듬음).
# 사람 플레이어에게만. 이낙연 대통령 깃발(TFRKP_HN_nak_president, tfrkphn.11)이 선 다음 날. 사건 7544. 다시 돌려도 된다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def W(p, s, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='\n').write(s)
HDR = '# [안내] 베타 안내 (이낙연 루트). tools/beta_notice/build.py 가 만든다.\n'
W('common/on_actions/TFRKPHN_beta_notice_on_actions.txt', HDR +
  'on_actions = {\n\ton_daily_KOR = {\n\t\teffect = {\n'
  '\t\t\tif = { limit = { is_ai = no has_country_flag = TFRKP_HN_nak_president NOT = { has_country_flag = TFRKPHN_beta_nak_seen } }\n'
  '\t\t\t\tset_country_flag = TFRKPHN_beta_nak_seen\n\t\t\t\tcountry_event = { id = tfrkphn.7544 days = 1 }\n\t\t\t}\n'
  '\t\t}\n\t}\n}\n')
W('events/TFRKPHN_beta_notice_events.txt', HDR + 'add_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7544\n\ttitle = tfrkphn.7544.t\n\tdesc = tfrkphn.7544.d\n'
  '\tpicture = GFX_TFRKPHN_hong_certain\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = { name = tfrkphn.7544.a }\n\toption = { name = tfrkphn.7544.b custom_effect_tooltip = tfrkphn.7544.b_tt }\n}\n')
W('localisation/korean/TFRKPHN_beta_notice_l_korean.yml', 'l_korean:\n'
  ' tfrkphn.7544.t:0 "아직 공사 중"\n'
  ' tfrkphn.7544.d:0 "이봐 친구, 여기는 아직 완성 안 됐어. 홍카콜라 개입부터 먼저 하고 있으라고."\n'
  ' tfrkphn.7544.a:0 "알겠어."\n'
  ' tfrkphn.7544.b:0 "좆까."\n'
  ' tfrkphn.7544.b_tt:0 "난 경고함. 여긴 아직 제대로 개발 안 됨."\n', 'utf-8-sig')
print('ok')
