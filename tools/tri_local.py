# 제3지대 루트(안철수 줄기, 심상정 줄기) 지방선거 3파전 (2026-12-03, 사용자 "이거 3지대 루트에서도 쓰자", "안철수, 심상정 둘 다", "열여섯 곳 모두").
# 기존 2026 지방선거 상황실(le26)을 그대로 쓰고, 깃발 TFRKPHN_l6_tri 가 있으면 열여섯 곳 모두 연합, 국민의힘, 민주당 3파전이 된다.
#   TFRKPHN_l6_v# = 연합 지지(행동이 올리는 숫자), TFRKPHN_jt_t# = 국민의힘 지지, 민주당 = 100 - 둘. 최다 득표가 이긴다.
#   땅 그림 14번째 칸(주황) = 연합 우세, 딱지 띠 다섯째 칸(주황) = 연합 우세. 빨강 = 국민의힘, 파랑 = 민주당.
#   심상정 줄기의 정의당 후보 장치(jp)는 3파전에서 쉬고, 정의당 후보가 연합 후보로 나온다.
#   심상정 줄기에서 국민의힘 우위 지역(양자 구도 국민의힘 55 이상)은 민주당 대신 우리공화당이 셋째로 나온다 (사용자 17시 26분). 그 자리는 깃발 TFRKPHN_jt_cons#, 우공 우세는 보라.
# 사건 7406(개표). jo_local.py 를 먼저 돌린 뒤에 돌린다. 한 번만 고친다 (# tri_local 표시).
import os, re
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# tri_local'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
G = 'gfx/interface/TFRKPHN_le26/'
PURPLE, ORANGE = (150, 90, 190), (235, 130, 30)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SEATS = [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]	# 5(광주)는 전남광주(14)로 합쳐진다
TRI = 'has_country_flag = TFRKPHN_l6_tri'
NAME = {1: '서울시장', 2: '부산시장', 3: '대구시장', 4: '인천시장', 6: '대전시장', 7: '울산시장', 8: '세종시장', 9: '경기도지사', 10: '강원특별자치도지사',
        11: '충북도지사', 12: '충남도지사', 13: '전북특별자치도지사', 14: '전남광주통합특별시장', 15: '경북도지사', 16: '경남도지사', 17: '제주도지사'}
JP = {1: '권수정', 2: '양경규', 4: '이정미', 7: '권영국', 14: '강은미', 16: '여영국', 17: '강순아'}	# 심상정 줄기의 정의당 후보 (sim_le26)
# 연합 후보 (사용자 17시 36분 "추천대로, 이미 있는 사진은 써")
A_SIM = {**JP, 9: '김동연', 13: '정동영', 3: '한민정', 15: '박창호', 6: '김윤기', 11: '김종대', 10: '강선경'}	# 실존 인물로 (사용자 2026-12-08 "실존인물로")
A_AHN = {1: '금태섭', 2: '이언주', 3: '유승민', 4: '문병호', 7: '권영국', 9: '김동연', 13: '정동영', 14: '박지원', 16: '여영국', 17: '강순아',
         6: '남충희', 8: '허철회', 11: '신용한', 12: '김용필', 15: '권오을', 10: '황영철'}	# 2018 바른미래당 광역단체장 후보 (2026-12-08)
JP_SEATS_SIM = set(JP) | {3, 15, 10}	# 심상정 줄기에서 정의당 이름표
JP_SEATS_AHN = {7, 16, 17}
U = {3: '조원진', 15: '김재원', 1: '인지연', 9: '홍문종'}
# 단일화로 한 쪽이 물러난 자리에 들어오는 지역의 무소속 거물 (2026-12-03 사용자 "지역 정치인으로", 부산은 "한동훈")
IND = {1: '김영배', 2: '한동훈', 3: '권영진', 4: '안상수', 6: '박성효', 7: '박맹우', 8: '이춘희', 9: '염태영', 10: '최문순',
       11: '이시종', 12: '양승조', 13: '송하진', 14: '박광태', 15: '김관용', 16: '허성무', 17: '우근민'}
GRAY = (140, 140, 148)
# 무소속 거물 얼굴: 본편이나 이 모드에 이미 있는 사진 (없는 사람은 빈 얼굴)
IFACE = {2: 'GFX_TFRKPHN_le_pg2',	# 한동훈 (본편 KOR_han_dong_hoon.png)
         3: 'gfx/leaders/KOR/TFRKPHN_kwon_young_jin.png', 8: 'gfx/leaders/KOR/TFRKPHN_lee_choon_hee.png', 10: 'gfx/leaders/KOR/TFRKPHN_choi_moon_soon.png',
         11: 'gfx/leaders/KOR/TFRKPHN_lee_si_jong.png',
        1: 'gfx/leaders/KOR/TFRKPHN_kim_young_bae.png', 4: 'gfx/leaders/KOR/TFRKPHN_ahn_sang_soo.png', 6: 'gfx/leaders/KOR/TFRKPHN_park_sung_hyo.png', 7: 'gfx/leaders/KOR/TFRKPHN_park_maeng_woo.png', 9: 'gfx/leaders/KOR/TFRKPHN_yeom_tae_young.png', 14: 'gfx/leaders/KOR/TFRKPHN_park_kwang_tae.png', 15: 'gfx/leaders/KOR/TFRKPHN_kim_kwan_yong.png', 16: 'gfx/leaders/KOR/TFRKPHN_heo_seong_mu.png', 17: 'gfx/leaders/KOR/TFRKPHN_woo_keun_min.png',
         12: 'gfx/leaders/KOR/TFRKPHN_yang_seung_jo.png', 13: 'gfx/leaders/KOR/TFRKPHN_song_ha_jin.png'}
def iface(n): return IFACE[n] if IFACE[n].startswith('GFX_') else f'GFX_TFRKPHN_jt_iface{n}'
# 연합 후보 얼굴: 자리 -> (그림 이름, 그림 파일, 안철수 줄기에서만인가)
# 연합 후보 얼굴: (자리, 그림 이름, 그림 파일, 줄기 'ahn' / 'sim' / 'both')
K = 'gfx/leaders/KOR/TFRKPHN_'
FACE_A = [(3, 'ysm', K + 'yoo_seong_min.png', 'ahn'), (9, 'kdy', 'gfx/leaders/PD1/PD1_kim_dong_yeon.png', 'both'),
          (1, 'kts', K + 'kum_tae_sup.png', 'ahn'), (2, 'lej', K + 'lee_eon_ju.png', 'ahn'), (4, 'mbh', K + 'moon_byung_ho.png', 'ahn'),
          (13, 'jdy', K + 'chung_dong_young.png', 'both'), (14, 'pjw', K + 'park_jie_won.png', 'ahn'),
          # 정의당 일곱 (사용자 사진 2026-12-03 21시 44분)
          (1, 'ksj', K + 'kwon_su_jeong.png', 'sim'), (2, 'ykk', K + 'yang_kyung_kyu.png', 'sim'), (4, 'ljm', K + 'lee_jeong_mi.png', 'sim'),
          (7, 'kyk', K + 'kwon_young_kook.png', 'both'), (14, 'kem', K + 'kang_eun_mi.png', 'sim'), (16, 'yyk', K + 'yeo_young_kook.png', 'both'),
          (17, 'ksa', K + 'kang_soon_ah.png', 'both'),
          # 2026-12-08 사용자 사진: 바른미래 계열 (안철수 줄기), 정의당 계열 (심상정 줄기)
          (6, 'nch', K + 'nam_choong_hee.png', 'ahn'), (8, 'hch', K + 'heo_chul_hoe.png', 'ahn'), (11, 'syh', K + 'shin_yong_han.png', 'ahn'),
          (12, 'kyp', K + 'kim_yong_pil.png', 'ahn'), (15, 'koe', K + 'kwon_oh_eul.png', 'ahn'),
          (10, 'hyc', K + 'hwang_young_chul.png', 'ahn'), (10, 'ksk', K + 'kang_sun_kyung.png', 'sim'),	# 강원 (사용자 사진 2026-12-10 22시 23분)
          (3, 'hmj', K + 'han_min_jeong.png', 'sim'), (15, 'pch', K + 'park_chang_ho.png', 'sim'), (6, 'kyg', K + 'kim_yun_ki.png', 'sim'),
          (11, 'kjd', K + 'kim_jong_dae.png', 'sim')]
# 단일화는 성향이 맞는 자리에서만 (사용자 17시 45분 "서로 성향이 전혀 다르면 안되게"). 안철수 줄기 후보 기준
D_NO_AHN = {2, 3}	# 이언주, 유승민: 보수 쪽이라 민주당과는 단일화하지 않는다
P_NO_AHN = {7, 9, 13, 14, 16, 17}	# 정의당 셋, 김동연, 정동영, 박지원: 진보 쪽이라 국민의힘과는 단일화하지 않는다	# 심상정 줄기 국민의힘 우위 지역의 우공 후보
BIO = {
    '조원진': '제18, 19, 20대 국회의원 (대구 달서병)\\n우리공화당 대표', '김재원': '국회의원 (경북 상주 군위 의성 청송)\\n청와대 정무수석',
    '유승민': '국회의원 (대구 동구을)\\n새누리당 원내대표\\n바른정당 창당', '김동연': '국무조정실장\\n아주대학교 총장',
    '정동영': '열린우리당 의장\\n통일부 장관\\n제17대 대통령 선거 후보\\n국민의당', '박지원': '대통령 비서실장\\n국민의당 대표',
    '문병호': '국회의원 (인천 부평갑)\\n국민의당', '이언주': '국회의원 (경기 광명을)\\n국민의당', '금태섭': '검사\\n국회의원 (서울 강서갑)',
    '남충희': '바른미래당 대전시당 위원장\\n대전시장 선거 후보 (2018)', '허철회': '바른미래당 세종시장 선거 후보 (2018)',
    '신용한': '대통령 직속 청년위원장\\n바른미래당 충북지사 선거 후보 (2018)', '김용필': '바른미래당 충남지사 선거 후보 (2018)',
    '권오을': '국회의원 (경북 안동)\\n바른미래당 경북지사 선거 후보 (2018)',
    '황영철': '제19, 20대 국회의원 (강원 홍천)\\n바른정당 창당 참여 (2017)', '강선경': '정의당 강원도당 사무처장\\n강원도의원 비례대표 선거 후보 (2022)',	# 강원 (사용자 2026-12-10 21시 30분 강원 연합 후보 인물이 안 뜸)
    '한민정': '정의당 대구시당 위원장\\n대구시장 선거 후보 (2022)', '김윤기': '정의당 대전시당 위원장\\n대전시장 선거 후보 (2018)',
    '김종대': '국회의원 (정의당 비례)\\n국회 국방위원회', '박창호': '정의당 경북도당 위원장\\n경북지사 선거 후보 (2018)',
    '인지연': '북한인권법통과를위한모임 대표\\n우리공화당 최고위원\\n대한애국당 서울시장 선거 후보 (2018)', '홍문종': '국회의원 (경기 의정부을)\\n우리공화당 공동대표',
}

FW = {1: 37, 2: 44, 3: 36, 4: 179, 5: 32, 6: 28, 7: 43, 8: 25, 9: 111, 10: 185, 11: 114, 12: 127, 13: 137, 14: 222, 15: 148, 16: 135, 17: 68}
def recolor(src, col):
    lum = src.convert('L'); new = Image.new('RGBA', src.size)
    px, lp, sp = new.load(), lum.load(), src.load()
    for y in range(src.height):
        for x in range(src.width):
            k = 0.55 + 0.45 * lp[x, y] / 255
            px[x, y] = (int(col[0] * k), int(col[1] * k), int(col[2] * k), sp[x, y][3])
    return new

def pics():
    for n in range(1, 18):
        p = R + G + f'TFRKPHN_l6_r{n}.png'
        im = Image.open(p).convert('RGBA')
        fw = FW[n]; nf = im.width // fw	# 칸 너비는 고정값으로 본다 (칸 수를 나눗셈으로 짐작하면 336처럼 12와 14로 모두 나뉘는 그림이 틀린다)
        if nf == 15: continue
        src = im.crop((6 * fw, 0, 7 * fw, im.height))
        out = Image.new('RGBA', (fw * 15, im.height)); out.paste(im, (0, 0))
        if nf == 12: out.paste(recolor(src, PURPLE), (fw * 12, 0))
        if nf <= 13: out.paste(recolor(src, ORANGE), (fw * 13, 0))
        out.paste(recolor(src, GRAY), (fw * 14, 0))	# 15번째 칸: 무소속
        out.save(p)
    p = R + G + 'TFRKPHN_l6_stripe.png'
    im = Image.open(p).convert('RGBA')
    if im.width == 16:
        out = Image.new('RGBA', (20, im.height)); out.paste(im, (0, 0))
        ImageDraw.Draw(out).rectangle((16, 0, 19, im.height - 1), fill=ORANGE + (255,)); out.save(p)
    os.makedirs(R + G + 'tri', exist_ok=True)
    def save(img, name): img.save(R + G + 'tri/' + name + '.png')
    im = Image.new('RGBA', (28, 20)); ImageDraw.Draw(im).rounded_rectangle((0, 0, 27, 19), 3, fill=(60, 36, 36, 255), outline=(200, 40, 40, 255)); save(im, 'tbox')
    im = Image.new('RGBA', (424, 36), (24, 26, 32, 255)); d = ImageDraw.Draw(im)
    for i, c in enumerate([ORANGE, (130, 130, 138), (200, 40, 40), (40, 90, 200), PURPLE]):
        x = 8 + i * 84; d.rectangle((x, 8, x + 6, 28), fill=c + (255,))
    save(im, 'legend')
    im = Image.new('RGBA', (416, 124), (20, 22, 28, 255)); d = ImageDraw.Draw(im)
    for i, c in enumerate([ORANGE, (200, 40, 40), (40, 90, 200)]):
        x0 = 8 + i * 136; d.rectangle((x0, 4, x0 + 62, 88), fill=(45, 45, 52, 255), outline=c + (255,), width=2)
    save(im, 'panel')
    save(Image.new('RGBA', (400, 8), (200, 40, 40, 255)), 'barp')
    r = Image.new('RGBA', (400 * 21, 8)); dr = ImageDraw.Draw(r)
    for k in range(1, 21): dr.rectangle((k * 400, 0, k * 400 + 20 * k - 1, 7), fill=ORANGE + (255,))
    save(r, 'barr')
    b = Image.new('RGBA', (400 * 21, 8)); db = ImageDraw.Draw(b)
    for k in range(1, 21): db.rectangle((k * 400 + 400 - 20 * k, 0, k * 400 + 399, 7), fill=PURPLE + (255,))
    save(b, 'barbu')
    im = Image.new('RGBA', (66, 86)); ImageDraw.Draw(im).rectangle((0, 0, 65, 85), outline=PURPLE + (255,), width=2); save(im, 'ring_u')

GFX = '''	# 제3지대 루트 3파전 (tri_local.py)
	spriteType = { name = "GFX_TFRKPHN_jt_tbox" texturefile = "gfx/interface/TFRKPHN_le26/tri/tbox.png" }
	spriteType = { name = "GFX_TFRKPHN_jt_legend" texturefile = "gfx/interface/TFRKPHN_le26/tri/legend.png" }
	spriteType = { name = "GFX_TFRKPHN_jt_panel" texturefile = "gfx/interface/TFRKPHN_le26/tri/panel.png" }
	spriteType = { name = "GFX_TFRKPHN_jt_barp" texturefile = "gfx/interface/TFRKPHN_le26/tri/barp.png" }
	spriteType = { name = "GFX_TFRKPHN_jt_barr" texturefile = "gfx/interface/TFRKPHN_le26/tri/barr.png" noOfFrames = 21 }
	spriteType = { name = "GFX_TFRKPHN_jt_barbu" texturefile = "gfx/interface/TFRKPHN_le26/tri/barbu.png" noOfFrames = 21 }
''' + ''.join(f'	spriteType = {{ name = "GFX_TFRKPHN_jt_face_{k}" texturefile = "{f}" }}\n' for _, k, f, _ in FACE_A) + ''.join(f'	spriteType = {{ name = "GFX_TFRKPHN_jt_iface{n}" texturefile = "{f}" }}\n' for n, f in IFACE.items() if not f.startswith('GFX_')) + '''	spriteType = { name = "GFX_TFRKPHN_jt_face_kjw" texturefile = "gfx/leaders/KOR/TFRKPHN_kim_jae_won.png" }
	spriteType = { name = "GFX_TFRKPHN_jt_ring_u" texturefile = "gfx/interface/TFRKPHN_le26/tri/ring_u.png" }
'''

def chip_pos():
    s = rd('interface/TFRKPHN_le26.gui'); P = {}
    for m in re.finditer(r'name = "TFRKPHN_l6_chip(\d+|m)" position = \{ x = (\d+) y = (\d+) \}', s): P[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    return P

def gui_add():
    P = chip_pos(); L = ['\t\t# 제3지대 루트 3파전 (tri_local.py). 깃발 TFRKPHN_l6_tri 가 있을 때만 보인다.']
    # 상자 자리: 딱지 오른쪽, 아래, 위, 왼쪽 가운데 다른 딱지나 상자와 겹치지 않는 첫 자리
    rects = [(P[k][0], P[k][1], P[k][0] + (150 if k == 'm' else 100), P[k][1] + 22) for k in P if k not in ('5', '14')]
    def hit(r): return any(r[0] < q[2] and q[0] < r[2] and r[1] < q[3] and q[1] < r[3] for q in rects)
    POS = {}
    for n in SEATS:
        x, y = P['m'] if n == 14 else P[str(n)]; w = 150 if n == 14 else 100
        for cx, cy in ((x + w, y + 1), (x + w - 28, y + 23), (x + w - 28, y - 21), (x - 29, y + 1), (x + w - 56, y + 23)):
            r = (cx, cy, cx + 28, cy + 20)
            if not hit(r): break
        rects.append(r); POS[n] = (cx, cy)
    for n in SEATS:
        x, y = POS[n]; y -= 1
        L.append(f'\t\ticonType = {{ name = "TFRKPHN_jt_tb{n}" position = {{ x = {x} y = {y + 1} }} spriteType = "GFX_TFRKPHN_jt_tbox" alwaystransparent = yes }}')
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jt_t{n}" position = {{ x = {x} y = {y + 2} }} text = "TFRKPHN_jt_t{n}" font = "hoi_16mbs" format = right maxWidth = 25 maxHeight = 20 alwaystransparent = yes }}')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_legend" position = { x = 520 y = 8 } spriteType = "GFX_TFRKPHN_jt_legend" alwaystransparent = yes }')
    for i, k in enumerate(('ct', 'cg', 'cr', 'cb', 'cu')):
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jt_lg_{k}" position = {{ x = {540 + i * 84} y = 16 }} text = "TFRKPHN_jt_lg_{k}" font = "hoi_16mbs" maxWidth = 72 maxHeight = 20 alwaystransparent = yes }}')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_footer" position = { x = 574 y = 536 } spriteType = "GFX_TFRKPHN_jl_footer" alwaystransparent = yes }')
    L.append('\t\tinstantTextBoxType = { name = "TFRKPHN_jt_foot1" position = { x = 578 y = 548 } text = "TFRKPHN_jt_foot1" font = "hoi_16mbs" maxWidth = 400 maxHeight = 20 alwaystransparent = yes }')
    L.append('\t\tinstantTextBoxType = { name = "TFRKPHN_jt_foot2" position = { x = 578 y = 568 } text = "TFRKPHN_jt_foot2" font = "hoi_16mbs" maxWidth = 400 maxHeight = 20 alwaystransparent = yes }')
    L.append('\t\tinstantTextBoxType = { name = "TFRKPHN_jt_foot3" position = { x = 578 y = 588 } text = "TFRKPHN_jt_foot3" font = "hoi_16mbs" maxWidth = 400 maxHeight = 20 alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_panel" position = { x = 574 y = 118 } spriteType = "GFX_TFRKPHN_jt_panel" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_pU" position = { x = 856 y = 124 } spriteType = "GFX_portrait_KOR_cho_won_jin_char_civilian_large" scale = 0.38 pdx_tooltip = "TFRKPHN_jt_bioU" }')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_pU15" position = { x = 856 y = 124 } spriteType = "GFX_TFRKPHN_jt_face_kjw" scale = 0.38 pdx_tooltip = "TFRKPHN_jt_bioU" }')
    for n, k, f, ahn in FACE_A:
        L.append(f'\t\ticonType = {{ name = "TFRKPHN_jt_pA{n}{k}" position = {{ x = 584 y = 124 }} spriteType = "GFX_TFRKPHN_jt_face_{k}" scale = 0.38 pdx_tooltip = "TFRKPHN_jt_bioA" }}')
    for i, s_ in enumerate('ABC'):
        L.append(f'\t\ticonType = {{ name = "TFRKPHN_jt_x{s_}" position = {{ x = {584 + i * 136} y = 124 }} spriteType = "GFX_TFRKPHN_l6_noface" scale = 0.38 pdx_tooltip = "TFRKPHN_jt_bioI" }}')
        for n in IFACE:
            L.append(f'\t\ticonType = {{ name = "TFRKPHN_jt_x{s_}{n}" position = {{ x = {584 + i * 136} y = 124 }} spriteType = "{iface(n)}" scale = 0.38 pdx_tooltip = "TFRKPHN_jt_bioI" }}')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_ringU" position = { x = 853 y = 121 } spriteType = "GFX_TFRKPHN_jt_ring_u" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_pA" position = { x = 584 y = 124 } spriteType = "GFX_TFRKPHN_l6_noface" scale = 0.38 pdx_tooltip = "TFRKPHN_jt_bioA" }')
    for n in SEATS:
        L.append(f'\t\ticonType = {{ name = "TFRKPHN_jt_pB{n}" position = {{ x = 720 y = 124 }} spriteType = "GFX_TFRKPHN_l6_pg{n}" scale = 0.38 pdx_tooltip = "TFRKPHN_l6_bio_g{n}" }}')
        L.append(f'\t\ticonType = {{ name = "TFRKPHN_jt_pC{n}" position = {{ x = 856 y = 124 }} spriteType = "GFX_TFRKPHN_l6_po{n}" scale = 0.38 pdx_tooltip = "TFRKPHN_l6_bio_o{n}" }}')
    for i, s in enumerate('ABC'):
        x0 = 582 + i * 136
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jt_n{s}" position = {{ x = {x0 + 68} y = 126 }} text = "TFRKPHN_jt_n{s}" font = "hoi_16mbs" maxWidth = 66 maxHeight = 20 alwaystransparent = yes }}')
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jt_q{s}" position = {{ x = {x0 + 68} y = 146 }} text = "TFRKPHN_jt_q{s}" font = "hoi_16mbs" maxWidth = 66 maxHeight = 20 alwaystransparent = yes }}')
        L.append(f'\t\tinstantTextBoxType = {{ name = "TFRKPHN_jt_s{s}" position = {{ x = {x0 + 68} y = 168 }} text = "TFRKPHN_jt_s{s}" font = "hoi_18mbs" maxWidth = 66 maxHeight = 22 alwaystransparent = yes }}')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_barp" position = { x = 582 y = 212 } spriteType = "GFX_TFRKPHN_jt_barp" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_barr" position = { x = 582 y = 212 } spriteType = "GFX_TFRKPHN_jt_barr" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_barb" position = { x = 582 y = 212 } spriteType = "GFX_TFRKPHN_jl_barb" alwaystransparent = yes }')
    L.append('\t\ticonType = { name = "TFRKPHN_jt_barbu" position = { x = 582 y = 212 } spriteType = "GFX_TFRKPHN_jt_barbu" alwaystransparent = yes }')
    L.append('\t\tinstantTextBoxType = { name = "TFRKPHN_jt_capt" position = { x = 582 y = 222 } text = "TFRKPHN_jt_capt" font = "hoi_16mbs" format = centre maxWidth = 400 maxHeight = 20 alwaystransparent = yes }')
    return '\n'.join(L) + '\n'

def sg_trig():
    L = ['\t\t\t# 제3지대 루트 3파전 (tri_local.py)']
    for n in SEATS:
        L.append(f'\t\t\tTFRKPHN_jt_tb{n}_visible = {{ {TRI} }}'); L.append(f'\t\t\tTFRKPHN_jt_t{n}_visible = {{ {TRI} }}')
        L.append(f'\t\t\tTFRKPHN_jt_pB{n}_visible = {{ {TRI} check_variable = {{ TFRKPHN_l6_sel = {n} }} NOT = {{ check_variable = {{ TFRKPHN_jt_sx = 2 }} }} }}')
        L.append(f'\t\t\tTFRKPHN_jt_pC{n}_visible = {{ {TRI} check_variable = {{ TFRKPHN_l6_sel = {n} }} NOT = {{ has_country_flag = TFRKPHN_jt_cons{n} }} NOT = {{ check_variable = {{ TFRKPHN_jt_sx = 3 }} }} }}')
    for k in ('legend', 'lg_ct', 'lg_cg', 'lg_cr', 'lg_cb', 'footer', 'foot1', 'foot2', 'foot3', 'panel', 'pA', 'nA', 'nB', 'nC', 'qA', 'qB', 'qC', 'sA', 'sB', 'sC', 'barp', 'barr', 'capt', 'lg_cu'):
        if k == 'pA': continue
        L.append(f'\t\t\tTFRKPHN_jt_{k}_visible = {{ {TRI} }}')
    L.append(f'\t\t\tTFRKPHN_jt_barb_visible = {{ {TRI} check_variable = {{ TFRKPHN_jt_scons = 0 }} }}')
    AHN = 'NOT = { has_focus_tree = TFRKPHN_sim_tree }'
    conds = []
    for n, k, f, rt in FACE_A:
        c = f'check_variable = {{ TFRKPHN_l6_sel = {n} }}' + {'ahn': f' {AHN}', 'sim': ' has_focus_tree = TFRKPHN_sim_tree', 'both': ''}[rt]
        L.append(f'\t\t\tTFRKPHN_jt_pA{n}{k}_visible = {{ {TRI} {c} NOT = {{ check_variable = {{ TFRKPHN_jt_sx = 1 }} }} }}')
        conds.append(f'NOT = {{ AND = {{ {c} }} }}')
    L.append(f'\t\t\tTFRKPHN_jt_pA_visible = {{ {TRI} {" ".join(conds)} NOT = {{ check_variable = {{ TFRKPHN_jt_sx = 1 }} }} }}')
    for i, s_ in enumerate('ABC'):
        NF = ' '.join(f'NOT = {{ check_variable = {{ TFRKPHN_l6_sel = {n} }} }}' for n in IFACE)
        L.append(f'\t\t\tTFRKPHN_jt_x{s_}_visible = {{ {TRI} check_variable = {{ TFRKPHN_jt_sx = {i + 1} }} {NF} }}')
        for n in IFACE:
            L.append(f'\t\t\tTFRKPHN_jt_x{s_}{n}_visible = {{ {TRI} check_variable = {{ TFRKPHN_jt_sx = {i + 1} }} check_variable = {{ TFRKPHN_l6_sel = {n} }} }}')
    L.append(f'\t\t\tTFRKPHN_jt_pU15_visible = {{ {TRI} check_variable = {{ TFRKPHN_jt_scons = 1 }} check_variable = {{ TFRKPHN_l6_sel = 15 }} }}')
    L.append(f'\t\t\tTFRKPHN_jt_pU_visible = {{ {TRI} check_variable = {{ TFRKPHN_jt_scons = 1 }} NOT = {{ check_variable = {{ TFRKPHN_l6_sel = 15 }} }} }}')
    for k in ('barbu', 'ringU'): L.append(f'\t\t\tTFRKPHN_jt_{k}_visible = {{ {TRI} check_variable = {{ TFRKPHN_jt_scons = 1 }} }}')
    L.append(f'\t\t\tTFRKPHN_l6_jp_line_visible = {{ NOT = {{ {TRI} }} }}')
    return '\n'.join(L) + '\n'

def per_seat(fn): return ''.join(fn(n) for n in SEATS)
SE = '''# [안내] 제3지대 루트 지방선거 3파전의 계산. tools/tri_local.py 가 만든다.
# TFRKPHN_l6_v# = 연합, TFRKPHN_jt_t# = 국민의힘, TFRKPHN_jt_o# = 민주당 (= 100 - 둘). 5(광주)는 14(전남광주)를 따라간다.
TFRKPHN_jt_route = {	# 안철수 줄기나 심상정 줄기가 아직 집권 중인가 (scripted effect 안에서 쓰는 깃발을 세운다)
	clr_country_flag = TFRKPHN_jt_route_ok
	if = { limit = { OR = { AND = { has_country_flag = TFRKPHN_e21_ahn has_government = market_liberal } AND = { has_country_flag = TFRKPHN_e21_sim_pres has_government = social_democrat } has_focus_tree = TFRKPHN_sim_tree } } set_country_flag = TFRKPHN_jt_route_ok }
}
TFRKPHN_jt_setup = {
	set_country_flag = TFRKPHN_l6_tri
	set_variable = { TFRKPHN_l6_sign = 1 }
	set_variable = { TFRKPHN_l6_neg = -1 }
	clr_country_flag = TFRKPHN_l6_ppp_rules
	set_variable = { TFRKPHN_l6_sel = 1 }
	# 연합의 기본 지지: 집권 정당 지지도에 따라 (0.25 면 24 쯤)
	set_temp_variable = { jt_pop = 0.25 }
	if = { limit = { has_government = market_liberal } set_temp_variable = { jt_pop = party_popularity@market_liberal } }
	if = { limit = { has_government = social_democrat } set_temp_variable = { jt_pop = party_popularity@social_democrat } }
	if = { limit = { check_variable = { jt_pop > 1.5 } } divide_temp_variable = { jt_pop = 100 } }
	set_temp_variable = { jt_a = jt_pop } multiply_temp_variable = { jt_a = 50 } add_to_temp_variable = { jt_a = 12 }
	clamp_temp_variable = { var = jt_a min = 14 max = 42 }
	if = { limit = { has_focus_tree = TFRKPHN_sim_tree } TFRKPHN_l6_jp_calc = yes }
''' + per_seat(lambda n: f'''	set_temp_variable = {{ jt_p = TFRKPHN_l6_v{n} }}
	set_temp_variable = {{ jt_s = jt_a }}
	clr_country_flag = TFRKPHN_jt_cons{n}
	if = {{ limit = {{ has_focus_tree = TFRKPHN_sim_tree check_variable = {{ jt_p > 54.5 }} }} set_country_flag = TFRKPHN_jt_cons{n} }}	# 국민의힘 우위: 민주당 대신 우공
''' + (f'''	if = {{ limit = {{ has_focus_tree = TFRKPHN_sim_tree has_variable = TFRKPHN_l6_j{n} }} set_temp_variable = {{ jt_s = TFRKPHN_l6_j{n} }} add_to_temp_variable = {{ jt_s = 4 }} }}
''' if n in JP else '') + f'''	set_temp_variable = {{ jt_q = 100 }} subtract_from_temp_variable = {{ jt_q = jt_s }}
	multiply_temp_variable = {{ jt_p = jt_q }} divide_temp_variable = {{ jt_p = 100 }}
	set_variable = {{ TFRKPHN_jt_t{n} = jt_p }} round_variable = TFRKPHN_jt_t{n}
	set_variable = {{ TFRKPHN_l6_v{n} = jt_s }} round_variable = TFRKPHN_l6_v{n}
	set_variable = {{ TFRKPHN_l6_n{n} = 0 }}
''') + '''	set_variable = { TFRKPHN_l6_v5 = TFRKPHN_l6_v14 } set_variable = { TFRKPHN_jt_t5 = TFRKPHN_jt_t14 }
	TFRKPHN_l6_draw = yes
	country_event = { id = tfrkphn.7409 days = 28 }	# 단일화 제안
}
# 단일화: 민주당과 (반국민의힘). 국민의힘 우위 지역의 3파전(민주당이 없는 곳)은 빼고, 연합과 민주당 가운데 약한 쪽이 물러난다. 물러난 쪽 표의 7할은 남은 후보, 3할은 국민의힘으로
TFRKPHN_jt_uni_d = {
	set_variable = { TFRKPHN_jt_uout = 0 }
''' + per_seat(lambda n: f'''	if = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_jt_cons{n} }}{" has_focus_tree = TFRKPHN_sim_tree" if n in D_NO_AHN else ""} }}
		set_temp_variable = {{ jt_o = 100 }} subtract_from_temp_variable = {{ jt_o = TFRKPHN_l6_v{n} }} subtract_from_temp_variable = {{ jt_o = TFRKPHN_jt_t{n} }}
		if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_v{n} > jt_o }} }}
			set_temp_variable = {{ jt_x = jt_o }} multiply_temp_variable = {{ jt_x = 0.5 }} subtract_from_temp_variable = {{ jt_x = 3 }} add_to_variable = {{ TFRKPHN_l6_v{n} = jt_x }}
			set_temp_variable = {{ jt_x = jt_o }} multiply_temp_variable = {{ jt_x = 0.2 }} subtract_from_temp_variable = {{ jt_x = 3 }} add_to_variable = {{ TFRKPHN_jt_t{n} = jt_x }}
			set_variable = {{ TFRKPHN_jt_x{n} = 3 }}
		}}
		else = {{
			set_temp_variable = {{ jt_x = TFRKPHN_l6_v{n} }} multiply_temp_variable = {{ jt_x = 0.2 }} subtract_from_temp_variable = {{ jt_x = 3 }} add_to_variable = {{ TFRKPHN_jt_t{n} = jt_x }}
			set_temp_variable = {{ jt_x = TFRKPHN_l6_v{n} }} multiply_temp_variable = {{ jt_x = 0.3 }} add_to_temp_variable = {{ jt_x = 6 }}
			set_variable = {{ TFRKPHN_l6_v{n} = jt_x }} add_to_variable = {{ TFRKPHN_jt_uout = 1 }}
			set_variable = {{ TFRKPHN_jt_x{n} = 1 }}
		}}
		round_variable = TFRKPHN_l6_v{n} round_variable = TFRKPHN_jt_t{n}
	}}
''') + '''	set_variable = { TFRKPHN_l6_v5 = TFRKPHN_l6_v14 }
	TFRKPHN_l6_draw = yes
}
# 단일화: 국민의힘과 (반민주당, 안철수 줄기만). 연합과 국민의힘 가운데 약한 쪽이 물러난다
TFRKPHN_jt_uni_p = {
	set_variable = { TFRKPHN_jt_uout = 0 }
''' + per_seat(lambda n: '' if n in P_NO_AHN else f'''	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_v{n} > TFRKPHN_jt_t{n} }} }}
		set_temp_variable = {{ jt_x = TFRKPHN_jt_t{n} }} multiply_temp_variable = {{ jt_x = 0.5 }} subtract_from_temp_variable = {{ jt_x = 3 }} add_to_variable = {{ TFRKPHN_l6_v{n} = jt_x }}
		set_temp_variable = {{ jt_x = TFRKPHN_jt_t{n} }} multiply_temp_variable = {{ jt_x = 0.3 }} add_to_temp_variable = {{ jt_x = 6 }}
		set_variable = {{ TFRKPHN_jt_t{n} = jt_x }} set_variable = {{ TFRKPHN_jt_x{n} = 2 }}
	}}
	else = {{
		set_temp_variable = {{ jt_x = TFRKPHN_l6_v{n} }} multiply_temp_variable = {{ jt_x = 0.5 }} subtract_from_temp_variable = {{ jt_x = 3 }} add_to_variable = {{ TFRKPHN_jt_t{n} = jt_x }}
		set_temp_variable = {{ jt_x = TFRKPHN_l6_v{n} }} multiply_temp_variable = {{ jt_x = 0.3 }} add_to_temp_variable = {{ jt_x = 6 }}
		set_variable = {{ TFRKPHN_l6_v{n} = jt_x }} add_to_variable = {{ TFRKPHN_jt_uout = 1 }} set_variable = {{ TFRKPHN_jt_x{n} = 1 }}
	}}
	round_variable = TFRKPHN_l6_v{n} round_variable = TFRKPHN_jt_t{n}
''') + '''	set_variable = { TFRKPHN_l6_v5 = TFRKPHN_l6_v14 } set_variable = { TFRKPHN_jt_t5 = TFRKPHN_jt_t14 }
	TFRKPHN_l6_draw = yes
}
# 기존 계산(TFRKPHN_l6_draw) 끝에 불린다: 열여섯 곳의 땅 색, 띠 색, 판세 수를 다시 셈한다
TFRKPHN_jt_draw = {
	set_variable = { TFRKPHN_l6_cr = 0 } set_variable = { TFRKPHN_l6_cg = 0 } set_variable = { TFRKPHN_l6_cb = 0 } set_variable = { TFRKPHN_l6_ct = 0 } set_variable = { TFRKPHN_l6_cu = 0 } set_variable = { TFRKPHN_jt_scons = 0 }
	set_variable = { TFRKPHN_jt_sx = 0 } set_variable = { TFRKPHN_l6_xsel = 0 }	# 고른 자리에서 단일화로 물러나 무소속 거물이 들어온 칸 (1 연합, 2 국민의힘, 3 민주당). 연합이 물러난 자리는 상황실 행동이 막힌다
	set_variable = { TFRKPHN_jt_t5 = TFRKPHN_jt_t14 }
''' + per_seat(lambda n: f'''	clamp_variable = {{ var = TFRKPHN_jt_t{n} min = 0 max = 80 }}
	set_variable = {{ TFRKPHN_jt_o{n} = 100 }} subtract_from_variable = {{ TFRKPHN_jt_o{n} = TFRKPHN_l6_v{n} }} subtract_from_variable = {{ TFRKPHN_jt_o{n} = TFRKPHN_jt_t{n} }}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_o{n} < 0 }} }} add_to_variable = {{ TFRKPHN_jt_t{n} = TFRKPHN_jt_o{n} }} set_variable = {{ TFRKPHN_jt_o{n} = 0 }} }}
	if = {{ limit = {{ NOT = {{ check_variable = {{ TFRKPHN_jt_t{n} > TFRKPHN_l6_v{n} }} }} NOT = {{ check_variable = {{ TFRKPHN_jt_o{n} > TFRKPHN_l6_v{n} }} }} }}
		set_temp_variable = {{ jt_m = TFRKPHN_jt_t{n} }} if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_o{n} > jt_m }} }} set_temp_variable = {{ jt_m = TFRKPHN_jt_o{n} }} }}
		set_temp_variable = {{ jt_g = TFRKPHN_l6_v{n} }} subtract_from_temp_variable = {{ jt_g = jt_m }}
		set_variable = {{ TFRKPHN_jt_w{n} = 1 }} set_variable = {{ TFRKPHN_l6_f{n} = 14 }}
	}}
	else_if = {{ limit = {{ NOT = {{ check_variable = {{ TFRKPHN_jt_o{n} > TFRKPHN_jt_t{n} }} }} }}
		set_temp_variable = {{ jt_m = TFRKPHN_l6_v{n} }} if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_o{n} > jt_m }} }} set_temp_variable = {{ jt_m = TFRKPHN_jt_o{n} }} }}
		set_temp_variable = {{ jt_g = TFRKPHN_jt_t{n} }} subtract_from_temp_variable = {{ jt_g = jt_m }}
		set_variable = {{ TFRKPHN_jt_w{n} = 2 }}
		set_temp_variable = {{ jt_k = jt_g }} divide_temp_variable = {{ jt_k = 4 }} round_temp_variable = jt_k clamp_temp_variable = {{ var = jt_k min = 0 max = 5 }}
		set_variable = {{ TFRKPHN_l6_f{n} = 7 }} add_to_variable = {{ TFRKPHN_l6_f{n} = jt_k }}
	}}
	else = {{
		set_temp_variable = {{ jt_m = TFRKPHN_l6_v{n} }} if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_t{n} > jt_m }} }} set_temp_variable = {{ jt_m = TFRKPHN_jt_t{n} }} }}
		set_temp_variable = {{ jt_g = TFRKPHN_jt_o{n} }} subtract_from_temp_variable = {{ jt_g = jt_m }}
		set_variable = {{ TFRKPHN_jt_w{n} = 3 }}
		set_temp_variable = {{ jt_k = jt_g }} divide_temp_variable = {{ jt_k = 4 }} round_temp_variable = jt_k clamp_temp_variable = {{ var = jt_k min = 0 max = 5 }}
		set_variable = {{ TFRKPHN_l6_f{n} = 6 }} subtract_from_variable = {{ TFRKPHN_l6_f{n} = jt_k }}
		if = {{ limit = {{ has_country_flag = TFRKPHN_jt_cons{n} }} set_variable = {{ TFRKPHN_l6_f{n} = 13 }} }}
	}}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_x{n} = TFRKPHN_jt_w{n} }} }} set_variable = {{ TFRKPHN_l6_f{n} = 15 }} set_variable = {{ TFRKPHN_l6_c{n} = 2 }} }}	# 무소속 거물이 앞선다
	else_if = {{ limit = {{ check_variable = {{ jt_g < 2.5 }} }} set_variable = {{ TFRKPHN_l6_c{n} = 2 }} add_to_variable = {{ TFRKPHN_l6_cg = 1 }} }}
	else_if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_w{n} = 1 }} }} set_variable = {{ TFRKPHN_l6_c{n} = 5 }} add_to_variable = {{ TFRKPHN_l6_ct = 1 }} }}
	else_if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_w{n} = 2 }} }} set_variable = {{ TFRKPHN_l6_c{n} = 1 }} add_to_variable = {{ TFRKPHN_l6_cr = 1 }} }}
	else_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_cons{n} }} set_variable = {{ TFRKPHN_l6_c{n} = 4 }} add_to_variable = {{ TFRKPHN_l6_cu = 1 }} }}
	else = {{ set_variable = {{ TFRKPHN_l6_c{n} = 3 }} add_to_variable = {{ TFRKPHN_l6_cb = 1 }} }}
	if = {{ limit = {{ check_variable = {{ TFRKPHN_l6_sel = {n} }} }}
		set_variable = {{ TFRKPHN_jt_sv = TFRKPHN_l6_v{n} }} set_variable = {{ TFRKPHN_jt_st = TFRKPHN_jt_t{n} }} set_variable = {{ TFRKPHN_jt_so = TFRKPHN_jt_o{n} }}
		set_variable = {{ TFRKPHN_jt_sw = TFRKPHN_jt_w{n} }} set_variable = {{ TFRKPHN_jt_sx = TFRKPHN_jt_x{n} }}
		if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_x{n} = 1 }} }} set_variable = {{ TFRKPHN_l6_xsel = 1 }} }}
		if = {{ limit = {{ has_country_flag = TFRKPHN_jt_cons{n} }} set_variable = {{ TFRKPHN_jt_scons = 1 }} }}
		set_variable = {{ TFRKPHN_l6_sv = 50 }} if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_w{n} = 1 }} }} add_to_variable = {{ TFRKPHN_l6_sv = jt_g }} }} else = {{ subtract_from_variable = {{ TFRKPHN_l6_sv = jt_g }} }}
	}}
''') + '''	set_variable = { TFRKPHN_l6_f5 = TFRKPHN_l6_f14 } set_variable = { TFRKPHN_l6_c5 = TFRKPHN_l6_c14 }
	set_variable = { TFRKPHN_jt_rf = TFRKPHN_jt_sv } divide_variable = { TFRKPHN_jt_rf = 5 } round_variable = TFRKPHN_jt_rf add_to_variable = { TFRKPHN_jt_rf = 1 } clamp_variable = { var = TFRKPHN_jt_rf min = 1 max = 21 }
	set_variable = { TFRKPHN_jt_bf = TFRKPHN_jt_so } divide_variable = { TFRKPHN_jt_bf = 5 } round_variable = TFRKPHN_jt_bf add_to_variable = { TFRKPHN_jt_bf = 1 } clamp_variable = { var = TFRKPHN_jt_bf min = 1 max = 21 }
}
TFRKPHN_jt_count = {
	set_country_flag = TFRKPHN_l6_done
	clr_country_flag = TFRKPHN_l6_on
	TFRKPHN_l6_draw = yes
	set_variable = { TFRKPHN_jt_wa = 0 } set_variable = { TFRKPHN_jt_wp = 0 } set_variable = { TFRKPHN_jt_wd = 0 } set_variable = { TFRKPHN_jt_wu = 0 } set_variable = { TFRKPHN_jt_wi = 0 }
''' + per_seat(lambda n: f'''	if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_x{n} = TFRKPHN_jt_w{n} }} }} set_country_flag = TFRKPHN_jt_w{n}_i add_to_variable = {{ TFRKPHN_jt_wi = 1 }} }}
	else_if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_w{n} = 1 }} }} set_country_flag = TFRKPHN_jt_w{n}_a add_to_variable = {{ TFRKPHN_jt_wa = 1 }} }}
	else_if = {{ limit = {{ check_variable = {{ TFRKPHN_jt_w{n} = 2 }} }} set_country_flag = TFRKPHN_jt_w{n}_p add_to_variable = {{ TFRKPHN_jt_wp = 1 }} }}
	else_if = {{ limit = {{ has_country_flag = TFRKPHN_jt_cons{n} }} set_country_flag = TFRKPHN_jt_w{n}_u add_to_variable = {{ TFRKPHN_jt_wu = 1 }} }}
	else = {{ set_country_flag = TFRKPHN_jt_w{n}_d add_to_variable = {{ TFRKPHN_jt_wd = 1 }} }}
''') + '''	set_variable = { TFRKPHN_l6_wins = TFRKPHN_jt_wa }
	country_event = { id = tfrkphn.7406 }
}
'''

ON = '''# [안내] 제3지대 루트 지방선거 3파전: 2026년 봄 상황실을 열고(광주전남 통합 깃발이 없어도), 남은 날이 0이 되면 개표. tools/tri_local.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = {
				limit = { original_tag = KOR date > 2026.4.3 date < 2026.6.1 NOT = { has_country_flag = TFRKPHN_l6_started } OR = { AND = { has_country_flag = TFRKPHN_e21_ahn has_government = market_liberal } has_focus_tree = TFRKPHN_sim_tree } }
				set_country_flag = TFRKPHN_l6_started
				country_event = { id = tfrkphn.6751 }
			}
			if = { limit = { has_country_flag = TFRKPHN_l6_tri has_variable = TFRKPHN_l6_days check_variable = { TFRKPHN_l6_days < 0.5 } NOT = { has_country_flag = TFRKPHN_l6_done } } TFRKPHN_jt_count = yes }
		}
	}
}
'''

EV = '''# [안내] 제3지대 루트 지방선거 개표 (7406). tools/tri_local.py 가 만든다. 글은 Claude 가 씀.
add_namespace = tfrkphn
country_event = {	# 단일화 제안 (상황실이 열리고 28일 뒤)
	id = tfrkphn.7409
	title = tfrkphn.7409.t
	desc = tfrkphn.7409.d
	picture = GFX_TFRKPHN_le26_6751
	is_triggered_only = yes
	trigger = { has_country_flag = TFRKPHN_l6_tri NOT = { has_country_flag = TFRKPHN_l6_done } }
	option = {
		name = tfrkphn.7409.a
		custom_effect_tooltip = TFRKPHN_jt_uni_d_tt
		hidden_effect = { TFRKPHN_jt_uni_d = yes set_country_flag = TFRKPHN_jt_uni_dem }
		add_stability = -0.01
		ai_chance = { factor = 1 }
	}
	option = {
		name = tfrkphn.7409.b
		trigger = { NOT = { has_focus_tree = TFRKPHN_sim_tree } }
		custom_effect_tooltip = TFRKPHN_jt_uni_p_tt
		hidden_effect = { TFRKPHN_jt_uni_p = yes set_country_flag = TFRKPHN_jt_uni_ppp }
		add_stability = -0.01
		ai_chance = { factor = 1 }
	}
	option = {
		name = tfrkphn.7409.c
		add_political_power = 30
		add_stability = 0.02
		ai_chance = { factor = 1 }
	}
}
country_event = {
	id = tfrkphn.7406
	title = tfrkphn.7406.t
	desc = tfrkphn.7406.d
	picture = GFX_TFRKPHN_le26_count_anim
	is_triggered_only = yes
	option = {
		name = tfrkphn.7406.a
		if = { limit = { check_variable = { TFRKPHN_jt_wa > 8.5 } } add_stability = 0.05 add_political_power = 100 }
		else_if = { limit = { check_variable = { TFRKPHN_jt_wa > 3.5 } } add_stability = 0.02 add_political_power = 40 }
		else = { add_stability = -0.04 }
	}
}
'''

def dt(name, cases, default):
    s = f'defined_text = {{ name = {name}'
    for trig, key in cases: s += f' text = {{ trigger = {{ {trig} }} localization_key = {key} }}'
    return s + f' text = {{ localization_key = {default} }} }}\n'

def names():
    s = rd('localisation/korean/TFRKPHN_le26_l_korean.yml'); N = {}
    for m in re.finditer(r'TFRKPHN_l6_bio_([go]\d+):0 "[^"]*?§Y([^§]+)§!', s): N[m.group(1)] = m.group(2)
    return N

def SL():
    s = '# [안내] 제3지대 루트 지방선거 3파전의 글. tools/tri_local.py 가 만든다.\n'
    IX = lambda k: [(f'check_variable = {{ TFRKPHN_jt_sx = {k} }} check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_in{n}') for n in IND]
    s += dt('TFRKPHN_jt_bioI_dt', [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_bi{n}') for n in IND], 'TFRKPHN_jt_i_party')
    s += dt('TFRKPHN_jt_qB_dt', [('check_variable = { TFRKPHN_jt_sx = 2 }', 'TFRKPHN_jt_i_party')], 'TFRKPHN_jt_p_party')
    s += dt('TFRKPHN_jt_wi_dt', [('check_variable = { TFRKPHN_jt_wi > 0.5 }', 'TFRKPHN_jt_wi_line')], 'TFRKPHN_empty_rec')
    s += dt('TFRKPHN_jt_nC_dt', IX(3) + [(f'check_variable = {{ TFRKPHN_jt_scons = 1 }} check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_un{n}') for n in U] + [('check_variable = { TFRKPHN_jt_scons = 1 }', 'TFRKPHN_jt_u_name')] + [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_nC{n}') for n in SEATS[:-1]], f'TFRKPHN_jt_nC{SEATS[-1]}')
    s += dt('TFRKPHN_jt_qC_dt', [('check_variable = { TFRKPHN_jt_sx = 3 }', 'TFRKPHN_jt_i_party'), ('check_variable = { TFRKPHN_jt_scons = 1 }', 'TFRKPHN_jt_u_party')], 'TFRKPHN_jt_d_party')
    s += dt('TFRKPHN_jt_qA_dt', [('check_variable = { TFRKPHN_jt_sx = 1 }', 'TFRKPHN_jt_i_party')] + [(f'has_focus_tree = TFRKPHN_sim_tree check_variable = {{ TFRKPHN_l6_sel = {n} }}', 'TFRKPHN_jt_a_party_sim') for n in sorted(JP_SEATS_SIM)] + [(f'NOT = {{ has_focus_tree = TFRKPHN_sim_tree }} check_variable = {{ TFRKPHN_l6_sel = {n} }}', 'TFRKPHN_jt_a_party_sim') for n in sorted(JP_SEATS_AHN)], 'TFRKPHN_jt_a_party')
    s += dt('TFRKPHN_jt_bioA_dt', [(f'has_focus_tree = TFRKPHN_sim_tree check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_bas{n}') for n in A_SIM] + [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_bah{n}') for n in A_AHN], 'TFRKPHN_jt_a_gen')
    s += dt('TFRKPHN_jt_bioU_dt', [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_bu{n}') for n in U], 'TFRKPHN_jt_u_name')
    s += dt('TFRKPHN_jt_sC_dt', [('check_variable = { TFRKPHN_jt_scons = 1 }', 'TFRKPHN_jt_sC_u')], 'TFRKPHN_jt_sC_d')
    s += dt('TFRKPHN_jt_foot3_dt', [('has_focus_tree = TFRKPHN_sim_tree', 'TFRKPHN_jt_foot3_sim')], 'TFRKPHN_jt_foot3_gen')
    s += dt('TFRKPHN_jt_uni_d_no', [('NOT = { has_focus_tree = TFRKPHN_sim_tree }', 'TFRKPHN_jt_uni_d_no_ahn')], 'TFRKPHN_empty_rec')
    s += dt('TFRKPHN_jt_wu_dt', [('check_variable = { TFRKPHN_jt_wu > 0.5 }', 'TFRKPHN_jt_wu_line')], 'TFRKPHN_empty_rec')
    for k in 'AB':
        s += dt(f'TFRKPHN_jt_n{k}_dt', IX('AB'.index(k) + 1) + [(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}', f'TFRKPHN_jt_n{k}{n}') for n in SEATS[:-1]], f'TFRKPHN_jt_n{k}{SEATS[-1]}')
    s += dt('TFRKPHN_jt_capt_dt', [('check_variable = { TFRKPHN_jt_sx = TFRKPHN_jt_sw }', 'TFRKPHN_jt_capt_i')] + [('check_variable = { TFRKPHN_jt_sw = 1 }', 'TFRKPHN_jt_capt_a'), ('check_variable = { TFRKPHN_jt_sw = 2 }', 'TFRKPHN_jt_capt_p'), ('check_variable = { TFRKPHN_jt_scons = 1 }', 'TFRKPHN_jt_capt_u')], 'TFRKPHN_jt_capt_d')
    s += dt('TFRKPHN_jt_res_dt', [('check_variable = { TFRKPHN_jt_wa > 8.5 }', 'TFRKPHN_jt_res_big'), ('check_variable = { TFRKPHN_jt_wa > 3.5 }', 'TFRKPHN_jt_res_mid')], 'TFRKPHN_jt_res_low')
    # 칩 풍선말: 3지대면 세 사람, 우공 3파전이면 그쪽(1~3), 아니면 원래 글
    for n in range(1, 18):
        cases = [(f'has_country_flag = TFRKPHN_l6_tri has_country_flag = TFRKPHN_jt_cons{n}', f'TFRKPHN_jt_chip{n}_tric'), ('has_country_flag = TFRKPHN_l6_tri', f'TFRKPHN_jt_chip{n}_tri')] if n in SEATS else []
        if n <= 3 or n == 10: cases.append(('has_country_flag = TFRKPHN_l6_jo', f'TFRKPHN_jl_chip{n}_jo'))
        s += dt(f'TFRKPHN_jt_chip{n}_dt', cases, f'TFRKPHN_jt_chip{n}_base')
    return s

def loc():
    N = names(); T = {}
    src = rd('localisation/korean/TFRKPHN_le26_l_korean.yml')
    for n in range(1, 18):
        m = re.search(rf'^ TFRKPHN_l6_chip{n}_tt:0 "(.*)"$', src, re.M)
        if m: T[f'TFRKPHN_jt_chip{n}_base'] = m.group(1)
        T[f'TFRKPHN_l6_chip{n}_tt'] = f'[TFRKPHN_jt_chip{n}_dt]'
    for n in SEATS:
        a = JP.get(n, '연합 후보')
        T[f'TFRKPHN_jt_nA{n}'] = f'[TFRKPHN_jt_nA{n}_s]'
        T[f'TFRKPHN_jt_nB{n}'] = N.get(f'g{n}', '국민의힘 후보')
        T[f'TFRKPHN_jt_nC{n}'] = N.get(f'o{n}', '민주당 후보')
        T[f'TFRKPHN_jt_t{n}'] = f'[?TFRKPHN_jt_t{n}|0]'
        T[f'TFRKPHN_jt_chip{n}_tric'] = f'§Y{NAME[n]}§!  §Y3파전§! (국민의힘 우위 지역)\\n§O정의당§! [TFRKPHN_jt_nA{n}_s] [?TFRKPHN_l6_v{n}|0]\\n§R국민의힘§! {T[f"TFRKPHN_jt_nB{n}"]} [?TFRKPHN_jt_t{n}|0]\\n우리공화당 {U.get(n, "우공 후보")} [?TFRKPHN_jt_o{n}|0]\\n누르면 이 자리를 고릅니다.'
        T[f'TFRKPHN_jt_chip{n}_tri'] = f'§Y{NAME[n]}§!  §Y3파전§!\\n§O연합§! [TFRKPHN_jt_nA{n}_s] [?TFRKPHN_l6_v{n}|0]\\n§R국민의힘§! {T[f"TFRKPHN_jt_nB{n}"]} [?TFRKPHN_jt_t{n}|0]\\n§B민주당§! {T[f"TFRKPHN_jt_nC{n}"]} [?TFRKPHN_jt_o{n}|0]\\n누르면 이 자리를 고릅니다.'
    for k in 'ABC': T[f'TFRKPHN_jt_n{k}'] = f'[TFRKPHN_jt_n{k}_dt]'
    T['TFRKPHN_jt_qA'] = '[TFRKPHN_jt_qA_dt]'; T['TFRKPHN_jt_qB'] = '[TFRKPHN_jt_qB_dt]'; T['TFRKPHN_jt_i_party'] = '무소속'; T['TFRKPHN_jt_p_party'] = '국민의힘'; T['TFRKPHN_jt_bioI'] = '[TFRKPHN_jt_bioI_dt]'
    for n, nm in IND.items(): T[f'TFRKPHN_jt_in{n}'] = nm
    T['TFRKPHN_jt_capt_i'] = '무소속 후보가 앞섭니다'; T['TFRKPHN_jt_wi_line'] = ' 무소속 [?TFRKPHN_jt_wi|0]곳.'; T['TFRKPHN_jt_qC'] = '[TFRKPHN_jt_qC_dt]'
    T['TFRKPHN_jt_a_party'] = '연합'; T['TFRKPHN_jt_a_party_sim'] = '정의당'; T['TFRKPHN_jt_d_party'] = '민주당'; T['TFRKPHN_jt_u_party'] = '우공'; T['TFRKPHN_jt_u_name'] = '우공 후보'
    T['TFRKPHN_jt_sA'] = '§O[?TFRKPHN_jt_sv|0]§!'; T['TFRKPHN_jt_sB'] = '§R[?TFRKPHN_jt_st|0]§!'; T['TFRKPHN_jt_sC'] = '[TFRKPHN_jt_sC_dt]'
    T['TFRKPHN_jt_sC_d'] = '§B[?TFRKPHN_jt_so|0]§!'; T['TFRKPHN_jt_sC_u'] = '[?TFRKPHN_jt_so|0]'
    T['TFRKPHN_jt_capt_u'] = '우공 후보가 앞섭니다'
    T['TFRKPHN_jt_wu_line'] = ' 우리공화당 [?TFRKPHN_jt_wu|0]곳.'
    T['TFRKPHN_jt_capt'] = '[TFRKPHN_jt_capt_dt]'
    T['TFRKPHN_jt_capt_a'] = '연합 후보가 앞섭니다'; T['TFRKPHN_jt_capt_p'] = '국민의힘 후보가 앞섭니다'; T['TFRKPHN_jt_capt_d'] = '민주당 후보가 앞섭니다'
    T['TFRKPHN_jt_lg_ct'] = '연합 우세 [?TFRKPHN_l6_ct|0]'; T['TFRKPHN_jt_lg_cg'] = '경합 [?TFRKPHN_l6_cg|0]'
    T['TFRKPHN_jt_lg_ct'] = '연합 [?TFRKPHN_l6_ct|0]'; T['TFRKPHN_jt_lg_cg'] = '경합 [?TFRKPHN_l6_cg|0]'
    T['TFRKPHN_jt_lg_cr'] = '국힘 [?TFRKPHN_l6_cr|0]'; T['TFRKPHN_jt_lg_cb'] = '민주 [?TFRKPHN_l6_cb|0]'; T['TFRKPHN_jt_lg_cu'] = '우공 [?TFRKPHN_l6_cu|0]'
    T['TFRKPHN_jt_foot1'] = '§Y열여섯 곳 모두 3파전§!: 최다 득표가 이깁니다.'
    T['TFRKPHN_jt_foot2'] = '딱지 숫자는 §O연합§!, 빨간 상자는 §R국민의힘§! 지지입니다.'
    T['TFRKPHN_jt_foot3'] = '[TFRKPHN_jt_foot3_dt]'
    T['TFRKPHN_jt_foot3_sim'] = '국민의힘 우위 지역은 민주당 대신 §Y우공§!이 나옵니다.'
    T['TFRKPHN_jt_foot3_gen'] = '행동은 연합 후보의 지지를 올립니다.'
    def bio(nm, party):
        return f'§Y{nm}§!  {party}' + (f'\\n§Y이력:§!\\n{BIO[nm]}' if nm in BIO else '')
    for n, nm in A_SIM.items():
        T[f'TFRKPHN_jt_as{n}'] = nm; T[f'TFRKPHN_jt_bas{n}'] = bio(nm, '정의당' if n in JP_SEATS_SIM else '제3지대 연합')
    for n, nm in A_AHN.items():
        T[f'TFRKPHN_jt_ah{n}'] = nm; T[f'TFRKPHN_jt_bah{n}'] = bio(nm, '정의당' if n in JP_SEATS_AHN else '제3지대 연합')
    for n, nm in U.items():
        T[f'TFRKPHN_jt_un{n}'] = nm; T[f'TFRKPHN_jt_bu{n}'] = bio(nm, '우리공화당')
    T['TFRKPHN_jt_bioA'] = '[TFRKPHN_jt_bioA_dt]'; T['TFRKPHN_jt_bioU'] = '[TFRKPHN_jt_bioU_dt]'
    T['TFRKPHN_jt_a_gen'] = '연합 후보'
    T['tfrkphn.7406.t'] = '세 가지 색'
    T['tfrkphn.7406.d'] = '개표 방송은 세 갈래 막대로 시작됐다. 방송사들은 처음으로 지도를 두 가지가 아니라 세 가지 색으로 칠했다. 날이 밝을 무렵 열여섯 곳의 색이 모두 정해졌다. 연합 [?TFRKPHN_jt_wa|0]곳, 국민의힘 [?TFRKPHN_jt_wp|0]곳, 민주당 [?TFRKPHN_jt_wd|0]곳.[TFRKPHN_jt_wu_dt][TFRKPHN_jt_wi_dt]\\n\\n[TFRKPHN_jt_res_dt]\\n\\n개표 방송 진행자들은 밤새 낯선 말을 연습해야 했다. 양자 대결에 맞춰 써 둔 원고에는 앞서는 쪽과 뒤지는 쪽밖에 없었다. 삼등이 일등의 표를 얼마나 가져갔는지를 설명하느라 해설 위원의 말은 길어졌고, 화면 아래 자막은 두 줄에서 세 줄로 늘었다. 새벽 세 시가 넘도록 순서가 정해지지 않은 곳도 있었다. 그런 곳의 선거 사무소 세 군데는 모두 불을 끄지 못했다.\\n\\n아침 신문들은 지도를 1면에 실었다. 두 가지 색으로만 칠하던 지도에 세 번째 색이 들어간 것은 여러 해 만이었다. 한 신문은 거대 양당의 시대가 저문다고 썼고, 다른 신문은 표가 갈린 덕에 어부지리를 본 곳이 절반이라고 썼다. 두 기사는 같은 숫자를 놓고 다른 제목을 달았다. 정치학 교수들은 방송에 나와 다음 총선의 셈법이 달라졌다고 말했고, 거대 양당의 당사에서는 그날 아침부터 책임을 묻는 목소리가 나왔다.\\n\\n개표가 끝난 뒤 연합 상황실 벽의 지도에는 주황 스티커가 [?TFRKPHN_jt_wa|0]장 붙었다. 상황실장은 쓰지 않은 스티커를 세어 보다가 상자째 서랍에 넣었다.'
    T['TFRKPHN_jt_res_big'] = '연합이 가장 많은 자리를 가져갔다. 두 거대 정당이 나눠 갖던 지도에 처음으로 셋째 색이 가장 넓게 칠해졌다. 양당의 텃밭이라던 곳 몇 군데에서도 주황색이 나왔다.'
    T['TFRKPHN_jt_res_mid'] = '연합은 몇 곳을 가져갔지만 지도의 대부분은 여전히 두 거대 정당의 색이었다. 그래도 양당이 번갈아 이기던 자리 몇 곳에 주황색이 박혔다.'
    T['TFRKPHN_jt_res_low'] = '연합은 거의 이기지 못했다. 집권 연합의 이름으로 치른 첫 지방선거에서 표는 다시 두 거대 정당으로 돌아갔다. 연합 후보들은 대부분 셋째에 머물렀다.'
    T['tfrkphn.7406.a'] = '셋째 색은 지워지지 않았다.'
    T['tfrkphn.7409.t'] = '세 가지 발표문'
    T['tfrkphn.7409.d'] = '선거를 한 달 앞두고 국회 의원회관의 한 사무실로 전화가 왔다. 민주당 사무총장이었다. 용건은 짧았다. 열여섯 곳 가운데 연합과 민주당이 표를 나눠 국민의힘에 자리를 내주게 생긴 곳이 여럿이라는 것이었다. 한 줄로 서자는 이야기였다.\\n\\n같은 주에 국민의힘 쪽에서도 다른 셈법을 들고 찾아온 사람이 있었다. 민주당을 막으려면 이번만큼은 손을 잡자는 것이었다.\\n\\n연합 상황실의 반응은 갈렸다. 한쪽은 지방 권력을 나눠 받는 것도 연합의 성과라고 했고, 다른 쪽은 제3지대가 어느 한쪽과 손을 잡는 순간 더는 제3지대가 아니라고 했다. 셈도 간단하지 않았다. 어느 쪽과 손을 잡든 연합이 더 약한 자리에서는 연합 후보가 물러나야 했다. 이미 현수막을 걸고 명함을 찍은 후보들이었다.\\n\\n연합 안에서도 셈은 달랐다. 정의당 출신 후보들은 민주당과 손잡는 쪽을, 국민의당 출신 후보들은 국민의힘과 손잡는 쪽을 조용히 바랐다. 같은 연합의 두 날개가 서로 다른 전화를 기다리고 있었다.\\n\\n여론조사 회사가 보내온 가상 대결 표는 열여섯 장이었다. 손을 잡았을 때와 잡지 않았을 때의 숫자가 나란히 적혀 있었고, 실무자들은 그 표에 형광펜으로 세 가지 색을 칠했다.\\n\\n대통령은 상황실 회의에서 지도 위의 주황 스티커를 한참 보았다. 스티커는 아직 몇 장 되지 않았다.\\n\\n그날 밤 연합 대변인실은 발표문 세 가지를 모두 써 두었다. 막내 행정관이 세 장을 나란히 출력해 상황실장 책상에 올렸고, 상황실장은 셋 가운데 하나만 남기고 나머지 두 장을 파쇄기에 넣었다.'
    T['tfrkphn.7409.a'] = '민주당과 한 줄로 선다.'
    T['tfrkphn.7409.b'] = '국민의힘과 한 줄로 선다.'
    T['tfrkphn.7409.c'] = '셋이 끝까지 간다.'
    T['TFRKPHN_jt_uni_d_tt'] = '연합과 민주당이 맞서는 자리마다 약한 쪽이 물러납니다 (국민의힘 우위 지역의 3파전은 빼고).\\n물러난 쪽 표의 §G7할§!은 남은 후보에게, §R3할§!은 국민의힘으로 갑니다.\\n연합이 약한 자리에서는 §R연합 후보가 물러나고, 그 자리에서는 상황실 행동을 할 수 없습니다§!.\\n물러난 자리에는 그 지역의 §Y무소속 거물§!이 나서서 물러난 쪽 표의 3할을 가져갑니다.\\n[TFRKPHN_jt_uni_d_no]'
    T['TFRKPHN_jt_uni_d_no_ahn'] = '§Y성향이 맞지 않아 단일화하지 않는 자리§!: 부산(이언주), 대구(유승민)'
    T['TFRKPHN_jt_uni_p_tt'] = '연합과 국민의힘 가운데 약한 쪽이 자리마다 물러납니다.\\n물러난 쪽 표의 §G7할§!은 남은 후보에게, §R3할§!은 민주당으로 갑니다.\\n연합이 약한 자리에서는 §R연합 후보가 물러나고, 그 자리에서는 상황실 행동을 할 수 없습니다§!.\\n물러난 자리에는 그 지역의 §Y무소속 거물§!이 나서서 물러난 쪽 표의 3할을 가져갑니다.\\n§Y성향이 맞지 않아 단일화하지 않는 자리§!: 울산, 경남, 제주(정의당), 경기(김동연), 전북(정동영), 전남광주(박지원)'
    return T

def SL2():
    s = ''
    for n in SEATS:
        cases = []
        if n in A_SIM: cases.append(('has_focus_tree = TFRKPHN_sim_tree', f'TFRKPHN_jt_as{n}'))
        if n in A_AHN: cases.append(('NOT = { has_focus_tree = TFRKPHN_sim_tree }', f'TFRKPHN_jt_ah{n}'))
        s += dt(f'TFRKPHN_jt_nA{n}_s', cases, 'TFRKPHN_jt_a_gen')
    return s

if __name__ == '__main__':
    pics()
    p = 'interface/TFRKPHN_le26.gfx'; s = rd(p)
    for n in range(1, 18):
        s = re.sub(rf'(name = "GFX_TFRKPHN_l6_r{n}" texturefile = "[^"]+" noOfFrames = )1[234]\b', r'\g<1>15', s)
    s = s.replace('texturefile = "gfx/interface/TFRKPHN_le26/TFRKPHN_l6_stripe.png" noOfFrames = 4', 'texturefile = "gfx/interface/TFRKPHN_le26/TFRKPHN_l6_stripe.png" noOfFrames = 5')
    s = re.sub(r'^.*GFX_TFRKPHN_jt_.*\n|^\t# 제3지대 루트 3파전 \(tri_local.py\)\n', '', s, flags=re.M)
    i = s.rindex('}'); s = s[:i] + GFX + s[i:]
    wr(p, s)
    p = 'interface/TFRKPHN_le26.gui'; s = rd(p)
    s = re.sub(r'^.*"TFRKPHN_jt_.*\n|^\t\t# 제3지대 루트 3파전 \(tri_local.py\).*\n', '', s, flags=re.M)
    a = '\t\tbuttonType = { name = "TFRKPHN_l6_close"'
    s = s.replace(a, gui_add() + a); wr(p, s)
    p = 'common/scripted_guis/TFRKPHN_le26_scripted_guis.txt'; s = rd(p)
    s = re.sub(r'^.*TFRKPHN_jt_.*\n|^\t\t\t# 제3지대 루트 3파전 \(tri_local.py\)\n|^\t\t\tTFRKPHN_l6_jp_line_visible.*\n', '', s, flags=re.M)
    a = '\t\t\tTFRKPHN_l6_bar = { frame = TFRKPHN_l6_barf }\n'
    s = s.replace(a, a + f'\t\t\tTFRKPHN_jt_barr = {{ frame = TFRKPHN_jt_rf }}\t{MARK}\n\t\t\tTFRKPHN_jt_barb = {{ frame = TFRKPHN_jt_bf }}\n\t\t\tTFRKPHN_jt_barbu = {{ frame = TFRKPHN_jt_bf }}\n')
    a = '\t\t\tTFRKPHN_l6_seoul_visible'
    s = s.replace(a, sg_trig() + a, 1)
    s = re.sub(r'(TFRKPHN_l6_act\d+_click_enabled = \{ NOT = \{ has_country_flag = TFRKPHN_l6_done \} )(?!NOT = \{ check_variable = \{ TFRKPHN_l6_xsel)', r'\1NOT = { check_variable = { TFRKPHN_l6_xsel = 1 } } ', s)
    if f'NOT = {{ {TRI} }} }}\n' not in s.split('TFRKPHN_l6_seoul_visible')[1][:200]:
        s = s.replace('OR = { has_country_flag = TFRKPHN_l6_jo NOT = { check_variable = { TFRKPHN_l6_sel = 1 } } }', f'OR = {{ has_country_flag = TFRKPHN_l6_jo {TRI} NOT = {{ check_variable = {{ TFRKPHN_l6_sel = 1 }} }} }}')
        s = s.replace('TFRKPHN_l6_seoul_visible = { check_variable = { TFRKPHN_l6_sel = 1 } NOT = { has_country_flag = TFRKPHN_l6_jo } }', f'TFRKPHN_l6_seoul_visible = {{ check_variable = {{ TFRKPHN_l6_sel = 1 }} NOT = {{ has_country_flag = TFRKPHN_l6_jo }} NOT = {{ {TRI} }} }}')
        for n in range(1, 18):
            for g in 'go':
                s = re.sub(rf'(TFRKPHN_l6_p{g}{n}_visible = \{{ check_variable = \{{ TFRKPHN_l6_sel = {n} \}})', rf'\1 NOT = {{ {TRI} }}', s)
    wr(p, s)
    p = 'common/scripted_effects/TFRKPHN_le26_scripted_effects.txt'; s = rd(p)
    if MARK not in s:
        a = '\tif = { limit = { NOT = { has_country_flag = TFRKPHN_l6_jo } } set_variable = { TFRKPHN_l6_v1 = 51 } }'
        assert s.count(a) == 1; s = s.replace(a, f'\tif = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_l6_jo }} NOT = {{ {TRI} }} }} set_variable = {{ TFRKPHN_l6_v1 = 51 }} }}')
        a = '\tif = { limit = { has_country_flag = TFRKPHN_l6_jo } TFRKPHN_jl_draw = yes }'
        assert s.count(a) == 1; s = s.replace(a, a + f'\n\tif = {{ limit = {{ {TRI} }} TFRKPHN_jt_draw = yes }}\t{MARK}')
        a = '\tif = { limit = { check_variable = { le_i = 1 } has_country_flag = TFRKPHN_l6_jo }'
        assert s.count(a) == 1; s = s.replace(a, f'\tif = {{ limit = {{ check_variable = {{ le_i = 1 }} OR = {{ has_country_flag = TFRKPHN_l6_jo {TRI} }} }}')
        # 상황실이 열릴 때 3지대 루트면 3파전으로
        i = s.index('TFRKPHN_l6_start = {'); j = s.index('\n}\n', i)
        s = s[:j] + f'\n\tTFRKPHN_jt_route = yes\n\tif = {{ limit = {{ has_country_flag = TFRKPHN_jt_route_ok NOT = {{ has_country_flag = TFRKPHN_l6_jo }} }} TFRKPHN_jt_setup = yes }}\t{MARK}' + s[j:]
        wr(p, s)
    p = 'common/on_actions/TFRKPHN_on_actions.txt'; s = rd(p)
    if MARK not in s:
        a = 'NOT = { has_country_flag = TFRKPHN_l6_jo } } TFRKPHN_l6_count = yes }'
        assert s.count(a) == 1; s = s.replace(a, f'NOT = {{ has_country_flag = TFRKPHN_l6_jo }} NOT = {{ {TRI} }} }} TFRKPHN_l6_count = yes }} {MARK}')
        wr(p, s)
    p = 'common/on_actions/TFRKPHN_sim_le26_on_actions.txt'; s = rd(p)
    if MARK not in s:
        a = 'has_focus_tree = TFRKPHN_sim_tree has_country_flag = TFRKPHN_l6_on } TFRKPHN_l6_jp_calc = yes }'
        assert s.count(a) == 1; s = s.replace(a, f'has_focus_tree = TFRKPHN_sim_tree has_country_flag = TFRKPHN_l6_on NOT = {{ {TRI} }} }} TFRKPHN_l6_jp_calc = yes }}\t{MARK} 3파전에서는 정의당 장치가 쉰다')
        wr(p, s)
    wr('common/scripted_effects/TFRKPHN_tri_local_scripted_effects.txt', SE)
    wr('common/on_actions/TFRKPHN_tri_local_on_actions.txt', ON)
    wr('events/TFRKPHN_tri_local_events.txt', EV)
    wr('common/scripted_localisation/TFRKPHN_tri_local_scripted_localisation.txt', SL() + SL2())
    L = ['l_korean:', ' # [안내] 제3지대 루트 지방선거 3파전 (2026-12-03). Claude 가 쓴 글. tools/tri_local.py 가 만든다. 칩 풍선말 열일곱 개는 원래 글을 TFRKPHN_jt_chip#_base 로 옮겨 두고 덮어쓴다.']
    for k, v in loc().items(): L.append(f' {k}:0 "{v}"')
    wr('localisation/korean/replace/zzzzzzzzzz_TFRKPHN_tri_local_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    # 우공 파일의 칩 풍선말 덮어쓰기는 3지대 파일(뒤에 읽힘)이 맡는다: 우공 파일에서 지운다
    p = 'localisation/korean/replace/zzzzzzzzzz_TFRKPHN_jo_local_l_korean.yml'; s = rd(p)
    s = re.sub(r'^ TFRKPHN_l6_chip[123]_tt:0 .*\n', '', s, flags=re.M); wr(p, s, bom=True)
    print('ok')
