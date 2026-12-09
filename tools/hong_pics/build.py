# -*- coding: utf-8 -*-
# [안내] 홍준표 승전 줄기 사건 그림 (사용자 2026-12-09 18시 20분 사진 다섯 장 "1에서5").
#  src/<사건번호>.jpg 를 CROP (x0, y0, 폭) 으로 2:1 자르고 500x250, 이벤트 필터를 한 번 얹는다. GFX_TFRKPHN_hp_<번호>.
#  7668 서울 공화국(광화문과 청와대 전경) / 7670 두 번째 주민투표(2011 회견, 자막과 방송사 표시는 잘라 냄) /
#  7671 영수회담 / 7673 두 개의 광장 / 7660 경선 공고(전당대회 무대)
#  18시 31분 (8~13): 7661 세 번째 후보(강당 회견) / 7662 대통령의 한마디(청와대 오찬) / 7663·7666 이인제 결말(청와대 정문) /
#   7667·7669 오세훈 결말(동대구역) / 7658 차기 주자(여론조사 그래프, 아래 주석과 방송사 표시는 잘라 냄) / 7657 세 장의 탈당계(탈당 선언 현수막)
#  18시 24분 "6,7": 7672 대정부 질문(국회 본회의장) / 7674 마지막 원내 협상(국회 사랑재, 원본이 작아 늘림)
#  23시 32분 "이거해": 7348 그날의 토론장(2017 대선 후보자토론회, 왼쪽 위 자막, SBS 표시, 수어 화면은 잘라 냄)
#  23시 46분 "7340": 7340 명단 1번(경찰 공개수배 전단. 실제 수배자의 얼굴과 이름, 인적 사항은 src 단계에서 모자이크해 알아볼 수 없게 함)
#  23시 47분 "콜라꺼짐": 7341 꺼진 홍카콜라(유튜브 계정 해지 화면)
#  23시 49분 "회의록": 7342 공개된 회의록(서류 더미)
#  23시 50분 "공천": 7692 공천 심사위원회(긴 회의 탁자, 오른쪽 아래 통신사 표시는 잘라 냄. 사건 그림 줄은 tools/end4/chains.py)
#  12-10 0시 18분 "조국" 네 장: 7685 장막 뒤(어두운 곳의 통화, 오른쪽 모자이크와 스티커는 잘라 냄) / 7687 부끄러운 동문(연단 뒷모습) /
#   7688 오상방위(차 앞 취재진) / 7689 목요일의 독서(밤 계단의 뒷모습). 그림 줄은 tools/end4/build.py, tools/kjt_clue/build.py
#  0시 19분 "베리샤": 7695 티라나에서 온 의사 (그림 줄은 tools/kmu_mirror/build.py)
#  0시 20분 "바웬사": 7694 그단스크에서 온 손님 (연대노조 현수막 앞, 그림 줄은 tools/kmu_mirror/build.py)
#  0시 21분 "한동훈" 다섯 장 가운데 손가락을 들어 설명하는 사진: 7677 증거 (강의 장면, 국회 휘장은 잘라 냄, 그림 줄은 tools/cho_opp/build.py)
#  0시 22분 "이준석" 네 장 가운데 정당 표시 없이 손가락을 들고 말하는 사진: 7676 두 청년 (그림 줄은 tools/cho_opp/build.py)
#  0시 23분 "유승민": 7675 배신자 (그림 줄은 tools/cho_opp/build.py)
#  0시 25분 "알바니아": 7698 비상사태(1997 무장한 시위대) / 7699 티라나처럼(해안의 벙커들). 그림 줄은 tools/kmu_mirror/build.py
#  0시 26분 (글 없이 보낸 사진): 7679 남은 광장 (광화문의 우리공화당 천막과 태극기). 그림 줄은 tools/end4/build.py
#  0시 27분 "원탁회의": 7704 둥근 탁자 (원본이 작아 늘림, 그림 줄은 tools/kmu_mirror/build.py)
#  0시 28분 "구미회관": 7343 수성구 토론회 (구민회관 건물)
#  각 사건의 picture 줄은 그 사건을 만드는 도구(succ_end, hong_opp, hong_succ)에 적어 두었다.
import os, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
CROP = {'7343': (0, 40, 909), '7704': (0, 25, 250), '7679': (0, 247, 2474), '7698': (0, 20, 588), '7699': (0, 50, 588), '7675': (0, 20, 560), '7676': (0, 30, 588), '7677': (10, 40, 440), '7694': (0, 40, 450), '7695': (0, 20, 549), '7685': (0, 35, 340), '7687': (19, 0, 642), '7688': (0, 50, 570), '7689': (0, 10, 420), '7692': (60, 0, 660), '7342': (0, 50, 588), '7341': (0, 0, 696), '7340': (150, 110, 700), '7348': (0, 55, 556), '7668': (0, 40, 559), '7670': (50, 0, 500), '7671': (0, 20, 600), '7673': (0, 60, 671), '7660': (0, 60, 1920), '7672': (0, 120, 2048), '7674': (0, 25, 250), '7661': (0, 20, 588), '7662': (0, 20, 700), '7663': (0, 40, 600), '7669': (0, 60, 516), '7658': (0, 80, 620), '7657': (0, 20, 730)}
made = []
ONLY = os.environ.get('HP_ONLY', '').split(',') if os.environ.get('HP_ONLY') else list(CROP)
for eid, (x0, y0, w) in CROP.items():
    if eid not in ONLY: continue
    import glob
    im = Image.open(glob.glob(R + f'tools/hong_pics/src/{eid}.*')[0]).convert('RGB')
    im = im.crop((x0, y0, x0 + w, y0 + w // 2)).resize((500, 250), Image.LANCZOS)
    p = f'gfx/event_pictures/TFRKPHN_hp_{eid}.png'
    im.save(R + p, optimize=True); made.append(p)
subprocess.run(['python3', R + 'tools/event_filter.py', '--force'] + [R + p for p in made], check=True)
g = '# [안내] tools/hong_pics/build.py 가 만든다.\nspriteTypes = {\n'
for eid in CROP:
    g += f'\tspriteType = {{ name = "GFX_TFRKPHN_hp_{eid}" texturefile = "gfx/event_pictures/TFRKPHN_hp_{eid}.png" }}\n'
open(R + 'interface/TFRKPHN_hong_pics.gfx', 'w', encoding='utf-8', newline='\n').write(g + '}\n')
print('ok')
