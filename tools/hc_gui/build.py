# 백일 위기(탄핵 초읽기) 탭 그림판 (2026-12-04 사용자 "100일위기 탭 이런식으로 만들수있어", TNO 브라질 백일 위기처럼).
# 네 칸 사진 + 가운데 국회 300석 고리. 고리는 시계 방향으로 민주당, 정의당, 여당 이탈표(여기까지 탄핵 찬성),
# 200석 금, 여당 잔류, 나머지(회색). 고리 칸마다 0~300석을 5석 단위 61장 프레임으로 그리고 겹쳐 쌓는다.
# 여당 이탈은 회색(사용자 21시 15분 "색 회색으로"), 나머지 의석은 짙은 회색.
# 사진: tools/hc_gui/photos/src_{dp,jp,def,hong}.png 가 있으면 쓰고, 없으면 빈 칸(색만)으로 둔다.
import os, re, math
from PIL import Image, ImageDraw, ImageOps, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
T = R + 'tools/hc_gui/'
G = 'gfx/interface/TFRKPHN_hcg/'
os.makedirs(R + G, exist_ok=True)

COL = {'dp': (40, 110, 215), 'jp': (240, 195, 20), 'def': (170, 174, 182), 'rem': (205, 40, 45), 'etc': (62, 65, 72)}
N = 61                       # 0, 5, 10 ... 300석
RS = 200                     # 고리 그림 한 변
RO, RI = 97, 68              # 바깥, 안쪽 반지름
SS = 4                       # 매끈하게 그리려고 크게 그렸다 줄인다

def ring(frac, rgb, base=False):
    s = RS * SS; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s / 2; ro = RO * SS; ri = RI * SS
    if base:
        d.ellipse((c - ri, c - ri, c + ri, c + ri), fill=(14, 16, 20, 215))
        d.ellipse((c - ro, c - ro, c + ro, c + ro), outline=None)
    if frac > 0:
        if frac >= 0.9999: d.ellipse((c - ro, c - ro, c + ro, c + ro), fill=rgb + (255,))
        else: d.pieslice((c - ro, c - ro, c + ro, c + ro), -90, -90 + 360 * frac, fill=rgb + (255,))
        hole = Image.new('L', (s, s), 0); ImageDraw.Draw(hole).ellipse((c - ri, c - ri, c + ri, c + ri), fill=255)
        im.paste((0, 0, 0, 0), (0, 0), hole)
        if base: im.paste((14, 16, 20, 215), (0, 0), hole)
    return im.resize((RS, RS), Image.LANCZOS)

def strip(rgb):
    out = Image.new('RGBA', (RS * N, RS), (0, 0, 0, 0))
    for k in range(N): out.paste(ring(k / (N - 1), rgb), (k * RS, 0))
    return out

def overlay():
    # 테두리 두 줄 + 200석 금(240도)
    s = RS * SS; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2
    for r in (RO * SS, RI * SS): d.ellipse((c - r, c - r, c + r, c + r), outline=(10, 12, 16, 255), width=2 * SS)
    a = math.radians(-90 + 240)
    p = lambda r: (c + r * math.cos(a), c + r * math.sin(a))
    d.line(p((RI - 6) * SS) + p((RO + 2) * SS), fill=(10, 12, 16, 255), width=6 * SS)
    d.line(p((RI - 5) * SS) + p((RO + 1) * SS), fill=(250, 250, 250, 255), width=3 * SS)
    return im.resize((RS, RS), Image.LANCZOS)

QW, QH = 219, 164            # 한 칸 (440x330 판, 가운데 2px 틈)
def quad(key, rgb):
    p = T + f'photos/src_{key}.png'
    if os.path.exists(p):
        im = Image.open(p).convert('RGB')
        im = ImageOps.fit(im, (QW, QH), Image.LANCZOS, centering=(0.5, 0.3))
        g = ImageOps.grayscale(im); g = ImageOps.autocontrast(g, cutoff=1)
        dark = tuple(int(v * 0.18) for v in rgb); light = tuple(int(v + (255 - v) * 0.75) for v in rgb)
        im = ImageOps.colorize(g, dark, light)
    else:
        im = Image.new('RGB', (QW, QH)); d = ImageDraw.Draw(im)
        for y in range(QH):
            t = y / QH; d.line((0, y, QW, y), fill=tuple(int(v * (0.22 + 0.18 * (1 - t))) for v in rgb))
    # 옛 신문 망점처럼 가는 가로줄
    d = ImageDraw.Draw(im)
    for y in range(0, QH, 3): d.line((0, y, QW, y), fill=(0, 0, 0), width=1) if False else None
    ov = Image.new('RGBA', (QW, QH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for y in range(0, QH, 3): od.line((0, y, QW, y), fill=(0, 0, 0, 38))
    im = Image.alpha_composite(im.convert('RGBA'), ov)
    ImageDraw.Draw(im).rectangle((0, 0, QW - 1, QH - 1), outline=rgb + (255,), width=3)
    return im

def board():
    b = Image.new('RGBA', (440, 330), (8, 10, 14, 255))
    b.paste(quad('hong', COL['rem']), (0, 0))
    b.paste(quad('dp', COL['dp']), (221, 0))
    b.paste(quad('def', COL['def']), (0, 166))
    b.paste(quad('jp', COL['jp']), (221, 166))
    return b

def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

if __name__ == '__main__':
    board().save(R + G + 'TFRKPHN_hcg_board.png')
    ring(1, COL['rem'], base=True).save(R + G + 'TFRKPHN_hcg_base.png')
    overlay().save(R + G + 'TFRKPHN_hcg_over.png')
    for k in ('rem', 'def', 'jp', 'dp'): strip(COL[k]).save(R + G + f'TFRKPHN_hcg_{k}.png')
    HDR = '# [안내] 백일 위기 탭 그림판. tools/hc_gui/build.py 가 만든다.\n'
    gfx = HDR + 'spriteTypes = {\n'
    for k in ('board', 'base', 'over'):
        gfx += f'\tspriteType = {{ name = "GFX_TFRKPHN_hcg_{k}" texturefile = "{G}TFRKPHN_hcg_{k}.png" legacy_lazy_load = no }}\n'
    for k in ('rem', 'def', 'jp', 'dp'):
        gfx += f'\tspriteType = {{ name = "GFX_TFRKPHN_hcg_{k}" texturefile = "{G}TFRKPHN_hcg_{k}.png" noOfFrames = {N} legacy_lazy_load = no }}\n'
    wr('interface/TFRKPHN_hcg.gfx', gfx + '}\n')
    X0, Y0 = 30, 8; RX, RY = X0 + 220 - RS // 2, Y0 + 165 - RS // 2
    gui = HDR + 'guiTypes = {\n\tcontainerWindowType = {\n\t\tname = "TFRKPHN_hcg_container"\n\t\tsize = { width = 100%% height = 350 }\n'
    gui += '\t\tcontainerWindowType = {\n\t\t\tname = "TFRKPHN_hcg_panel"\n\t\t\tposition = { x = 0 y = 0 }\n\t\t\tsize = { width = 500 height = 346 }\n'
    gui += f'\t\t\ticonType = {{ name = "TFRKPHN_hcg_board" position = {{ x = {X0} y = {Y0} }} spriteType = "GFX_TFRKPHN_hcg_board" pdx_tooltip = "TFRKPHN_hcg_board_tt" }}\n'
    gui += f'\t\t\ticonType = {{ name = "TFRKPHN_hcg_base" position = {{ x = {RX} y = {RY} }} spriteType = "GFX_TFRKPHN_hcg_base" alwaystransparent = yes }}\n'
    for k in ('rem', 'def', 'jp', 'dp'):
        gui += f'\t\t\ticonType = {{ name = "TFRKPHN_hcg_{k}" position = {{ x = {RX} y = {RY} }} spriteType = "GFX_TFRKPHN_hcg_{k}" alwaystransparent = yes }}\n'
    gui += f'\t\t\ticonType = {{ name = "TFRKPHN_hcg_over" position = {{ x = {RX} y = {RY} }} spriteType = "GFX_TFRKPHN_hcg_over" pdx_tooltip = "TFRKPHN_hcg_ring_tt" }}\n'
    gui += f'\t\t\tinstantTextBoxType = {{ name = "TFRKPHN_hcg_days" position = {{ x = {RX + 40} y = {RY + 68} }} text = "TFRKPHN_hcg_days" font = "hoi_24header" format = centre maxWidth = 120 maxHeight = 34 alwaystransparent = yes }}\n'
    gui += f'\t\t\tinstantTextBoxType = {{ name = "TFRKPHN_hcg_days_l" position = {{ x = {RX + 40} y = {RY + 104} }} text = "TFRKPHN_hcg_days_l" font = "hoi_16mbs" format = centre maxWidth = 120 maxHeight = 20 alwaystransparent = yes }}\n'
    gui += '\t\t}\n\t}\n}\n'
    wr('interface/TFRKPHN_hcg.gui', gui)
    sg = HDR + 'scripted_gui = {\n\tTFRKPHN_hcg_gui = {\n\t\tcontext_type = decision_category\n\t\twindow_name = "TFRKPHN_hcg_container"\n\t\tproperties = {\n'
    for k in ('rem', 'def', 'jp', 'dp'): sg += f'\t\t\tTFRKPHN_hcg_{k} = {{ frame = TFRKPHN_hcg_f_{k} }}\n'
    sg += '\t\t}\n\t}\n}\n'
    wr('common/scripted_guis/TFRKPHN_hcg_scripted_guis.txt', sg)
    # 고리 값: 누적 의석 / 5 를 반올림해 프레임 번호(1부터)로
    ef = HDR + 'TFRKPHN_hcg_refresh = {\n'
    ef += '\tset_variable = { TFRKPHN_hcg_rm = KOR_NatAsm_PPP_seats }\n\tsubtract_from_variable = { TFRKPHN_hcg_rm = TFRKPHN_imp_def }\n\tclamp_variable = { var = TFRKPHN_hcg_rm min = 0 max = 300 }\n'
    ef += '\tset_variable = { TFRKPHN_hcg_dv = KOR_NatAsm_PPP_seats }\n\tsubtract_from_variable = { TFRKPHN_hcg_dv = TFRKPHN_hcg_rm }\n'
    ef += '\tset_variable = { TFRKPHN_hcg_c_dp = KOR_NatAsm_DP_seats }\n'
    ef += '\tset_variable = { TFRKPHN_hcg_c_jp = TFRKPHN_hcg_c_dp }\n\tadd_to_variable = { TFRKPHN_hcg_c_jp = KOR_NatAsm_JP_seats }\n'
    ef += '\tset_variable = { TFRKPHN_hcg_c_def = TFRKPHN_hcg_c_jp }\n\tadd_to_variable = { TFRKPHN_hcg_c_def = TFRKPHN_hcg_dv }\n'
    ef += '\tset_variable = { TFRKPHN_hcg_c_rem = 300 }\n'	# 찬성 밖은 모두 빨강: 처음엔 빨강이 크고 이탈할수록 회색이 는다 (사용자 21시 17분)
    ef += '\tset_variable = { TFRKPHN_hcg_etc = 300 }\n\tsubtract_from_variable = { TFRKPHN_hcg_etc = TFRKPHN_hcg_c_def }\n\tsubtract_from_variable = { TFRKPHN_hcg_etc = TFRKPHN_hcg_rm }\n\tclamp_variable = { var = TFRKPHN_hcg_etc min = 0 max = 300 }\n'
    for k in ('dp', 'jp', 'def', 'rem'):
        ef += f'\tset_variable = {{ TFRKPHN_hcg_f_{k} = TFRKPHN_hcg_c_{k} }}\n\tdivide_variable = {{ TFRKPHN_hcg_f_{k} = 5 }}\n\tround_variable = TFRKPHN_hcg_f_{k}\n\tclamp_variable = {{ var = TFRKPHN_hcg_f_{k} min = 0 max = {N - 1} }}\n\tadd_to_variable = {{ TFRKPHN_hcg_f_{k} = 1 }}\n'
    ef += '}\n'
    wr('common/scripted_effects/TFRKPHN_hcg_scripted_effects.txt', ef)
    wr('common/on_actions/TFRKPHN_hcg_on_actions.txt', HDR + 'on_actions = {\n\ton_daily_KOR = { effect = { if = { limit = { has_country_flag = TFRKPHN_hc_on } TFRKPHN_hcg_refresh = yes } } }\n}\n')
    L = ['l_korean:', ' # [안내] 백일 위기 탭 그림판. tools/hc_gui/build.py 가 만든다.',
         ' TFRKPHN_hcg_days:0 "[?TFRKPHN_hc_days|0]"',
         ' TFRKPHN_hcg_days_l:0 "남은 날"',
         ' TFRKPHN_hcg_board_tt:0 "§R홍준표 정부와 여당 잔류파§!, §B민주당§!, §g여당 이탈파§!, §Y정의당§!"',
         ' TFRKPHN_hcg_ring_tt:0 "§Y국회 300석§!\\n§B민주당§! [?KOR_NatAsm_DP_seats|0]석\\n§Y정의당§! [?KOR_NatAsm_JP_seats|0]석\\n§g여당 이탈§! [?TFRKPHN_hcg_dv|0]석\\n탄핵 찬성 §R[?TFRKPHN_imp_yes|0]§! / 200\\n\\n§R탄핵 반대§!\\n여당 잔류 [?TFRKPHN_hcg_rm|0]석\\n그 밖의 의석 [?TFRKPHN_hcg_etc|0]석\\n\\n여당에서 이탈하는 의원이 늘수록 빨간 고리가 회색으로 바뀝니다. 찬성 쪽 고리가 흰 금(200석)에 닿으면 탄핵소추안이 가결됩니다."']
    wr('localisation/korean/TFRKPHN_hcg_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    # 탭에 그림판을 붙인다 (whole.py 가 다시 써도 붙도록 whole.py 에도)
    for p in ('tools/tnoh/whole.py', 'common/decisions/categories/TFRKPHN_tnow_categories.txt'):
        s = open(R + p, encoding='utf-8', newline='').read()
        if 'TFRKPHN_hcg_gui' not in s:
            s = s.replace('\tpriority = 241\n', '\tpriority = 241\n\tscripted_gui = TFRKPHN_hcg_gui\n', 1).replace('\tpriority = 241\r\n', '\tpriority = 241\r\n\tscripted_gui = TFRKPHN_hcg_gui\r\n', 1)
            assert 'TFRKPHN_hcg_gui' in s, p
            open(R + p, 'w', encoding='utf-8', newline='').write(s)
    print('ok')
