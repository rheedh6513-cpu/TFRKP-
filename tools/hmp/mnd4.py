# 국방부 임명 장군 가운데 본편 초상화가 없는 넷 (황유성, 김형수, 이영수, 손석락): 사용자가 보낸 초록 배경 사진으로 초상화와 고문 아이콘을 다시 만든다
# (2026-12-05 사용자, 이름표로 확인: 1 황유성, 2 김형수(이름표 없음, 남은 한 사람), 3 이영수, 4 손석락).
# 초상화 156x210 은 tools/hmp/style.py 로 보라 배경과 피부색을 맞추고 tools/skin_fix.py 를 한 번 더 부른다.
# 고문 아이콘은 같은 액자를 쓰는 고문 아이콘들에서 사진 자리를 구해 그 안만 바꾼다 (tools/usaf/build.py 의 플로이스 아이콘과 같은 방식).
import os, sys, glob, subprocess
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
import importlib.util as iu
import importlib.util as _iuf; _spf = _iuf.spec_from_file_location('portrait_frame', R + 'tools/portrait_frame.py'); _pf = _iuf.module_from_spec(_spf); _spf.loader.exec_module(_pf)	# 본편 비율 (tools/portrait_frame.py)
sp = iu.spec_from_file_location('skin_fix', R + 'tools/skin_fix.py'); skin = iu.module_from_spec(sp); sp.loader.exec_module(skin)
subprocess.run([sys.executable, R + 'tools/hmp/style.py'], check=True, stdout=subprocess.DEVNULL)
P = {'hwang_you_sung': 'hys', 'kim_hyoung_soo': 'khs', 'lee_young_soo': 'lys', 'son_sug_rag': 'ssr'}
ADV = R + 'gfx/interface/ideas/TFRKPHN_advisors/'
def face(ph, w, h, zoom=1.0):
    im = Image.open(R + f'tools/hmp/photos/{ph}.png').convert('RGB'); W, H = im.size
    if zoom != 1.0:
        cw = int(W / zoom); im = im.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H)); W, H = im.size
    if W / H > w / h: nw = int(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: nh = int(W * h / w); top = int(H * 0.04); im = im.crop((0, top, W, top + nh))
    return im.resize((w, h), Image.LANCZOS)
ref = np.asarray(Image.open(ADV + 'TFRKPHN_lee_young_soo.png').convert('RGBA')).astype(int)
ring = np.zeros(ref.shape[:2], bool); ring[:4] = ring[-4:] = True; ring[:, :4] = ring[:, -4:] = True
same = []
for f in glob.glob(ADV + '*.png'):
    x = np.asarray(Image.open(f).convert('RGBA')).astype(int)
    if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 2: same.append(x)
m = np.stack(same)[..., :3].std(0).mean(-1) > 8
rows = [y for y in range(m.shape[0]) if m[y].sum() > 10]; y0, y1 = rows[0], rows[-1] + 1
x0 = min(np.where(m[y])[0].min() for y in rows); x1 = max(np.where(m[y])[0].max() for y in rows) + 1
for key, ph in P.items():
    out = R + f'gfx/leaders/KOR/TFRKPHN_{key}.png'; (_pf.frame(Image.open(R + f'tools/hmp/photos/{ph}.png')) or face(ph, 156, 210)).save(out); skin.fix(out)
    fr = face(ph, x1 - x0, y1 - y0, zoom=1.3).convert('RGB')
    ic = np.asarray(fr).astype(int); a = ref.copy()
    for y in rows:
        xx = np.where(m[y])[0]; a0, a1 = xx.min(), xx.max() + 1
        a[y, a0:a1, :3] = ic[y - y0, a0 - x0:a1 - x0]
    Image.fromarray(a.astype('uint8'), 'RGBA').save(ADV + f'TFRKPHN_{key}.png')
print('ok', len(same), 'same-frame icons')
