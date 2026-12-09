# -*- coding: utf-8 -*-
# [안내] 홍준표 승전 줄기 사건 그림 (사용자 2026-12-09 18시 20분 사진 다섯 장 "1에서5").
#  src/<사건번호>.jpg 를 CROP (x0, y0, 폭) 으로 2:1 자르고 500x250, 이벤트 필터를 한 번 얹는다. GFX_TFRKPHN_hp_<번호>.
#  7668 서울 공화국(광화문과 청와대 전경) / 7670 두 번째 주민투표(2011 회견, 자막과 방송사 표시는 잘라 냄) /
#  7671 영수회담 / 7673 두 개의 광장 / 7660 경선 공고(전당대회 무대)
#  18시 24분 "6,7": 7672 대정부 질문(국회 본회의장) / 7674 마지막 원내 협상(국회 사랑재, 원본이 작아 늘림)
#  각 사건의 picture 줄은 그 사건을 만드는 도구(succ_end, hong_opp, hong_succ)에 적어 두었다.
import os, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
CROP = {'7668': (0, 40, 559), '7670': (50, 0, 500), '7671': (0, 20, 600), '7673': (0, 60, 671), '7660': (0, 60, 1920), '7672': (0, 120, 2048), '7674': (0, 25, 250)}
made = []
ONLY = os.environ.get('HP_ONLY', '').split(',') if os.environ.get('HP_ONLY') else list(CROP)
for eid, (x0, y0, w) in CROP.items():
    if eid not in ONLY: continue
    im = Image.open(R + f'tools/hong_pics/src/{eid}.jpg').convert('RGB')
    im = im.crop((x0, y0, x0 + w, y0 + w // 2)).resize((500, 250), Image.LANCZOS)
    p = f'gfx/event_pictures/TFRKPHN_hp_{eid}.png'
    im.save(R + p, optimize=True); made.append(p)
subprocess.run(['python3', R + 'tools/event_filter.py', '--force'] + [R + p for p in made], check=True)
g = '# [안내] tools/hong_pics/build.py 가 만든다.\nspriteTypes = {\n'
for eid in CROP:
    g += f'\tspriteType = {{ name = "GFX_TFRKPHN_hp_{eid}" texturefile = "gfx/event_pictures/TFRKPHN_hp_{eid}.png" }}\n'
open(R + 'interface/TFRKPHN_hong_pics.gfx', 'w', encoding='utf-8', newline='\n').write(g + '}\n')
print('ok')
