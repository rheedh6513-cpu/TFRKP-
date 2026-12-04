# 예전에 만든 초상화를 본편 비율(tools/portrait_frame.py)로 다시 만든다 (2026-12-05 사용자 "비율", "1번").
# tools/photos_old/src_<키>.png 는 사용자가 이 대화에 올린 초록 배경 사진을 지금 초상화와 그림 비교로 짝지어 모은 것.
# 보라 배경과 피부색(tools/hmp/style.py) -> 비율 자르기 -> 피부색 확인(tools/skin_fix.py) -> gfx/leaders/KOR/TFRKPHN_<키>.png
import os, sys, glob
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'tools'); sys.path.insert(0, R + 'tools/hmp')
import style, portrait_frame, skin_fix
n = 0
for s in sorted(glob.glob(R + 'tools/photos_old/src_*.png')):
    k = os.path.basename(s)[4:-4]; tmp = R + f'tools/photos_old/{k}.png'
    style.stylize(s, tmp)
    fr = portrait_frame.frame(Image.open(tmp))
    if fr is None: print('얼굴 못 찾음', k); continue
    out = R + f'gfx/leaders/KOR/TFRKPHN_{k}.png'; fr.save(out); skin_fix.fix(out); n += 1
print('ok', n)
