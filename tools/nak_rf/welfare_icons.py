# 신복지 그림 (사용자 2026-12-05 22시 6분 "신복지 내가줬자나 사진"): 사용자가 준 신복지정책 지지선언 사진(tools/nak_rf/src_welfare.jpg)으로
# 중점 11 그림(167x150, 중점 1과 같은 크기)과 국민정신 신복지 그림(64x64, 금테 원형).
import os
from PIL import Image, ImageDraw
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
src = Image.open(R + 'tools/nak_rf/src_welfare.jpg').convert('RGB')
# 중점: 현수막 일부와 "신복지 내 삶을 지켜" 판이 보이게
f = src.crop((10, 0, 10 + round(372 * 167 / 150), 372))
f = f.resize((167, 150), Image.LANCZOS).convert('RGBA')
m = Image.new('L', (167, 150), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 166, 149), radius=10, fill=255)
f.putalpha(m)
d = ImageDraw.Draw(f); d.rounded_rectangle((0, 0, 166, 149), radius=10, outline=(40, 70, 150, 255), width=3)
f.save(R + 'gfx/interface/goals/TFRKPHN_nak_b01_11.png')
# 국민정신: "신복지" 판 세 장
c = src.crop((10, 150, 200, 300)).resize((52, 52), Image.LANCZOS).convert('RGBA')
ic = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
mask = Image.new('L', (52, 52), 0); ImageDraw.Draw(mask).ellipse((0, 0, 51, 51), fill=255)
ic.paste(c, (6, 6), mask)
ImageDraw.Draw(ic).ellipse((2, 2, 61, 61), outline=(220, 207, 172, 255), width=4)
ic.save(R + 'gfx/interface/ideas/TFRKPHN_nak_welfare.png')
open(R + 'interface/TFRKPHN_nak_welfare_icons.gfx', 'w', encoding='utf-8', newline='\r\n').write(
 '# [안내] tools/nak_rf/welfare_icons.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_focus_TFRKPHN_nak_b01_11" texturefile = "gfx/interface/goals/TFRKPHN_nak_b01_11.png" }\n\tspriteType = { name = "GFX_idea_TFRKPHN_nak_welfare" texturefile = "gfx/interface/ideas/TFRKPHN_nak_welfare.png" }\n}\n')
prev = Image.new('RGBA', (400, 180), (60, 60, 60, 255)); prev.alpha_composite(f, (10, 15)); prev.alpha_composite(ic.resize((128, 128), Image.LANCZOS), (220, 25))
prev.save('/tmp/claude-0/-home-claude/055f542b-8f03-5118-8c48-a2ad76f47cfc/scratchpad/naktree/wf_icons.png')
print('ok')
