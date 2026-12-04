# 사용자가 보낸 초록 배경 사진으로 만든 초상화 가운데 얼굴이 본편보다 밝은 것만 본편 피부색에 맞춘다
# (2026-12-05 사용자 "내가 보낸거 전부", "조원진 새 초상화는 하지마", "피부색 저런것도 하지마" -> 1번: 이미 색이 맞는 그림은 빼고).
# 기준: 사용자가 준 피부색 표 skin (151, 109, 91). 얼굴 가운데 평균 빨강이 LIM 보다 밝은 그림만 고친다.
# 보라 배경은 그대로 두고 사람 부분만 채널별로 어둡게 한다 (원본 사진이 없는 그림이 많아 완성된 그림에서 고친다).
# python3 tools/skin_fix.py [--dry] [파일...]   파일을 안 주면 gfx/leaders/KOR/TFRKPHN_*.png 전부를 본다. 한 번 고친 그림은 다시 밝지 않아 두 번 돌려도 그대로다.
import sys, glob, os
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
TARGET = np.array([151., 109., 91.]); LIM = 165
SKIP = {'TFRKPHN_cho_won_jin_new.png'}	# 사용자 그림 (건드리지 않음)
def face(a):
    c = a[75:115, 58:98].reshape(-1, 3); sk = c[(c[:, 0] > c[:, 1]) & (c[:, 1] > c[:, 2])]
    return sk.mean(0) if len(sk) >= 50 else None
def bgmask(a):	# 1: 보라 배경, 0: 사람
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.clip((b - g - 6) / 14, 0, 1) * np.clip((b - r + 25) / 25, 0, 1)
    # 가장자리에서 이어진 보라만 배경으로 (옷의 남색이 배경으로 잡히지 않게)
    from scipy import ndimage
    lab, _ = ndimage.label(m > 0.35)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    keep = np.isin(lab, list(edge))
    keep = ndimage.binary_dilation(keep, iterations=1)
    return np.where(keep, m, 0)
def fix(p, dry=False):
    im = Image.open(p).convert('RGB'); a = np.asarray(im).astype(float)
    m = face(a)
    if m is None or m[0] <= LIM: return None
    gain = np.clip(TARGET / m, 0.6, 1.0)
    s = a / 255; x = s * gain; mu = x.mean(); x = np.clip((x - mu) * 1.06 + mu, 0, 1) * 255
    bm = bgmask(a)[..., None]
    out = a * bm + x * (1 - bm)
    if not dry: Image.fromarray(np.clip(out, 0, 255).astype('uint8')).save(p)
    return m.round(), gain.round(2)
if __name__ == '__main__':
    dry = '--dry' in sys.argv; fs = [f for f in sys.argv[1:] if f != '--dry'] or sorted(glob.glob(R + 'gfx/leaders/KOR/TFRKPHN_*.png'))
    n = 0
    for f in fs:
        if os.path.basename(f) in SKIP or Image.open(f).size != (156, 210): continue
        r = fix(f, dry)
        if r: n += 1; print(os.path.basename(f), *r)
    print('fixed' if not dry else 'would fix', n)
