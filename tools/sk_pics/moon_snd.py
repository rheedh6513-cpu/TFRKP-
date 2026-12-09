# [안내] 내각제 뒤(7154 「총리 지명」) 신민당 대표가 문형배로 바뀌면 국회 탭 신민당 풍선말도 문형배로 (사용자 2026-12-09 14시 48분, 사진).
# 7154 가 뜰 때 깃발 TFRKPHN_snd_moon 을 세우고, 풍선말 TFRKPHN_NA_desc 에서 그 깃발이면 TFRKPHN_NA_snd_desc_moon 을 쓴다.
# 다시 돌려도 된다. 글은 tools/sk_pics/heo_young.py 가 같이 만든다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
p = R + 'events/TFRKPHN_skx_events.txt'; s = open(p, encoding='utf-8').read()
a = '\tid = tfrkphn.7154\n\ttitle = tfrkphn.7154.t\n\tdesc = tfrkphn.7154.d\n\tpicture = GFX_TFRKPHN_ph_7154\n\tis_triggered_only = yes\n'
if 'TFRKPHN_snd_moon' not in s:
    assert a in s
    s = s.replace(a, a + '\timmediate = { set_country_flag = TFRKPHN_snd_moon }\t# 신민당 대표 문형배 (tools/sk_pics/moon_snd.py)\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
p = R + 'common/scripted_localisation/TFRKPHN_natasm_orp_scripted_localisation.txt'; s = open(p, encoding='utf-8').read()
b = '\ttext = { trigger = { check_variable = { KOR_NatAsm_faction = 1 } has_country_flag = TFRKPHN_snd_formed } localization_key = TFRKPHN_NA_snd_desc }\n'
if 'TFRKPHN_NA_snd_desc_moon' not in s:
    assert b in s
    s = s.replace(b, '\ttext = { trigger = { check_variable = { KOR_NatAsm_faction = 1 } has_country_flag = TFRKPHN_snd_formed has_country_flag = TFRKPHN_snd_moon } localization_key = TFRKPHN_NA_snd_desc_moon }\t# tools/sk_pics/moon_snd.py\n' + b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
open(R + 'interface/TFRKPHN_heo_young.gfx', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 신민당 대표 초상 (사용자 사진, tools/ahn_cab/build.py). 국회 탭 신민당 풍선말에 쓴다. tools/sk_pics/moon_snd.py 가 만든다.\nspriteTypes = {\n'
    + ''.join(f'\tspriteType = {{\n\t\tname = "GFX_TFRKPHN_portrait_{k}"\n\t\ttexturefile = "gfx/leaders/KOR/TFRKPHN_{k}.png"\n\t\tlegacy_lazy_load = no\n\t}}\n' for k in ('heo_young', 'moon_hyung_bae')) + '}\n')
print('ok')
