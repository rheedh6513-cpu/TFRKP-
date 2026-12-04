# 지방선거 상황실에서 우리공화당은 우공 초록으로 (2026-12-04 사용자 "우공은 지방선거때 우공초록으로 나오게").
#  - 우공 루트(TFRKPHN_l6_jo)의 서울, 부산, 대구: 우공 후보가 앞서면 땅과 딱지 띠가 빨강 대신 초록, 막대도 초록.
#  - 심상정 줄기 3파전에서 우공이 셋째로 나오는 자리(TFRKPHN_jt_cons#): 우공 우세는 보라 대신 초록.
#  땅 그림은 15칸 뒤에 초록 6칸(16~21, 빨강 7~12와 같은 진하기)을 붙이고, 딱지 띠는 6째 칸(초록)을 붙인다.
#  다른 후보(보수 단일 후보, 무소속, 민주당, 연합)의 색은 그대로다.
# jo_local.py, tri_local.py 를 다시 돌리면 막대 그림이 예전 색으로 돌아가니 이것도 다시 돌린다. 다시 돌려도 된다 (# orp_green 표시).
import os, re, glob
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# orp_green'
GREEN = (20, 160, 70)
G = 'gfx/interface/TFRKPHN_le26/'
SEATS = [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
def rk(p): return open(R + p, 'rb').read().decode('utf-8-sig')
def keep(p, s):
    raw = open(R + p, 'rb').read()
    open(R + p, 'wb').write((b'\xef\xbb\xbf' if raw[:3] == b'\xef\xbb\xbf' else b'') + s.encode('utf-8'))

def tint(src):	# 색상만 초록으로 돌리고 진하기(채도)와 밝기는 그대로 둔다: 빨강의 여섯 단계가 초록에서도 살아 있게
    import colorsys
    src = src.convert('RGBA'); new = Image.new('RGBA', src.size); px, sp = new.load(), src.load()
    gh = colorsys.rgb_to_hsv(GREEN[0] / 255, GREEN[1] / 255, GREEN[2] / 255)[0]
    for y in range(src.height):
        for x in range(src.width):
            r, g, b, a = sp[x, y]
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if s > 0.08: r, g, b = (int(c * 255) for c in colorsys.hsv_to_rgb(gh, min(1, s * 1.05), v))
            px[x, y] = (r, g, b, a)
    return new

def pics():
    n = 0
    for p in sorted(glob.glob(R + G + 'TFRKPHN_l6_r*.png')):
        im = Image.open(p).convert('RGBA')
        gfx = rk('interface/TFRKPHN_le26.gfx')
        name = os.path.basename(p)[:-4]
        m = re.search(r'name = "GFX_' + name + r'" texturefile = "[^"]+" noOfFrames = (\d+)', gfx)
        if not m or int(m.group(1)) not in (15, 21): continue
        fw = im.width // int(m.group(1))
        out = Image.new('RGBA', (fw * 21, im.height)); out.paste(im.crop((0, 0, fw * 15, im.height)), (0, 0))
        for k in range(6):
            out.paste(tint(im.crop(((6 + k) * fw, 0, (7 + k) * fw, im.height))), ((15 + k) * fw, 0))
        out.save(p)
        if m.group(1) != '21': keep('interface/TFRKPHN_le26.gfx', gfx[:m.start(1)] + '21' + gfx[m.end(1):])
        n += 1
    # 딱지 띠 6째 칸
    p = R + G + 'TFRKPHN_l6_stripe.png'; im = Image.open(p).convert('RGBA')
    gfx = rk('interface/TFRKPHN_le26.gfx')
    a = 'TFRKPHN_l6_stripe.png" noOfFrames = 5 }'
    if a in gfx:
        fw = im.width // 5
        out = Image.new('RGBA', (fw * 6, im.height)); out.paste(im, (0, 0)); out.paste(Image.new('RGBA', (fw, im.height), GREEN + (255,)), (fw * 5, 0)); out.save(p)
        keep('interface/TFRKPHN_le26.gfx', gfx.replace(a, 'TFRKPHN_l6_stripe.png" noOfFrames = 6 }'))
    # 막대: 우공 루트의 우공 막대(빨강), 심상정 줄기의 우공 막대(보라)를 초록으로
    for f, old in ((G + 'jo/barr.png', (200, 40, 40)), (G + 'tri/barbu.png', (150, 90, 190))):
        im = Image.open(R + f).convert('RGBA'); px = im.load(); c = 0
        for y in range(im.height):
            for x in range(im.width):
                r, g, b, a_ = px[x, y]
                if a_ and abs(r - old[0]) < 12 and abs(g - old[1]) < 12 and abs(b - old[2]) < 12: px[x, y] = GREEN + (a_,); c += 1
        if c: im.save(R + f)
    return n

def effects():
    s = '# [안내] 지방선거 상황실: 우리공화당이 앞서는 자리는 초록. tools/orp_green.py 가 만든다.\n# 땅 그림 16~21째 칸 = 초록(빨강 7~12와 같은 진하기), 딱지 띠 6째 칸 = 초록.\nTFRKPHN_orp_green = {\n'
    s += '\tif = { limit = { has_country_flag = TFRKPHN_l6_jo }\n'
    for n in (1, 2, 3):
        s += (f'\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_l6_f{n} > 6.5 }} check_variable = {{ TFRKPHN_l6_f{n} < 12.5 }} }} add_to_variable = {{ TFRKPHN_l6_f{n} = 9 }} }}\n'
              f'\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_l6_c{n} = 1 }} }} set_variable = {{ TFRKPHN_l6_c{n} = 6 }} }}\n')
    s += '\t}\n\tif = { limit = { has_country_flag = TFRKPHN_l6_tri }\n'
    for n in SEATS:
        s += (f'\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_jt_cons{n} }}\n'
              f'\t\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_l6_f{n} = 13 }} }} set_variable = {{ TFRKPHN_l6_f{n} = 19 }} }}\n'
              f'\t\t\tif = {{ limit = {{ check_variable = {{ TFRKPHN_l6_c{n} = 4 }} }} set_variable = {{ TFRKPHN_l6_c{n} = 6 }} }}\n\t\t}}\n')
    return s + '\t}\n}\n'

def hook():
    p = 'common/scripted_effects/TFRKPHN_le26_scripted_effects.txt'; t = rk(p)
    if MARK in t: return 0
    a = '\tif = { limit = { has_country_flag = TFRKPHN_l6_tri } TFRKPHN_jt_draw = yes }\t# tri_local\t# jo_local'
    assert t.count(a) == 1
    nl = '\r\n' if '\r\n' in t else '\n'
    keep(p, t.replace(a, a + nl + f'\tTFRKPHN_orp_green = yes\t{MARK} 우공이 앞서는 자리는 초록'))
    return 1

def text():
    n = 0
    for p in ('localisation/korean/replace/zzzzzzzzzz_TFRKPHN_jo_local_l_korean.yml', 'tools/jo_local.py'):
        t = rk(p)
        if '§R우공§!' in t: keep(p, t.replace('§R우공§!', '§G우공§!')); n += 1
    return n

if __name__ == '__main__':
    a = pics()
    open(R + 'common/scripted_effects/TFRKPHN_orp_green_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(effects())
    print('pics', a, 'hook', hook(), 'text', text())
