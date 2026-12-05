# 45일 대치 결정 탭 맨 위의 대치 지도 (사용자 2026-12-05 19시 33분~34분):
#   "45일간의 디시전 기간중 서울 강원은 위원회에 넘어가도록 하고 나머지는 한국, 충청은 빨간색 파란색 빗금으로",
#   "디시전 모양이야", "이렇게 디시전 펼치면 전선지도로 서로의 경계 보이게" (낙동강 방어선, 우크라이나 전선 지도 참고).
# 게임 안의 땅: 위원회(ROK)는 서울 주(1041, 수도권 전체)와 강원(871). 지도도 서울, 인천, 경기, 강원이 빨강.
# 그림 세 칸: 1 충청 빗금(경합 중), 2 충청 빨강(위원회가 가져감), 3 충청 파랑(대한민국이 지킴).
# 시도 경계: southkorea-maps (kostat 2013, skorea_provinces_geo_simple.json, GitHub southkorea/southkorea-maps).
import os, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
D = os.path.dirname(os.path.abspath(__file__)) + '/'
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
W, H = 500, 330
MAPW = 268
RED = (214, 92, 98); BLUE = (98, 146, 210); SEA = (222, 229, 234); LAND_EDGE = (255, 255, 255)
REDS = {'서울특별시', '인천광역시', '경기도', '강원도'}	# 사용자 2026-12-05 20시 15분 "경기도 위원회로 해야지": 게임의 서울 주(수도권 전체)와 같게
CC = {'충청북도', '충청남도', '대전광역시', '세종특별자치시'}
geo = json.load(open(D + 'skorea_provinces.json', encoding='utf-8'))
LON0, LON1, LAT0, LAT1 = 124.55, 130.0, 33.05, 38.65
kx = math.cos(math.radians(36.0))
sx = (MAPW - 16) / ((LON1 - LON0) * kx); sy = (H - 16) / (LAT1 - LAT0); s = min(sx, sy)
def P(lon, lat): return (8 + (lon - LON0) * kx * s, 8 + (LAT1 - lat) * s)
def polys(g):
    if g['type'] == 'Polygon': return [g['coordinates']]
    return g['coordinates']
def layer(names):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    for f in geo['features']:
        if f['properties']['name'] in names:
            for poly in polys(f['geometry']):
                d.polygon([P(*c) for c in poly[0]], fill=255)
    return np.asarray(m) > 127
ALL = {f['properties']['name'] for f in geo['features']}
m_red, m_cc, m_all = layer(REDS), layer(CC), layer(ALL)
yy, xx = np.mgrid[0:H, 0:W]
hatch = ((xx + yy) // 6) % 2 == 0
font = lambda n: ImageFont.truetype(FONT, n)
def frame(mode):
    a = np.zeros((H, W, 3), np.uint8); a[:] = SEA
    a[m_all] = BLUE; a[m_red] = RED
    if mode == 1: a[m_cc & hatch] = RED; a[m_cc & ~hatch] = BLUE
    elif mode == 2: a[m_cc] = RED
    redside = m_red | (m_cc if mode == 2 else np.zeros_like(m_red))
    blueside = m_all & ~redside & ~(m_cc if mode == 1 else np.zeros_like(m_red))
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    # 시도 경계 (흰 선)
    for f in geo['features']:
        for poly in polys(f['geometry']):
            d.line([P(*c) for c in poly[0]] + [P(*poly[0][0])], fill=LAND_EDGE, width=1)
    # 전선: 빨간 땅과 (파란 땅 또는 경합 땅)이 맞닿는 곳에 굵은 점선
    a2 = np.asarray(im).copy()
    def near(m, r=2):
        out = np.zeros_like(m)
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                out |= np.roll(np.roll(m, dy, 0), dx, 1)
        return out
    other = (blueside | (m_cc if mode == 1 else np.zeros_like(m_red)))
    front = redside & near(other, 2) & near(redside, 0)
    dash = ((xx // 5 + yy // 5) % 2 == 0)
    a2[front & dash] = (120, 20, 30)
    if mode == 1:	# 경합 땅과 파란 땅 사이에도 가는 점선
        f2 = m_cc & near(blueside, 1)
        a2[f2 & dash] = (30, 50, 110)
    im = Image.fromarray(a2); d = ImageDraw.Draw(im)
    def lab(lon, lat, t, n=13, col=(255, 255, 255)):
        x, y = P(lon, lat); w = d.textlength(t, font=font(n))
        d.text((x - w / 2 + 1, y + 1), t, font=font(n), fill=(40, 30, 30))
        d.text((x - w / 2, y), t, font=font(n), fill=col)
    lab(127.0, 37.72, '수도권'); lab(128.35, 37.65, '강원'); lab(127.45, 36.78, '충청', 14)
    lab(128.75, 36.3, '경북'); lab(128.15, 35.5, '경남'); lab(127.1, 35.4, '전라')
    x, y = P(129.05, 35.15); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 230, 90), outline=(60, 40, 0))
    d.text((x - 62, y + 7), '부산 임시수도', font=font(11), fill=(20, 30, 70))
    x, y = P(127.25, 36.27); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255), outline=(0, 0, 0))
    d.text((x - 30, y - 2), '계룡', font=font(11), fill=(10, 10, 10))
    # 오른쪽 범례
    X = MAPW + 12
    d.text((X, 14), '대치 상황', font=font(22), fill=(30, 30, 30))
    d.text((X, 44), '갈라진 날부터 45일', font=font(12), fill=(70, 70, 70))
    def key(y, fill, t, hat=False):
        if hat:
            bx = np.zeros((16, 26, 3), np.uint8); by, bxx = np.mgrid[0:16, 0:26]
            bx[:] = BLUE; bx[((bxx + by) // 6) % 2 == 0] = RED
            box = Image.fromarray(bx)
            im.paste(box, (X, y))
        else:
            d.rectangle((X, y, X + 26, y + 16), fill=fill)
        d.rectangle((X, y, X + 26, y + 16), outline=(60, 60, 60))
        d.text((X + 34, y - 1), t, font=font(13), fill=(30, 30, 30))
    key(80, RED, '국가비상위원회')
    key(106, BLUE, '대한민국 (구국군)')
    if mode == 1: key(132, None, '충청 경합 지역', hat=True)
    y = 132 if mode != 1 else 158
    for i in range(0, 26, 6): d.line([(X + i, y + 8), (X + i + 3, y + 8)], fill=(120, 20, 30), width=3)
    d.text((X + 34, y - 1), '대치선', font=font(13), fill=(30, 30, 30))
    note = {1: '충청을 두고 양쪽이\n부대와 사람을 모으고 있다.\n30일째 많이 모은 쪽이\n충청을 가져간다.',
            2: '충청은 위원회로 넘어갔다.\n구국군은 계룡을 잃고\n부산으로 내려갔다.',
            3: '충청은 구국군이 지켰다.\n대치선은 경기와 충청의\n도 경계에 그어졌다.'}[mode]
    d.multiline_text((X, 200), note, font=font(12), fill=(50, 50, 50), spacing=5)
    d.rectangle((0, 0, W - 1, H - 1), outline=(90, 90, 90))
    return im
G = 'gfx/interface/TFRKPHN_ljh_front/'
os.makedirs(R + G, exist_ok=True)
strip = Image.new('RGB', (W * 3, H))
for i, mode in enumerate([1, 2, 3]): strip.paste(frame(mode), (i * W, 0))
strip.save(R + G + 'TFRKPHN_ljh_front.png')
HDR = '# [안내] 45일 대치 결정 탭의 대치 지도. tools/ljh_front/build.py 가 만든다.\n'
open(R + 'interface/TFRKPHN_ljh_front.gfx', 'w', encoding='utf-8', newline='\n').write(
    HDR + 'spriteTypes = {\n\tspriteType = {\n\t\tname = "GFX_TFRKPHN_ljh_front"\n\t\ttexturefile = "' + G + 'TFRKPHN_ljh_front.png"\n\t\tnoOfFrames = 3\n\t}\n}\n')
open(R + 'interface/TFRKPHN_ljh_front.gui', 'w', encoding='utf-8', newline='\n').write(
    HDR + 'guiTypes = {\n\tcontainerWindowType = {\n\t\tname = "TFRKPHN_ljh_front_container"\n\t\tsize = { width = 100% height = 336 }\n'
    '\t\ticonType = { name = "TFRKPHN_ljh_front_map" position = { x = 0 y = 2 } spriteType = "GFX_TFRKPHN_ljh_front" alwaystransparent = yes }\n\t}\n}\n')
open(R + 'common/scripted_guis/TFRKPHN_ljh_front_scripted_guis.txt', 'w', encoding='utf-8', newline='\n').write(
    HDR + 'scripted_gui = {\n\tTFRKPHN_ljh_front_gui = {\n\t\tcontext_type = decision_category\n\t\twindow_name = "TFRKPHN_ljh_front_container"\n'
    '\t\tproperties = {\n\t\t\tTFRKPHN_ljh_front_map = { frame = TFRKPHN_front_f }\n\t\t}\n\t}\n}\n')
# 칸 번호: 대한민국과 위원회 양쪽에 매일 맞춘다 (525 가 위원회 땅이면 2, 아직 경합이면 1, 끝났는데 대한민국 땅이면 3)
eff = ('if = { limit = { 525 = { is_owned_by = ROK } } set_variable = { TFRKPHN_front_f = 2 } } '
       'else_if = { limit = { has_global_flag = TFRKPHN_cc_open } set_variable = { TFRKPHN_front_f = 1 } } '
       'else = { set_variable = { TFRKPHN_front_f = 3 } }')
open(R + 'common/on_actions/TFRKPHN_ljh_front_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(
    HDR + 'on_actions = {\n\ton_daily_KOR = { effect = { if = { limit = { has_country_flag = TFRKPHN_ljh_standoff } ' + eff + ' } } }\n'
    '\ton_daily_ROK = { effect = { if = { limit = { country_exists = KOR KOR = { has_country_flag = TFRKPHN_ljh_standoff } } ' + eff + ' } } }\n}\n')
print('ok')
