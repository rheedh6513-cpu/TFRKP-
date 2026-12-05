# 국민생활기준 2030 피라미드 (사용자 2026-12-05 21시 25분 "개혁할수록 아래서부터 위로 올라오게", 사용자가 준 피라미드 그림 tools/nak_rf/src_pyramid.jpg).
# 마친 단계만큼 아래 칸부터 빛깔이 들어오고, 나머지는 잿빛. 5칸(0~4단계) 띠. 오른쪽에 단계 이름.
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
src = np.asarray(Image.open(R + 'tools/nak_rf/src_pyramid.jpg').convert('RGB')).astype(float)
src = src[60:368, 10:438]
H0, W0 = src.shape[:2]
BANDS = [(265 - 60, 368 - 60), (186 - 60, 265 - 60), (118 - 60, 186 - 60), (0, 118 - 60)]	# 1단계(아래) ~ 4단계(위)
white = src.min(-1)
alpha = np.clip((250 - white) / 25, 0, 1)	# 흰 바탕은 투명
grey = src.mean(-1, keepdims=True).repeat(3, -1) * 0.3 + 35
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
f = ImageFont.truetype(FB, 15, index=1)
NAMES = ['범국민특별위원회', '소득과 돌봄', '노동과 의료', '주거와 교육']
FW, FH = 500, 230
N = 21	# 누른 결정 0~12개 (단계마다 셋, 사용자 21시 28분 "누를수록 피라미드 색이 들어오는")
strip = Image.new('RGBA', (FW * N, FH), (0, 0, 0, 0))
for k in range(N):
    rgb = grey.copy(); a = alpha.copy()
    for i in range(4):
        y0, y1 = BANDS[i]; part = min(max(k - 5 * i, 0), 5)
        cut = round(y1 - (y1 - y0) * part / 5)	# 칸 아래에서부터 위로
        rgb[cut:y1] = src[cut:y1]; a[y0:cut] *= 0.6
    im = Image.fromarray(np.dstack([rgb, a * 255]).clip(0, 255).astype('uint8'), 'RGBA')
    s = 220 / H0; im = im.resize((round(W0 * s), 220), Image.LANCZOS)
    fr = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); fr.alpha_composite(im, (6, 5))
    d = ImageDraw.Draw(fr)
    for i in range(4):
        y0, y1 = BANDS[i]; cy = 5 + (y0 + y1) / 2 * s
        part = min(max(k - 5 * i, 0), 5); done = part == 5
        d.text((318, cy), f'{i + 1}  {NAMES[i]}  {part}/5', font=f, fill=(150, 230, 160, 255) if done else (170, 170, 170, 255), anchor='lm')
        x1 = 6 + W0 * s * (0.5 + 0.5 * (y1 / H0)) - 10
        d.line((min(x1, 310), cy, 312, cy), fill=(120, 120, 120, 160), width=1)
    strip.alpha_composite(fr, (FW * k, 0))
os.makedirs(R + 'gfx/interface/TFRKPHN_nak', exist_ok=True)
strip.save(R + 'gfx/interface/TFRKPHN_nak/TFRKPHN_nak_rf_pyramid.png')
open(R + 'interface/TFRKPHN_nak_rf.gfx', 'w', encoding='utf-8', newline='\r\n').write('# [안내] tools/nak_rf/pyramid.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_nak_rf_pyramid" texturefile = "gfx/interface/TFRKPHN_nak/TFRKPHN_nak_rf_pyramid.png" noOfFrames = 21 }\n}\n')
open(R + 'interface/TFRKPHN_nak_rf.gui', 'w', encoding='utf-8', newline='\r\n').write('# [안내] 국민생활기준 2030 피라미드. tools/nak_rf/pyramid.py 가 만든다.\nguiTypes = {\n\tcontainerWindowType = {\n\t\tname = "TFRKPHN_nak_rf_container"\n\t\tsize = { width = 100% height = 236 }\n\t\ticonType = { name = "TFRKPHN_nak_rf_pyramid" position = { x = 0 y = 2 } spriteType = "GFX_TFRKPHN_nak_rf_pyramid" alwaystransparent = yes }\n\t}\n}\n')
open(R + 'common/scripted_guis/TFRKPHN_nak_rf_scripted_guis.txt', 'w', encoding='utf-8', newline='\r\n').write('# [안내] tools/nak_rf/pyramid.py 가 만든다. 칸 = 누른 결정 수 + 1.\nscripted_gui = {\n\tTFRKPHN_nak_rf_gui = {\n\t\tcontext_type = decision_category\n\t\twindow_name = "TFRKPHN_nak_rf_container"\n\t\tproperties = {\n\t\t\tTFRKPHN_nak_rf_pyramid = { frame = TFRKPHN_nak_rf_f }\n\t\t}\n\t}\n}\n')
prev = Image.new('RGBA', (FW * 2, FH * 3), (40, 36, 30, 255))
for j, k in enumerate((0, 3, 5, 12, 17, 20)): prev.alpha_composite(strip.crop((FW * k, 0, FW * (k + 1), FH)), (FW * (j % 2), FH * (j // 2)))
prev.save('/tmp/claude-0/-home-claude/055f542b-8f03-5118-8c48-a2ad76f47cfc/scratchpad/naktree/pyr.png')
print('ok')
