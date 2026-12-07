# 지역 설명 상자(주 변동치)의 시장, 도지사 칸을 우공 루트에 맞춘다 (2026-12-04 사용자).
#  1) 「시도지사 임명제」(cho_23)를 찍으면 열일곱 시도의 시장과 도지사가 우리공화당 사람으로 바뀐다.
#     ("시도지사 임명제 찍으면 실제로 주변동치 시장이나 도지사가 우공 인물이되게")
#  2) 우공 루트 지방선거(jo_local, 서울 부산 대구 3파전) 결과가 상자에 반영되지 않던 것을 고친다.
#     ("우공이 승리해도 주변동치 시장은 여전히 오세훈같은 국힘 사람임 민주당이 이겨도 오세훈")
#     jo_local 의 개표는 상자에 결과를 적는 TFRKPHN_gov_result26 을 부르지 않았다.
# 서울, 부산 상자는 본편(Korea Plus)의 칸을 빌린다: 서울은 김재섭 칸, 부산은 조경태 칸에 우리 글을 끼운다.
# 정권이 무너지면(TFRKPHN_kjt_fallen, TFRKPHN_hjr_formed) 임명된 사람들은 물러난다.
# 다시 돌려도 된다 (# gov_orp 표시).
import os, re
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# gov_orp'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def keep(p, s):	# 줄 끝과 BOM 을 그대로 두고 쓴다
    raw = open(R + p, 'rb').read()
    open(R + p, 'wb').write((b'\xef\xbb\xbf' if raw[:3] == b'\xef\xbb\xbf' else b'') + s.encode('utf-8'))
def rk(p): return open(R + p, 'rb').read().decode('utf-8-sig')

FR = 'gfx/interface/TFRKPHN_gov_frames/'
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
# 새로 틀을 만드는 사람 (이 모드에 초상이 있는 사람만): 로마자 -> 이름
NEW = {'seo_byung_soo': '서병수', 'yoo_young_ha': '유영하', 'ahn_sang_soo': '안상수', 'park_sung_hyo': '박성효', 'park_maeng_woo': '박맹우',
       'hwangbo_seung_hee': '황보승희', 'hong_moon_jong': '홍문종', 'kwon_seong_dong': '권성동', 'chung_jin_suk': '정진석',
       'oh_kyung_hoon': '오경훈', 'lee_jin_sook': '이진숙'}
# 임명되는 사람: 상자 -> 틀 그림 이름 (gvp_ 뒤). 지역에 연고가 있는 사람을 먼저, 없으면 조원진 내각 출신을 보낸다.
ORP = {'daegu': 'yoo_young_ha', 'incheon': 'ahn_sang_soo', 'gwangju': 'lee_jung_hyun', 'daejeon': 'park_sung_hyo', 'ulsan': 'park_maeng_woo',
       'sejong': 'hwangbo_seung_hee', 'gyeonggi': 'hong_moon_jong', 'gangwon': 'kwon_seong_dong', 'chungbuk': 'kim_young_hwan',
       'chungnam': 'chung_jin_suk', 'jeonbuk': 'oh_kyung_hoon', 'jeonnam': 'lee_jung_hyun', 'gyeongbuk': 'kim_jae_won',
       'gyeongnam': 'park_wan_su', 'jeju': 'KOR_won_hee_ryong', 'jg': 'lee_jung_hyun'}
MARK2 = '# gov_orp_jl'
NUM = {'incheon': 4, 'gwangju': 14, 'daejeon': 6, 'ulsan': 7, 'sejong': 8, 'gyeonggi': 9, 'gangwon': 10, 'chungbuk': 11, 'chungnam': 12,
       'jeonbuk': 13, 'jeonnam': 14, 'gyeongbuk': 15, 'gyeongnam': 16, 'jeju': 17}
OFF = 'NOT = { has_country_flag = TFRKPHN_kjt_fallen } NOT = { has_country_flag = TFRKPHN_hjr_formed }'
ORP_LABEL = '£GFX_TFRKPHN_orp_texticon §G우리공화당§!'
JLP_LABEL = '£GFX_TFRKPHN_orp_texticon §G보수 단일 (여당 연대)§!'	# 국회 탭 우익 정당 줄의 마크 (2026-12-04 사용자 "우공마크 국회탭에있는")

def frames():
    base = Image.open(R + FR + 'TFRKPHN_gvf_kim_tae_heum.png').convert('RGBA')
    f = ImageFont.truetype(FONT, 13, index=1)
    g = ['spriteTypes = {']
    for k, nm in NEW.items():
        im = base.copy(); d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = 5, 21, 118, 175
        face = Image.open(R + f'gfx/leaders/KOR/TFRKPHN_{k}.png').convert('RGBA').resize((x1 - x0 + 1, y1 - y0 + 1), Image.LANCZOS)
        im.paste(face, (x0, y0))
        d.rectangle([x0, 176, x1, 177], fill=(30, 30, 30, 255))
        plate = im.getpixel((12, 190)); d.rectangle([10, 181, 113, 199], fill=plate)
        d.text((im.width / 2 + 1, 192), nm, font=f, fill=(0, 0, 0, 200), anchor='mm'); d.text((im.width / 2, 191), nm, font=f, fill=(235, 235, 235, 255), anchor='mm')
        p = FR + f'TFRKPHN_gvf_{k}.png'; im.save(R + p)
        g.append(f'\tspriteType = {{ name = "GFX_TFRKPHN_gvp_{k}" texturefile = "{p}" legacy_lazy_load = no }}')
    wr('interface/TFRKPHN_gov_orp.gfx', '# [안내] 우공 루트의 시장, 도지사 틀 그림. tools/gov_orp.py 가 만든다.\n' + '\n'.join(g) + '\n}\n')

def loc():
    src = rd('localisation/korean/replace/zzzz_TFRKPHN_gov_l_korean.yml')
    def six(box): return re.search(r'^ TFRKPHN_gov_' + box + r'_6p:0 "(.*)"', src, re.M).group(1)
    def swap(text, pic, label):
        text, n = re.subn(r'£GFX_TFRKPHN_gvp_\w+', '£GFX_TFRKPHN_gvp_' + pic, text); assert n == 1
        text, n = re.subn(r'£GFX_KOR_PPP_texticon §A국민의힘§!', lambda m: label, text); assert n == 1, text
        return text
    L = ['l_korean:', ' # [안내] 우공 루트의 시장, 도지사 칸 (2026-12-04). tools/gov_orp.py 가 만든다.']
    for box, pic in ORP.items():
        L.append(f' TFRKPHN_gov_{box}_orp:0 "{swap(six("gwangju" if box == "jg" else box), pic, ORP_LABEL)}"')
    # 우공 루트 지방선거에서 보수 단일 후보(여당 연대)가 이긴 자리 (2026-12-07 사용자 "지방선거 전국에서 다 이겨도 지방지도자가 안바뀜")
    for box in NUM:
        pic = 'kwon_seong_dong' if box == 'gangwon' else re.search(r'£GFX_TFRKPHN_gvp_(\w+)', six(box)).group(1)
        L.append(f' TFRKPHN_gov_{box}_jlp:0 "{swap(six(box), pic, JLP_LABEL)}"')
    L.append(f' TFRKPHN_gov_daegu_jlg:0 "{swap(six("daegu"), "yoo_young_ha", ORP_LABEL)}"')
    L.append(f' TFRKPHN_gov_daegu_jlt:0 "{swap(six("daegu"), "lee_jin_sook", "§W무소속§!")}"')
    L.append(' TFRKPHN_mayor_kms_txt:0 "\\n§Y서울특별시장:§!\\n\\n\\n\\n\\n\\n\\n\\n\\n\\n£GFX_portrait_KOR_kim_moon_soo_char_civilian_large\\n\\n\\n\\n\\n\\n\\n\\n§W         김문수§!\\n\\n\\n§Y집권 정당: §!§G우리공화당§!"')
    L.append(' TFRKPHN_busan_seo:0 "\\n\\n\\n\\n                    §Y부산광역시장§!\\n\\n\\n                    §Y집권 정당§!\\n£GFX_TFRKPHN_gvp_seo_byung_soo\\n                    ' + ORP_LABEL + '\\n\\n\\n\\n\\n\\n\\n"')
    L.append(' TFRKPHN_gov_orp_tt:0 "시장과 도지사를 대통령이 임명합니다. 열일곱 시도의 단체장이 모두 §Y우리공화당§! 사람으로 바뀝니다."')
    wr('localisation/korean/TFRKPHN_gov_orp_l_korean.yml', '\n'.join(L) + '\n', bom=True)

def sloc():
    p = 'common/scripted_localisation/TFRKPHN_gov_scripted_loc.txt'; t = rk(p)
    if MARK not in t:
        nl = '\r\n' if '\r\n' in t else '\n'
        for box in ORP:
            a = f'\tname = GetTFRKPHNGov_{box}{nl}'; assert t.count(a) == 1, box
            t = t.replace(a, a + f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_orp {OFF} }} }} localization_key = TFRKPHN_gov_{box}_orp }}\t{MARK} 임명제{nl}')
        # 대구: 우공 루트 3파전 결과 (유영하, 이진숙, 김부겸)
        a = '\ttext = { trigger = { KOR = { has_country_flag = TFRKPHN_g6_3_p } } localization_key = TFRKPHN_gov_daegu_6p }'
        assert t.count(a) == 1
        t = t.replace(a, f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_jl_done has_country_flag = TFRKPHN_jl_w3_g }} }} localization_key = TFRKPHN_gov_daegu_jlg }}\t{MARK} 우공 루트 3파전{nl}'
                         f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_jl_done has_country_flag = TFRKPHN_jl_w3_t }} }} localization_key = TFRKPHN_gov_daegu_jlt }}{nl}'
                         f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_jl_done has_country_flag = TFRKPHN_jl_w3_o }} }} localization_key = TFRKPHN_gov_daegu_6d }}{nl}' + a)
        a = '\ttext = { localization_key = TFRKPHN_busan_cho_orig }'; assert t.count(a) == 1
        t = t.replace(a, f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_busan_seo }} }} localization_key = TFRKPHN_busan_seo }}\t{MARK} 서병수{nl}' + a)
        keep(p, t)
    p = 'common/scripted_localisation/TFRKPHN_gov_scripted_loc.txt'; t = rk(p)
    if MARK2 not in t:
        nl = '\r\n' if '\r\n' in t else '\n'
        for box, n in NUM.items():
            a = f'localization_key = TFRKPHN_gov_{box}_orp }}\t{MARK} 임명제{nl}'; assert t.count(a) == 1, box
            cond = f'has_country_flag = TFRKPHN_gov_jl_done NOT = {{ has_country_flag = TFRKPHN_gv{n}_g }} NOT = {{ has_country_flag = TFRKPHN_gv{n}_o }}'
            kp = f'TFRKPHN_gov_{box}_jlp'
            t = t.replace(a, a + f'\ttext = {{ trigger = {{ KOR = {{ {cond} has_country_flag = TFRKPHN_g6_{n}_p }} }} localization_key = {kp} }}\t{MARK2} 우공 루트 지방선거 결과 (날짜를 기다리지 않는다){nl}'
                               f'\ttext = {{ trigger = {{ KOR = {{ {cond} has_country_flag = TFRKPHN_g6_{n}_d }} }} localization_key = TFRKPHN_gov_{box}_6d }}{nl}')
        keep(p, t)
    p = 'common/scripted_localisation/TFRKPHN_mayor_scripted_loc.txt'; t = rk(p)
    if MARK not in t:
        nl = '\r\n' if '\r\n' in t else '\n'
        a = '\ttext = { localization_key = TFRKPHN_mayor_kim_jaesub_orig }'; assert t.count(a) == 1
        t = t.replace(a, f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_mayor_kms }} }} localization_key = TFRKPHN_mayor_kms_txt }}\t{MARK} 김문수{nl}' + a)
        keep(p, t)

SEOUL_CLR = 'KOR_seoul_city_mayor_reset_effect = yes clr_country_flag = TFRKPHN_mayor_chung clr_country_flag = TFRKPHN_mayor_yoon clr_country_flag = TFRKPHN_mayor_kimbm clr_country_flag = TFRKPHN_mayor_na clr_country_flag = TFRKPHN_mayor_kms'
BUSAN_CLR = 'KOR_busan_city_mayor_reset_effect = yes clr_country_flag = TFRKPHN_busan_han clr_country_flag = TFRKPHN_busan_seo'
REST = (4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17)
def effects():
    s = '# [안내] 우공 루트의 시장, 도지사 칸. tools/gov_orp.py 가 만든다.\n'
    s += f'TFRKPHN_gov_seoul_kms = {{\t# 서울시장 김문수 (본편의 김재섭 칸을 빌린다)\n\t{SEOUL_CLR}\n\tset_country_flag = KOR_seoul_mayor_kim_jaesub\n\tset_country_flag = TFRKPHN_mayor_kms\n}}\n'
    s += f'TFRKPHN_gov_busan_seo = {{\t# 부산시장 서병수 (본편의 조경태 칸을 빌린다)\n\t{BUSAN_CLR}\n\tset_country_flag = KOR_busan_mayor_cho_gyeongtae\n\tset_country_flag = TFRKPHN_busan_seo\n}}\n'
    s += '# 시도지사 임명제: 열일곱 시도를 우리공화당 사람으로\nTFRKPHN_gov_orp_apply = {\n\tset_country_flag = TFRKPHN_gov_orp\n\tTFRKPHN_gov_seoul_kms = yes\n\tTFRKPHN_gov_busan_seo = yes\n}\n'
    s += f'# 정권이 무너지면 임명된 사람들이 물러난다. 서울과 부산은 선거로 뽑혔던 무소속 시장 칸으로 돌린다\nTFRKPHN_gov_orp_end = {{\n\tclr_country_flag = TFRKPHN_gov_orp\n\tset_country_flag = TFRKPHN_gov_orp_off\n\t{SEOUL_CLR}\n\tset_country_flag = KOR_seoul_mayor_oh_sehoon\n\t{BUSAN_CLR}\n\tset_country_flag = KOR_busan_mayor_park_hyeongjoon\n}}\n'
    s += '# 우공 루트 지방선거(서울 부산 대구 3파전, 나머지는 보수 단일 후보 대 민주당) 결과를 상자에 적는다\nTFRKPHN_gov_jl_apply = {\n\tset_country_flag = TFRKPHN_gov_jl_done\n'
    s += '\tif = { limit = { NOT = { has_country_flag = TFRKPHN_gov_orp } }\n'
    s += '\t\tif = { limit = { has_country_flag = TFRKPHN_jl_w1_g } TFRKPHN_gov_seoul_kms = yes }\n'
    s += f'\t\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jl_w1_t }} {SEOUL_CLR} set_country_flag = KOR_seoul_mayor_oh_sehoon }}\n'
    s += f'\t\telse = {{ {SEOUL_CLR} set_country_flag = KOR_seoul_mayor_jeong_wonoh }}\n'
    s += '\t\tif = { limit = { has_country_flag = TFRKPHN_jl_w2_g } TFRKPHN_gov_busan_seo = yes }\n'
    s += f'\t\telse_if = {{ limit = {{ has_country_flag = TFRKPHN_jl_w2_t }} {BUSAN_CLR} set_country_flag = KOR_busan_mayor_park_hyeongjoon }}\n'
    s += f'\t\telse = {{ {BUSAN_CLR} set_country_flag = KOR_busan_mayor_jeon_jaesoo }}\n\t}}\n'
    for n in REST:
        s += (f'\tif = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_g6_{n}_p }} NOT = {{ has_country_flag = TFRKPHN_g6_{n}_d }} }}\n'
              f'\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_l6_v{n} > 49.9 }} }} set_country_flag = TFRKPHN_g6_{n}_p }} else = {{ set_country_flag = TFRKPHN_g6_{n}_d }}\n\t}}\n')
    return s + '}\n'

ON = f'''# [안내] 우공 루트의 시장, 도지사 칸: 지방선거 결과와 임명제를 상자에 반영한다. tools/gov_orp.py 가 만든다.
on_actions = {{
	on_daily_KOR = {{
		effect = {{
			# 우공 루트 지방선거가 끝났는데 상자에 결과가 없으면 적는다 (예전 저장 포함)
			if = {{ limit = {{ has_country_flag = TFRKPHN_l6_jo has_country_flag = TFRKPHN_jl_res_sent NOT = {{ has_country_flag = TFRKPHN_gov_jl_done }} }} TFRKPHN_gov_jl_apply = yes }}
			# 임명제 중점을 이미 찍은 저장
			if = {{ limit = {{ has_completed_focus = TFRKPHN_cho_23 NOT = {{ has_country_flag = TFRKPHN_gov_orp }} NOT = {{ has_country_flag = TFRKPHN_gov_orp_off }} {OFF} }} TFRKPHN_gov_orp_apply = yes }}
			if = {{ limit = {{ has_country_flag = TFRKPHN_gov_orp OR = {{ has_country_flag = TFRKPHN_kjt_fallen has_country_flag = TFRKPHN_hjr_formed }} }} TFRKPHN_gov_orp_end = yes }}
		}}
	}}
}}
'''

def focus():
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; t = rd(p)
    m = re.search(r'\n\t\tid = TFRKPHN_cho_23\s*\n', t); e = t.find('\n\tfocus = {', m.end())
    blk = t[m.start():e]
    if MARK in blk: return 0
    a = '\t\tcompletion_reward = {\n'; assert blk.count(a) == 1
    blk = blk.replace(a, a + f'\t\t\tcustom_effect_tooltip = TFRKPHN_gov_orp_tt\t{MARK}\n\t\t\thidden_effect = {{ TFRKPHN_gov_orp_apply = yes }}\n', 1)
    wr(p, t[:m.start()] + blk + t[e:]); return 1

if __name__ == '__main__':
    frames(); loc(); sloc()
    wr('common/scripted_effects/TFRKPHN_gov_orp_scripted_effects.txt', effects())
    wr('common/on_actions/TFRKPHN_gov_orp_on_actions.txt', ON)
    print('ok', focus())
