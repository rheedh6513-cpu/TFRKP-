# 베타 안내 (10시 49분 알겠어 = 홍준표 당선으로 바꿔 홍 루트, 10시 48분 선택지 「좆까」와 그 툴팁 추가, 사용자 글):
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
# 알겠어: 대선 결과를 홍준표 당선으로 바꾼다. korea.52 의 홍준표 갈래(events/TFR_events_KOR.txt)와 같은 일을 하고, 이낙연 쪽 표시를 걷는다.
W('common/scripted_effects/TFRKPHN_beta_notice_scripted_effects.txt', HDR +
  'TFRKPHN_beta_to_hong = {\n'
  '\tif = { limit = { has_character = KOR_lee_nak_yon_char } KOR_lee_nak_yon_char = { remove_country_leader_role = { ideology = korean_social_liberal } } }\n'
  '\tif = { limit = { has_idea = TFRKPHN_jeong_chung_rae_HM } remove_ideas = TFRKPHN_jeong_chung_rae_HM }\n'
  '\tclr_country_flag = KOR_lee_path\n\tclr_country_flag = TFRKP_HN_nak_president\n\tset_country_flag = TFRKPHN_nak_pm_set\n'
  '\tclr_country_flag = TFRKP_HN_PPP_yoon\n\tset_country_flag = TFRKP_HN_PPP_hong\n'
  '\tif = { limit = { NOT = { has_character = KOR_hong_joon_pyo_char } } recruit_character = KOR_hong_joon_pyo_char }\n'
  '\tKOR_hong_joon_pyo_char = { promote_character = korean_neoconservatism }\n'
  '\tset_politics = { ruling_party = conservative last_election = "2022.5.9" election_frequency = 60 elections_allowed = yes }\n'
  '\tset_country_flag = KOR_yoon_path\n\tset_rule = { can_send_volunteers = yes }\n'
  '\tif = { limit = { has_idea = KOR_candlelight_idea } remove_ideas = KOR_candlelight_idea }\n'
  '\tif = { limit = { has_character = KOR_lee_jae_myung_char } KOR_lee_jae_myung_char = { promote_character = legislative_pragmatism } }\n'
  '\tset_temp_variable = { ruling_party_wing_var_temp = token:market_liberal }\n\tadd_ruling_party_wing = yes\n'
  '\tTFRKPHN_hong_start_effect = yes\n'
  '\tcountry_event = { id = korea.292 hours = 6 }\n'
  '}\n')
W('events/TFRKPHN_beta_notice_events.txt', HDR + 'add_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7544\n\ttitle = tfrkphn.7544.t\n\tdesc = tfrkphn.7544.d\n'
  '\tpicture = GFX_TFRKPHN_hong_certain\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7544.a\n\t\tcustom_effect_tooltip = tfrkphn.7544.a_tt\n\t\thidden_effect = { TFRKPHN_beta_to_hong = yes }\n\t}\n\toption = { name = tfrkphn.7544.b custom_effect_tooltip = tfrkphn.7544.b_tt }\n}\n')
W('localisation/korean/TFRKPHN_beta_notice_l_korean.yml', 'l_korean:\n'
  ' tfrkphn.7544.t:0 "아직 공사 중"\n'
  ' tfrkphn.7544.d:0 "이봐 친구, 여기는 아직 완성 안 됐어. 홍카콜라 개입부터 먼저 하고 있으라고."\n'
  ' tfrkphn.7544.a:0 "알겠어."\n'
  ' tfrkphn.7544.a_tt:0 "대선 결과를 §Y홍준표 당선§!으로 바꿉니다. 홍준표 루트를 처음부터 합니다."\n'
  ' tfrkphn.7544.b:0 "좆까."\n'
  ' tfrkphn.7544.b_tt:0 "난 경고함. 여긴 아직 제대로 개발 안 됨."\n', 'utf-8-sig')
print('ok')
