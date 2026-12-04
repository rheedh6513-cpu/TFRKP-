# 장관, 국민정신, 고문 아이콘과 정부 액자, 총리 카드에서 사용자 사진으로 만든 얼굴만 피부색 표에 맞춘다 (2026-12-05 사용자 "그래 피부색만").
# 얼굴을 찾아(tools/portrait_frame.py 의 얼굴 찾기) 얼굴 가운데 평균이 tools/skin_fix.py 의 LIM 보다 밝으면 TARGET 에 맞춘다.
# 액자는 건드리지 않는다: 같은 액자를 쓰는 그림 묶음에서 그림마다 달라지는 칸(사진 자리)만 고친다. 보라 배경도 그대로 둔다.
# 본편 그림(어두운 초상)은 얼굴이 이미 기준보다 어두워 그대로 지나간다. 두 번 돌려도 그대로다.
import os, sys, glob
import numpy as np, cv2
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'tools')
import skin_fix, portrait_frame
GROUPS = [glob.glob(R + 'gfx/interface/ideas/TFRKPHN_*.png'), glob.glob(R + 'gfx/interface/ideas/TFRKPHN_advisors/*.png'),
          glob.glob(R + 'gfx/interface/TFRKPHN_gov_frames/*.png'), [R + 'gfx/leaders/KOR/TFRKPHN_park_choong_kwon_premier.png', R + 'gfx/leaders/KOR/TFRKPHN_park_choong_kwon_icon.png']]
def windows(files):
    """같은 크기, 같은 테두리끼리 묶어 사진 자리(그림마다 다른 칸)를 구한다. 묶이지 않은 그림은 전체."""
    arr = {f: np.asarray(Image.open(f).convert('RGBA')).astype(int) for f in files}
    out = {}; left = set(files)
    for f in files:
        if f not in left: continue
        a = arr[f]; ring = np.zeros(a.shape[:2], bool); k = max(2, min(a.shape[:2]) // 16); ring[:k] = ring[-k:] = True; ring[:, :k] = ring[:, -k:] = True
        same = [g for g in left if arr[g].shape == a.shape and np.abs(arr[g] - a)[ring].mean() < 3]
        if len(same) >= 3:
            m = np.stack([arr[g] for g in same])[..., :3].std(0).mean(-1) > 8
            m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool)
            ys, xs = np.where(m); m = np.zeros_like(m); m[ys.min():ys.max() + 1, xs.min():xs.max() + 1] = True	# 사진 자리는 네모로
            for g in same: out[g] = m; left.discard(g)
        else:
            out[f] = np.ones(a.shape[:2], bool); left.discard(f)
    return out, arr
def bgmask(a, win):
    """보라 배경: 사진 자리의 가장자리에서 이어진 보라만 (액자 안쪽 사진이라 그림 테두리가 아니라 사진 자리 테두리에서 잇는다)."""
    from scipy import ndimage
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.clip((b - g - 6) / 14, 0, 1) * np.clip((b - r + 25) / 25, 0, 1) * win
    ys, xs = np.where(win); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    lab, _ = ndimage.label(m > 0.35)
    edge = set(np.unique(np.concatenate([lab[y0:y0 + 3].ravel(), lab[y1 - 2:y1 + 1].ravel(), lab[:, x0:x0 + 3].ravel(), lab[:, x1 - 2:x1 + 1].ravel()]))) - {0}
    keep = ndimage.binary_dilation(np.isin(lab, list(edge)), iterations=1)
    return np.where(keep, m, 0)
def face_mean(rgb):
    up = max(1, int(round(600 / max(rgb.shape[:2]))))
    big = cv2.resize(rgb.astype(np.uint8), None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
    g = cv2.cvtColor(big, cv2.COLOR_RGB2GRAY)
    d = portrait_frame._cas.detectMultiScale(g, 1.05, 4, minSize=(int(big.shape[1] * 0.25),) * 2)
    if len(d) == 0: return None
    x, y, w, h = [v / up for v in max(d, key=lambda r: r[2] * r[3])]
    c = rgb[int(y + h * .35):int(y + h * .75), int(x + w * .2):int(x + w * .8)].reshape(-1, 3).astype(float)
    sk = c[(c[:, 0] > c[:, 1]) & (c[:, 1] > c[:, 2])]
    return sk.mean(0) if len(sk) >= 8 else None
def run(dry=False):
    n = 0
    for files in GROUPS:
        files = [f for f in files if os.path.exists(f)]
        win, arr = windows(files)
        for f in files:
            a = arr[f]; rgb = a[..., :3]; m = face_mean(rgb)
            if m is None or m[0] <= skin_fix.LIM: continue
            gain = np.clip(skin_fix.TARGET / m, 0.6, 1.0)
            x = rgb / 255 * gain; mu = x.mean(); x = np.clip((x - mu) * 1.06 + mu, 0, 1) * 255
            bg = bgmask(rgb.astype(float), win[f])
            w = (win[f] * (1 - bg))[..., None]
            new = a.copy(); new[..., :3] = rgb * (1 - w) + x * w
            if not dry: Image.fromarray(np.clip(new, 0, 255).astype('uint8'), 'RGBA').save(f)
            n += 1; print(os.path.relpath(f, R), m.round(), gain.round(2))
    print('fixed' if not dry else 'would fix', n)
if __name__ == '__main__':
    run('--dry' in sys.argv)
