# -*- coding: utf-8 -*-
# [안내] 홍준표 초기 중점 길게 늘인 배치도 (2026-12-18 사용자 "초기중점 이렇게 길게, 배치도만"). 게임에는 아직 넣지 않음.
# 모양: 1 -> 1 -> 3 -> 4 -> 1 -> 2 -> 1 (13칸). 위 9칸은 지금 있는 b01 갈래, 아래 4칸은 새 칸.
import sys, html
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1]
N = [  # 번호, 줄, 칸(가로 위치, 0~6), 이름, 새 칸?
 ('b01_01', 0, 3, '홍준표 정부 출범', 0),
 ('b01_02', 1, 3, '폭풍이 지나간 이후', 0),
 ('b01_03', 2, 1, '사법시험 부활', 0), ('b01_04', 2, 3, '노동 유연성 확대', 0), ('b01_05', 2, 5, '단계적 모병제', 0),
 ('b01_06', 3, 0, '정시 확대', 0), ('b01_07', 3, 2, '국가수사국 설립', 0), ('b01_08', 3, 4, '공영방송 민영화', 0), ('b01_09', 3, 6, '핵공유 협의체', 0),
 ('b01_10', 4, 3, '해협의 먹구름', 1),
 ('b01_11', 5, 1.5, '스트롱맨의 안보', 1), ('b01_12', 5, 4.5, '서민 대통령의 곳간', 1),
 ('b01_13', 6, 3, '결단의 시간', 1),
]
E = [('b01_01', 'b01_02'), ('b01_02', 'b01_03'), ('b01_02', 'b01_04'), ('b01_02', 'b01_05'),
     ('b01_03', 'b01_06'), ('b01_04', 'b01_06'), ('b01_03', 'b01_07'), ('b01_04', 'b01_07'), ('b01_05', 'b01_08'), ('b01_04', 'b01_08'), ('b01_05', 'b01_09'), ('b01_04', 'b01_09'),
     ('b01_06', 'b01_10'), ('b01_07', 'b01_10'), ('b01_08', 'b01_10'), ('b01_09', 'b01_10'),
     ('b01_10', 'b01_11'), ('b01_10', 'b01_12'), ('b01_11', 'b01_13'), ('b01_12', 'b01_13')]
# 그림
W, H = 1400, 1200; CW, CH, BW, BH = 175, 150, 160, 92; X0, Y0 = 150, 60
im = Image.new('RGB', (W, H), (6, 10, 8)); d = ImageDraw.Draw(im)
for x in range(0, W, 24): d.line([(x, 0), (x, H)], fill=(12, 22, 16))
for y in range(0, H, 24): d.line([(0, y), (W, y)], fill=(12, 22, 16))
F = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', s, index=1)
pos = {k: (X0 + c * CW + CW / 2, Y0 + r * CH) for k, r, c, *_ in N}
for a, b in E:
    xa, ya = pos[a]; xb, yb = pos[b]; y0 = ya + BH; ym = yb - 22
    d.line([(xa, y0), (xa, ym), (xb, ym), (xb, yb)], fill=(70, 110, 120), width=3)
for k, r, c, t, new in N:
    x, y = pos[k]
    fill = (60, 30, 34) if new else (34, 40, 46); edge = (230, 70, 90) if new else (150, 160, 170)
    d.rectangle([x - BW / 2, y, x + BW / 2, y + BH - 26], fill=(18, 22, 26), outline=edge, width=2)
    d.text((x, y + 20), '그림 자리' if new else '(지금 그림)', font=F(13), fill=(110, 120, 130), anchor='ma')
    d.rectangle([x - BW / 2, y + BH - 26, x + BW / 2, y + BH], fill=fill, outline=edge, width=2)
    d.text((x, y + BH - 22), t, font=F(15), fill=(235, 235, 235), anchor='ma')
    d.text((x + BW / 2 - 4, y + 3), k.replace('b01_', ''), font=F(12), fill=(200, 200, 140), anchor='ra')
d.text((W - 40, H - 120), '홍준표 초기 중점 배치도', font=F(44), fill=(235, 90, 110), anchor='ra')
d.text((W - 40, H - 62), '회색: 지금 있는 9칸   빨강: 새로 넣을 4칸   (13칸, 1-1-3-4-1-2-1)', font=F(18), fill=(200, 200, 200), anchor='ra')
d.text((pos['b01_13'][0], pos['b01_13'][1] + BH + 10), '아래로 대만지원법 발의(b02_01)', font=F(15), fill=(230, 160, 170), anchor='ma')
im.save(OUT + '.png')
# draw.io
cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
for k, r, c, t, new in N:
    st = 'rounded=0;whiteSpace=wrap;html=1;fontSize=13;' + ('fillColor=#f8cecc;strokeColor=#b85450;' if new else 'fillColor=#f5f5f5;strokeColor=#666666;')
    cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="1"><mxGeometry x="%d" y="%d" width="160" height="70" as="geometry"/></mxCell>' % (k, html.escape('<b>%s</b><br>%s' % (t, k), quote=True), st, int(c * 175), r * 130))
for i, (a, b) in enumerate(E):
    cells.append('<mxCell id="e%d" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;" edge="1" parent="1" source="%s" target="%s"><mxGeometry relative="1" as="geometry"/></mxCell>' % (i, a, b))
open(OUT + '.drawio', 'w', encoding='utf-8').write('<mxfile host="app.diagrams.net"><diagram name="홍준표 초기 중점"><mxGraphModel grid="1" gridSize="10"><root>%s</root></mxGraphModel></diagram></mxfile>' % ''.join(cells))
print('ok')
