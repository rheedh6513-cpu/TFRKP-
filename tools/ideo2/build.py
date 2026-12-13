# -*- coding: utf-8 -*-
# [안내] 김진태 「일민주의」, 김문수 「보수적 민주주의」 고유 이념 (사용자 2026-12-13 23시 10분).
#  두 이념 모두 authoritarian_democrat(지금 쓰는 ultra_conservatism 과 같은 무리)에 넣어 정당·선거는 그대로 둔다.
#  한 번 돌린다. 그림은 아직 전용 그림이 없어 Korea Plus 한국식 보수주의 그림을 가리킨다.
import re, glob, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rw(p, f):
    b = open(R+p, 'rb').read(); bom = b.startswith(b'\xef\xbb\xbf'); crlf = b'\r\n' in b
    s = b.decode('utf-8-sig').replace('\r\n', '\n'); t = f(s)
    if crlf: t = t.replace('\n', '\r\n')
    open(R+p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + t.encode('utf-8'))
# 1) 이념 정의
def ide(s):
    a = '\t\t\tultra_conservatism = {\n\t\t\t\tcan_be_randomly_selected = no\n\t\t\t\tcolor = {\n\t\t\t\t\t123\n\t\t\t\t\t128\n\t\t\t\t\t162\n\t\t\t\t}\n\t\t\t}'
    assert s.count(a) == 1 and 'korean_ilminism' not in s
    add = ('\n\t\t\tkorean_ilminism = {	# TFRKP Hong Nak: 김진태 (2026-12-13)\n\t\t\t\tcan_be_randomly_selected = no\n\t\t\t\tcolor = { 123 128 162 }\n\t\t\t}'
           '\n\t\t\tkorean_conservative_democracy = {	# TFRKP Hong Nak: 김문수 (2026-12-13)\n\t\t\t\tcan_be_randomly_selected = no\n\t\t\t\tcolor = { 123 128 162 }\n\t\t\t}')
    return s.replace(a, a + add)
rw('common/ideologies/TFR_ideologies.txt', ide)
# 2) 정치 화면 이념 이름 (subideology scripted loc)
def sl(s):
    a = '\ttext = {\n\t\ttrigger = {\n\t\t\thas_country_leader_ideology = korean_pragmatic_centrism\n\t\t}\n\t\tlocalization_key = korean_pragmatic_centrism\n\t}\n'
    assert s.count(a) == 1
    b = ''.join('\ttext = {\n\t\ttrigger = {\n\t\t\thas_country_leader_ideology = %s\n\t\t}\n\t\tlocalization_key = %s\n\t}\n' % (k, k) for k in ('korean_ilminism', 'korean_conservative_democracy'))
    return s.replace(a, b + a)
rw('common/scripted_localisation/TFR_subideology_scripted_loc.txt', sl)
# 3) 그림
def gfx(s):
    add = ''.join('\tspriteType = {\n\t\tname = "GFX_ideology_%s"\n\t\ttexturefile = "gfx/interface/ideologies/korean_conservatism.png"\n\t}\n' % k for k in ('korean_ilminism', 'korean_conservative_democracy'))
    s = s.replace('「실용적 중도주의」(안철수, 국민의당 세 원 표시) 그림.', '「실용적 중도주의」(안철수, 국민의당 세 원 표시) 「일민주의」(김진태) 「보수적 민주주의」(김문수) 그림.')
    i = s.rstrip().rfind('}'); return s[:i] + add + '}\n'
rw('interface/TFRKPHN_ideology.gfx', gfx)
# 4) 글
IL = ('§Y일민주의§!는 1949년 이승만 대통령이 공산주의에 맞설 나라의 이념으로 내세운 말입니다. 한 핏줄과 한 운명을 가진 백성은 하나여야 하며, 하나 아닌 둘 이상은 있을 수 없다는 것이 그 뜻이었습니다. '
      '철학자 안호상이 이론을 세웠고, 일민주의보급회가 전국에 조직을 두려 했지만 전쟁 통에 흐지부지되었습니다.\\n\\n'
      '수십 년 동안 교과서에만 남아 있던 이 낱말을 김진태 정부가 다시 꺼냈습니다. 광장의 백사십 퍼센트는 나라가 하나라는 증거로 불렸고, 정부를 반대하는 목소리는 갈라진 백성의 목소리로 불렸습니다. '
      '지도자를 가운데 두고 국민이 한 줄로 서는 나라, 그것이 이 정부가 말하는 통합입니다.')
CD = ('§Y보수적 민주주의§!는 튀르키예의 정의개발당이 2000년대 초 자기 이념에 붙인 이름입니다. 나라의 전통과 가족의 가치를 지키되, 그 힘은 투표함에서 나온 다수에게서 얻는다는 것이 그 뜻이었습니다.\\n\\n'
      '김문수 정부는 그 이름에서 종교를 덜어 내고 공단과 가정을 채웠습니다. 금속 노조가 지지를 선언했고, 공단의 표가 한쪽으로 몰렸습니다. 정부는 선거에서 이길 때마다 그 다수로 법을 바꿨습니다. '
      '지도자 아래 하나가 되자는 일민주의와 달리, 이 정부의 정당성은 언제나 다음 선거의 개표 결과에 걸려 있습니다.')
def lo(s):
    assert 'korean_ilminism' not in s
    s = s.replace(' # 한국식 신보수주의(홍준표, 이인제), 따뜻한 보수주의(오세훈), 실용적 중도주의(안철수)', ' # 한국식 신보수주의(홍준표, 이인제), 따뜻한 보수주의(오세훈), 실용적 중도주의(안철수), 일민주의(김진태), 보수적 민주주의(김문수)')
    return s.rstrip('\n') + '\n korean_ilminism:0 "일민주의"\n korean_ilminism_desc:0 "%s"\n korean_conservative_democracy:0 "보수적 민주주의"\n korean_conservative_democracy_desc:0 "%s"\n' % (IL, CD)
rw('localisation/korean/TFRKPHN_ideology_l_korean.yml', lo)
# 5) 지도자 승격을 새 이념으로 (만드는 도구까지)
REP = [('KOR_TFRKPHN_kim_jin_tae_char = { promote_character = ultra_conservatism }', 'KOR_TFRKPHN_kim_jin_tae_char = { promote_character = korean_ilminism }'),
       ('KOR_kim_moon_soo_char = { promote_character = ultra_conservatism }', 'KOR_kim_moon_soo_char = { promote_character = korean_conservative_democracy }'),
       ('picture = GFX_portrait_TFRKPHN_kim_jin_tae expire = "2065.1.1" ideology = ultra_conservatism', 'picture = GFX_portrait_TFRKPHN_kim_jin_tae expire = "2065.1.1" ideology = korean_ilminism'),
       ('desc = TFRKPHN_kmu_desc ideology = ultra_conservatism', 'desc = TFRKPHN_kmu_desc ideology = korean_conservative_democracy')]
n = 0
for p in ['common/scripted_effects/TFRKPHN_lead_fallback_scripted_effects.txt', 'common/on_actions/TFRKPHN_kjt_kmu_cabinet_on_actions.txt', 'common/on_actions/TFRKPHN_regime_guard_on_actions.txt',
          'events/TFRKPHN_kmu_events.txt', 'events/TFRKPHN_cho3_events.txt', 'tools/cho_succ.py', 'tools/kjt_kmu_cab.py', 'tools/kjt_leader_fix.py']:
    def f(s):
        global n
        for a, b in REP: n += s.count(a); s = s.replace(a, b)
        return s
    rw(p, f)
def ch(s):
    a = '\t\t\ttraits = { TFRKPHN_trait_leader_kjt }\n\t\t\tideology = ultra_conservatism\n'
    assert s.count(a) == 1
    return s.replace(a, '\t\t\ttraits = { TFRKPHN_trait_leader_kjt }\n\t\t\tideology = korean_ilminism	# 2026-12-13 고유 이념 (tools/ideo2)\n')
rw('common/characters/TFRKPHN_kjt_characters.txt', ch)
print('replaced', n)
