# 정부 액자 가운데 회색 실루엣으로 남은 것에 이미 있는 지도자 초상화를 넣는다 (2026-12-08 사용자 "잠만 강은미 만들어서 줬잖아").
# 노동당 이장우(울산, jp_lee_jang_woo_lp)는 대전시장 이장우와 다른 사람: 사용자 사진으로 tools/ahn_cab/build.py 가 TFRKPHN_lee_jang_woo_lp.png 와 액자를 만든다.
# 2026 지선 진보 후보 액자(gvf_jp_*)는 만든 도구가 저장소에 없어 그림만 고친다. 얼굴 칸은 tools/gov_jt.py 와 같은 (5,21)-(118,175).
import os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
FR = R + 'gfx/interface/TFRKPHN_gov_frames/TFRKPHN_gvf_'
M = {'jp_kang_eun_mi': 'kang_eun_mi', 'jp_kang_sun_a': 'kang_soon_ah', 'jp_kwon_young_gook': 'kwon_young_kook',
      'jp_lee_jeong_mi': 'lee_jeong_mi', 'jp_yeo_young_guk': 'yeo_young_kook'}
for fk, lk in M.items():
    im = Image.open(FR + fk + '.png').convert('RGBA'); x0, y0, x1, y1 = 5, 21, 118, 175
    im.paste(Image.open(R + f'gfx/leaders/KOR/TFRKPHN_{lk}.png').convert('RGBA').resize((x1 - x0 + 1, y1 - y0 + 1), Image.LANCZOS), (x0, y0))
    im.save(FR + fk + '.png'); print('ok', fk)
