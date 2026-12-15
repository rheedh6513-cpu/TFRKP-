# [안내] 투명 배경이나 흰 배경 사진을 초록 바탕으로 바꾸고 얼굴 위치를 맞춰 156x210 으로 자른다. 다음에 tools/portrait_green.py 로 보라 바탕과 가로줄을 입힌다. python3 tools/portrait_cut.py 원본.png /tmp/x.png
import sys, cv2, numpy as np
sys.path.insert(0,'/home/claude/work/tools')
from PIL import Image
import portrait_frame as pf
src, out = sys.argv[1], sys.argv[2]
raw = cv2.imread(src, cv2.IMREAD_UNCHANGED); im = raw[...,:3].copy(); h, w = im.shape[:2]
alpha = raw[...,3].astype(np.float32)/255 if raw.shape[2]==4 else None
mask = np.zeros((h+2, w+2), np.uint8)
flags = 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8) | cv2.FLOODFILL_FIXED_RANGE
lim = int(h*0.7)
seeds = [(x,0) for x in range(0,w,20)] + [(0,y) for y in range(0,lim,20)] + [(w-1,y) for y in range(0,lim,20)]
for (x,y) in seeds:
    if mask[y+1,x+1]==0 and im[y,x].min()>225:
        cv2.floodFill(im, mask, (x,y), 0, (18,18,18), (18,18,18), flags)
bgm = mask[1:-1,1:-1].astype(np.float32)/255
bgm = cv2.GaussianBlur(cv2.erode(bgm, np.ones((3,3))), (5,5), 0)
if alpha is not None and alpha.min()<0.5: bgm = 1-alpha
green = np.zeros_like(im); green[:] = (0,255,0)
comp = (im*(1-bgm[...,None]) + green*bgm[...,None]).astype(np.uint8)
pil = Image.fromarray(cv2.cvtColor(comp, cv2.COLOR_BGR2RGB))
fr = pf.frame(pil)
assert fr is not None, 'no face'
fr.save(out); print('ok', fr.size)
