# 제3지대 루트(안철수 줄기, 심상정 줄기) 지방선거 3파전 결과를 지역 설명 상자와 여당 단체장 보너스에 잇는다 (2026-12-08).
#  사용자 "지방선거 전국에서 다 이겨도 지방지도자가 안바뀜 / 여당 보너스도 없고" 를 우공 루트(gov_orp.py)에 이어 제3지대 루트에도.
#  개표(TFRKPHN_jt_count) 끝에 TFRKPHN_gov_jt_apply 를 부른다.
#   국민의힘, 민주당이 이긴 자리 -> 보통 루트와 같은 깃발(TFRKPHN_g6_#_p / _d)
#   연합, 무소속, 우공이 이긴 자리 -> 상자에 새 칸 (TFRKPHN_gov_<상자>_jt{a,s,i,u})
#   서울, 부산은 본편 칸(김재섭, 조경태 칸)을 빌린다.
#   연합이 이긴 자리는 여당 단체장 보너스(ally_rp = 4)를 받는다.
# 다시 돌려도 된다 (# gov_jt 표시 줄을 지우고 다시 쓴다).
import os, re
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# gov_jt'
g = {'__name__': 'gov_jt', '__file__': R + 'tools/tri_local.py'}
exec(open(R + 'tools/tri_local.py', encoding='utf-8').read(), g)
A_AHN, A_SIM, JP_SEATS_AHN, JP_SEATS_SIM, IND, IFACE, U, FACE_A = (g[k] for k in ('A_AHN', 'A_SIM', 'JP_SEATS_AHN', 'JP_SEATS_SIM', 'IND', 'IFACE', 'U', 'FACE_A'))
FR = 'gfx/interface/TFRKPHN_gov_frames/'
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
K = 'gfx/leaders/KOR/TFRKPHN_'

def rk(p):
    return open(R + p, 'rb').read().decode('utf-8-sig')
def keep(p, s):	# BOM 과 줄 끝을 그대로 둔다
    raw = open(R + p, 'rb').read()
    crlf = b'\r\n' in raw
    s = s.replace('\r\n', '\n')
    if crlf: s = s.replace('\n', '\r\n')
    open(R + p, 'wb').write((b'\xef\xbb\xbf' if raw[:3] == b'\xef\xbb\xbf' else b'') + s.encode('utf-8'))
def strip_mark(s):
    return '\n'.join(l for l in s.replace('\r\n', '\n').split('\n') if MARK not in l)

# 상자 -> 자리 번호 (서울 1, 부산 2 은 따로)
BOX = {'daegu': 3, 'incheon': 4, 'daejeon': 6, 'ulsan': 7, 'sejong': 8, 'gyeonggi': 9, 'gangwon': 10, 'chungbuk': 11,
       'chungnam': 12, 'jeonbuk': 13, 'gwangju': 14, 'jeonnam': 14, 'jg': 14, 'gyeongbuk': 15, 'gyeongnam': 16, 'jeju': 17}
STATE = {1: 1041, 2: 1409, 3: 1411, 4: 1041, 6: 525, 7: 1410, 8: 525, 9: 1041, 10: 871, 11: 525, 12: 525, 13: 869, 14: 869,
         15: 870, 16: 1412, 17: 869}
SEATS = [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]

# 얼굴 그림: (자리, 줄기) -> 그림 파일
FA = {}
for n, code, path, br in FACE_A:
    for b in (('ahn', 'sim') if br == 'both' else (br,)):
        FA[(n, b)] = path
def a_face(n, br):
    if (n, br) in FA: return FA[(n, br)]
    nm = (A_AHN if br == 'ahn' else A_SIM).get(n)
    return None if not nm or '후보' in nm else None
def i_face(n):
    p = IFACE.get(n)
    if p == 'GFX_TFRKPHN_le_pg2': return 'gfx/leaders/KOR/KOR_han_dong_hoon.png'	# 본편 그림
    return p
U_FACE = {3: K + 'cho_won_jin_new.png', 15: K + 'kim_jae_won.png', 1: K + 'in_ji_yeon.png', 9: K + 'hong_moon_jong.png'}

def stem(p):
    return os.path.splitext(os.path.basename(p))[0].replace('TFRKPHN_', '')

def frame_sprites():
    """얼굴 -> 틀 그림 이름. 이미 틀이 있으면 그것을 쓴다."""
    gfx = ''.join(open(R + 'interface/' + f, encoding='utf-8', errors='ignore').read() for f in os.listdir(R + 'interface') if f.endswith('.gfx') and 'gov_jt' not in f)
    base = Image.open(R + FR + 'TFRKPHN_gvf_kim_tae_heum.png').convert('RGBA')
    f = ImageFont.truetype(FONT, 13, index=1)
    out = ['spriteTypes = {']
    made = {}
    def make(key, name, face):
        if key in made: return made[key]
        if face and f'"GFX_TFRKPHN_gvp_{key}"' in gfx:
            made[key] = key; return key
        im = base.copy(); d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = 5, 21, 118, 175
        if face and os.path.exists(R + face):
            im.paste(Image.open(R + face).convert('RGBA').resize((x1 - x0 + 1, y1 - y0 + 1), Image.LANCZOS), (x0, y0))
        else:	# 얼굴 없는 후보: 회색 실루엣
            d.rectangle([x0, y0, x1, y1], fill=(58, 58, 64, 255))
            d.ellipse([x0 + 34, y0 + 28, x1 - 34, y0 + 84], fill=(96, 96, 104, 255))
            d.rounded_rectangle([x0 + 16, y0 + 92, x1 - 16, y1 + 20], radius=30, fill=(96, 96, 104, 255))
        d.rectangle([x0, 176, x1, 177], fill=(30, 30, 30, 255))
        plate = im.getpixel((12, 190)); d.rectangle([10, 181, 113, 199], fill=plate)
        d.text((im.width / 2 + 1, 192), name, font=f, fill=(0, 0, 0, 200), anchor='mm'); d.text((im.width / 2, 191), name, font=f, fill=(235, 235, 235, 255), anchor='mm')
        k2 = 'jt_' + key
        p = FR + f'TFRKPHN_gvf_{k2}.png'; im.save(R + p)
        out.append(f'\tspriteType = {{ name = "GFX_TFRKPHN_gvp_{k2}" texturefile = "{p}" legacy_lazy_load = no }}')
        made[key] = k2; return k2
    return make, out

def main():
    make, gfx = frame_sprites()
    jp = '£GFX_KOR_JP_texticon §Y정의당§!'
    yeon = '§O제3지대연합§!'
    orp = '£GFX_TFRKPHN_orp_texticon §G우리공화당§!'
    ind = '§W무소속§!'
    # 칸마다 (깃발 조건, 그림, 이름표)
    cells = {}	# 자리 -> [(뒷이름, 조건, 그림키, 이름표, 이름)]
    for n in SEATS:
        L = []
        nm = A_AHN.get(n, '연합 후보'); face = a_face(n, 'ahn')
        L.append(('jta', f'has_country_flag = TFRKPHN_jt_w{n}_a NOT = {{ has_country_flag = TFRKPHN_gov_jt_sim }}', make(stem(face) if face else (f'a{n}_gen' if n in A_AHN else 'a_gen'), nm, face), jp if n in JP_SEATS_AHN else yeon, nm, face))
        nm = A_SIM.get(n, '연합 후보'); face = a_face(n, 'sim')
        L.append(('jts', f'has_country_flag = TFRKPHN_jt_w{n}_a has_country_flag = TFRKPHN_gov_jt_sim', make(stem(face) if face else (f's{n}_gen' if n in A_SIM else ('jp_gen' if n in JP_SEATS_SIM else 'a_gen')), nm if '후보' not in nm else ('정의당 후보' if n in JP_SEATS_SIM else '연합 후보'), face), jp if n in JP_SEATS_SIM else yeon, nm, face))	# 얼굴 없는 실존 후보는 자리마다 이름표 틀 (2026-12-10 21시 30분 강원 연합 후보 이름이 안 뜸)
        face = i_face(n)
        L.append(('jti', f'has_country_flag = TFRKPHN_jt_w{n}_i', make(stem(face) if face else f'i{n}_gen', IND[n], face), ind, IND[n], face))
        if n in U:
            L.append(('jtu', f'has_country_flag = TFRKPHN_jt_w{n}_u', make(stem(U_FACE[n]), U[n], U_FACE[n]), orp, U[n], U_FACE[n]))
        else:
            L.append(('jtu', f'has_country_flag = TFRKPHN_jt_w{n}_u', make('u_gen', '우공 후보', None), orp, '우공 후보', None))
        cells[n] = L
    # 같은 그림을 두 번 만들지 않게 이름이 같은 '연합 후보' 틀은 하나로 (make 가 key 로 막는다)
    open(R + 'interface/TFRKPHN_gov_jt.gfx', 'w', encoding='utf-8', newline='\n').write('# [안내] 제3지대 루트 지방선거 당선자 틀 그림. tools/gov_jt.py 가 만든다.\n' + '\n'.join(gfx) + '\n}\n')

    # 서울 칸 (큰 초상): 그림 이름 정의
    seoul_spr = ['spriteTypes = {']
    def portrait(face, key):
        if face is None: return None
        seoul_spr.append(f'\tspriteType = {{ name = "GFX_TFRKPHN_portrait_jt_{key}" texturefile = "{face}" legacy_lazy_load = no }}')
        return f'GFX_TFRKPHN_portrait_jt_{key}'

    # 글
    src = rk('localisation/korean/replace/zzzz_TFRKPHN_gov_l_korean.yml')
    def six(box): return re.search(r'^ TFRKPHN_gov_' + box + r'_6p:0 "(.*)"', src, re.M).group(1)
    def swap(text, pic, label):
        text, c = re.subn(r'£GFX_TFRKPHN_gvp_\w+', '£GFX_TFRKPHN_gvp_' + pic, text); assert c == 1
        text, c = re.subn(r'£GFX_KOR_PPP_texticon §A국민의힘§!', lambda m: label, text); assert c == 1, text
        return text
    T = ['l_korean:', ' # [안내] 제3지대 루트 지방선거 당선자 칸 (2026-12-08). tools/gov_jt.py 가 만든다.']
    for box, n in BOX.items():
        for suf, cond, pic, label, nm, face in cells[n]:
            T.append(f' TFRKPHN_gov_{box}_{suf}:0 "{swap(six("gwangju" if box == "jg" else box), pic, label)}"')
    # 부산 (틀 칸)
    busan_tpl = rk('localisation/korean/TFRKPHN_gov_orp_l_korean.yml')
    btxt = re.search(r'^ TFRKPHN_busan_seo:0 "(.*)"', busan_tpl, re.M).group(1)
    for suf, cond, pic, label, nm, face in cells[2]:
        t = re.sub(r'£GFX_TFRKPHN_gvp_\w+', '£GFX_TFRKPHN_gvp_' + pic, btxt)
        t = t.replace('£GFX_TFRKPHN_orp_texticon §G우리공화당§!', label)
        T.append(f' TFRKPHN_busan_{suf}:0 "{t}"')
    # 서울 (큰 초상)
    for suf, cond, pic, label, nm, face in cells[1]:
        spr = portrait(face, stem(face) if face else None)
        pic_line = f'£{spr}' if spr else '\\n\\n\\n\\n'
        party = label.replace('£GFX_KOR_JP_texticon ', '').replace('£GFX_TFRKPHN_orp_texticon ', '')
        T.append(f' TFRKPHN_mayor_{suf}_txt:0 "\\n§Y서울특별시장:§!\\n\\n\\n\\n\\n\\n\\n\\n\\n\\n{pic_line}\\n\\n\\n\\n\\n\\n\\n\\n§W         {nm}§!\\n\\n\\n§Y집권 정당: §!{party}"')
    T.append(' TFRKPHN_gov_jt_tt:0 "연합 후보가 이긴 시도는 §G여당 단체장§! 보너스를 받습니다. 지역 설명 상자의 시장, 도지사가 당선자로 바뀝니다."')
    open(R + 'localisation/korean/TFRKPHN_gov_jt_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(T) + '\n')
    seoul_spr.append('}')
    if len(seoul_spr) > 2:
        s = open(R + 'interface/TFRKPHN_gov_jt.gfx', encoding='utf-8').read().rstrip()
        assert s.endswith('}')
        s = s[:-1] + '\n'.join(seoul_spr[1:-1]) + '\n}\n'
        open(R + 'interface/TFRKPHN_gov_jt.gfx', 'w', encoding='utf-8', newline='\n').write(s)

    # 상자 고르기 (scripted loc): 임명제 줄 바로 뒤에 끼운다
    p = 'common/scripted_localisation/TFRKPHN_gov_scripted_loc.txt'
    s = strip_mark(rk(p))
    for box, n in BOX.items():
        a = f'\tname = GetTFRKPHNGov_{box}\n'
        i = s.index(a) + len(a)
        j = s.index('\n', i) + 1	# 첫 줄(임명제) 다음
        assert 'gov_orp' in s[i:j], box
        add = ''.join(f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_jt_done {cond} }} }} localization_key = TFRKPHN_gov_{box}_{suf} }}\t{MARK}\n' for suf, cond, *_ in cells[n])
        s = s[:j] + add + s[j:]
    a = '\tname = GetTFRKPHNBusanMayor\n'; i = s.index(a) + len(a)
    add = ''.join(f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_jt_done has_country_flag = TFRKPHN_busan_{suf} }} }} localization_key = TFRKPHN_busan_{suf} }}\t{MARK}\n' for suf, *_ in cells[2])
    s = s[:i] + add + s[i:]
    keep(p, s)
    p = 'common/scripted_localisation/TFRKPHN_mayor_scripted_loc.txt'
    s = strip_mark(rk(p))
    a = '\tname = GetTFRKPHNSeoulMayorGov\n'; i = s.index(a) + len(a)
    add = ''.join(f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_mayor_{suf} }} }} localization_key = TFRKPHN_mayor_{suf}_txt }}\t{MARK}\n' for suf, *_ in cells[1])
    s = s[:i] + add + s[i:]
    keep(p, s)

    # 효과
    E = ['# [안내] 제3지대 루트 지방선거 결과를 지역 상자에 적는다. tools/gov_jt.py 가 만든다.', 'TFRKPHN_gov_jt_apply = {', '\tset_country_flag = TFRKPHN_gov_jt_done',
         '\tif = { limit = { has_focus_tree = TFRKPHN_sim_tree } set_country_flag = TFRKPHN_gov_jt_sim }']
    seoul_clr = 'KOR_seoul_city_mayor_reset_effect = yes clr_country_flag = TFRKPHN_mayor_chung clr_country_flag = TFRKPHN_mayor_yoon clr_country_flag = TFRKPHN_mayor_kimbm clr_country_flag = TFRKPHN_mayor_na clr_country_flag = TFRKPHN_mayor_kms clr_country_flag = TFRKPHN_mayor_jta clr_country_flag = TFRKPHN_mayor_jts clr_country_flag = TFRKPHN_mayor_jti clr_country_flag = TFRKPHN_mayor_jtu clr_country_flag = TFRKPHN_mayor_jtp clr_country_flag = TFRKPHN_mayor_jtd'
    E.append(f'\tif = {{ limit = {{ has_country_flag = TFRKPHN_jt_w1_p }} {seoul_clr} set_country_flag = KOR_seoul_mayor_kim_jaesub set_country_flag = TFRKPHN_mayor_jtp }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w1_d }} {seoul_clr} set_country_flag = KOR_seoul_mayor_kim_jaesub set_country_flag = TFRKPHN_mayor_jtd }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w1_a NOT = {{ has_country_flag = TFRKPHN_gov_jt_sim }} }} {seoul_clr} set_country_flag = KOR_seoul_mayor_kim_jaesub set_country_flag = TFRKPHN_mayor_jta }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w1_a }} {seoul_clr} set_country_flag = KOR_seoul_mayor_kim_jaesub set_country_flag = TFRKPHN_mayor_jts }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w1_i }} {seoul_clr} set_country_flag = KOR_seoul_mayor_kim_jaesub set_country_flag = TFRKPHN_mayor_jti }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w1_u }} {seoul_clr} set_country_flag = KOR_seoul_mayor_kim_jaesub set_country_flag = TFRKPHN_mayor_jtu }}')
    busan_clr = 'KOR_busan_city_mayor_reset_effect = yes clr_country_flag = TFRKPHN_busan_han clr_country_flag = TFRKPHN_busan_seo clr_country_flag = TFRKPHN_busan_jta clr_country_flag = TFRKPHN_busan_jts clr_country_flag = TFRKPHN_busan_jti clr_country_flag = TFRKPHN_busan_jtu clr_country_flag = TFRKPHN_busan_jtp clr_country_flag = TFRKPHN_busan_jtd'
    E.append(f'\tif = {{ limit = {{ has_country_flag = TFRKPHN_jt_w2_p }} {busan_clr} set_country_flag = KOR_busan_mayor_cho_gyeongtae set_country_flag = TFRKPHN_busan_jtp }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w2_d }} {busan_clr} set_country_flag = KOR_busan_mayor_cho_gyeongtae set_country_flag = TFRKPHN_busan_jtd }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w2_a NOT = {{ has_country_flag = TFRKPHN_gov_jt_sim }} }} {busan_clr} set_country_flag = KOR_busan_mayor_cho_gyeongtae set_country_flag = TFRKPHN_busan_jta }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w2_a }} {busan_clr} set_country_flag = KOR_busan_mayor_cho_gyeongtae set_country_flag = TFRKPHN_busan_jts }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w2_i }} {busan_clr} set_country_flag = KOR_busan_mayor_cho_gyeongtae set_country_flag = TFRKPHN_busan_jti }}')
    E.append(f'\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_w2_u }} {busan_clr} set_country_flag = KOR_busan_mayor_cho_gyeongtae set_country_flag = TFRKPHN_busan_jtu }}')
    for n in sorted(set(BOX.values())):
        E.append(f'\tclr_country_flag = TFRKPHN_g6_{n}_p clr_country_flag = TFRKPHN_g6_{n}_d')
        E.append(f'\tif = {{ limit = {{ has_country_flag = TFRKPHN_jt_w{n}_p }} set_country_flag = TFRKPHN_g6_{n}_p }}')
        E.append(f'\tif = {{ limit = {{ has_country_flag = TFRKPHN_jt_w{n}_d }} set_country_flag = TFRKPHN_g6_{n}_d }}')
    E.append('}')
    open(R + 'common/scripted_effects/TFRKPHN_gov_jt_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(E) + '\n')

    # 개표에서 부른다
    p = 'common/scripted_effects/TFRKPHN_tri_local_scripted_effects.txt'
    s = strip_mark(rk(p))
    a = '\tcountry_event = { id = tfrkphn.7406 }\n'
    assert s.count(a) == 1
    s = s.replace(a, f'\tTFRKPHN_gov_jt_apply = yes\t{MARK}\n' + a)
    keep(p, s)

    # 여당 단체장 보너스: ally_rp = 4 (제3지대 정부, 연합 당선자)
    p = 'common/scripted_effects/TFRKPHN_localfx_scripted_effects.txt'
    s = strip_mark(rk(p))
    a = '\tif = { limit = { check_variable = { ally_rp = 2 } OR = { has_country_flag = TFRKPHN_gov_jl_done has_country_flag = TFRKPHN_gov_orp } } set_temp_variable = { ally_rp = 3 } }'
    i = s.index('\n', s.index(a)) + 1
    add = f'\tif = {{ limit = {{ has_country_flag = TFRKPHN_gov_jt_done OR = {{ has_government = market_liberal has_government = social_democrat }} }} set_temp_variable = {{ ally_rp = 4 }} }}\t{MARK} 제3지대 루트\n'
    for n in SEATS:
        add += f'\tif = {{ limit = {{ check_variable = {{ ally_rp = 4 }} has_country_flag = TFRKPHN_jt_w{n}_a }} {STATE[n]} = {{ add_to_variable = {{ TFRKPHN_ally_n = 1 }} }} }}\t{MARK}\n'
    s = s[:i] + add + s[i:]
    a = '\tif = { limit = { OR = { check_variable = { ally_rp = 1 } check_variable = { ally_rp = 3 } } }'
    if s.count(a) == 1:
        s = s.replace(a, '\tif = { limit = { OR = { check_variable = { ally_rp = 1 } check_variable = { ally_rp = 3 } check_variable = { ally_rp = 4 } } }')
    else:
        assert 'check_variable = { ally_rp = 4 } } }' in s
    keep(p, s)

    # 개표 사건: 여당 지지율, 보너스 안내
    p = 'events/TFRKPHN_tri_local_events.txt'
    s = rk(p)
    old = '''		if = { limit = { check_variable = { TFRKPHN_jt_wa > 8.5 } } add_stability = 0.05 add_political_power = 100 }
		else_if = { limit = { check_variable = { TFRKPHN_jt_wa > 3.5 } } add_stability = 0.02 add_political_power = 40 }
		else = { add_stability = -0.04 }
'''
    new = '''		if = { limit = { check_variable = { TFRKPHN_jt_wa > 8.5 } } add_stability = 0.05 add_political_power = 100 custom_effect_tooltip = TFRKPHN_ruling_up_tt hidden_effect = { TFRKPHN_ruling_pop_up = yes } }	# gov_jt
		else_if = { limit = { check_variable = { TFRKPHN_jt_wa > 3.5 } } add_stability = 0.02 add_political_power = 40 }
		else = { add_stability = -0.04 custom_effect_tooltip = TFRKPHN_ruling_down_tt hidden_effect = { TFRKPHN_ruling_pop_down = yes } }	# gov_jt
		custom_effect_tooltip = TFRKPHN_gov_jt_tt	# gov_jt
		custom_effect_tooltip = TFRKPHN_ally_tt	# gov_jt
		hidden_effect = { TFRKPHN_ally_apply = yes }	# gov_jt
'''
    s = s.replace('\r\n', '\n')
    if 'TFRKPHN_gov_jt_tt' not in s:
        assert old in s
        s = s.replace(old, new)
        keep(p, s)
    print('ok')

if __name__ == '__main__':
    main()

# 덧붙이는 손질 (2026-12-10)
import runpy as _rp
_rp.run_path(R + 'tools/local_icon/gov_jt_post.py', run_name='__main__')
