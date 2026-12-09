# [안내] 조갑제 사건 그림 셋 (사용자 2026-12-09 12시 44분 "조갑제 이벤사진"). 500x250으로 자르고 이벤트 필터를 얹는다.
import os, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
# (원본, 자를 상자 x0, y0, x1) 높이는 폭의 절반
CROP = [('src1.jpg', 0, 15, 720), ('src2.jpg', 0, 20, 694), ('src3.jpg', 0, 15, 739)]
out = []
for i, (f, x0, y0, x1) in enumerate(CROP, 1):
    im = Image.open(R + 'tools/cho_gj/pic/' + f).convert('RGB')
    w = x1 - x0; h = w // 2
    y0 = min(y0, im.height - h)
    im = im.crop((x0, y0, x1, y0 + h)).resize((500, 250), Image.LANCZOS)
    p = f'gfx/event_pictures/TFRKPHN_ph_cho_gj_{i}.png'
    im.save(R + p, optimize=True); out.append(p)
subprocess.run(['python3', R + 'tools/event_filter.py', '--force'] + [R + p for p in out], check=True)
g = '# [안내] 조갑제 사건 그림. tools/cho_gj/pics.py 가 만든다.\nspriteTypes = {\n'
for i, p in enumerate(out, 1):
    g += f'\tspriteType = {{ name = "GFX_TFRKPHN_ph_cho_gj_{i}" texturefile = "{p}" }}\n'
open(R + 'interface/TFRKPHN_cho_gj.gfx', 'w', encoding='utf-8', newline='\n').write(g + '}\n')
