# -*- coding: utf-8 -*-
# [안내] 조원진 「국민보수주의」 고유 이념 (사용자 2026-12-13 23시 22분). 한 번 돌린다. tools/ideo2/build.py 와 같은 방식.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
K = 'korean_national_conservatism'
def rw(p, f):
    b = open(R+p, 'rb').read(); bom = b.startswith(b'\xef\xbb\xbf'); crlf = b'\r\n' in b
    s = b.decode('utf-8-sig').replace('\r\n', '\n'); t = f(s)
    if crlf: t = t.replace('\n', '\r\n')
    open(R+p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + t.encode('utf-8'))
def ide(s):
    a = '\t\t\tkorean_ilminism = {'
    assert s.count(a) == 1 and K not in s
    return s.replace(a, '\t\t\t%s = {	# TFRKP Hong Nak: 조원진 (2026-12-13)\n\t\t\t\tcan_be_randomly_selected = no\n\t\t\t\tcolor = { 123 128 162 }\n\t\t\t}\n' % K + a)
rw('common/ideologies/TFR_ideologies.txt', ide)
def sl(s):
    a = '\ttext = {\n\t\ttrigger = {\n\t\t\thas_country_leader_ideology = korean_ilminism\n'
    assert s.count(a) == 1
    return s.replace(a, '\ttext = {\n\t\ttrigger = {\n\t\t\thas_country_leader_ideology = %s\n\t\t}\n\t\tlocalization_key = %s\n\t}\n' % (K, K) + a)
rw('common/scripted_localisation/TFR_subideology_scripted_loc.txt', sl)
def gfx(s):
    s = s.replace('「일민주의」(김진태)', '「국민보수주의」(조원진) 「일민주의」(김진태)')
    i = s.rstrip().rfind('}')
    return s[:i] + '\tspriteType = {\n\t\tname = "GFX_ideology_%s"\n\t\ttexturefile = "gfx/interface/ideologies/korean_conservatism.png"\n\t}\n}\n' % K
rw('interface/TFRKPHN_ideology.gfx', gfx)
D = ('§Y국민보수주의§!는 나라의 정체성과 주권, 가족과 전통 같은 공동체의 가치를 무엇보다 앞세우는 보수주의입니다. 시장의 자유보다 나라의 결속을, 세계화보다 국경과 국익을 먼저 따집니다. '
     '2010년대 들어 유럽과 미국의 우파에서 이 이름이 다시 크게 쓰였습니다.\\n\\n'
     '조원진 정부는 광장에서 이 이름을 집어 들었습니다. 태극기를 든 사람들은 무엇보다 나라를 지키자고 외쳤고, 정부는 반공과 질서, 그리고 다시 이기는 나라라는 약속으로 그 목소리를 붙들었습니다. '
     '정부는 한 사람의 지도자나 시장보다 나라라는 공동체에 기대며, 그 공동체를 지키는 일이라면 거리의 질서와 언론의 입도 단단히 묶을 수 있다고 봅니다.')
def lo(s):
    s = s.replace('일민주의(김진태)', '국민보수주의(조원진), 일민주의(김진태)')
    return s.rstrip('\n') + '\n %s:0 "국민보수주의"\n %s_desc:0 "%s"\n' % (K, K, D)
rw('localisation/korean/TFRKPHN_ideology_l_korean.yml', lo)
def se(s):
    a = '\t\tKOR_cho_won_jin_char = { promote_character = ultra_conservatism }\n'
    assert s.count(a) == 1
    return s.replace(a, '\t\tKOR_cho_won_jin_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_cho_desc ideology = %s expire = "2065.1.1" } promote_leader = yes } }	# 고유 이념 (tools/ideo2/cho.py)\n' % K)
rw('common/scripted_effects/TFRKPHN_scripted_effects.txt', se)
def imp(s):
    a = 'add_country_leader_role = { country_leader = { desc = TFRKPHN_cho_desc ideology = ultra_conservatism expire = "2065.1.1" } promote_leader = yes }'
    assert s.count(a) == 1
    return s.replace(a, a.replace('ultra_conservatism', K))
rw('events/TFRKPHN_impeach_events.txt', imp)
def rg(s):
    a = 'KOR_cho_won_jin_char = { promote_character = ultra_conservatism }'
    assert s.count(a) == 1
    return s.replace(a, 'KOR_cho_won_jin_char = { promote_character = %s }' % K)
rw('common/on_actions/TFRKPHN_regime_guard_on_actions.txt', rg)
def oa(s):
    a = '\t\t\tif = { limit = { has_country_flag = TFRKPHN_kjt_pres'
    assert s.count(a) == 1
    add = ('\t\t\tif = { limit = { has_country_flag = TFRKPHN_e21_cho NOT = { has_country_flag = TFRKPHN_cho_removed } NOT = { has_country_flag = TFRKPHN_ideo2_cho }\n'
           '\t\t\t\t\thas_country_leader = { character = KOR_cho_won_jin_char ruling_only = yes } NOT = { has_country_leader_ideology = %s } }\n'
           '\t\t\t\tset_country_flag = TFRKPHN_ideo2_cho\n'
           '\t\t\t\tKOR_cho_won_jin_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_cho_desc ideology = %s expire = "2065.1.1" } promote_leader = yes } }\n'
           '\t\t\t}\n') % (K, K)
    s = s.replace('# [안내] 예전 저장 파일: 이미 대통령인 김진태·김문수를', '# [안내] 예전 저장 파일: 이미 대통령인 조원진·김진태·김문수를')
    return s.replace(a, add + a)
rw('common/on_actions/TFRKPHN_ideo2_on_actions.txt', oa)
print('ok')
