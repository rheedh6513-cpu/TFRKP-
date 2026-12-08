# 사용자가 보낸 초록 배경 사진으로 만드는 지도자 초상화 (2026-12-08 안철수 루트 인물부터, 이후 다른 인물 교체도 여기서). 사진마다 사용자가 이름을 붙임.
# tools/ahn_cab/photos/src_<이름>.png -> gfx/leaders/KOR/TFRKPHN_<이름>.png (156x210)
# 보라 배경(tools/hmp/style.py) -> 본편 비율(tools/portrait_frame.py) -> 피부색(tools/skin_fix.py).
# 사진을 더 넣고 다시 돌리면 그 사람 것만 새로 만든다 (이미 있는 그림도 다시 만든다).
import os, glob, importlib.util as iu
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def load(name, path):
    sp = iu.spec_from_file_location(name, R + path); m = iu.module_from_spec(sp); sp.loader.exec_module(m); return m
style = load('style', 'tools/hmp/style.py'); pf = load('portrait_frame', 'tools/portrait_frame.py'); skin = load('skin_fix', 'tools/skin_fix.py')
for s in sorted(glob.glob(R + 'tools/ahn_cab/photos/src_*.png')):
    key = os.path.basename(s)[4:-4]; mid = R + f'tools/ahn_cab/photos/{key}.png'
    style.stylize(s, mid)
    im = Image.open(mid); out = R + f'gfx/leaders/KOR/TFRKPHN_{key}.png'
    fr = pf.frame(im)
    if fr is None:	# 얼굴을 못 찾으면 위쪽을 기준으로 3:4 를 156x210 에 맞춰 자른다
        W, H = im.size; nh = int(W * 210 / 156); fr = im.crop((0, 0, W, min(H, nh))).resize((156, 210), Image.LANCZOS); print('no face box', key)
    fr.convert('RGB').save(out); skin.fix(out); print('ok', key)

# 고문 아이콘이 이미 있는 사람은 아이콘의 사진 자리도 바꾼다 (tools/hmp/mnd4.py 와 같은 방식: 같은 액자 아이콘들에서 사진 자리를 구함)
import numpy as np
ADV = R + 'gfx/interface/ideas/TFRKPHN_advisors/'
ref = np.asarray(Image.open(ADV + 'TFRKPHN_lee_young_soo.png').convert('RGBA')).astype(int)
ring = np.zeros(ref.shape[:2], bool); ring[:4] = ring[-4:] = True; ring[:, :4] = ring[:, -4:] = True
same = [np.asarray(Image.open(f).convert('RGBA')).astype(int) for f in glob.glob(ADV + '*.png')]
same = [x for x in same if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 2]
m = np.stack(same)[..., :3].std(0).mean(-1) > 8
rows = [y for y in range(m.shape[0]) if m[y].sum() > 10]; y0, y1 = rows[0], rows[-1] + 1
x0 = min(np.where(m[y])[0].min() for y in rows); x1 = max(np.where(m[y])[0].max() for y in rows) + 1
def face(src, w, h, zoom=1.3):
    im = Image.open(src).convert('RGB'); W, H = im.size
    cw = int(W / zoom); im = im.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H)); W, H = im.size
    if W / H > w / h: nw = int(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: nh = int(W * h / w); top = int(H * 0.04); im = im.crop((0, top, W, top + nh))
    return im.resize((w, h), Image.LANCZOS)
for s in sorted(glob.glob(R + 'tools/ahn_cab/photos/src_*.png')):
    key = os.path.basename(s)[4:-4]; ic_path = ADV + f'TFRKPHN_{key}.png'
    if not os.path.exists(ic_path): continue
    cur = np.asarray(Image.open(ic_path).convert('RGBA')).astype(int)
    if cur.shape != ref.shape or np.abs(cur - ref)[ring].mean() >= 2: print('skip icon (other frame)', key); continue
    fr = np.asarray(face(R + f'tools/ahn_cab/photos/{key}.png', x1 - x0, y1 - y0)).astype(int); a = cur.copy()
    for y in rows:
        xx = np.where(m[y])[0]; a0, a1 = xx.min(), xx.max() + 1
        a[y, a0:a1, :3] = fr[y - y0, a0 - x0:a1 - x0]
    Image.fromarray(a.astype('uint8'), 'RGBA').save(ic_path); print('icon', key)

# 정부 액자(gfx/interface/TFRKPHN_gov_frames/TFRKPHN_gvf_*<이름>.png)가 이미 있으면 얼굴 칸(5,21)-(118,175)에 새 초상화를 넣는다 (tools/gov_jt.py 와 같은 자리)
FRD = R + 'gfx/interface/TFRKPHN_gov_frames/'
for s in sorted(glob.glob(R + 'tools/ahn_cab/photos/src_*.png')):
    key = os.path.basename(s)[4:-4]
    for fp in glob.glob(FRD + f'TFRKPHN_gvf_{key}.png') + glob.glob(FRD + f'TFRKPHN_gvf_*_{key}.png'):
        im = Image.open(fp).convert('RGBA'); x0, y0, x1, y1 = 5, 21, 118, 175
        im.paste(Image.open(R + f'gfx/leaders/KOR/TFRKPHN_{key}.png').convert('RGBA').resize((x1 - x0 + 1, y1 - y0 + 1), Image.LANCZOS), (x0, y0))
        im.save(fp); print('frame', os.path.basename(fp))
