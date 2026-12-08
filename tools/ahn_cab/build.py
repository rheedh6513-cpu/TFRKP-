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
