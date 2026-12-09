# 장관 카드 그림 (62x67, 정진석 카드 액자)과 그 스프라이트를 만든다. tools/ahn_y2.py icon_cards() 와 같은 방식.
# 쓰는 법: python3 tools/cab_card.py lee_yong_joon [다른 이름 ...]  또는 이름=원본경로 (본편 초상화로 카드를 만들 때)
#  원본 초상화: gfx/leaders/KOR/TFRKPHN_<이름>.png -> 카드: gfx/interface/ideas/TFRKPHN_<이름>.png
#  스프라이트 GFX_idea_TFRKPHN_<이름> 은 interface/TFRKPHN_cab_cards.gfx 에 모아 둔다 (2026-12-09 내각 교체부터).
import os, sys, glob, re
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
ref = np.asarray(Image.open(R + 'gfx/interface/ideas/TFRKPHN_chung_jin_suk.png').convert('RGBA')).astype(int)
ring = np.zeros(ref.shape[:2], bool); ring[:5] = ring[-5:] = True; ring[:, :5] = ring[:, -5:] = True
same = []
for f in glob.glob(R + 'gfx/interface/ideas/TFRKPHN_*.png'):
    x = np.asarray(Image.open(f).convert('RGBA')).astype(int)
    if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 1: same.append(x)
m = np.stack(same)[..., :3].std(0).mean(-1) > 8
rows = [y for y in range(m.shape[0]) if m[y].sum() > 20]
y0, y1 = rows[0], rows[-1] + 1
xs0 = min(np.where(m[y])[0].min() for y in rows); xs1 = max(np.where(m[y])[0].max() for y in rows) + 1
GFX = R + 'interface/TFRKPHN_cab_cards.gfx'
g = open(GFX, encoding='utf-8').read() if os.path.exists(GFX) else '# [안내] 장관 카드 스프라이트. tools/cab_card.py 가 덧붙인다.\nspriteTypes = {\n}\n'
for arg in sys.argv[1:]:
    k, _, sp = arg.partition('=')
    src = Image.open(sp if sp else R + f'gfx/leaders/KOR/TFRKPHN_{k}.png').convert('RGB'); W, H = src.size
    z = 1.3; cw = int(W / z); src = src.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H))
    w, h = xs1 - xs0, y1 - y0; W, H = src.size
    if W / H > w / h: nw = int(H * w / h); src = src.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: nh = int(W * h / w); src = src.crop((0, 0, W, nh))
    inner = np.asarray(src.resize((w, h), Image.LANCZOS).convert('RGBA')).astype(int)
    out = ref.copy()
    for y in rows:
        xx = np.where(m[y])[0]; a0, a1 = xx.min(), xx.max() + 1
        out[y, a0:a1] = inner[y - y0, a0 - xs0:a1 - xs0]
    Image.fromarray(out.astype('uint8'), 'RGBA').save(R + f'gfx/interface/ideas/TFRKPHN_{k}.png')
    name = f'GFX_idea_TFRKPHN_{k}'
    exists = any(name + '"' in open(f, encoding='utf-8', errors='ignore').read() for f in glob.glob(R + 'interface/*.gfx') if f != GFX)
    if not exists and name + '"' not in g:
        g = g.rstrip().rstrip('}') + f'\tspriteType = {{ name = "{name}" texturefile = "gfx/interface/ideas/TFRKPHN_{k}.png" }}\n}}\n'
    print('card', k, '(sprite already elsewhere)' if exists else '')
open(GFX, 'w', encoding='utf-8', newline='\n').write(g)
