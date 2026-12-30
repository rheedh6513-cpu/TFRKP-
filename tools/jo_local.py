# 우공 루트 지방선거 3파전 (2026-12-03, 사용자 "이렇게 하자": 기존 지방선거 상황실에 셋째 후보를 얹는다).
# 기존 2026 지방선거 상황실(le26)을 그대로 쓰고, 깃발 TFRKPHN_l6_jo 가 있을 때만 서울, 부산, 대구가 3파전이 된다.
#   셋째 후보 지지 TFRKPHN_jl_t1~3. 야당 = 100 - 여당 - 셋째. 3파전 자리는 셋 가운데 가장 많이 얻은 사람이 이긴다.
#   딱지 띠 넷째 칸(보라) = 셋째 우세, 땅 그림 13번째 칸(보라) = 셋째 우세.
# 사건 7404(공고, 「두 번째 임기」 20일 뒤), 7405(개표 방송). 한 번만 고친다 (# jo_local 표시).
import os, re
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# jo_local'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
G = 'gfx/interface/TFRKPHN_le26/'
PURPLE = (150, 90, 190)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(n): return ImageFont.truetype(FONT, n, index=1)

# ---------------------------------------------------------------- 그림
def pics():
    # 땅 그림 서울, 부산, 대구에 13번째 칸(보라)을 붙인다
    for n in (1, 2, 3):
        p = R + G + f'TFRKPHN_l6_r{n}.png'
        im = Image.open(p).convert('RGBA')
        fw = {1: 37, 2: 44, 3: 36}[n]
        if im.width != fw * 12: continue	# 이미 칸을 붙였다 (tri_local.py 가 14칸까지 늘린다)
        src = im.crop((6 * fw, 0, 7 * fw, im.height))
        lum = src.convert('L')
        new = Image.new('RGBA', src.size)
        px, lp, sp = new.load(), lum.load(), src.load()
        for y in range(src.height):
            for x in range(src.width):
                a = sp[x, y][3]
                k = 0.55 + 0.45 * lp[x, y] / 255
                px[x, y] = (int(PURPLE[0] * k), int(PURPLE[1] * k), int(PURPLE[2] * k), a)
        out = Image.new('RGBA', (fw * 13, im.height)); out.paste(im, (0, 0)); out.paste(new, (fw * 12, 0))
        out.save(p)
    # 딱지 띠 넷째 칸
    p = R + G + 'TFRKPHN_l6_stripe.png'
    im = Image.open(p).convert('RGBA')
    if im.width == 12:
        out = Image.new('RGBA', (16, im.height)); out.paste(im, (0, 0))
        ImageDraw.Draw(out).rectangle((12, 0, 15, im.height - 1), fill=PURPLE + (255,))
        out.save(p)
    os.makedirs(R + G + 'jo', exist_ok=True)
    def save(img, name): img.save(R + G + 'jo/' + name + '.png')
    # 셋째 숫자 상자
    im = Image.new('RGBA', (28, 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 27, 19), 3, fill=(50, 44, 60, 255), outline=PURPLE + (255,), width=1); save(im, 'tbox')
    # 위쪽 범례 덮개
    im = Image.new('RGBA', (424, 36), (24, 26, 32, 255)); d = ImageDraw.Draw(im)
    for i, c in enumerate([(200, 40, 40), (130, 130, 138), (40, 90, 200), PURPLE]):
        x = 8 + i * 104; d.rectangle((x, 8, x + 6, 28), fill=c + (255,))
    save(im, 'legend')
    # 아래쪽 안내 덮개
    save(Image.new('RGBA', (404, 80), (24, 26, 32, 255)), 'footer')
    # 오른쪽 후보 칸 (세 사람)
    im = Image.new('RGBA', (416, 124), (20, 22, 28, 255)); d = ImageDraw.Draw(im)
    for i, c in enumerate([(200, 40, 40), PURPLE, (40, 90, 200)]):
        x0 = 8 + i * 136; d.rectangle((x0, 4, x0 + 62, 88), fill=(45, 45, 52, 255), outline=c + (255,), width=2)
    save(im, 'panel')
    # 세 갈래 막대: 보라 바탕 + 왼쪽부터 빨강(21칸) + 오른쪽부터 파랑(21칸)
    save(Image.new('RGBA', (400, 8), PURPLE + (255,)), 'barp')
    r = Image.new('RGBA', (400 * 21, 8), (0, 0, 0, 0)); b = Image.new('RGBA', (400 * 21, 8), (0, 0, 0, 0))
    dr, db = ImageDraw.Draw(r), ImageDraw.Draw(b)
    for k in range(21):
        w = 20 * k
        if w: dr.rectangle((k * 400, 0, k * 400 + w - 1, 7), fill=(200, 40, 40, 255)); db.rectangle((k * 400 + 400 - w, 0, k * 400 + 399, 7), fill=(40, 90, 200, 255))
    save(r, 'barr'); save(b, 'barb')
    # 행동 단추 둘 (글자를 그림에 넣는다, 기존 행동 단추와 같은 방식)
    for name, t1, t2 in (('uni', '단일화 협상', '정치력 40, 셋째 표 일부를 우공으로'), ('ral', '보수 결집 호소', '광장 열기 10, 셋째 -3 / 우공 +2')):
        im = Image.new('RGBA', (188 * 2, 36), (0, 0, 0, 0))
        for k, (fill, out) in enumerate((((70, 55, 30), (220, 180, 90)), ((95, 75, 40), (255, 215, 120)))):
            d = ImageDraw.Draw(im); x = k * 188
            d.rounded_rectangle((x, 0, x + 187, 35), 4, fill=fill + (255,), outline=out + (255,), width=2)
            d.text((x + 8, 1), t1, font=F(13), fill=(255, 225, 150)); d.text((x + 8, 18), t2, font=F(10), fill=(225, 225, 225))
        save(im, name)
    im = Image.new('RGBA', (228, 44), (32, 35, 41, 255)); d = ImageDraw.Draw(im)
    d.text((0, -2), '권성동', font=F(19), fill=(240, 240, 240)); d.text((0, 24), '보수 단일', font=F(13), fill=(230, 185, 60))
    d.text((228, -2), '우상호', font=F(19), fill=(240, 240, 240), anchor='ra'); d.text((228, 24), '도전', font=F(13), fill=(170, 170, 180), anchor='ra')
    save(im, 'cand10')

# ---------------------------------------------------------------- 화면
GFX = '''	# 우공 루트 3파전 (jo_local.py)
	spriteType = { name = "GFX_TFRKPHN_jl_tbox" texturefile = "gfx/interface/TFRKPHN_le26/jo/tbox.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_legend" texturefile = "gfx/interface/TFRKPHN_le26/jo/legend.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_footer" texturefile = "gfx/interface/TFRKPHN_le26/jo/footer.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_panel" texturefile = "gfx/interface/TFRKPHN_le26/jo/panel.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_barp" texturefile = "gfx/interface/TFRKPHN_le26/jo/barp.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_barr" texturefile = "gfx/interface/TFRKPHN_le26/jo/barr.png" noOfFrames = 21 }
	spriteType = { name = "GFX_TFRKPHN_jl_barb" texturefile = "gfx/interface/TFRKPHN_le26/jo/barb.png" noOfFrames = 21 }
	spriteType = { name = "GFX_TFRKPHN_jl_uni" texturefile = "gfx/interface/TFRKPHN_le26/jo/uni.png" noOfFrames = 2 }
	spriteType = { name = "GFX_TFRKPHN_jl_ral" texturefile = "gfx/interface/TFRKPHN_le26/jo/ral.png" noOfFrames = 2 }
	spriteType = { name = "GFX_TFRKPHN_jl_face_seo" texturefile = "gfx/leaders/KOR/TFRKPHN_seo_byung_soo.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_face_yyh" texturefile = "gfx/leaders/KOR/TFRKPHN_yoo_young_ha.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_face_ljs" texturefile = "gfx/leaders/KOR/TFRKPHN_lee_jin_sook.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_face_ksd" texturefile = "gfx/leaders/KOR/TFRKPHN_kwon_seong_dong.png" }
	spriteType = { name = "GFX_TFRKPHN_jl_cand10" texturefile = "gfx/interface/TFRKPHN_le26/jo/cand10.png" }
'''
CHIP = {1: (100, 139), 2: (359, 420), 3: (290, 331)}
def gui_add():
    L = ['\t\t# 우공 루트 3파전 (jo_local.py). 깃발 TFRKPHN_l6_jo 가 있을 때만 보인다.']
    for n, (x, y) in CHIP.items():
        L.append(f'\t\ticonType = {{ name = "TFRKPHN_jl_tb{n}" position = {{ x = {x + 100} y = {y + 1} }} spriteType = "GFX_TFRKPHN_jl_tbox" alwaystransparent = yes }}')
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jl_t{n}" position = {{ x = {x + 100} y = {y + 2} }} text = "TFRKPHN_jl_t{n}" font = "hoi_16mbs" format = right maxWidth = 25 maxHeight = 20 alwaystransparent = yes }}')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_legend" position = { x = 520 y = 8 } spriteType = "GFX_TFRKPHN_jl_legend" alwaystransparent = yes }')
    for i, k in enumerate(('cr', 'cg', 'cb', 'ct')):
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jl_lg_{k}" position = {{ x = {520 + 8 + i * 104 + 12} y = 16 }} text = "TFRKPHN_jl_lg_{k}" font = "hoi_16mbs" maxWidth = 92 maxHeight = 20 alwaystransparent = yes }}')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_footer" position = { x = 574 y = 536 } spriteType = "GFX_TFRKPHN_jl_footer" alwaystransparent = yes }')
    L.append('\t\tinstantTextBoxType = { name = "TFRKPHN_jl_foot1" position = { x = 578 y = 580 } text = "TFRKPHN_jl_foot1" font = "hoi_16mbs" maxWidth = 400 maxHeight = 20 alwaystransparent = yes }')
    L.append('\t\tinstantTextBoxType = { name = "TFRKPHN_jl_foot2" position = { x = 578 y = 598 } text = "TFRKPHN_jl_foot2" font = "hoi_16mbs" maxWidth = 400 maxHeight = 20 alwaystransparent = yes }')
    L.append('\t\tbuttonType = { name = "TFRKPHN_jl_uni" position = { x = 578 y = 540 } spriteType = "GFX_TFRKPHN_jl_uni" pdx_tooltip = "TFRKPHN_jl_uni_tt" clicksound = click_default }')
    L.append('\t\tbuttonType = { name = "TFRKPHN_jl_ral" position = { x = 772 y = 540 } spriteType = "GFX_TFRKPHN_jl_ral" pdx_tooltip = "TFRKPHN_jl_ral_tt" clicksound = click_default }')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_cand10" position = { x = 656 y = 122 } spriteType = "GFX_TFRKPHN_jl_cand10" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_pg10" position = { x = 578 y = 122 } spriteType = "GFX_TFRKPHN_jl_face_ksd" scale = 0.45 pdx_tooltip = "TFRKPHN_jl_bio_g10" }')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_panel" position = { x = 574 y = 118 } spriteType = "GFX_TFRKPHN_jl_panel" alwaystransparent = yes }')
    face = {'A': {1: 'GFX_portrait_KOR_kim_moon_soo_char_civilian_large', 2: 'GFX_TFRKPHN_jl_face_seo', 3: 'GFX_TFRKPHN_jl_face_yyh'},
            'B': {1: 'GFX_TFRKPHN_l6_pg1', 2: 'GFX_TFRKPHN_l6_pg2', 3: 'GFX_TFRKPHN_jl_face_ljs'},
            'C': {1: 'GFX_TFRKPHN_l6_po1', 2: 'GFX_TFRKPHN_l6_po2', 3: 'GFX_TFRKPHN_l6_po3'}}
    bio = {'A': {1: 'TFRKPHN_jl_bio_a1', 2: 'TFRKPHN_jl_bio_a2', 3: 'TFRKPHN_jl_bio_a3'},
           'B': {1: 'TFRKPHN_jl_bio_b1', 2: 'TFRKPHN_jl_bio_b2', 3: 'TFRKPHN_jl_bio_b3'},
           'C': {1: 'TFRKPHN_l6_bio_o1', 2: 'TFRKPHN_l6_bio_o2', 3: 'TFRKPHN_l6_bio_o3'}}
    for i, s in enumerate('ABC'):
        x0 = 582 + i * 136
        for n in (1, 2, 3):
            L.append(f'\t\ticonType = {{ name = "TFRKPHN_jl_p{s}{n}" position = {{ x = {x0 + 2} y = 124 }} spriteType = "{face[s][n]}" scale = 0.38 pdx_tooltip = "{bio[s][n]}" }}')
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jl_n{s}" position = {{ x = {x0 + 68} y = 126 }} text = "TFRKPHN_jl_n{s}" font = "hoi_16mbs" maxWidth = 66 maxHeight = 20 alwaystransparent = yes }}')
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jl_q{s}" position = {{ x = {x0 + 68} y = 146 }} text = "TFRKPHN_jl_q{s}" font = "hoi_16mbs" maxWidth = 66 maxHeight = 20 alwaystransparent = yes }}')
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jl_s{s}" position = {{ x = {x0 + 68} y = 168 }} text = "TFRKPHN_jl_s{s}" font = "hoi_18mbs" maxWidth = 66 maxHeight = 22 alwaystransparent = yes }}')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_barp" position = { x = 582 y = 212 } spriteType = "GFX_TFRKPHN_jl_barp" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_barr" position = { x = 582 y = 212 } spriteType = "GFX_TFRKPHN_jl_barr" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jl_barb" position = { x = 582 y = 212 } spriteType = "GFX_TFRKPHN_jl_barb" alwaystransparent = yes }')
    L.append('\t\tinstantTextBoxType = { name = "TFRKPHN_jl_capt" position = { x = 582 y = 222 } text = "TFRKPHN_jl_capt" font = "hoi_16mbs" format = centre maxWidth = 400 maxHeight = 20 alwaystransparent = yes }')
    return '\n'.join(L) + '\n'

SG_PROPS = '''			TFRKPHN_jl_barr = { frame = TFRKPHN_jl_rf }	''' + MARK + '''
			TFRKPHN_jl_barb = { frame = TFRKPHN_jl_bf }
'''
SG_EFF = '''			TFRKPHN_jl_uni_click = { add_political_power = -40 TFRKPHN_jl_uni = yes }	''' + MARK + '''
			TFRKPHN_jl_ral_click = { TFRKPHN_jl_ral = yes }
'''
J = 'has_country_flag = TFRKPHN_l6_jo'
SEL3 = 'check_variable = { TFRKPHN_l6_sel < 3.5 }'
def sg_trig():
    L = [f'\t\t\t# 우공 루트 3파전 (jo_local.py)']
    for n in (1, 2, 3):
        L.append(f'\t\t\tTFRKPHN_jl_tb{n}_visible = {{ {J} }}')
        L.append(f'\t\t\tTFRKPHN_jl_t{n}_visible = {{ {J} }}')
    L.append(f'\t\t\tTFRKPHN_jl_cand10_visible = {{ {J} check_variable = {{ TFRKPHN_l6_sel = 10 }} }}')
    L.append(f'\t\t\tTFRKPHN_jl_pg10_visible = {{ {J} check_variable = {{ TFRKPHN_l6_sel = 10 }} }}')
    for k in ('legend', 'lg_cr', 'lg_cg', 'lg_cb', 'lg_ct', 'footer', 'foot1', 'foot2'):
        L.append(f'\t\t\tTFRKPHN_jl_{k}_visible = {{ {J} }}')
    for k in ('panel', 'nA', 'nB', 'nC', 'qA', 'qB', 'qC', 'sA', 'sB', 'sC', 'barp', 'barr', 'barb', 'capt', 'uni', 'ral'):
        L.append(f'\t\t\tTFRKPHN_jl_{k}_visible = {{ {J} {SEL3} }}')
    for s in 'ABC':
        for n in (1, 2, 3):
            L.append(f'\t\t\tTFRKPHN_jl_p{s}{n}_visible = {{ {J} check_variable = {{ TFRKPHN_l6_sel = {n} }} }}')
    L.append(f'\t\t\tTFRKPHN_jl_uni_click_enabled = {{ NOT = {{ has_country_flag = TFRKPHN_l6_done }} has_political_power > 39.9 check_variable = {{ TFRKPHN_jl_tsel > 3.9 }} check_variable = {{ TFRKPHN_jl_unisel = 0 }} }}')
    L.append(f'\t\t\tTFRKPHN_jl_ral_click_enabled = {{ NOT = {{ has_country_flag = TFRKPHN_l6_done }} has_variable = TFRKPHN_cr check_variable = {{ TFRKPHN_cr > 9.9 }} check_variable = {{ TFRKPHN_jl_tsel > 0.9 }} check_variable = {{ TFRKPHN_jl_ralsel < 1.5 }} }}')
    return '\n'.join(L) + '\n'

# ---------------------------------------------------------------- 계산
def per(n, body): return ''.join(body.replace('#', str(n)) for _ in [0])
SE = '''# [안내] 우공 루트 지방선거 3파전의 계산. tools/jo_local.py 가 만든다.
# 자리 1 서울, 2 부산, 3 대구. TFRKPHN_l6_v# = 우공 지지, TFRKPHN_jl_t# = 셋째(무소속) 지지, 야당 = 100 - 둘.
TFRKPHN_jl_start = {
	TFRKPHN_l6_start = yes
	set_country_flag = TFRKPHN_l6_jo
	set_variable = { TFRKPHN_l6_sign = 1 }
	set_variable = { TFRKPHN_l6_neg = -1 }
	set_country_flag = TFRKPHN_l6_ppp_rules
	set_variable = { TFRKPHN_l6_sel = 1 }
	set_variable = { TFRKPHN_l6_v1 = 32 } set_variable = { TFRKPHN_jl_t1 = 30 }
	set_variable = { TFRKPHN_l6_v2 = 33 } set_variable = { TFRKPHN_jl_t2 = 31 }
	set_variable = { TFRKPHN_l6_v3 = 42 } set_variable = { TFRKPHN_jl_t3 = 14 }
	set_variable = { TFRKPHN_l6_n1 = 0 } set_variable = { TFRKPHN_l6_n2 = 0 } set_variable = { TFRKPHN_l6_n3 = 0 }
	set_variable = { TFRKPHN_jl_uni1 = 0 } set_variable = { TFRKPHN_jl_uni2 = 0 } set_variable = { TFRKPHN_jl_uni3 = 0 }
	set_variable = { TFRKPHN_jl_ral1 = 0 } set_variable = { TFRKPHN_jl_ral2 = 0 } set_variable = { TFRKPHN_jl_ral3 = 0 }
	# 조원진 정부의 성적표: 한 줄마다 3파전 자리에서 셋째 표 1.5가 우공으로, 다른 자리는 우공 +0.5
	if = { limit = { has_variable = TFRKPHN_cho_rec }
		set_temp_variable = { jl_r = TFRKPHN_cho_rec } multiply_temp_variable = { jl_r = 1.5 }
		add_to_variable = { TFRKPHN_l6_v1 = jl_r } subtract_from_variable = { TFRKPHN_jl_t1 = jl_r }
		add_to_variable = { TFRKPHN_l6_v2 = jl_r } subtract_from_variable = { TFRKPHN_jl_t2 = jl_r }
		add_to_variable = { TFRKPHN_l6_v3 = jl_r } subtract_from_variable = { TFRKPHN_jl_t3 = jl_r }
		set_temp_variable = { jl_a = TFRKPHN_cho_rec } multiply_temp_variable = { jl_a = 0.5 }
		TFRKPHN_jl_all = yes
	}
	# 보궐선거 대승(7403)
	if = { limit = { has_country_flag = TFRKPHN_cho_byelec_won } set_temp_variable = { jl_a = 2 } TFRKPHN_jl_all = yes add_to_variable = { TFRKPHN_l6_v1 = 2 } add_to_variable = { TFRKPHN_l6_v2 = 2 } add_to_variable = { TFRKPHN_l6_v3 = 2 } }
	# 광장 열기: 50에서 10마다 1
	if = { limit = { has_variable = TFRKPHN_cr }
		set_temp_variable = { jl_a = TFRKPHN_cr } subtract_from_temp_variable = { jl_a = 50 } divide_temp_variable = { jl_a = 10 }
		TFRKPHN_jl_all = yes
		add_to_variable = { TFRKPHN_l6_v1 = jl_a } add_to_variable = { TFRKPHN_l6_v2 = jl_a } add_to_variable = { TFRKPHN_l6_v3 = jl_a }
	}
	round_variable = TFRKPHN_l6_v1 round_variable = TFRKPHN_l6_v2 round_variable = TFRKPHN_l6_v3
	round_variable = TFRKPHN_jl_t1 round_variable = TFRKPHN_jl_t2 round_variable = TFRKPHN_jl_t3
	TFRKPHN_l6_draw = yes
}
TFRKPHN_jl_all = {	# 3파전이 아닌 자리 모두에 jl_a 를 더한다
''' + ''.join(f'\tadd_to_variable = {{ TFRKPHN_l6_v{n} = jl_a }} round_variable = TFRKPHN_l6_v{n}\n' for n in range(4, 18)) + '''}
# 기존 계산(TFRKPHN_l6_draw) 끝에 불린다: 3파전 자리의 땅 색, 띠 색, 판세 수를 다시 셈한다
TFRKPHN_jl_draw = {
	set_variable = { TFRKPHN_l6_ct = 0 }
	set_variable = { TFRKPHN_jl_tsel = 0 } set_variable = { TFRKPHN_jl_unisel = 1 } set_variable = { TFRKPHN_jl_ralsel = 9 }
''' + ''.join(f'''	clamp_variable = {{ var = TFRKPHN_jl_t{n} min = 0 max = 60 }}
	set_variable = {{ TFRKPHN_jl_o{n} = 100 }} subtract_from_variable = {{ TFRKPHN_jl_o{n} = TFRKPHN_l6_v{n} }} subtract_from_variable = {{ TFRKPHN_jl_o{n} = TFRKPHN_jl_t{n} }}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_c{n} = 1 }} }} add_to_variable = {{ TFRKPHN_l6_cr = -1 }} }}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_c{n} = 2 }} }} add_to_variable = {{ TFRKPHN_l6_cg = -1 }} }}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_c{n} = 3 }} }} add_to_variable = {{ TFRKPHN_l6_cb = -1 }} }}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_jl_t{n} > TFRKPHN_l6_v{n} }} check_variable = {{ TFRKPHN_jl_t{n} > TFRKPHN_jl_o{n} }} }}
		set_variable = {{ TFRKPHN_l6_f{n} = 13 }} set_variable = {{ TFRKPHN_l6_c{n} = 4 }} add_to_variable = {{ TFRKPHN_l6_ct = 1 }}
	}}
	else = {{
		set_temp_variable = {{ jl_d = TFRKPHN_l6_v{n} }} subtract_from_temp_variable = {{ jl_d = TFRKPHN_jl_o{n} }}
		set_temp_variable = {{ jl_k = jl_d }} if = {{ limit = {{ check_variable = {{ jl_k < 0 }} }} multiply_temp_variable = {{ jl_k = -1 }} }}
		divide_temp_variable = {{ jl_k = 4 }} round_temp_variable = jl_k clamp_temp_variable = {{ var = jl_k min = 0 max = 5 }}
		if = {{ limit = {{ check_variable = {{ jl_d > 0 }} }} set_variable = {{ TFRKPHN_l6_f{n} = 7 }} add_to_variable = {{ TFRKPHN_l6_f{n} = jl_k }} }}
		else = {{ set_variable = {{ TFRKPHN_l6_f{n} = 6 }} subtract_from_variable = {{ TFRKPHN_l6_f{n} = jl_k }} }}
		if = {{ limit = {{ check_variable = {{ jl_d > 2.5 }} }} set_variable = {{ TFRKPHN_l6_c{n} = 1 }} add_to_variable = {{ TFRKPHN_l6_cr = 1 }} }}
		else_if = {{ limit = {{ check_variable = {{ jl_d < -2.5 }} }} set_variable = {{ TFRKPHN_l6_c{n} = 3 }} add_to_variable = {{ TFRKPHN_l6_cb = 1 }} }}
		else = {{ set_variable = {{ TFRKPHN_l6_c{n} = 2 }} add_to_variable = {{ TFRKPHN_l6_cg = 1 }} }}
	}}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_sel = {n} }} }}
		set_variable = {{ TFRKPHN_jl_sv = TFRKPHN_l6_v{n} }} set_variable = {{ TFRKPHN_jl_st = TFRKPHN_jl_t{n} }} set_variable = {{ TFRKPHN_jl_so = TFRKPHN_jl_o{n} }}
		set_variable = {{ TFRKPHN_jl_tsel = TFRKPHN_jl_t{n} }} set_variable = {{ TFRKPHN_jl_unisel = TFRKPHN_jl_uni{n} }} set_variable = {{ TFRKPHN_jl_ralsel = TFRKPHN_jl_ral{n} }}
	}}
''' for n in (1, 2, 3)) + '''	set_variable = { TFRKPHN_jl_sum = TFRKPHN_jl_sv } add_to_variable = { TFRKPHN_jl_sum = TFRKPHN_jl_st }
	set_variable = { TFRKPHN_jl_rf = TFRKPHN_jl_sv } divide_variable = { TFRKPHN_jl_rf = 5 } round_variable = TFRKPHN_jl_rf add_to_variable = { TFRKPHN_jl_rf = 1 } clamp_variable = { var = TFRKPHN_jl_rf min = 1 max = 21 }
	set_variable = { TFRKPHN_jl_bf = TFRKPHN_jl_so } divide_variable = { TFRKPHN_jl_bf = 5 } round_variable = TFRKPHN_jl_bf add_to_variable = { TFRKPHN_jl_bf = 1 } clamp_variable = { var = TFRKPHN_jl_bf min = 1 max = 21 }
}
# 단일화 협상: 열에 여섯은 셋째 표의 육 할이 우공으로 온다. 깨지면 셋째가 버틴다
TFRKPHN_jl_uni = {
''' + ''.join(f'''	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_sel = {n} }} }}
		set_variable = {{ TFRKPHN_jl_uni{n} = 1 }}
		random_list = {{
			60 = {{ set_temp_variable = {{ jl_m = TFRKPHN_jl_t{n} }} multiply_temp_variable = {{ jl_m = 0.6 }} round_temp_variable = jl_m add_to_variable = {{ TFRKPHN_l6_v{n} = jl_m }} subtract_from_variable = {{ TFRKPHN_jl_t{n} = jl_m }} set_country_flag = TFRKPHN_jl_uni_ok{n} custom_effect_tooltip = TFRKPHN_jl_uni_ok_tt set_variable = {{ TFRKPHN_jl_useat = {n} }} country_event = tfrkphn.7407 }}
			40 = {{ add_to_variable = {{ TFRKPHN_jl_t{n} = 2 }} add_to_variable = {{ TFRKPHN_l6_v{n} = -1 }} custom_effect_tooltip = TFRKPHN_jl_uni_fail_tt set_variable = {{ TFRKPHN_jl_useat = {n} }} country_event = tfrkphn.7408 }}
		}}
	}}
''' for n in (1, 2, 3)) + '''	TFRKPHN_l6_draw = yes
}
# 보수 결집 호소: 광장 열기 10을 쓴다. 셋째 -3, 우공 +2 (나머지 1은 야당으로)
TFRKPHN_jl_ral = {
	add_to_variable = { TFRKPHN_cr = -10 } TFRKPHN_cr_refresh = yes
''' + ''.join(f'''	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_sel = {n} }} }} add_to_variable = {{ TFRKPHN_jl_ral{n} = 1 }} add_to_variable = {{ TFRKPHN_jl_t{n} = -3 }} add_to_variable = {{ TFRKPHN_l6_v{n} = 2 }} }}
''' for n in (1, 2, 3)) + '''	TFRKPHN_l6_draw = yes
}
# 무소속과 민주당의 단일화 (2026-12-03 사용자 "오세훈 이진숙 박형준이 표가 너무 낮을경우 민주당과 단일화 이벤트, 35퍼 아래면").
# 선거 20일 전에 한 번 본다. 우공과 단일화하지 않은 자리에서 무소속이 35 아래면 물러나고, 그 표의 7할은 민주당, 3할은 우공으로
TFRKPHN_jl_dcheck = {
	set_country_flag = TFRKPHN_jl_dchecked
	set_variable = { TFRKPHN_jl_dn = 0 }
''' + ''.join(f'''	if = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_jl_uni_ok{n} }} check_variable = {{ TFRKPHN_jl_t{n} < 35 }} check_variable = {{ TFRKPHN_jl_t{n} > 0.5 }} }}
		set_temp_variable = {{ jl_m = TFRKPHN_jl_t{n} }} multiply_temp_variable = {{ jl_m = 0.3 }} round_temp_variable = jl_m add_to_variable = {{ TFRKPHN_l6_v{n} = jl_m }}
		set_variable = {{ TFRKPHN_jl_t{n} = 0 }} set_country_flag = TFRKPHN_jl_dun{n} add_to_variable = {{ TFRKPHN_jl_dn = 1 }}
	}}
''' for n in (1, 2, 3)) + '''	TFRKPHN_l6_draw = yes
	if = { limit = { check_variable = { TFRKPHN_jl_dn > 0.5 } } country_event = { id = tfrkphn.7419 } }
}
# 개표 (날짜가 아니라 남은 날이 0이 되면)
TFRKPHN_jl_count = {
	set_country_flag = TFRKPHN_l6_done
	clr_country_flag = TFRKPHN_l6_on
	TFRKPHN_jl_tally = yes
}
# 승패를 세고 개표 방송을 띄운다. 개표가 다른 길로 끝나 방송이 안 뜬 경우에도 on_action 이 이것을 다시 부른다 (2026-12-03 사용자 "지방선거 결과가 안뜨는 버그")
TFRKPHN_jl_tally = {
	set_country_flag = TFRKPHN_jl_res_sent
	log = "[TFRKPHN] jo_local tally: v1=[?TFRKPHN_l6_v1] t1=[?TFRKPHN_jl_t1] days=[?TFRKPHN_l6_days]"
	TFRKPHN_l6_draw = yes
	set_variable = { TFRKPHN_jl_wg = 0 } set_variable = { TFRKPHN_jl_wt = 0 } set_variable = { TFRKPHN_jl_wo = 0 }
''' + ''.join(f'''	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_c{n} = 4 }} }} set_country_flag = TFRKPHN_jl_w{n}_t add_to_variable = {{ TFRKPHN_jl_wt = 1 }} }}
	else_if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_v{n} > TFRKPHN_jl_o{n} }} }} set_country_flag = TFRKPHN_jl_w{n}_g add_to_variable = {{ TFRKPHN_jl_wg = 1 }} }}
	else = {{ set_country_flag = TFRKPHN_jl_w{n}_o add_to_variable = {{ TFRKPHN_jl_wo = 1 }} }}
''' for n in (1, 2, 3)) + ''.join(f'''	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_v{n} > 49.9 }} }} add_to_variable = {{ TFRKPHN_jl_wg = 1 }} }} else = {{ add_to_variable = {{ TFRKPHN_jl_wo = 1 }} }}
''' for n in (4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17)) + '''	set_variable = { TFRKPHN_l6_wins = TFRKPHN_jl_wg }
	TFRKPHN_gov_jl_apply = yes	# 방송 선택지의 여당 단체장 보너스가 결과를 보도록 상자부터 적는다
	country_event = { id = tfrkphn.7405 }
}
'''

ON = '''# [안내] 우공 루트 지방선거 3파전: 남은 날이 0이 되면 개표. tools/jo_local.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_l6_jo has_variable = TFRKPHN_l6_days check_variable = { TFRKPHN_l6_days < 0.5 } NOT = { has_country_flag = TFRKPHN_l6_done } } TFRKPHN_jl_count = yes }
			if = { limit = { has_country_flag = TFRKPHN_l6_jo has_country_flag = TFRKPHN_l6_done NOT = { has_country_flag = TFRKPHN_jl_res_sent } NOT = { has_variable = TFRKPHN_jl_wg } } clr_country_flag = TFRKPHN_l6_on TFRKPHN_jl_tally = yes }	# 다른 길로 개표가 끝났으면 우공 개표 방송을 띄운다
			if = { limit = { has_country_flag = TFRKPHN_l6_jo has_variable = TFRKPHN_l6_days check_variable = { TFRKPHN_l6_days < 20.5 } NOT = { has_country_flag = TFRKPHN_jl_dchecked } NOT = { has_country_flag = TFRKPHN_l6_done } } TFRKPHN_jl_dcheck = yes }	# 무소속과 민주당의 단일화
		}
	}
}
'''

EV = '''# [안내] 우공 루트 지방선거 (7404 공고, 7405 개표 방송). tools/jo_local.py 가 만든다. 글은 Claude 가 씀.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7404
	title = tfrkphn.7404.t
	desc = tfrkphn.7404.d
	picture = GFX_TFRKPHN_le26_6751
	is_triggered_only = yes
	trigger = { NOT = { has_country_flag = TFRKPHN_l6_started } NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }
	option = {
		name = tfrkphn.7404.a
		custom_effect_tooltip = TFRKPHN_jl_start_tt
		hidden_effect = { TFRKPHN_jl_start = yes }
	}
}
country_event = {	# 단일화 성사 (단일화 협상 단추)
	id = tfrkphn.7407
	title = tfrkphn.7407.t
	desc = tfrkphn.7407.d
	picture = GFX_TFRKPHN_le26_6751
	is_triggered_only = yes
	option = { name = tfrkphn.7407.a }
}
country_event = {	# 단일화 결렬
	id = tfrkphn.7408
	title = tfrkphn.7408.t
	desc = tfrkphn.7408.d
	picture = GFX_TFRKPHN_le26_6751
	is_triggered_only = yes
	option = { name = tfrkphn.7408.a }
}
country_event = {	# 무소속과 민주당의 단일화 (선거 20일 전)
	id = tfrkphn.7419
	title = tfrkphn.7419.t
	desc = tfrkphn.7419.d
	picture = GFX_TFRKPHN_le26_6751
	is_triggered_only = yes
	option = { name = tfrkphn.7419.a custom_effect_tooltip = TFRKPHN_jl_dun_tt }
}
country_event = {
	id = tfrkphn.7405
	title = tfrkphn.7405.t
	desc = tfrkphn.7405.d
	picture = GFX_TFRKPHN_le26_count_anim
	is_triggered_only = yes
	option = {
		name = tfrkphn.7405.a
		hidden_effect = { TFRKPHN_jtv_start = yes }
		if = {
			limit = { check_variable = { TFRKPHN_jl_wg > 10.5 } }
			add_stability = 0.05
			add_political_power = 100
			custom_effect_tooltip = TFRKPHN_ruling_up_tt hidden_effect = { TFRKPHN_ruling_pop_up = yes }
			if = { limit = { has_variable = TFRKPHN_cr } custom_effect_tooltip = TFRKPHN_cho_cr10_tt hidden_effect = { add_to_variable = { TFRKPHN_cr = 10 } clamp_variable = { var = TFRKPHN_cr min = 0 max = 100 } TFRKPHN_cr_refresh = yes } }
		}
		else_if = {
			limit = { check_variable = { TFRKPHN_jl_wg > 7.5 } }
			add_stability = 0.02
			add_political_power = 50
		}
		else = {
			add_stability = -0.04
			custom_effect_tooltip = TFRKPHN_ruling_down_tt hidden_effect = { TFRKPHN_ruling_pop_down = yes }
			if = { limit = { has_variable = TFRKPHN_cr } custom_effect_tooltip = TFRKPHN_jl_cr_m10_tt hidden_effect = { add_to_variable = { TFRKPHN_cr = -10 } clamp_variable = { var = TFRKPHN_cr min = 0 max = 100 } TFRKPHN_cr_refresh = yes } }
		}
		custom_effect_tooltip = TFRKPHN_ally_tt
		hidden_effect = { TFRKPHN_ally_apply = yes }
	}
}
'''

def dt(name, cases, default):
    s = f'defined_text = {{ name = {name}'
    for trig, key in cases: s += f' text = {{ trigger = {{ {trig} }} localization_key = {key} }}'
    return s + f' text = {{ localization_key = {default} }} }}\n'
def SL():
    s = '# [안내] 우공 루트 지방선거 3파전의 글. tools/jo_local.py 가 만든다.\n'
    for slot in 'ABC':
        for kind in 'nq':
            if slot + kind == 'Bq': continue
            s += dt(f'TFRKPHN_jl_{kind}{slot}_dt', [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jl_{kind}{slot}{n}') for n in (1, 2)], f'TFRKPHN_jl_{kind}{slot}3')
    s += dt('TFRKPHN_jl_capt_dt', [('check_variable = { TFRKPHN_jl_st > TFRKPHN_jl_sv } check_variable = { TFRKPHN_jl_st > TFRKPHN_jl_so }', 'TFRKPHN_jl_capt_t'),
                                    ('check_variable = { TFRKPHN_jl_so > TFRKPHN_jl_sv } check_variable = { TFRKPHN_jl_sum > 50 }', 'TFRKPHN_jl_capt_split'),
                                    ('check_variable = { TFRKPHN_jl_so > TFRKPHN_jl_sv }', 'TFRKPHN_jl_capt_o')], 'TFRKPHN_jl_capt_g')
    for n in (1, 2, 3):
        s += dt(f'TFRKPHN_jl_dun{n}_dt', [(f'has_country_flag = TFRKPHN_jl_dun{n}', f'TFRKPHN_jl_dun{n}')], 'TFRKPHN_empty_rec')
    s += dt('TFRKPHN_jl_qB_dt', [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }} has_country_flag = TFRKPHN_jl_dun{n}', 'TFRKPHN_jl_qBd') for n in (1, 2, 3)] + [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jl_qB{n}') for n in (1, 2)], 'TFRKPHN_jl_qB3')
    s += dt('TFRKPHN_jl_uok_dt', [(f'check_variable = {{ TFRKPHN_jl_useat = {n} }}', f'TFRKPHN_jl_uok{n}') for n in (1, 2)], 'TFRKPHN_jl_uok3')
    s += dt('TFRKPHN_jl_ufail_dt', [(f'check_variable = {{ TFRKPHN_jl_useat = {n} }}', f'TFRKPHN_jl_ufail{n}') for n in (1, 2)], 'TFRKPHN_jl_ufail3')
    for n in (1, 2, 3):
        s += dt(f'TFRKPHN_jl_chip{n}_dt', [('has_country_flag = TFRKPHN_l6_jo', f'TFRKPHN_jl_chip{n}_jo')], f'TFRKPHN_jl_chip{n}_base')
        s += dt(f'TFRKPHN_jl_res{n}_dt', [(f'has_country_flag = TFRKPHN_jl_w{n}_o has_country_flag = TFRKPHN_jl_dun{n}', f'TFRKPHN_jl_res{n}_od'), (f'has_country_flag = TFRKPHN_jl_w{n}_g', f'TFRKPHN_jl_res{n}_g'), (f'has_country_flag = TFRKPHN_jl_w{n}_t', f'TFRKPHN_jl_res{n}_t')], f'TFRKPHN_jl_res{n}_o')
    return s

NAMES = {
    'nA1': '김문수', 'qA1': '우공', 'nB1': '오세훈', 'qB1': '무소속', 'nC1': '정원오', 'qC1': '민주당',
    'nA2': '서병수', 'qA2': '우공', 'nB2': '박형준', 'qB2': '무소속', 'nC2': '전재수', 'qC2': '민주당',
    'nA3': '유영하', 'qA3': '우공', 'nB3': '이진숙', 'qB3': '무소속', 'nC3': '김부겸', 'qC3': '민주당',
}
BASE = {1: ('서울시장', '오세훈', '정원오'), 2: ('부산시장', '박형준', '전재수'), 3: ('대구시장', '추경호', '김부겸')}

def loc():
    T = {}
    for k, v in NAMES.items(): T['TFRKPHN_jl_' + k] = v
    for s in 'ABC':
        T[f'TFRKPHN_jl_n{s}'] = f'[TFRKPHN_jl_n{s}_dt]'
        T[f'TFRKPHN_jl_q{s}'] = f'[TFRKPHN_jl_q{s}_dt]'
    T['TFRKPHN_jl_sA'] = '§R[?TFRKPHN_jl_sv|0]§!'
    T['TFRKPHN_jl_sB'] = '[?TFRKPHN_jl_st|0]'
    T['TFRKPHN_jl_sC'] = '§B[?TFRKPHN_jl_so|0]§!'
    for n in (1, 2, 3): T[f'TFRKPHN_jl_t{n}'] = f'[?TFRKPHN_jl_t{n}|0]'
    T['TFRKPHN_jl_capt'] = '[TFRKPHN_jl_capt_dt]'
    T['TFRKPHN_jl_capt_g'] = '우공 후보가 앞섭니다'
    T['TFRKPHN_jl_capt_t'] = '무소속 후보가 앞섭니다'
    T['TFRKPHN_jl_capt_o'] = '야당 후보가 앞섭니다'
    T['TFRKPHN_jl_capt_split'] = '보수 표는 과반, 그러나 갈려서 야당 후보가 앞섭니다'
    T['TFRKPHN_jl_lg_cr'] = '우공 우세 [?TFRKPHN_l6_cr|0]'
    T['TFRKPHN_jl_lg_cg'] = '경합 [?TFRKPHN_l6_cg|0]'
    T['TFRKPHN_jl_lg_cb'] = '야당 우세 [?TFRKPHN_l6_cb|0]'
    T['TFRKPHN_jl_lg_ct'] = '셋째 우세 [?TFRKPHN_l6_ct|0]'
    T['TFRKPHN_jl_foot1'] = '§Y서울, 부산, 대구는 3파전§!: 최다 득표가 이깁니다.'
    T['TFRKPHN_jl_foot2'] = '다른 자리는 보수 단일 후보, 50을 넘기면 이깁니다.'
    T['TFRKPHN_jl_uni_tt'] = '§Y단일화 협상§!\\n정치력 §Y40§!\\n열에 여섯은 무소속 후보 표의 §G6할§!이 우공 후보에게 옵니다.\\n열에 넷은 협상이 깨져 무소속 §R+2§!, 우공 §R-1§!.\\n자리마다 한 번, 무소속 지지가 4 이상일 때만.'
    T['TFRKPHN_jl_ral_tt'] = '§Y보수 결집 호소§!\\n광장 열기 §Y10§!\\n무소속 §G-3§!, 우공 §G+2§!. 빠진 표 하나는 야당으로 갑니다.\\n자리마다 두 번까지.'
    T['TFRKPHN_jl_uni_ok_tt'] = '단일화가 이루어졌습니다.'
    T['TFRKPHN_jl_uni_fail_tt'] = '협상이 깨졌습니다.'
    T['TFRKPHN_jl_start_tt'] = '§Y지방선거 상황실§!이 열립니다. 서울, 부산, 대구는 우공, 무소속, 야당의 §Y3파전§!입니다.\\n[TFRKPHN_ct_total], 보궐선거 결과, 광장 열기가 출발선을 바꿉니다.'
    T['TFRKPHN_jl_cr_m10_tt'] = '광장 열기 §R-10§!'
    T['TFRKPHN_jl_bio_a1'] = '£GFX_KOR_PPP_texticon §Y김문수§!  우리공화당\\n§Y출생:§! 1951년, 경상북도 영천\\n§Y학력:§! 서울대학교 경영학과\\n§Y이력:§!\\n노동운동가\\n제15, 16, 17대 국회의원 (경기 부천 소사)\\n경기도지사 (2006~2014)'
    T['TFRKPHN_jl_bio_a2'] = '§Y서병수§!  우리공화당\\n§Y이력:§!\\n부산 해운대구청장\\n제16, 17, 18, 19대 국회의원 (부산 해운대 기장)\\n부산광역시장'
    T['TFRKPHN_jl_bio_g10'] = '§Y권성동§!  보수 단일 후보\\n§Y이력:§!\\n검사\\n제18, 19, 20대 국회의원 (강원 강릉)'
    T['TFRKPHN_jl_chip10_jo'] = '§Y강원특별자치도지사§!\\n보수 단일 후보 권성동  대  £GFX_KOR_DemocraticParty_texticon 우상호\\n여당 후보 지지 [?TFRKPHN_l6_v10|0]\\n누르면 이 자리를 고릅니다.'
    T['TFRKPHN_jl_bio_a3'] = '£GFX_KOR_PPP_texticon §Y유영하§!  우리공화당\\n§Y이력:§!\\n변호사\\n박근혜 전 대통령의 변호인'
    T['TFRKPHN_jl_bio_b3'] = '§Y이진숙§!  무소속\\n§Y이력:§!\\nMBC 기자, 보도본부장\\n대전MBC 사장'
    for n, (seat, b, o) in BASE.items():
        a, bb, c = NAMES[f'nA{n}'], NAMES[f'nB{n}'], NAMES[f'nC{n}']
        T[f'TFRKPHN_jl_chip{n}_jo'] = f'§Y{seat}§!  §Y3파전§!\\n§G우공§! {a} [?TFRKPHN_l6_v{n}|0]\\n무소속 {bb} [?TFRKPHN_jl_t{n}|0]\\n§B야당§! {c} [?TFRKPHN_jl_o{n}|0]\\n누르면 이 자리를 고릅니다.'
        T[f'TFRKPHN_l6_chip{n}_tt'] = f'[TFRKPHN_jl_chip{n}_dt]'
    return T

# 기존 글을 옮겨 둔다 (덮어쓰기 파일이 원래 키를 [TFRKPHN_jl_chip#_dt] 로 바꾸므로)
def base_tips():
    src = rd('localisation/korean/TFRKPHN_le26_l_korean.yml')
    out = {}
    for n in (1, 2, 3):
        m = re.search(rf'^ TFRKPHN_l6_chip{n}_tt:0 "(.*)"$', src, re.M)
        out[f'TFRKPHN_jl_chip{n}_base'] = m.group(1)
    return out

E = {}
E['7404.t'] = '벽보 세 장'
E['7404.d'] = """중앙선거관리위원회가 전국동시지방선거 일정을 공고한 날, 여당 사무총장실 칠판에는 지역 이름 열일곱 개가 적혀 있었다. 열네 곳 옆에는 보수 단일 후보라는 글자가 붙었다. 국회 포격 뒤에도 여당과 손을 놓지 않은 옛 보수 정당 사람들과 나눠 낸 후보였다. 남은 세 곳은 비어 있었다. 서울, 부산, 대구였다.

서울과 부산의 현직 시장은 연대를 거절했다. 두 사람은 포격 뒤 여당과 거리를 둔 몇 안 되는 보수 단체장이었고, 여당 공천 없이 무소속으로 나가겠다고 했다. 대구에서는 여당이 박근혜 전 대통령의 변호인을 내세우자, 방송사 간부 출신이 더 강한 보수를 내걸고 무소속으로 등록했다.

야당은 오히려 웃었다. 보수 표가 셋으로 갈리면 사십 퍼센트로도 이길 수 있었다. 서울에는 구청장 출신이, 부산에는 부산에서 내리 이긴 국회의원이, 대구에는 대구에서 여러 번 지고도 다시 돌아온 야당 중진이 나섰다.

여론조사는 세 곳 모두 오차 범위 안이었다. 조사 회사마다 일등이 달랐고, 같은 회사의 조사에서도 주마다 순서가 바뀌었다. 방송사들은 개표 방송에 쓸 막대그래프를 두 갈래에서 세 갈래로 다시 만들었다.

서울의 여당 후보는 김문수였다. 노동운동가에서 경기도지사를 거친 그는 출마 회견을 구로공단 옛터에서 했다.

대통령은 사무총장의 보고를 듣고 세 곳의 이름 옆에 동그라미를 쳤다. 그는 연대를 거절한 두 시장을 설득하라고 하지 않았다. 대신 선거 상황실을 차리라고 했다.

며칠 뒤 서울의 한 동네 벽보 게시판에 서울시장 후보 벽보가 세 장 나란히 붙었다. 셋 가운데 둘은 같은 빨간 넥타이를 매고 있었다."""
E['7404.a'] = '세 곳을 이기면 나라를 이긴다.'
E['7405.t'] = '개표 방송'
E['7405.d'] = '개표 방송은 새벽 두 시까지 이어졌다. 출구조사가 나오는 순간 여당 상황실은 조용했다. 날이 밝을 무렵 화면 아래 숫자가 멈췄다. 열여섯 곳 가운데 여당 [?TFRKPHN_jl_wg|0]곳, 야당 [?TFRKPHN_jl_wo|0]곳, 무소속 [?TFRKPHN_jl_wt|0]곳.\\n\\n[TFRKPHN_jl_res1_dt][TFRKPHN_jl_res2_dt][TFRKPHN_jl_res3_dt]방송사 스튜디오의 지도는 밤새 세 가지 색 사이를 오갔다. 서울의 막대 셋은 자정을 넘기고도 순서가 두 번 바뀌었고, 진행자는 아직은 알 수 없다는 말을 네 번 되풀이했다. 당사 앞에 모인 지지자들은 휴대전화 화면을 서로 보여 주며 구청별 개표율을 소리 내어 불렀다. 새벽 한 시쯤 누군가 컵라면 상자를 들고 왔고, 상자는 십 분 만에 비었다.\\n\\n야당 당사의 분위기도 다르지 않았다. 보수 표가 갈린 덕을 볼 것이라던 계산은 구마다 다르게 맞고 다르게 틀렸다. 선거 전문가들은 방송에 나와 세 사람이 나선 선거에서는 일등의 득표율보다 이등과 삼등의 차이를 보아야 한다고 설명했다. 그 말을 알아들은 시청자는 많지 않았지만, 다음 날 신문들은 모두 그 숫자를 표로 실었다.\\n\\n대통령은 개표가 끝날 때까지 상황실을 떠나지 않았다. 마지막 결과가 뜨자 그는 지도 위의 세 곳을 한 번씩 손가락으로 짚고, 불을 끄라고 했다.'
E['7405.a'] = '표는 셌다. 이제 나라를 센다.'
E['7407.t'] = '소수점 첫째 자리'
E['7407.d'] = '여의도의 한 호텔 회의실에서 두 캠프 실무자가 마주 앉은 것은 밤 열한 시였다. 탁자 위에는 여론조사 회사 세 곳의 결과지와 식은 커피가 놓여 있었다. 방식은 하루 만에 정해졌다. 휴대전화 여론조사 두 곳의 평균을 내고, 소수점 첫째 자리까지 본다. 진 쪽이 물러난다.\\n\\n[TFRKPHN_jl_uok_dt]\\n\\n단일화 소식은 한 시간 안에 모든 방송의 자막으로 나갔다. 야당 캠프는 예상했던 일이라는 논평을 냈지만, 그날 저녁 유세 일정 두 개를 취소하고 긴급 회의를 열었다. 회의는 자정을 넘겼다. 회의실 칠판에는 사십이라는 숫자가 적혔다가 지워지고 오십이 적혔다.\\n\\n그날 오후부터 물러난 후보의 선거 사무소 앞에서는 현수막을 떼는 작업이 시작됐다. 사다리를 잡고 있던 자원봉사자 하나는 현수막을 접다가, 후보 얼굴이 안쪽으로 가게 다시 접었다. 사무소 안에는 다 돌리지 못한 명함 상자가 쌓여 있었다. 여당 캠프는 물러난 후보의 공약 가운데 세 가지를 그대로 받겠다고 발표했다.\\n\\n여당 상황실에서는 박수가 나왔지만 오래가지 않았다. 물러난 후보의 지지자 가운데 상당수는 여당 후보에게 오지 않을 것이라는 분석이 같은 날 밤 올라왔다. 협상장을 나서던 실무자 하나는 결과지를 접어 주머니에 넣었다. 두 후보의 차이는 소수점 첫째 자리에서 갈렸다.'
E['7407.a'] = '보수는 하나다.'
E['7408.t'] = '문항 하나'
E['7408.d'] = '협상은 사흘째 새벽에 깨졌다. 쟁점은 여론조사 문항 하나였다. 보수 단일 후보로 누가 적합한지를 물을지, 야당 후보와 맞붙으면 누가 이기는지를 물을지. 앞의 문항은 여당 후보에게, 뒤의 문항은 무소속 후보에게 유리했다. 두 캠프는 사흘 동안 그 한 줄을 두고 열한 번 문안을 바꿨다.\\n\\n[TFRKPHN_jl_ufail_dt]\\n\\n무소속 캠프의 사무장은 기자들에게 문항이 문제가 아니라 믿음이 문제였다고 말했다. 여당 쪽 실무자는 같은 질문에 답하지 않고 엘리베이터에 탔다. 호텔 회의실 탁자에는 사흘 동안 쌓인 도시락 상자와 빨간 줄이 그어진 문안 뭉치가 남았다. 청소하러 들어온 직원은 문안 뭉치를 분리수거함의 종이 칸에 넣었다. 맨 위 장에는 누군가 볼펜으로 내일 다시라고 적어 두었지만, 내일 그 방을 예약한 사람은 없었다.\\n\\n이튿날 아침 보수 성향 신문 두 곳이 같은 제목의 사설을 실었다. 이대로면 진다. 사설은 어느 쪽에 물러나라고 하지 않았다. 두 캠프는 각자 그 사설을 자기 쪽 단체 대화방에 올렸다.\\n\\n결렬 소식이 나간 뒤 야당 후보 캠프의 단체 대화방에는 웃는 얼굴 그림이 줄줄이 올라왔다. 여당 상황실장은 그날 오후 협상 실무자를 불러 문안 열한 개를 모두 출력해 오라고 했다. 실무자는 열두 번째 문안도 함께 가져왔다. 아무도 꺼내 보지 않은 안이었다.'
E['7408.a'] = '셋이 끝까지 간다.'
E['7419.t'] = '두 번째 단일화'
E['7419.d'] = '선거를 스무 날 앞두고 후보 등록 변경 마감일이 왔다. 그날 오후 여론조사 회사 세 곳이 동시에 새 숫자를 냈다. 무소속 후보들의 숫자는 석 달 내내 제자리였다. 셋이 끝까지 가면 우공이 이긴다는 계산이 어느 신문에나 실렸다.\\n\\n[TFRKPHN_jl_dun1_dt][TFRKPHN_jl_dun2_dt][TFRKPHN_jl_dun3_dt]여당 상황실은 그날 저녁 긴급 회의를 열었다. 보수 표를 갈라 먹던 상대가 사라지자 셈이 단순해졌다. 우공 후보 하나와 민주당 후보 하나, 그리고 물러난 사람의 지지자들. 상황실장은 지지자들의 표가 어디로 갈지 묻는 조사를 다시 돌리라고 했다. 결과는 이튿날 아침에 나왔고, 열에 일곱이 민주당 쪽이었다.\\n\\n대통령은 그 숫자를 보고 오래 말이 없었다. 그는 상황실 벽 지도에서 해당 지역의 무소속 스티커를 떼어 내라고 했다. 막내 행정관이 스티커를 떼자 그 자리에 하얀 자국이 남았다. 아무도 그 자리에 새 스티커를 붙이지 않았다.\\n\\n야당 당사 앞에서는 그날 밤 작은 환호가 있었다. 오래 서로를 비판해 온 사람들이 같은 연단에 서는 것은 어색한 일이었다. 연단 위의 두 사람은 악수를 하고, 사진 기자들의 요청에 한 번 더 악수를 했다.'
E['7419.a'] = '셋이 둘이 되었다.'
UNI = {
    'TFRKPHN_jl_uok1': '서울에서는 무소속 현직 시장이 물러났다. 그는 짧은 회견에서 보수가 갈라져 서울을 내줄 수는 없다고 밝히고 김문수 후보와 손을 맞잡았다. 사진 기자들이 손을 한 번 더 들어 달라고 했지만, 시장은 손을 한 번만 들었다.',
    'TFRKPHN_jl_uok2': '부산에서는 무소속 현직 시장이 물러났다. 사퇴 회견은 오 분 만에 끝났고, 그는 서병수 후보의 이름을 한 번만 불렀다. 그날 저녁 두 캠프 사람들이 해운대의 한 횟집에서 처음으로 같은 상에 앉았다.',
    'TFRKPHN_jl_uok3': '대구에서는 무소속 후보가 물러났다. 더 강한 보수를 내걸었던 그는 유영하 후보의 손을 들어 주었고, 그 장면은 달성의 사저 앞을 비추던 유튜브 생중계로 그대로 나갔다.',
    'TFRKPHN_jl_ufail1': '서울의 무소속 현직 시장 캠프는 협상장을 나오자마자 완주를 선언하는 회견을 열었다. 같은 시각 김문수 캠프는 구로에서 지지자 집회를 열었다. 두 회견장은 지하철로 네 정거장 떨어져 있었다.',
    'TFRKPHN_jl_ufail2': '부산의 무소속 현직 시장 캠프는 완주를 선언했다. 서병수 캠프는 협상 결렬의 책임을 상대에게 돌리는 보도자료를 냈고, 한 시간 뒤 상대 캠프도 같은 형식의 보도자료를 냈다.',
    'TFRKPHN_jl_ufail3': '대구의 무소속 후보 캠프는 완주를 선언했다. 그날 밤 유영하 캠프와 무소속 캠프의 지지자들이 서문시장 앞에서 마주쳤고, 경찰이 두 집회 사이에 줄을 쳤다.',
}
DUN = {
    'TFRKPHN_jl_dun1': '서울에서는 오세훈 시장이 후보 등록을 철회했다. 그는 짧은 회견에서 서울을 우공에 내줄 수는 없다며 민주당 정원오 후보를 돕겠다고 밝혔다. 시청 기자실에서는 한동안 아무도 질문하지 않았다.\\n\\n',
    'TFRKPHN_jl_dun2': '부산에서는 박형준 시장이 물러났다. 그는 민주당 전재수 후보와 손을 맞잡지는 않았지만, 지지자들에게 우공에는 표를 주지 말아 달라고 했다. 그 말이 무엇을 뜻하는지 모르는 사람은 없었다.\\n\\n',
    'TFRKPHN_jl_dun3': '대구에서는 이진숙 후보가 등록을 철회했다. 그는 김부겸 후보의 이름을 끝내 입에 올리지 않았다. 다음 날 아침 그의 캠프에서 일하던 사람 몇이 김부겸 캠프의 회의실에 앉아 있었다.\\n\\n',
    'TFRKPHN_jl_qBd': '사퇴',
    'TFRKPHN_jl_dun_tt': '무소속 후보가 물러난 자리에서는 그 표의 §R7할§!이 민주당 후보에게, §G3할§!이 우공 후보에게 갑니다.',
    'TFRKPHN_jl_res1_od': '서울에서는 민주당 정원오가 이겼다. 물러난 현직 시장의 표가 그쪽으로 몰렸다. 김문수 캠프는 마지막 주에 그 표를 되찾으려 했지만 시간이 모자랐다.\\n\\n',
    'TFRKPHN_jl_res2_od': '부산에서는 민주당 전재수가 이겼다. 현직 시장이 물러난 자리를 그가 차지했다. 우공 후보의 득표는 지난 여론조사와 거의 같았다.\\n\\n',
    'TFRKPHN_jl_res3_od': '대구에서는 김부겸이 이겼다. 대구에서 민주당 후보가 시장에 오른 것은 처음이었다. 물러난 무소속 후보의 표가 어디로 갔는지를 두고 우공 대구시당은 밤새 회의를 했다.\\n\\n',
}
RES = {
    'TFRKPHN_jl_res1_g': '서울에서는 김문수가 이겼다. 무소속 현직 시장이 보수 표를 갈랐지만 끝내 여당 후보를 넘지 못했다. 구로의 선거 사무소에서 그는 한참 동안 개표 화면 앞에 서 있었다.\\n\\n',
    'TFRKPHN_jl_res1_t': '서울에서는 무소속 현직 시장이 다시 이겼다. 여당 후보는 셋째였다. 당선 소감에서 시장은 여당의 이름을 한 번도 부르지 않았다.\\n\\n',
    'TFRKPHN_jl_res1_o': '서울에서는 야당 후보가 이겼다. 보수 후보 둘의 표를 합치면 과반이 넘었다. 여당 상황실의 누군가가 계산기를 두드리다가 그만두었다.\\n\\n',
    'TFRKPHN_jl_res2_g': '부산에서는 여당 후보가 이겼다. 해협 전쟁 유족이 많이 사는 바닷가 동네에서 표가 몰렸다.\\n\\n',
    'TFRKPHN_jl_res2_t': '부산에서는 무소속 현직 시장이 버텼다. 당선이 확정되자 그는 부산항 부두로 가서 사진을 찍었다.\\n\\n',
    'TFRKPHN_jl_res2_o': '부산에서는 야당 후보가 이겼다. 득표율은 사십 퍼센트를 조금 넘었다.\\n\\n',
    'TFRKPHN_jl_res3_g': '대구에서는 박근혜 전 대통령의 변호인이 이겼다. 달성의 사저 앞에 밤늦게까지 꽃바구니가 쌓였다.\\n\\n',
    'TFRKPHN_jl_res3_t': '대구에서는 더 강한 보수를 내건 무소속 후보가 이겼다. 여당 안에서도 그 결과를 웃어넘기는 사람은 없었다.\\n\\n',
    'TFRKPHN_jl_res3_o': '대구에서는 야당 중진이 이겼다. 보수 후보 둘이 나눠 가진 표가 그를 시청으로 보냈다. 대구에서 야당 시장이 나온 것은 처음이었다.\\n\\n',
}

def y(s): return '\\n\\n'.join(p.strip().replace('\n', ' ') for p in s.strip().split('\n\n')).replace('"', '\\"')

if __name__ == '__main__':
    pics()
    # gfx
    p = 'interface/TFRKPHN_le26.gfx'; s = rd(p)
    s = re.sub(r'^.*GFX_TFRKPHN_jl_.*\n|^\t# 우공 루트 3파전 \(jo_local.py\)\n', '', s, flags=re.M)
    if MARK not in s and 'GFX_TFRKPHN_l6_r1" texturefile = "gfx/interface/TFRKPHN_le26/TFRKPHN_l6_r1.png" noOfFrames = 12' in s:
        for n in (1, 2, 3):
            a = f'name = "GFX_TFRKPHN_l6_r{n}" texturefile = "gfx/interface/TFRKPHN_le26/TFRKPHN_l6_r{n}.png" noOfFrames = 12'
            assert s.count(a) == 1; s = s.replace(a, a[:-2] + '13')
        a = 'name = "GFX_TFRKPHN_l6_stripe" texturefile = "gfx/interface/TFRKPHN_le26/TFRKPHN_l6_stripe.png" noOfFrames = 3'
        assert s.count(a) == 1; s = s.replace(a, a[:-1] + '4')
    i = s.rindex('}'); s = s[:i] + GFX + s[i:]
    wr(p, s)
    # gui: 창 맨 끝(닫기 단추 앞)에 얹는다
    p = 'interface/TFRKPHN_le26.gui'; s = rd(p)
    s = re.sub(r'^.*"TFRKPHN_jl_.*\n|^\t\t# 우공 루트 3파전 \(jo_local.py\).*\n', '', s, flags=re.M)
    a = '\t\tbuttonType = { name = "TFRKPHN_l6_close"'
    assert s.count(a) == 1; s = s.replace(a, gui_add() + a)
    wr(p, s)
    # scripted gui
    p = 'common/scripted_guis/TFRKPHN_le26_scripted_guis.txt'; s = rd(p)
    s = re.sub(r'^.*TFRKPHN_jl_.*\n|^\t\t\t# 우공 루트 3파전 \(jo_local.py\)\n', '', s, flags=re.M)
    a = '\t\t\tTFRKPHN_l6_bar = { frame = TFRKPHN_l6_barf }\n'
    assert s.count(a) == 1; s = s.replace(a, a + SG_PROPS)
    a = '\t\t\tTFRKPHN_l6_close_click = { clr_country_flag = TFRKPHN_l6_on }\n'
    assert s.count(a) == 1; s = s.replace(a, a + SG_EFF)
    a = '\t\t\tTFRKPHN_l6_seoul_visible'
    s = s.replace(a, sg_trig() + a, 1)
    if 'TFRKPHN_l6_pg10_visible = { check_variable = { TFRKPHN_l6_sel = 10 } NOT = { has_country_flag = TFRKPHN_l6_jo }' not in s:
        s = s.replace('TFRKPHN_l6_pg10_visible = { check_variable = { TFRKPHN_l6_sel = 10 }', 'TFRKPHN_l6_pg10_visible = { check_variable = { TFRKPHN_l6_sel = 10 } NOT = { has_country_flag = TFRKPHN_l6_jo }', 1)
    if 'TFRKPHN_l6_jo' not in s:
        # 서울은 실제 결과로 막혀 있다: 우공 루트에서는 연다
        s = s.replace('NOT = { check_variable = { TFRKPHN_l6_sel = 1 } } has_political_power', 'OR = { has_country_flag = TFRKPHN_l6_jo NOT = { check_variable = { TFRKPHN_l6_sel = 1 } } } has_political_power')
        for k in range(1, 7):
            s = s.replace(f'TFRKPHN_l6_act{k}_visible = {{ NOT = {{ check_variable = {{ TFRKPHN_l6_sel = 1 }} }} }}', f'TFRKPHN_l6_act{k}_visible = {{ OR = {{ has_country_flag = TFRKPHN_l6_jo NOT = {{ check_variable = {{ TFRKPHN_l6_sel = 1 }} }} }} }}')
        s = s.replace('TFRKPHN_l6_seoul_visible = { check_variable = { TFRKPHN_l6_sel = 1 } }', 'TFRKPHN_l6_seoul_visible = { check_variable = { TFRKPHN_l6_sel = 1 } NOT = { has_country_flag = TFRKPHN_l6_jo } }')
        for n in (1, 2, 3):
            for g in 'go':
                s = s.replace(f'TFRKPHN_l6_p{g}{n}_visible = {{ check_variable = {{ TFRKPHN_l6_sel = {n} }} }}', f'TFRKPHN_l6_p{g}{n}_visible = {{ check_variable = {{ TFRKPHN_l6_sel = {n} }} NOT = {{ has_country_flag = TFRKPHN_l6_jo }} }}')
        pass
    wr(p, s)
    # 기존 계산에 끼워 넣기
    p = 'common/scripted_effects/TFRKPHN_le26_scripted_effects.txt'; s = rd(p)
    if MARK not in s:
        a = '\tset_variable = { TFRKPHN_l6_v1 = 51 }	# 서울은 실제 결과(오세훈 재선)대로\n'
        assert s.count(a) == 1
        s = s.replace(a, '\tif = { limit = { NOT = { has_country_flag = TFRKPHN_l6_jo } } set_variable = { TFRKPHN_l6_v1 = 51 } }	# 서울은 실제 결과(오세훈 재선)대로. 우공 루트 3파전은 빼고 (' + MARK[2:] + '.py)\n')
        # draw 끝
        i = s.index('TFRKPHN_l6_draw = {'); j = s.index('\n}\n', i)
        s = s[:j] + f'\n\tif = {{ limit = {{ has_country_flag = TFRKPHN_l6_jo }} TFRKPHN_jl_draw = yes }}\t{MARK}' + s[j:]
        # add: 서울(1번)도 받는다
        a = 'TFRKPHN_l6_add = {\n\tset_temp_variable = { le_ds = 0 }\n'
        assert s.count(a) == 1
        s = s.replace(a, a + f'''	if = {{ limit = {{ check_variable = {{ le_i = 1 }} has_country_flag = TFRKPHN_l6_jo }}	{MARK} 우공 루트에서는 서울도 움직인다
		if = {{ limit = {{ check_variable = {{ le_cap = 1 }} }} set_temp_variable = {{ le_room = 8 }} subtract_from_temp_variable = {{ le_room = TFRKPHN_l6_g1 }} if = {{ limit = {{ check_variable = {{ le_d > le_room }} }} set_temp_variable = {{ le_d = le_room }} }} add_to_variable = {{ TFRKPHN_l6_g1 = le_d }} }}
		set_temp_variable = {{ le_ds = le_d }} multiply_temp_variable = {{ le_ds = TFRKPHN_l6_sign }} add_to_variable = {{ TFRKPHN_l6_v1 = le_ds }}
	}}
''')
        wr(p, s)
    # 날짜 개표가 우공 루트 선거를 건드리지 않게
    p = 'common/on_actions/TFRKPHN_on_actions.txt'; s = rd(p)
    a = 'if = { limit = { has_country_flag = TFRKPHN_l6_started has_variable = TFRKPHN_l6_days date > 2026.6.2 NOT = { has_country_flag = TFRKPHN_l6_done } } TFRKPHN_l6_count = yes }'
    if MARK not in s:
        assert s.count(a) == 1
        s = s.replace(a, a.replace('NOT = { has_country_flag = TFRKPHN_l6_done } }', 'NOT = { has_country_flag = TFRKPHN_l6_done } NOT = { has_country_flag = TFRKPHN_l6_jo } }') + f'\t{MARK}')
        wr(p, s)
    # 「두 번째 임기」 20일 뒤 공고
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    if MARK not in s:
        a = '\t\t\thidden_effect = { country_event = { id = tfrkphn.7170 days = 1 } }\n'
        assert s.count(a) == 1
        s = s.replace(a, a + f'\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.7404 days = 20 }} }}\t{MARK} 지방선거 3파전\n')
        wr(p, s)
    wr('common/scripted_effects/TFRKPHN_jo_local_scripted_effects.txt', SE)
    wr('common/on_actions/TFRKPHN_jo_local_on_actions.txt', ON)
    wr('events/TFRKPHN_jo_local_events.txt', EV)
    wr('common/scripted_localisation/TFRKPHN_jo_local_scripted_localisation.txt', SL())
    T = loc(); T.update(base_tips()); T.update(RES); T.update(UNI); T.update(DUN); T['TFRKPHN_jl_qB'] = '[TFRKPHN_jl_qB_dt]'
    L = ['l_korean:', ' # [안내] 우공 루트 지방선거 3파전 (2026-12-03). Claude 가 쓴 글. tools/jo_local.py 가 만든다. 칩 풍선말 세 개는 원래 글을 TFRKPHN_jl_chip#_base 로 옮겨 두고 덮어쓴다.']
    for k, v in T.items(): L.append(f' {k}:0 "{v}"')
    for k, v in E.items(): L.append(f' tfrkphn.{k}:0 "{y(v) if k.endswith(".d") and "[" not in v else v}"')
    wr('localisation/korean/replace/zzzzzzzzzz_TFRKPHN_jo_local_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    print('ok')
