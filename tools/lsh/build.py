# 본편 이상훈(민중민주당 지도자, KOR_lee_sang_hoon_char) 설명 (사용자 2026-12-05 20시 9분~10분 "이상훈 설명도 쓰자", "본편에").
# 본편 인물 정의에는 설명(desc)이 없다. 같은 인물을 다시 정의하지 않고, 게임 시작 때 지도자 역할을 설명이 붙은 같은 역할로 바꿔 끼운다.
# 확인한 것만 쓴다: 민중민주당 대표, 2016년 11월 5일 창당, 당의 노선(민중민주주의, 반제국주의, 즉각 평화협정, 외국군 완전 철수), 국회 의석 없음.
# 출생, 학력, 이전 경력은 확인하지 못해 쓰지 않았다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
open(R + 'common/on_actions/TFRKPHN_lsh_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 본편 이상훈 지도자 역할에 설명을 붙인다. tools/lsh/build.py 가 만든다.\n'
    'on_actions = {\n\ton_startup = {\n\t\teffect = {\n'
    '\t\t\tif = { limit = { country_exists = KOR KOR = { has_character = KOR_lee_sang_hoon_char } }\n'
    '\t\t\t\tKOR = {\n'
    '\t\t\t\t\tremove_country_leader_role = { character = KOR_lee_sang_hoon_char ideology = jucheism }\n'
    '\t\t\t\t\tadd_country_leader_role = { character = KOR_lee_sang_hoon_char country_leader = { desc = KOR_lee_sang_hoon_char_desc ideology = jucheism } promote_leader = no }\n'
    '\t\t\t\t}\n\t\t\t}\n\t\t}\n\t}\n}\n')
D = ('민중민주당 대표\\n\\n'
     '이상훈은 2016년 11월 5일 창당한 민중민주당을 이끌고 있습니다. 민중민주당은 생산수단을 민중이 소유하는 민중민주주의와 반제국주의를 내걸고, '
     '북과 즉각 평화협정을 맺고 이 땅의 외국군을 모두 내보내야 한다고 주장합니다.\\n\\n'
     '당은 국회에 한 석도 갖지 못했습니다. 거리의 집회와 성명이 이 당이 가진 전부였습니다. 적어도 지금까지는.')
open(R + 'localisation/korean/TFRKPHN_lsh_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
    'l_korean:\n # [안내] 본편 이상훈 설명. tools/lsh/build.py 가 만든다.\n KOR_lee_sang_hoon_char_desc:0 "' + D + '"\n')
print('ok')
