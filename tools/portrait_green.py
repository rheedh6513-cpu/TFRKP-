# 초록 바탕 사진을 다른 지도자 사진과 같은 보라 바탕(156x210)으로 바꾼다 (2026-12-03, 사용자가 준 사진).
# python3 tools/portrait_green.py 원본.png 이름   ->  gfx/leaders/KOR/TFRKPHN_이름.png
import sys, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
W, H = 156, 210
def bg():
    # 기존 사진(서병수, 김재원, 유승민)의 바탕에서 잰 색: 왼쪽 위, 오른쪽 위, 왼쪽 아래, 오른쪽 아래
    tl, tr, bl, br = (114, 96, 140), (190, 178, 202), (70, 55, 95), (115, 100, 135)
    im = Image.new('RGB', (W, H)); px = im.load()
    for y in range(H):
        for x in range(W):
            u, v = x / (W - 1), y / (H - 1)
            px[x, y] = tuple(int((1 - u) * (1 - v) * a + u * (1 - v) * b + (1 - u) * v * c + u * v * d) for a, b, c, d in zip(tl, tr, bl, br))
    return im
def key(src):
    im = Image.open(src).convert('RGB').resize((W, H), Image.LANCZOS)
    out = bg(); o = out.load(); p = im.load()
    for y in range(H):
        for x in range(W):
            r, g, b = p[x, y]
            d = g - max(r, b)
            a = 1.0 if d < 25 else 0.0 if d > 80 else 1 - (d - 25) / 55
            if d > 0: g = max(r, b) + int(min(d, 10) * 0.3)	# 초록 번짐 덜기
            br_ = o[x, y]
            o[x, y] = tuple(int(a * c + (1 - a) * k) for c, k in zip((r, g, b), br_))
    # 기존 사진처럼 가는 가로줄(세 줄에 한 줄 어둡게)과 채도 조금 낮추기
    from PIL import ImageEnhance
    out = ImageEnhance.Color(out).enhance(0.88); o = out.load()
    for y in range(0, H, 3):
        for x in range(W): o[x, y] = tuple(int(c * 0.9) for c in o[x, y])
    return out
if __name__ == '__main__':
    key(sys.argv[1]).save(R + f'gfx/leaders/KOR/TFRKPHN_{sys.argv[2]}.png')
    import importlib.util as _iu2; _sf = _iu2.spec_from_file_location('skin_fix', R + 'tools/skin_fix.py'); _skin = _iu2.module_from_spec(_sf); _sf.loader.exec_module(_skin)	# 피부색 맞추기 (tools/skin_fix.py)
    _skin.fix(R + f'gfx/leaders/KOR/TFRKPHN_{sys.argv[2]}.png')
    print('ok', sys.argv[2])
