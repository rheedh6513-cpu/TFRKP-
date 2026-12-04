# 초록 배경 증명사진을 다른 지도자 초상화처럼 보라 배경과 가로줄로 바꾼다 (tools/hmp/person.py 의 stylize 와 같은 방식).
# tools/hmp/photos/src_<줄기>.png -> tools/hmp/photos/<줄기>.png. 카드는 tools/hmp/ljh.py, ljh_wait.py 가 만든다.
import os, sys, glob
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def stylize(src, dst):
    a = np.asarray(Image.open(src).convert('RGB')).astype(float) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    alpha = np.clip(1 - ((g - np.maximum(r, b)) - 0.12) / 0.18, 0, 1)
    g2 = np.minimum(g, np.maximum(r, b) + 0.02); a2 = np.stack([r, np.where(alpha < 1, g2, g), b], -1)
    # 본편 장군 초상화 색에 맞춘다 (2026-12-05 사용자 "본편과 비교해서 초록배경 인물 피부색이 다른거같아").
    # 사용자가 준 피부색 표(skin 151,109,91 / 수염 자국 122,91,77 / 입술 157,106,93 / 볼 145,96,82)에 얼굴 평균을 맞춘다.
    # 보정 전 얼굴 평균은 약 (188, 136, 116): 어둡게, 붉은 기 줄이고, 대비 조금, 가장자리 어둡게.
    Hh, Ww = alpha.shape; vy, vx = np.mgrid[0:Hh, 0:Ww]
    a2 = (a2 ** 1.15) * np.array([0.78, 0.83, 0.84]); _m = a2.mean(); a2 = (a2 - _m) * 1.12 + _m
    _d = np.sqrt(((vx / Ww - 0.5) / 0.55) ** 2 + ((vy / Hh - 0.42) / 0.65) ** 2)
    a2 = np.clip(a2 * np.clip(1 - 0.35 * np.clip(_d - 0.45, 0, 1) / 0.55, 0.6, 1)[..., None], 0, 1)
    H, W = alpha.shape; yy, xx = np.mgrid[0:H, 0:W]; t = yy / H; lx = xx / W
    top = np.array([0.42, 0.34, 0.54]); bot = np.array([0.33, 0.25, 0.43])
    bg = top * (1 - t)[..., None] + bot * t[..., None] + (0.25 * np.clip(lx - 0.6, 0, 1))[..., None]
    out = a2 * alpha[..., None] + bg * (1 - alpha[..., None])
    line = (yy // max(1, H // 210 * 2)) % 2 == 0
    out = out * np.where(line, 1.0, 0.93)[..., None]
    Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(dst)
if __name__ == '__main__':
    for s in sorted(glob.glob(R + 'tools/hmp/photos/src_*.png')):
        stem = os.path.basename(s)[4:-4]; stylize(s, R + f'tools/hmp/photos/{stem}.png'); print('styled', stem)
