# 홍문표 대통령에게도 과로 게이트 (2026-12-04 사용자 "과로도 홍문표에게").
# - TFRKPHN_lij_active 가 홍문표 대통령일 때도 참이 된다.
# - 첫 쓰러짐(7077)은 그림에 이인제가 나와서, 홍문표 판 7444 를 따로 둔다 (글과 효과는 같다).
# - 세상을 떠나면(7079) 이인제 대신 홍문표가 물러나고, 권한대행은 이인제 때와 같이 총리 정진석.
# 다시 돌려도 된다 (# hmp_fat 표시).
import os, re
from PIL import Image, ImageEnhance, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# hmp_fat'
def rd(p): return open(R + p, encoding='utf-8-sig', newline='').read()
def wr(p, s): open(R + p, 'w', encoding='utf-8', newline='').write(s)
def sub1(p, a, b, key):
    t = rd(p)
    if key in t: return
    nl = '\r\n' if '\r\n' in t else '\n'; a = a.replace('\n', nl); b = b.replace('\n', nl)
    assert t.count(a) == 1, (p, a[:60]); wr(p, t.replace(a, b))

sub1('common/scripted_triggers/TFRKPHN_lij_triggers.txt',
     'has_country_leader = { character = KOR_lee_in_je_char ruling_only = yes } }',
     'OR = { has_country_leader = { character = KOR_lee_in_je_char ruling_only = yes } AND = { has_country_flag = TFRKPHN_hmp_pres has_country_leader = { character = KOR_TFRKPHN_hong_moon_pyo_char ruling_only = yes } } } }\t' + M, M)
sub1('common/scripted_effects/TFRKPHN_lij_scripted_effects.txt',
     'country_event = { id = tfrkphn.7077 days = 1 } }',
     'if = { limit = { has_country_flag = TFRKPHN_hmp_pres } country_event = { id = tfrkphn.7444 days = 1 } } else = { country_event = { id = tfrkphn.7077 days = 1 } } }\t' + M, M)
sub1('events/TFRKPHN_lij_events.txt',
     '\t\t\tKOR_lee_in_je_char = { retire = yes }',
     '\t\t\tif = { limit = { has_country_flag = TFRKPHN_hmp_pres } KOR_TFRKPHN_hong_moon_pyo_char = { retire = yes } } else = { KOR_lee_in_je_char = { retire = yes } }\t' + M, M)
t = rd('events/TFRKPHN_lij_events.txt')
if 'tfrkphn.7444' not in t:
    nl = '\r\n' if '\r\n' in t else '\n'
    t += nl.join(['country_event = {\t' + M + ' 홍문표 판 첫 쓰러짐 (그림만 다르다)', '\tid = tfrkphn.7444', '\ttitle = tfrkphn.7077.t', '\tdesc = tfrkphn.7077.d',
                  '\tpicture = GFX_TFRKPHN_hmp_tired', '\tis_triggered_only = yes', '\toption = {', '\t\tname = tfrkphn.7077.a',
                  '\t\tadd_timed_idea = { idea = TFRKPHN_lij_dizzy days = 30 }', '\t\tcustom_effect_tooltip = TFRKPHN_lij_c1_tt', '\t}', '}', ''])
    wr('events/TFRKPHN_lij_events.txt', t)
ph = Image.open(R + 'tools/hmp/photo.png').convert('RGB')
W, H = ph.size
im = ph.crop((0, int(H * 0.12), W, int(H * 0.12) + W // 2)).resize((500, 250), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.35); im = ImageEnhance.Brightness(im).enhance(0.75); im = im.filter(ImageFilter.GaussianBlur(0.6))
im.save(R + 'gfx/event_pictures/TFRKPHN_hmp_tired.png')
open(R + 'interface/TFRKPHN_hmp_fat.gfx', 'w', encoding='utf-8', newline='\n').write('spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_hmp_tired" texturefile = "gfx/event_pictures/TFRKPHN_hmp_tired.png" }\n}\n')
print('ok')

import subprocess, sys as _sys
def _filter(paths): subprocess.run([_sys.executable, R + 'tools/event_filter.py', '--force'] + [R + p for p in paths], check=True)  # 사용자 이벤트 사진 필터 (그림_규칙)
_filter(['gfx/event_pictures/TFRKPHN_hmp_tired.png'])
