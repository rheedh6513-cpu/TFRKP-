# [안내] 삼김 루트 사건 그림 바꾸기 (사용자 2026-12-09 14시 12분 "3김루트 사진 필요한거").
# tools/sk_pics/src/<사건번호>.(png|jpg) 를 500x250으로 잘라(가운데, 2:1) 이벤트 필터를 얹고,
# GFX_TFRKPHN_sk_<번호> 로 등록한 뒤 그 사건의 picture 줄을 바꾼다. 다시 돌려도 된다.
# 자르는 위치를 바꾸려면 CROP 에 (x0, y0, x1) 을 적는다 (원본 좌표, 높이는 폭의 절반).
import os, re, glob, subprocess
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
CROP = {'7163': (0, 50, 800), '7115': (0, 178, 2555), '7245': (0, 70, 500), '7241': (0, 270, 1200), '7253': (0, 30, 683), '7097': (0, 80, 547), '7247': (0, 345, 750)}
# 흐리게 할 곳 (원본 좌표 x0, y0, x1, y1): 실제 상호가 보이는 간판 등
BLUR = {}  # 7241 간판은 사용자 지시로 그대로 둔다 (2026-12-09 14시 20분 "간판 그대로둬")
srcs = sorted(glob.glob(R + 'tools/sk_pics/src/*.*'))
made = []
for s in srcs:
    eid = os.path.splitext(os.path.basename(s))[0]
    im = Image.open(s).convert('RGB')
    for b in BLUR.get(eid, []):
        im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(9)), b[:2])
    if eid in CROP:
        x0, y0, x1 = CROP[eid]
    else:
        w, h = im.size
        if w >= 2 * h: x1 = (w + 2 * h) // 2; x0 = x1 - 2 * h; y0 = 0
        else: x0, x1 = 0, w; y0 = (h - w // 2) // 2
    w = x1 - x0
    im = im.crop((x0, y0, x1, y0 + w // 2)).resize((500, 250), Image.LANCZOS)
    p = f'gfx/event_pictures/TFRKPHN_sk_{eid}.png'
    im.save(R + p, optimize=True)
    made.append((eid, p))
if made:
    subprocess.run(['python3', R + 'tools/event_filter.py', '--force'] + [R + p for _, p in made], check=True)
g = '# [안내] tools/sk_pics/build.py 가 만든다. 삼김 루트 사건 그림.\nspriteTypes = {\n'
for eid, p in made:
    g += f'\tspriteType = {{ name = "GFX_TFRKPHN_sk_{eid}" texturefile = "{p}" }}\n'
open(R + 'interface/TFRKPHN_sk_pics.gfx', 'w', encoding='utf-8', newline='\n').write(g + '}\n')
for eid, _ in made:
    for f in glob.glob(R + 'events/*.txt'):
        t = open(f, encoding='utf-8', errors='strict').read()
        pat = re.compile(r'(\tid = tfrkphn\.' + eid + r'\n(?:(?!\n\}).)*?\tpicture = )(\S+)', re.S)
        if pat.search(t):
            t2 = pat.sub(lambda m: m.group(1) + f'GFX_TFRKPHN_sk_{eid}', t, count=1)
            if t2 != t: open(f, 'w', encoding='utf-8', newline='\n').write(t2)
            print(eid, os.path.basename(f))
