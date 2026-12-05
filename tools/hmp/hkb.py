# 심상정 루트 지선 개각 기재부 장관 홍기빈 아이콘 (사용자 사진, 2026-12-05). 정태인(2022년 별세) 자리를 바꿨다.
# 강은미 장관 아이콘과 같은 액자를 쓰는 아이콘들에서 사진 자리를 구해 그 안에 사진을 넣는다. 피부색은 style.py, skin_fix_icons 기준.
import os, sys, glob, subprocess
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
sys.path.insert(0, R + 'tools')
import portrait_frame
subprocess.run([sys.executable, R + 'tools/hmp/style.py'], check=True, stdout=subprocess.DEVNULL)
ID = R + 'gfx/interface/ideas/'
ref = np.asarray(Image.open(ID + 'TFRKPHN_sim_kang_eun_mi_EM.png').convert('RGBA')).astype(int)
ring = np.zeros(ref.shape[:2], bool); ring[:3] = ring[-3:] = True; ring[:, :3] = ring[:, -3:] = True
same = [np.asarray(Image.open(f).convert('RGBA')).astype(int) for f in glob.glob(ID + 'TFRKPHN_*.png')]
same = [x for x in same if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 3]
m = np.stack(same)[..., :3].std(0).mean(-1) > 8
ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
big = portrait_frame.frame(Image.open(R + 'tools/hmp/photos/hkb.png'), 156, 210)
big = big.crop((14, 8, 142, 180))	# 다른 장관 아이콘처럼 얼굴을 조금 크게
ph = np.asarray(big.resize((x1 - x0, int((x1 - x0) * 172 / 128)), Image.LANCZOS)).astype(int)
top = 0; ph = ph[top:top + (y1 - y0)]
if ph.shape[0] < y1 - y0: ph = np.asarray(big.resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(int)
out = ref.copy()
for y in range(y0, y1):
    xx = np.where(m[y])[0]
    if len(xx): out[y, xx, :3] = ph[y - y0, xx - x0, :3]
Image.fromarray(out.astype('uint8'), 'RGBA').save(ID + 'TFRKPHN_sim_hong_ki_bin_EM.png')
print('ok', len(same), (x0, y0, x1, y1))
