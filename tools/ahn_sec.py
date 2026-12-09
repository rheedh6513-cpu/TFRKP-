# 안철수 루트 고유 장치 「국정 백신 센터」와 패치 노트 (2026-12-08 사용자 "패치 노트 하고 이런식으로 꾸며줘").
# 주의: 이 도구를 다시 돌리면 scripted effects 파일을 새로 쓰므로, 그 뒤에 tools/ahn_y1.py 도 다시 돌릴 것.
# 사용자가 보여 준 보안 프로그램 화면(어두운 대시보드 + 밝은 로그 창)의 짜임만 빌리고, 상표와 이름은 쓰지 않는다.
#  위기 셋을 취약점으로 둔다: 1 국군(절망적인 국군), 2 인재(의대선호, 공대기피), 3 정치(부패뿐인 정치). 위험도 0~100.
#  타일 단추로 패치를 배포하면 위험도가 내려가고, 넷에 하나꼴로 다른 항목에 회귀 오류가 난다. 위험도는 매주 조금씩 오른다.
#  모든 일은 아래 로그 창(일곱 줄)에 남는다. 위험도는 국민정신 「국정 취약점」으로 군 조직력, 연구 속도, 안정도, 정치력에 벌점.
#  중점: t02 센터 시작, t03~t05 긴급 패치, t06 엔진 업데이트(위협 증가 절반), t07 패치 강화, t08 실시간 감시(위협 증가 멈춤).
import os, re
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
G = 'gfx/interface/TFRKPHN_ahn_sec/'
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FR = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
DYL = 58
W, H = 500, 572 + DYL
NAMES = {1: '국군', 2: '인재', 3: '정치'}
K555 = ['디스플레이', '2차전지', 'SMR', '수소', '바이오']
VAR = 'TFRKPHN_ahn_'
TILE_X = [10, 129, 248, 367]; TILE_Y = 212; TILE_W = [113, 113, 113, 123]; TILE_H = 108
LOG_Y0 = 438 + 58; LOG_DY = 18; LOGN = 7
COLX = {'d': 18, 'l': 104, 'c': 146, 'm': 232}

def f(sz, bold=True): return ImageFont.truetype(FB if bold else FR, sz, index=1 if bold else 1)

def images():
    os.makedirs(R + G, exist_ok=True)
    im = Image.new('RGBA', (W, H), (52, 52, 54, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 34], fill=(36, 36, 38, 255))
    d.text((12, 17), '국정 백신 센터', font=f(15), fill=(240, 240, 240, 255), anchor='lm')
    d.text((W - 12, 17), '대한민국 정부', font=f(11, False), fill=(150, 150, 150, 255), anchor='rm')
    # 여론 클라우드 칸
    d.rectangle([320, 44, 490, 204], fill=(232, 232, 232, 255))
    cx, cy = 405, 92
    for (ox, oy, r) in [(-18, 6, 16), (0, -6, 20), (18, 6, 16)]:
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], fill=(60, 60, 62, 255))
    d.rectangle([cx - 34, cy + 6, cx + 34, cy + 22], fill=(60, 60, 62, 255))
    d.text((cx, cy + 6), '여론', font=f(13), fill=(255, 255, 255, 255), anchor='mm')
    d.text((cx, 136), '여론 클라우드', font=f(14), fill=(40, 40, 40, 255), anchor='mm')
    # 아래 꼬리말 줄
    d.line([10, 346, 490, 346], fill=(80, 80, 82, 255))
    # 초격차 5-5-5 줄
    d.text((14, 362), '초격차 5-5-5', font=f(13), fill=(240, 240, 240, 255), anchor='lt')
    # 로그 창
    o = DYL
    d.rectangle([10, 354 + o, 490, 566 + o], fill=(250, 250, 250, 255), outline=(170, 170, 170, 255))
    d.rectangle([22, 362 + o, 42, 386 + o], fill=(40, 150, 220, 255))
    for i in range(4): d.line([26, 368 + o + i * 5, 38, 368 + o + i * 5], fill=(255, 255, 255, 255), width=2)
    d.text((50, 366 + o), '로그', font=f(14), fill=(30, 30, 30, 255), anchor='lt')
    d.text((50, 384 + o), '국정 백신 센터가 실행, 탐지, 차단 등 작업을 하며 남긴 기록입니다.', font=f(10, False), fill=(80, 80, 80, 255), anchor='lt')
    d.rectangle([14, 398 + o, 104, 416 + o], fill=(250, 250, 250, 255), outline=(40, 150, 220, 255))
    d.text((59, 407 + o), '이벤트 로그', font=f(11), fill=(30, 30, 30, 255), anchor='mm')
    d.rectangle([104, 398 + o, 176, 416 + o], fill=(225, 225, 225, 255), outline=(180, 180, 180, 255))
    d.text((140, 407 + o), '진단 로그', font=f(11, False), fill=(90, 90, 90, 255), anchor='mm')
    d.line([10, 416 + o, 490, 416 + o], fill=(40, 150, 220, 255))
    im.save(R + G + 'bg.png')
    # 표 머리 (줄 위 따로 그림 한 장)
    hd = Image.new('RGBA', (476, 18), (236, 236, 236, 255)); dh = ImageDraw.Draw(hd)
    for x, t in [(COLX['d'] - 12, '날짜'), (COLX['l'] - 12, '수준'), (COLX['c'] - 12, '구분'), (COLX['m'] - 12, '내용')]:
        dh.text((x + 4, 9), t, font=f(11, False), fill=(60, 60, 60, 255), anchor='lm')
        if x > 10: dh.line([x - 2, 2, x - 2, 16], fill=(200, 200, 200, 255))
    hd.save(R + G + 'loghead.png')
    # 상태 칸 (파랑, 주황, 빨강)
    st = Image.new('RGBA', (300 * 3, 160))
    for i, c in enumerate([(30, 160, 225), (230, 140, 40), (215, 65, 58)]):
        t = Image.new('RGBA', (300, 160), c + (255,)); dt = ImageDraw.Draw(t)
        dt.line([12, 78, 288, 78], fill=(255, 255, 255, 110))
        st.paste(t, (300 * i, 0))
    st.save(R + G + 'status.png')
    # 타일 단추
    def tile(i, w, label, dark=False):
        t = Image.new('RGBA', (w, TILE_H), ((44, 44, 46, 255) if dark else (110, 110, 112, 255))); dt = ImageDraw.Draw(t)
        cx, cy = w // 2, 46
        col = (235, 235, 235, 255)
        if i == 1:	# 철모
            dt.pieslice([cx - 26, cy - 24, cx + 26, cy + 26], 180, 360, fill=col)
            dt.rectangle([cx - 32, cy, cx + 32, cy + 6], fill=col)
            dt.rectangle([cx - 4, cy - 18, cx + 4, cy - 2], fill=(110, 110, 112, 255))
        elif i == 2:	# 사각모
            dt.polygon([(cx, cy - 22), (cx + 32, cy - 8), (cx, cy + 6), (cx - 32, cy - 8)], fill=col)
            dt.rectangle([cx - 16, cy, cx + 16, cy + 18], fill=col)
            dt.line([cx + 26, cy - 6, cx + 26, cy + 18], fill=col, width=3)
        elif i == 3:	# 국회 건물
            dt.polygon([(cx - 32, cy - 10), (cx, cy - 26), (cx + 32, cy - 10)], fill=col)
            for k in range(5): dt.rectangle([cx - 28 + k * 13, cy - 6, cx - 22 + k * 13, cy + 16], fill=col)
            dt.rectangle([cx - 34, cy + 18, cx + 34, cy + 24], fill=col)
        else:	# 돋보기
            dt.ellipse([cx - 24, cy - 26, cx + 12, cy + 10], outline=col, width=6)
            dt.line([cx + 6, cy + 4, cx + 26, cy + 24], fill=col, width=9)
            dt.polygon([(w - 22, 0), (w, 0), (w, 22)], fill=(250, 200, 40, 255))
        dt.text((w // 2, 92), label, font=f(14), fill=(250, 250, 250, 255), anchor='mm')
        t.save(R + G + f'tile{i}.png')
    for i, lab in enumerate(['국군 패치', '인재 패치', '정치 패치', '빠른 검사'], 1):
        tile(i, TILE_W[i - 1], lab, dark=(i == 4))
    # 초격차 칸 다섯 (빈 칸 / 찬 칸)
    for i, nm in enumerate(K555, 1):
        t = Image.new('RGBA', (70 * 2, 40)); 
        for fr, (bgc, fg) in enumerate([((70, 70, 72, 255), (170, 170, 170, 255)), ((30, 160, 225, 255), (255, 255, 255, 255))]):
            c = Image.new('RGBA', (70, 40), bgc); dc = ImageDraw.Draw(c)
            dc.rectangle([0, 0, 69, 39], outline=(130, 130, 132, 255) if fr == 0 else (180, 225, 250, 255))
            dc.text((35, 20), nm, font=f(12), fill=fg, anchor='mm')
            t.paste(c, (70 * fr, 0))
        t.save(R + G + f'k{i}.png')
    # 여론 막대 21칸
    bar = Image.new('RGBA', (140 * 21, 10))
    for k in range(21):
        b = Image.new('RGBA', (140, 10), (170, 170, 170, 255)); db = ImageDraw.Draw(b)
        s = round(140 * k / 20); o = round((140 - s) * 0.62)
        if s: db.rectangle([0, 0, s - 1, 9], fill=(40, 120, 215, 255))
        if o: db.rectangle([s, 0, s + o - 1, 9], fill=(235, 140, 40, 255))
        bar.paste(b, (140 * k, 0))
    bar.save(R + G + 'cloudbar.png')

def gfx():
    s = '# [안내] 안철수 루트 「국정 백신 센터」 그림. tools/ahn_sec.py 가 만든다.\nspriteTypes = {\n'
    s += f'\tspriteType = {{ name = "GFX_TFRKPHN_ahn_sec_bg" texturefile = "{G}bg.png" }}\n'
    s += f'\tspriteType = {{ name = "GFX_TFRKPHN_ahn_sec_loghead" texturefile = "{G}loghead.png" }}\n'
    s += f'\tspriteType = {{ name = "GFX_TFRKPHN_ahn_sec_status" texturefile = "{G}status.png" noOfFrames = 3 }}\n'
    s += f'\tspriteType = {{ name = "GFX_TFRKPHN_ahn_sec_cloudbar" texturefile = "{G}cloudbar.png" noOfFrames = 21 }}\n'
    for i in range(1, 5):
        s += f'\tspriteType = {{ name = "GFX_TFRKPHN_ahn_sec_tile{i}" texturefile = "{G}tile{i}.png" effectFile = "gfx/FX/buttonstate.lua" clicksound = click_default }}\n'
    for i in range(1, 6):
        s += f'\tspriteType = {{ name = "GFX_TFRKPHN_ahn_sec_k{i}" texturefile = "{G}k{i}.png" noOfFrames = 2 effectFile = "gfx/FX/buttonstate.lua" }}\n'
    s += '}\n'
    open(R + 'interface/TFRKPHN_ahn_sec.gfx', 'w', encoding='utf-8', newline='\n').write(s)

def tb(name, x, y, w, font='hoi_16mbs', fmt='left', h=20):
    return f'\t\t\tinstantTextBoxType = {{ name = "{name}" position = {{ x = {x} y = {y} }} text = "{name}" font = "{font}" format = {fmt} maxWidth = {w} maxHeight = {h} fixedsize = yes alwaystransparent = yes }}\n'

def gui():
    s = '# [안내] 안철수 루트 「국정 백신 센터」 판. tools/ahn_sec.py 가 만든다.\nguiTypes = {\n\tcontainerWindowType = {\n\t\tname = "TFRKPHN_ahn_sec_container"\n\t\tsize = { width = 100%% height = %d }\n' % (H + 4)
    s += '\t\tcontainerWindowType = {\n\t\t\tname = "TFRKPHN_ahn_sec_panel"\n\t\t\tposition = { x = 0 y = 0 }\n\t\t\tsize = { width = %d height = %d }\n' % (W, H)
    s += '\t\t\ticonType = { name = "TFRKPHN_ahn_sec_bg" position = { x = 0 y = 0 } spriteType = "GFX_TFRKPHN_ahn_sec_bg" alwaystransparent = yes }\n'
    s += '\t\t\ticonType = { name = "TFRKPHN_ahn_sec_status" position = { x = 10 y = 44 } spriteType = "GFX_TFRKPHN_ahn_sec_status" pdx_tooltip = "TFRKPHN_ahn_sec_status_tt" }\n'
    s += tb('TFRKPHN_ahn_sec_msg', 22, 52, 280, 'hoi_18mbs', h=24)
    s += tb('TFRKPHN_ahn_sec_l1', 22, 80, 280)
    s += tb('TFRKPHN_ahn_sec_l2', 22, 97, 280)
    for i in range(1, 5):
        s += tb(f'TFRKPHN_ahn_sec_r{i}', 22, 112 + i * 17, 150)
        s += tb(f'TFRKPHN_ahn_sec_v{i}', 170, 112 + i * 17, 128, fmt='right')
    s += '\t\t\ticonType = { name = "TFRKPHN_ahn_sec_cloudbar" position = { x = 335 y = 150 } spriteType = "GFX_TFRKPHN_ahn_sec_cloudbar" pdx_tooltip = "TFRKPHN_ahn_sec_cloud_tt" }\n'
    for i, y in enumerate([164, 178, 192], 1):
        s += tb(f'TFRKPHN_ahn_sec_c{i}', 335, y - 2, 140)
    for i in range(1, 5):
        s += f'\t\t\tbuttonType = {{ name = "TFRKPHN_ahn_sec_t{i}" position = {{ x = {TILE_X[i-1]} y = {TILE_Y} }} spriteType = "GFX_TFRKPHN_ahn_sec_tile{i}" pdx_tooltip = "TFRKPHN_ahn_sec_t{i}_tt" clicksound = click_default }}\n'
        s += tb(f'TFRKPHN_ahn_sec_cd{i}', TILE_X[i - 1] + 6, TILE_Y + 4, TILE_W[i - 1] - 12)
    s += tb('TFRKPHN_ahn_sec_rift', 14, 326, 260)	# 호남계 당내 불만 (tools/ahn_le26/build.py 가 글을 채움)
    s += tb('TFRKPHN_ahn_sec_foot', 10, 326, 480, fmt='right')
    s += tb('TFRKPHN_ahn_sec_k_n', 14, 382, 100)
    for i in range(1, 6):
        s += f'\t\t\tbuttonType = {{ name = "TFRKPHN_ahn_sec_k{i}" position = {{ x = {120 + (i - 1) * 74} y = 356 }} spriteType = "GFX_TFRKPHN_ahn_sec_k{i}" pdx_tooltip = "TFRKPHN_ahn_sec_k{i}_tt" clicksound = click_default }}\n'
    s += f'\t\t\ticonType = {{ name = "TFRKPHN_ahn_sec_loghead" position = {{ x = 12 y = {LOG_Y0 - 20} }} spriteType = "GFX_TFRKPHN_ahn_sec_loghead" alwaystransparent = yes }}\n'
    for n in range(1, LOGN + 1):
        y = LOG_Y0 + (n - 1) * LOG_DY
        s += tb(f'TFRKPHN_ahn_lg{n}_d', COLX['d'], y, 84)
        s += tb(f'TFRKPHN_ahn_lg{n}_l', COLX['l'], y, 40)
        s += tb(f'TFRKPHN_ahn_lg{n}_c', COLX['c'], y, 84)
        s += tb(f'TFRKPHN_ahn_lg{n}_m', COLX['m'], y, 256)
    s += '\t\t}\n\t}\n}\n'
    open(R + 'interface/TFRKPHN_ahn_sec.gui', 'w', encoding='utf-8', newline='\n').write(s)

# 로그 종류: (구분, 수준 0 일반 1 주의, 내용) 내용의 {n} 은 숫자
LOGT = {
    1: ('국군 보호', 0, '국군 패치를 배포했습니다. (위험도 -{n})'),
    2: ('인재 보호', 0, '인재 패치를 배포했습니다. (위험도 -{n})'),
    3: ('정치 보호', 0, '정치 패치를 배포했습니다. (위험도 -{n})'),
    4: ('국군 보호', 1, '회귀 오류가 발생했습니다. (위험도 +{n})'),
    5: ('인재 보호', 1, '회귀 오류가 발생했습니다. (위험도 +{n})'),
    6: ('정치 보호', 1, '회귀 오류가 발생했습니다. (위험도 +{n})'),
    7: ('국정 검사', 0, '빠른 검사를 마쳤습니다. (치료 -{n})'),
    8: ('엔진', 0, '엔진을 업데이트했습니다. (버전 1.{n})'),
    9: ('시스템', 0, '국정 백신 센터를 시작했습니다.'),
    10: ('위협 탐지', 1, '새 위협을 탐지했습니다. (전 항목 +{n})'),
    12: ('공지', 0, '패치 노트를 공개했습니다.'),
    14: ('국군 보호', 0, '긴급 패치를 배포했습니다. (위험도 -{n})'),
    15: ('인재 보호', 0, '긴급 패치를 배포했습니다. (위험도 -{n})'),
    16: ('정치 보호', 0, '긴급 패치를 배포했습니다. (위험도 -{n})'),
    17: ('시스템', 0, '실시간 감시를 시작했습니다.'),
    40: ('네트워크', 0, '연합 회의를 열었습니다. (유지도 +{n})'),
}

def effects():
    v = VAR
    s = '# [안내] 안철수 루트 「국정 백신 센터」. tools/ahn_sec.py 가 만든다.\n'
    # 로그 밀어 넣기: temp ahn_lt (종류), ahn_ln (숫자)
    s += 'TFRKPHN_ahn_log_push = {\n'
    for n in range(LOGN, 1, -1):
        s += f'\tset_variable = {{ {v}lg{n}_t = {v}lg{n-1}_t }} set_variable = {{ {v}lg{n}_n = {v}lg{n-1}_n }} set_variable = {{ {v}lg{n}_d = {v}lg{n-1}_d }}\n'
    s += f'\tset_variable = {{ {v}lg1_t = ahn_lt }} set_variable = {{ {v}lg1_n = ahn_ln }} set_variable = {{ {v}lg1_d = {v}day }}\n}}\n'
    s += f'''TFRKPHN_ahn_sec_init = {{
	set_country_flag = TFRKPHN_ahn_sec_open
	set_variable = {{ {v}v1 = 70 }} set_variable = {{ {v}v2 = 65 }} set_variable = {{ {v}v3 = 80 }} set_variable = {{ {v}net = 60 }}
	set_variable = {{ {v}day = 0 }} set_variable = {{ {v}ver = 0 }} set_variable = {{ {v}lastp = -1 }} set_variable = {{ {v}lasts = -1 }} set_variable = {{ {v}wk = 0 }} set_variable = {{ {v}acc = 0 }}
	set_variable = {{ {v}cd1 = 0 }} set_variable = {{ {v}cd2 = 0 }} set_variable = {{ {v}cd3 = 0 }} set_variable = {{ {v}cd4 = 0 }}
	set_variable = {{ {v}k1f = 1 }} set_variable = {{ {v}k2f = 1 }} set_variable = {{ {v}k3f = 1 }} set_variable = {{ {v}k4f = 1 }} set_variable = {{ {v}k5f = 1 }} set_variable = {{ {v}n555 = 0 }}
	set_temp_variable = {{ ahn_lt = 9 }} set_temp_variable = {{ ahn_ln = 0 }} TFRKPHN_ahn_log_push = yes
	country_event = {{ id = tfrkphn.7556 days = 3 }}
	country_event = {{ id = tfrkphn.7557 days = 45 }}
	if = {{ limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_ahn_sec_dm }} }} }} add_dynamic_modifier = {{ modifier = TFRKPHN_ahn_sec_dm }} }}
	TFRKPHN_ahn_sec_refresh = yes
}}
TFRKPHN_ahn_sec_refresh = {{
	clamp_variable = {{ var = {v}net min = 0 max = 100 }}
	clamp_variable = {{ var = {v}v1 min = 0 max = 100 }} clamp_variable = {{ var = {v}v2 min = 0 max = 100 }} clamp_variable = {{ var = {v}v3 min = 0 max = 100 }}
	set_variable = {{ {v}vmax = {v}v1 }}
	if = {{ limit = {{ check_variable = {{ {v}v2 > {v}vmax }} }} set_variable = {{ {v}vmax = {v}v2 }} }}
	if = {{ limit = {{ check_variable = {{ {v}v3 > {v}vmax }} }} set_variable = {{ {v}vmax = {v}v3 }} }}
	set_variable = {{ {v}sf = 1 }}
	if = {{ limit = {{ check_variable = {{ {v}vmax > 39.9 }} }} set_variable = {{ {v}sf = 2 }} }}
	if = {{ limit = {{ check_variable = {{ {v}vmax > 69.9 }} }} set_variable = {{ {v}sf = 3 }} }}
	set_variable = {{ {v}m1 = {v}v1 }} multiply_variable = {{ {v}m1 = -0.0015 }}
	set_variable = {{ {v}m2 = {v}v2 }} multiply_variable = {{ {v}m2 = -0.001 }}
	set_temp_variable = {{ ahn_k = {v}n555 }} multiply_temp_variable = {{ ahn_k = 0.01 }} add_to_variable = {{ {v}m2 = ahn_k }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_g5 }} add_to_variable = {{ {v}m2 = 0.05 }} }}
	set_variable = {{ {v}m3 = {v}v3 }} multiply_variable = {{ {v}m3 = -0.001 }}
	set_variable = {{ {v}m4 = {v}v3 }} multiply_variable = {{ {v}m4 = -0.002 }}
	set_temp_variable = {{ ahn_s = party_popularity@market_liberal }}
	multiply_temp_variable = {{ ahn_s = 100 }}
	set_variable = {{ {v}sup = ahn_s }} round_variable = {v}sup
	set_variable = {{ {v}opp = 100 }} subtract_from_variable = {{ {v}opp = {v}sup }} multiply_variable = {{ {v}opp = 0.62 }} round_variable = {v}opp
	set_variable = {{ {v}und = 100 }} subtract_from_variable = {{ {v}und = {v}sup }} subtract_from_variable = {{ {v}und = {v}opp }}
	set_variable = {{ {v}cbf = {v}sup }} divide_variable = {{ {v}cbf = 5 }} round_variable = {v}cbf add_to_variable = {{ {v}cbf = 1 }} clamp_variable = {{ var = {v}cbf min = 1 max = 21 }}
	set_variable = {{ {v}agop = {v}day }} subtract_from_variable = {{ {v}agop = {v}lastp }}
	set_variable = {{ {v}agos = {v}day }} subtract_from_variable = {{ {v}agos = {v}lasts }}
}}
TFRKPHN_ahn_sec_daily = {{
	add_to_variable = {{ {v}day = 1 }}
	if = {{ limit = {{ check_variable = {{ {v}cd1 > 0 }} }} add_to_variable = {{ {v}cd1 = -1 }} }}
	if = {{ limit = {{ check_variable = {{ {v}cd2 > 0 }} }} add_to_variable = {{ {v}cd2 = -1 }} }}
	if = {{ limit = {{ check_variable = {{ {v}cd3 > 0 }} }} add_to_variable = {{ {v}cd3 = -1 }} }}
	if = {{ limit = {{ check_variable = {{ {v}cd4 > 0 }} }} add_to_variable = {{ {v}cd4 = -1 }} }}
	TFRKPHN_ahn_sec_refresh = yes
}}
TFRKPHN_ahn_sec_weekly = {{
	set_temp_variable = {{ ahn_d = 1 }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_drift_half }} set_temp_variable = {{ ahn_d = 0.5 }} }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_realtime }} set_temp_variable = {{ ahn_d = 0.25 }} }}
	add_to_variable = {{ {v}v1 = ahn_d }} add_to_variable = {{ {v}v2 = ahn_d }} add_to_variable = {{ {v}v3 = ahn_d }}
	add_to_variable = {{ {v}acc = ahn_d }} add_to_variable = {{ {v}wk = 1 }}
	add_to_variable = {{ {v}net = -0.25 }}	# 연합은 저절로 식는다
	if = {{ limit = {{ check_variable = {{ {v}wk > 3.5 }} }}
		set_variable = {{ {v}wk = 0 }}
		if = {{ limit = {{ check_variable = {{ {v}acc > 0.1 }} }} set_temp_variable = {{ ahn_lt = 10 }} set_temp_variable = {{ ahn_ln = {v}acc }} TFRKPHN_ahn_log_push = yes }}
		set_variable = {{ {v}acc = 0 }}
	}}
	TFRKPHN_ahn_sec_refresh = yes
}}
'''
    for i in range(1, 4):
        others = [k for k in (1, 2, 3) if k != i]
        s += f'''TFRKPHN_ahn_patch{i} = {{
	add_political_power = -50
	set_temp_variable = {{ ahn_p = 12 }}
	if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_patch_plus }} set_temp_variable = {{ ahn_p = 16 }} }}
	subtract_from_variable = {{ {v}v{i} = ahn_p }}
	set_variable = {{ {v}cd{i} = 30 }} set_variable = {{ {v}lastp = {v}day }}
	set_temp_variable = {{ ahn_lt = {i} }} set_temp_variable = {{ ahn_ln = ahn_p }} TFRKPHN_ahn_log_push = yes
	random_list = {{
		75 = {{ }}
		13 = {{ add_to_variable = {{ {v}v{others[0]} = 6 }} set_temp_variable = {{ ahn_lt = {others[0] + 3} }} set_temp_variable = {{ ahn_ln = 6 }} TFRKPHN_ahn_log_push = yes }}
		12 = {{ add_to_variable = {{ {v}v{others[1]} = 6 }} set_temp_variable = {{ ahn_lt = {others[1] + 3} }} set_temp_variable = {{ ahn_ln = 6 }} TFRKPHN_ahn_log_push = yes }}
	}}
	TFRKPHN_ahn_sec_refresh = yes
}}
TFRKPHN_ahn_urgent{i} = {{
	subtract_from_variable = {{ {v}v{i} = 15 }}
	set_temp_variable = {{ ahn_lt = {i + 13} }} set_temp_variable = {{ ahn_ln = 15 }} TFRKPHN_ahn_log_push = yes
	TFRKPHN_ahn_sec_refresh = yes
}}
'''
    s += f'''TFRKPHN_ahn_scan = {{
	add_political_power = -25
	set_variable = {{ {v}cd4 = 30 }} set_variable = {{ {v}lasts = {v}day }}
	if = {{ limit = {{ check_variable = {{ {v}v1 = {v}vmax }} }} add_to_variable = {{ {v}v1 = -4 }} }}
	else_if = {{ limit = {{ check_variable = {{ {v}v2 = {v}vmax }} }} add_to_variable = {{ {v}v2 = -4 }} }}
	else = {{ add_to_variable = {{ {v}v3 = -4 }} }}
	set_temp_variable = {{ ahn_lt = 7 }} set_temp_variable = {{ ahn_ln = 4 }} TFRKPHN_ahn_log_push = yes
	TFRKPHN_ahn_sec_refresh = yes
}}
TFRKPHN_ahn_engine = {{	# temp ahn_e 만큼 버전을 올린다
	add_to_variable = {{ {v}ver = ahn_e }}
	set_temp_variable = {{ ahn_lt = 8 }} set_temp_variable = {{ ahn_ln = {v}ver }} TFRKPHN_ahn_log_push = yes
	TFRKPHN_ahn_sec_refresh = yes
}}
TFRKPHN_ahn_sec_close = {{
	set_country_flag = TFRKPHN_ahn_sec_closed
	if = {{ limit = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_ahn_sec_dm }} }} remove_dynamic_modifier = {{ modifier = TFRKPHN_ahn_sec_dm }} }}
}}
'''
    open(R + 'common/scripted_effects/TFRKPHN_ahn_sec_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(s)

    K_EFF = '\n'.join(f'\t\t\tTFRKPHN_ahn_sec_k{i}_click = {{ TFRKPHN_ahn_k{i}_buy = yes }}' for i in range(1, 6))
    K_TRG = '\n'.join(f'\t\t\tTFRKPHN_ahn_sec_k{i}_click_enabled = {{ has_country_flag = TFRKPHN_ahn_555_open has_political_power > 99.99 check_variable = {{ {v}k{i}f < 1.5 }} }}' for i in range(1, 6))
    K_PROP = '\n'.join(f'\t\t\tTFRKPHN_ahn_sec_k{i} = {{ frame = {v}k{i}f }}' for i in range(1, 6))
    open(R + 'common/scripted_guis/TFRKPHN_ahn_sec_scripted_guis.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 안철수 루트 「국정 백신 센터」 판의 단추. tools/ahn_sec.py 가 만든다.
scripted_gui = {{
	TFRKPHN_ahn_sec_gui = {{
		context_type = decision_category
		window_name = "TFRKPHN_ahn_sec_container"
		properties = {{
			TFRKPHN_ahn_sec_status = {{ frame = {v}sf }}
			TFRKPHN_ahn_sec_cloudbar = {{ frame = {v}cbf }}
{K_PROP}
		}}
		effects = {{
			TFRKPHN_ahn_sec_t1_click = {{ set_variable = {{ {v}cd1 = 30 }} country_event = {{ id = tfrkphn.7553 }} }}
			TFRKPHN_ahn_sec_t2_click = {{ set_variable = {{ {v}cd2 = 30 }} country_event = {{ id = tfrkphn.7554 }} }}
			TFRKPHN_ahn_sec_t3_click = {{ set_variable = {{ {v}cd3 = 30 }} country_event = {{ id = tfrkphn.7555 }} }}
{K_EFF}
			TFRKPHN_ahn_sec_t4_click = {{ TFRKPHN_ahn_scan = yes }}
		}}
		triggers = {{
			TFRKPHN_ahn_sec_t1_click_enabled = {{ has_political_power > 49.99 check_variable = {{ {v}cd1 < 0.5 }} }}
			TFRKPHN_ahn_sec_t2_click_enabled = {{ has_political_power > 49.99 check_variable = {{ {v}cd2 < 0.5 }} }}
			TFRKPHN_ahn_sec_t3_click_enabled = {{ has_political_power > 49.99 check_variable = {{ {v}cd3 < 0.5 }} }}
			TFRKPHN_ahn_sec_t4_click_enabled = {{ has_political_power > 24.99 check_variable = {{ {v}cd4 < 0.5 }} }}
{K_TRG}
		}}
	}}
}}
''')
    open(R + 'common/decisions/categories/TFRKPHN_ahn_sec_decision_categories.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 안철수 루트 「국정 백신 센터」. tools/ahn_sec.py 가 만든다.
TFRKPHN_ahn_sec_category = {
	icon = generic_political_actions
	priority = 232
	scripted_gui = TFRKPHN_ahn_sec_gui
	visible_when_empty = yes
	allowed = { original_tag = KOR }
	visible = { has_country_flag = TFRKPHN_ahn_sec_open NOT = { has_country_flag = TFRKPHN_ahn_sec_closed } }
}
''')
    open(R + 'common/decisions/TFRKPHN_ahn_sec_decisions.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 안철수 루트 「국정 백신 센터」의 결정. tools/ahn_sec.py 가 만든다.
TFRKPHN_ahn_sec_category = {{
	TFRKPHN_ahn_coalmeet = {{
		icon = generic_political_actions
		allowed = {{ original_tag = KOR }}
		visible = {{ has_country_flag = TFRKPHN_ahn_sec_open }}
		cost = 40
		days_re_enable = 60
		fire_only_once = no
		complete_effect = {{
			custom_effect_tooltip = TFRKPHN_ahn_coalmeet_tt
			hidden_effect = {{ add_to_variable = {{ {v}net = 10 }} set_temp_variable = {{ ahn_lt = 40 }} set_temp_variable = {{ ahn_ln = 10 }} TFRKPHN_ahn_log_push = yes TFRKPHN_ahn_sec_refresh = yes }}
		}}
		ai_will_do = {{ factor = 1 }}
	}}
	TFRKPHN_ahn_patchnote = {{
		icon = generic_political_actions
		allowed = {{ original_tag = KOR }}
		visible = {{ has_country_flag = TFRKPHN_ahn_sec_open }}
		cost = 25
		days_re_enable = 60
		fire_only_once = no
		complete_effect = {{
			add_stability = 0.01
			custom_effect_tooltip = TFRKPHN_ahn_patchnote_tt
			hidden_effect = {{ set_temp_variable = {{ ahn_lt = 12 }} set_temp_variable = {{ ahn_ln = 0 }} TFRKPHN_ahn_log_push = yes add_to_variable = {{ {v}v3 = -2 }} TFRKPHN_ahn_sec_refresh = yes }}
		}}
		ai_will_do = {{ factor = 1 }}
	}}
}}
''')
    open(R + 'common/dynamic_modifiers/TFRKPHN_ahn_sec_dynamic_modifiers.txt', 'w', encoding='utf-8', newline='\n').write(f'''# [안내] 안철수 루트 「국정 취약점」. tools/ahn_sec.py 가 만든다.
TFRKPHN_ahn_sec_dm = {{
	icon = GFX_idea_generic_political_pressure
	army_org_factor = {v}m1
	research_speed_factor = {v}m2
	stability_factor = {v}m3
	political_power_factor = {v}m4
}}
''')
    open(R + 'common/on_actions/TFRKPHN_ahn_sec_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 안철수 루트 「국정 백신 센터」 시계. tools/ahn_sec.py 가 만든다.
on_actions = {
	on_daily_KOR = {
		effect = {
			if = {
				limit = { has_country_flag = TFRKPHN_ahn_sec_open NOT = { has_country_flag = TFRKPHN_ahn_sec_closed } }
				if = {
					limit = { NOT = { has_country_leader = { character = KOR_ahn_cheol_soo_char ruling_only = yes } } }
					TFRKPHN_ahn_sec_close = yes
				}
				else = { TFRKPHN_ahn_sec_daily = yes }
			}
		}
	}
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open NOT = { has_country_flag = TFRKPHN_ahn_sec_closed } } TFRKPHN_ahn_sec_weekly = yes }
		}
	}
}
''')

def sloc_loc():
    v = VAR
    S = '# [안내] 안철수 루트 「국정 백신 센터」 글 고르기. tools/ahn_sec.py 가 만든다.\n'
    def dt(name, cases, default):
        o = f'defined_text = {{\n\tname = {name}\n'
        for c, k in cases: o += f'\ttext = {{ trigger = {{ {c} }} localization_key = {k} }}\n'
        o += f'\ttext = {{ localization_key = {default} }}\n}}\n'
        return o
    S += dt('GetAhnSecMsg', [(f'check_variable = {{ {v}sf = 3 }}', 'TFRKPHN_ahn_msg3'), (f'check_variable = {{ {v}sf = 2 }}', 'TFRKPHN_ahn_msg2')], 'TFRKPHN_ahn_msg1')
    for i in range(1, 4):
        S += dt(f'GetAhnSecV{i}', [(f'check_variable = {{ {v}v{i} > 69.9 }}', f'TFRKPHN_ahn_v{i}_3'), (f'check_variable = {{ {v}v{i} > 39.9 }}', f'TFRKPHN_ahn_v{i}_2')], f'TFRKPHN_ahn_v{i}_1')
    for i in range(1, 5):
        S += dt(f'GetAhnSecCd{i}', [(f'check_variable = {{ {v}cd{i} > 0.5 }}', f'TFRKPHN_ahn_cd{i}_wait')], 'TFRKPHN_ahn_cd_ok')
    S += dt('GetAhnSecNet', [(f'check_variable = {{ {v}net < 30 }}', 'TFRKPHN_ahn_net_3'), (f'check_variable = {{ {v}net < 60 }}', 'TFRKPHN_ahn_net_2')], 'TFRKPHN_ahn_net_1')
    S += dt('GetAhnSecLastP', [(f'check_variable = {{ {v}lastp < 0 }}', 'TFRKPHN_ahn_none')], 'TFRKPHN_ahn_lastp')
    S += dt('GetAhnSecLastS', [(f'check_variable = {{ {v}lasts < 0 }}', 'TFRKPHN_ahn_none')], 'TFRKPHN_ahn_lasts')
    for n in range(1, LOGN + 1):
        cases_c, cases_l, cases_m = [], [], []
        for t, (cat, lv, msg) in LOGT.items():
            cond = f'check_variable = {{ {v}lg{n}_t = {t} }}'
            cases_c.append((cond, f'TFRKPHN_ahn_lc{t}'))
            cases_l.append((cond, f'TFRKPHN_ahn_ll{lv}'))
            cases_m.append((cond, f'TFRKPHN_ahn_lm{t}_{n}'))
        S += dt(f'GetAhnLog{n}C', cases_c, 'TFRKPHN_ahn_empty')
        S += dt(f'GetAhnLog{n}L', cases_l, 'TFRKPHN_ahn_empty')
        S += dt(f'GetAhnLog{n}M', cases_m, 'TFRKPHN_ahn_empty')
        S += dt(f'GetAhnLog{n}D', [(f'check_variable = {{ {v}lg{n}_t > 0.5 }}', f'TFRKPHN_ahn_ld{n}')], 'TFRKPHN_ahn_empty')
    open(R + 'common/scripted_localisation/TFRKPHN_ahn_sec_scripted_loc.txt', 'w', encoding='utf-8', newline='\n').write(S)

    L = {}
    L['TFRKPHN_ahn_sec_category'] = '국정 백신 센터'
    L['TFRKPHN_ahn_sec_category_desc'] = '안철수 정부는 나라의 위기를 취약점으로 보고 하나씩 패치합니다. 타일을 눌러 패치를 배포하고, 아래 로그 창에서 기록을 확인할 수 있습니다.'
    L['TFRKPHN_ahn_sec_msg'] = '[GetAhnSecMsg]'
    L['TFRKPHN_ahn_msg1'] = '국정의 보안 상태가 안전합니다.'
    L['TFRKPHN_ahn_msg2'] = '국정에 주의가 필요한 항목이 있습니다.'
    L['TFRKPHN_ahn_msg3'] = '국정이 위험에 노출되어 있습니다.'
    L['TFRKPHN_ahn_sec_l1'] = '최근 패치: [GetAhnSecLastP]'
    L['TFRKPHN_ahn_sec_l2'] = '최근 검사: [GetAhnSecLastS]'
    L['TFRKPHN_ahn_lastp'] = '[?TFRKPHN_ahn_agop|0]일 전'
    L['TFRKPHN_ahn_lasts'] = '[?TFRKPHN_ahn_agos|0]일 전'
    L['TFRKPHN_ahn_none'] = '정보 없음'
    for i, nm in NAMES.items():
        L[f'TFRKPHN_ahn_sec_r{i}'] = f'{nm} 보안'
        L[f'TFRKPHN_ahn_sec_v{i}'] = f'[GetAhnSecV{i}]'
        L[f'TFRKPHN_ahn_v{i}_1'] = f'위험도 [?TFRKPHN_ahn_v{i}|0]  §W안전§!'
        L[f'TFRKPHN_ahn_v{i}_2'] = f'위험도 [?TFRKPHN_ahn_v{i}|0]  §Y주의§!'
        L[f'TFRKPHN_ahn_v{i}_3'] = f'위험도 [?TFRKPHN_ahn_v{i}|0]  §R위험§!'
    L['TFRKPHN_ahn_sec_status_tt'] = ('§Y국정 취약점§!\n위험도는 매주 조금씩 오릅니다. 위험도가 높을수록 벌점이 커집니다.\n'
        '국군 [?TFRKPHN_ahn_v1|0]: 군 조직력 [?TFRKPHN_ahn_m1|%1]\n인재 [?TFRKPHN_ahn_v2|0]: 연구 속도 [?TFRKPHN_ahn_m2|%1]\n'
        '정치 [?TFRKPHN_ahn_v3|0]: 안정도 [?TFRKPHN_ahn_m3|%1], 정치력 획득 [?TFRKPHN_ahn_m4|%1]\n'
        '네트워크 보안은 정의당과의 연합 유지도입니다. 높을수록 좋고, 매주 조금씩 식습니다.\n\n가장 높은 항목이 40 이상이면 주의, 70 이상이면 위험입니다.')
    L['TFRKPHN_ahn_sec_c1'] = '§B지지§! §b[?TFRKPHN_ahn_sup|0]%§!'
    L['TFRKPHN_ahn_sec_c2'] = '§O반대§! §b[?TFRKPHN_ahn_opp|0]%§!'
    L['TFRKPHN_ahn_sec_c3'] = '§g미정 [?TFRKPHN_ahn_und|0]%§!'
    L['TFRKPHN_ahn_sec_cloud_tt'] = '집권 연합의 지지율을 기준으로 셉니다. 반대와 미정은 나머지를 나눈 어림값입니다.'
    L['TFRKPHN_ahn_sec_foot'] = '§g엔진 버전 1.[?TFRKPHN_ahn_ver|0]    임기 [?TFRKPHN_ahn_day|0]일째§!'
    for i in range(1, 5): L[f'TFRKPHN_ahn_sec_cd{i}'] = f'[GetAhnSecCd{i}]'
    L['TFRKPHN_ahn_sec_r4'] = '네트워크 보안'
    L['TFRKPHN_ahn_sec_v4'] = '[GetAhnSecNet]'
    L['TFRKPHN_ahn_net_1'] = '유지도 [?TFRKPHN_ahn_net|0]  §W안정§!'
    L['TFRKPHN_ahn_net_2'] = '유지도 [?TFRKPHN_ahn_net|0]  §Y흔들림§!'
    L['TFRKPHN_ahn_net_3'] = '유지도 [?TFRKPHN_ahn_net|0]  §R위험§!'
    L['TFRKPHN_ahn_coalmeet'] = '연합 회의'
    L['TFRKPHN_ahn_coalmeet_desc'] = '정의당 쪽과 마주 앉아 다음 달 국회 일정을 맞춥니다. 극우만은 안 된다는 약속으로 맺은 연합은 내버려 두면 식습니다.'
    L['TFRKPHN_ahn_coalmeet_tt'] = '연합 유지도 §G+10§!, 로그에 남습니다.'
    L['TFRKPHN_ahn_cd_ok'] = '§G배포 가능§!'
    for i in range(1, 5): L[f'TFRKPHN_ahn_cd{i}_wait'] = f'§g[?TFRKPHN_ahn_cd{i}|0]일 뒤§!'
    for i, nm in NAMES.items():
        L[f'TFRKPHN_ahn_sec_t{i}_tt'] = (f'§Y{nm} 패치§!\n실제 정책에서 가져온 패치 후보 셋 가운데 하나를 고릅니다. 정치력 §R50§!.\n'
            f'후보마다 위험도를 내리는 폭과 §R회귀 오류§!가 날 확률이 다릅니다.\n같은 항목은 30일 뒤에 다시 배포할 수 있습니다.')
    L['TFRKPHN_ahn_sec_t4_tt'] = '§Y빠른 검사§!\n정치력 §R25§!를 씁니다.\n지금 가장 위험한 항목을 찾아 위험도 §G-4§!.\n회귀 오류는 없습니다. 30일 뒤에 다시 할 수 있습니다.'
    L['TFRKPHN_ahn_patchnote'] = '패치 노트 공개'
    L['TFRKPHN_ahn_patchnote_desc'] = '지난 패치에서 무엇을 고쳤고 무엇이 새로 고장 났는지 국민에게 그대로 알립니다.'
    L['TFRKPHN_ahn_patchnote_tt'] = '정치 위험도 §G-2§!, 로그에 남습니다.'
    L['TFRKPHN_ahn_sec_dm'] = '국정 취약점'
    L['TFRKPHN_ahn_sec_dm_desc'] = '국군, 인재, 정치의 위험도가 높을수록 커지는 벌점입니다. 국정 백신 센터에서 패치로 낮출 수 있습니다.'
    L['TFRKPHN_ahn_empty'] = ''
    L['TFRKPHN_ahn_ll0'] = '§b일반§!'
    L['TFRKPHN_ahn_ll1'] = '§R주의§!'
    for t, (cat, lv, msg) in LOGT.items():
        L[f'TFRKPHN_ahn_lc{t}'] = f'§b{cat}§!'
    for n in range(1, LOGN + 1):
        L[f'TFRKPHN_ahn_lg{n}_d'] = f'[GetAhnLog{n}D]'
        L[f'TFRKPHN_ahn_lg{n}_l'] = f'[GetAhnLog{n}L]'
        L[f'TFRKPHN_ahn_lg{n}_c'] = f'[GetAhnLog{n}C]'
        L[f'TFRKPHN_ahn_lg{n}_m'] = f'[GetAhnLog{n}M]'
        L[f'TFRKPHN_ahn_ld{n}'] = f'§b임기 [?TFRKPHN_ahn_lg{n}_d|0]일§!'
        for t, (cat, lv, msg) in LOGT.items():
            L[f'TFRKPHN_ahn_lm{t}_{n}'] = '§b' + msg.replace('{n}', f'[?TFRKPHN_ahn_lg{n}_n|0]') + '§!'
    # 중점 안내
    L['TFRKPHN_ahn_sec_open_tt'] = '결정 탭 §Y국정 백신 센터§!를 엽니다. 국군, 인재, 정치 세 항목의 위험도가 생기고, 국민정신 §Y국정 취약점§!이 붙습니다.'
    L['TFRKPHN_ahn_urg1_tt'] = '§Y국정 백신 센터§!: 국군 위험도 §G-15§! (긴급 패치)'
    L['TFRKPHN_ahn_urg2_tt'] = '§Y국정 백신 센터§!: 인재 위험도 §G-15§! (긴급 패치)'
    L['TFRKPHN_ahn_urg3_tt'] = '§Y국정 백신 센터§!: 정치 위험도 §G-15§! (긴급 패치)'
    L['TFRKPHN_ahn_t06_tt'] = '§Y국정 백신 센터§!: 엔진 버전 +5. 위험도가 매주 오르는 폭이 §G절반§!으로 줄어듭니다. §Y초격차 5-5-5§! 칸이 열립니다.'
    L['TFRKPHN_ahn_t07_tt'] = '§Y국정 백신 센터§!: 엔진 버전 +5. 패치 한 번에 위험도가 §G-16§!씩 내려갑니다.'
    L['TFRKPHN_ahn_t08_tt'] = '§Y국정 백신 센터§!: §G실시간 감시§!. 위험도가 매주 오르는 폭이 §G4분의 1§!로 줄어듭니다. 새 위협은 그래도 생깁니다.'
    out = ['l_korean:', ' # [안내] 안철수 루트 「국정 백신 센터」. tools/ahn_sec.py 가 만든다.']
    for k, val in L.items():
        out.append(f' {k}:0 "{val.replace(chr(34), chr(92)+chr(34)).replace(chr(10), chr(92)+"n")}"')
    open(R + 'localisation/korean/TFRKPHN_ahn_sec_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(out) + '\n')

def focus():
    p = 'common/national_focus/TFRKPHN_ahn_cheol_soo_focus.txt'
    s = open(R + p, encoding='utf-8').read()
    s = '\n'.join(l for l in s.split('\n') if '# ahn_sec' not in l)
    add = {
        't02': 'custom_effect_tooltip = TFRKPHN_ahn_sec_open_tt hidden_effect = { TFRKPHN_ahn_sec_init = yes }',
        't03': 'custom_effect_tooltip = TFRKPHN_ahn_urg1_tt hidden_effect = { if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open } TFRKPHN_ahn_urgent1 = yes } country_event = { id = tfrkphn.7558 days = 2 } }',
        't04': 'custom_effect_tooltip = TFRKPHN_ahn_urg2_tt hidden_effect = { if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open } TFRKPHN_ahn_urgent2 = yes } }',
        't05': 'custom_effect_tooltip = TFRKPHN_ahn_urg3_tt hidden_effect = { if = { limit = { has_country_flag = TFRKPHN_ahn_sec_open } TFRKPHN_ahn_urgent3 = yes } }',
        't06': 'custom_effect_tooltip = TFRKPHN_ahn_t06_tt hidden_effect = { set_country_flag = TFRKPHN_ahn_555_open set_country_flag = TFRKPHN_ahn_drift_half set_temp_variable = { ahn_e = 5 } TFRKPHN_ahn_engine = yes }',
        't07': 'custom_effect_tooltip = TFRKPHN_ahn_t07_tt hidden_effect = { set_country_flag = TFRKPHN_ahn_patch_plus set_temp_variable = { ahn_e = 5 } TFRKPHN_ahn_engine = yes }',
        't08': 'custom_effect_tooltip = TFRKPHN_ahn_t08_tt hidden_effect = { set_country_flag = TFRKPHN_ahn_realtime set_temp_variable = { ahn_lt = 17 } set_temp_variable = { ahn_ln = 0 } TFRKPHN_ahn_log_push = yes TFRKPHN_ahn_sec_refresh = yes }',
    }
    for k, eff in add.items():
        m = re.search(r'id = TFRKPHN_ahn_cheol_soo_' + k + r'\n.*?completion_reward = \{\n', s, re.S)
        assert m, k
        s = s[:m.end()] + f'\t\t\t{eff}\t# ahn_sec\n' + s[m.end():]
    open(R + p, 'w', encoding='utf-8', newline='\n').write(s)

def main_all():
    images(); gfx(); gui(); effects(); sloc_loc(); focus()
    print('ok')

# ---- 1. 실제 정책 이름으로 된 패치 후보 (2026-12-08 사용자 "1,2,4") ----
# (뒷글자, 이름, 배율, 회귀 (대상, 확률, 크기) 또는 None, 덧붙는 효과, 덧붙는 효과 안내)
POL = {
    1: [('a', '부사관 확충', 1.0, (2, 25, 6), '', ''),
        ('b', '군 사법과 인권 개혁', 0.75, None, f'hidden_effect = {{ add_to_variable = {{ {VAR}v3 = -3 }} TFRKPHN_ahn_sec_refresh = yes }}', '정치 위험도 §G-3§!'),
        ('c', '전역 지원금 1,000만 원', 1.25, (3, 50, 6), '', '')],
    2: [('a', '과학기술부총리', 1.0, (3, 25, 6), '', ''),
        ('b', '4차산업 특목고 17곳', 0.75, None, 'add_political_power = 25', '정치력 §G+25§!'),
        ('c', '핵심 인재 병역 대체', 1.25, (1, 50, 8), '', '')],
    3: [('a', '권력 축소형 개헌안', 1.0, (1, 25, 6), f'hidden_effect = {{ add_to_variable = {{ {VAR}net = 5 }} TFRKPHN_ahn_sec_refresh = yes }}', '연합 유지도 §G+5§!'),
        ('b', '여야 통합내각', 0.75, None, f'add_stability = 0.01 hidden_effect = {{ add_to_variable = {{ {VAR}net = -4 }} TFRKPHN_ahn_sec_refresh = yes }}', '안정도 §G+1%§!, 연합 유지도 §R-4§!'),
        ('c', '현금 공약 거부', 1.25, None, f'add_popularity = {{ ideology = market_liberal popularity = -0.02 }} hidden_effect = {{ add_to_variable = {{ {VAR}net = -3 }} TFRKPHN_ahn_sec_refresh = yes }}', '시장자유주의 지지도 §R-2%§!, 연합 유지도 §R-3§!')],
}
for i, lst in POL.items():
    for j, (suf, nm, mul, reg, ex, ext) in enumerate(lst):
        LOGT[20 + (i - 1) * 3 + j + 1] = (f'{NAMES[i]} 보호', 0, f'{nm} 패치를 배포했습니다. (위험도 -{{n}})')
for i, nm in enumerate(K555, 1):
    LOGT[30 + i] = ('초격차', 0, f'{nm}에 초격차 펀드를 투자했습니다.')
LOGT[36] = ('초격차', 0, '다섯 칸이 모두 찼습니다. G5에 들어섭니다.')

EV = {}
EV[7553] = ('국군 패치 후보', '''국가안보실과 국방부가 함께 올린 패치 후보는 세 장이었다. 대통령은 세 장을 나란히 놓고 위험도 표와 번갈아 보았다.

첫 장은 부사관을 늘려 첨단 무기를 다룰 손을 채우는 안이었다. 둘째 장은 군 사법 체계와 병영 인권을 손보는 안으로, 효과는 느리지만 부작용이 적었다. 셋째 장은 병역을 마친 청년에게 사회진출지원금을 주는 안이었다. 장병들의 반응은 가장 빨리 올 것이고, 돈으로 표를 산다는 말도 가장 빨리 나올 것이었다.''')
EV[7554] = ('인재 패치 후보', '''과학기술 보좌관이 올린 패치 후보는 세 장이었다. 의대 지원자 수와 공대 지원자 수가 나란히 적힌 표가 맨 앞에 붙어 있었다.

첫 장은 과학기술부총리를 세워 연구개발 예산을 한 사람이 책임지게 하는 안이었다. 둘째 장은 시도마다 4차산업 특목고를 하나씩 세우는 안이었다. 셋째 장은 인공지능과 반도체 핵심 인재에게 병역 대체 복무를 넓혀 주는 안이었다. 연구실은 가장 반길 것이고, 병무청과 국방부는 가장 싫어할 것이었다.''')
EV[7555] = ('정치 패치 후보', '''정무수석이 올린 패치 후보는 세 장이었다. 맨 위에 붙은 쪽지에는 국회 의석 분포가 적혀 있었다. 거대 양당이 여전히 의석 대부분을 쥐고 있었다.

첫 장은 대통령의 권한을 덜어 내는 권력 축소형 개헌안이었다. 둘째 장은 여야를 가리지 않고 장관을 고르는 통합내각 안이었다. 셋째 장은 양당이 내놓은 현금 공약을 하나도 받지 않겠다고 선언하는 안이었다. 셋째 장 귀퉁이에는 정무수석의 글씨로 지지율이 빠질 수 있다고 적혀 있었다.''')

EV[7556] = ('브레인', '''1988년 여름이었다. 의대 박사과정생 안철수는 연구실 컴퓨터가 유난히 느리다는 것을 알았다. 디스켓을 넣으면 드라이브가 한참 돌았고, 디스켓의 이름표가 처음 보는 글자로 바뀌어 있었다. 브레인이라는 바이러스였다. 세계 최초의 컴퓨터 바이러스라고 했다.

그는 그날 밤 연구실에 남았다. 바이러스의 코드를 한 줄씩 뜯어보고, 그것을 지우는 작은 프로그램을 짰다. 새벽에 프로그램이 돌아갔을 때 그는 이름을 붙여야 한다는 것을 깨달았다. 병을 막는 것이니 백신이라고 했다. 그는 그 프로그램을 돈 받지 않고 나눠 주었다. 디스켓을 들고 온 사람에게는 복사해 주었고, 잡지에도 실었다.

이제 그는 대통령이었다. 국정 백신 센터가 처음 켜진 날, 비서관이 화면 맨 위 줄을 가리키며 물었다. 왜 하필 백신이라는 이름이냐고 했다.

"고치는 프로그램이니까요. 그때도 그렇게 붙였어요." 대통령은 화면을 보며 말했다. "그런데 하나 배운 게 있어요. 백신은 한 번 만들고 끝나는 게 아니에요. 바이러스가 바뀌면 백신도 바뀌어야 하거든요. 그래서 버전을 붙였죠. 1, 2, 3."

비서관이 화면 아래쪽을 보았다. 엔진 버전 1.0이라고 적혀 있었다. 대통령은 그 숫자를 손가락으로 두드렸다. "이게 올라가야 일하는 거예요. 안 올라가면 놀고 있는 거고."

국군, 인재, 정치. 위험도 표에는 숫자 셋이 빨갛게 떠 있었다. 대통령은 그 여름밤과 같은 자세로 의자를 당겨 앉았다.''')
EV[7557] = ('방호복', '''밤 열한 시, 관저 서재의 모니터에는 국정 백신 센터의 위험도 표가 떠 있었다. 대통령은 그 숫자들이 어딘가 낯익다고 생각했다. 한참 뒤에야 생각이 났다. 병상 현황판이었다.

2020년 봄, 그는 아내와 함께 대구의 한 병원에서 코로나 환자를 보았다. 둘 다 의사였다. 방호복을 입으면 숨이 막혔고, 고글 안에 김이 서려 환자의 얼굴이 흐리게 보였다. 하루에 마흔 명 넘는 환자를 보았다. 의료진들은 네 시간마다 교대했다. 방호복을 입고 네 시간을 버티면 누구라도 녹초가 되었기 때문이다. 정치인이 사진을 찍으러 왔다는 말도 들었다. 그는 대꾸하지 않았다. 대꾸할 기운이 없었다.

그 병원에서 그가 가장 많이 들은 말은 교대 시간이었다. 아무리 급해도 한 사람이 계속 버티면 그 사람부터 쓰러졌다. 병원은 사람을 바꿔 가며 버텼다. 그날 진료를 마치고 그가 동료들에게 한 말은 하나였다. "내일은 몇 시까지 올까요?"

대통령은 위험도 표를 다시 보았다. 국군, 인재, 정치. 한꺼번에 다 낮출 수는 없었다. 한 항목에 패치를 내면 다른 항목이 흔들렸다. 병원에서처럼 순서를 정하고 교대를 해야 했다.

그는 메모장에 세 항목의 순서를 적었다가 지우고 다시 적었다. 비서실장에게 보낼 문자를 쓰다가, 문장 끝을 고쳤다.''')
EV[7558] = ('모병제', '''국방부 인력정책과장 윤은 보고서 맨 앞에 지원병 기수별 출신 지역 표를 붙였다. 앞 정부 때 홍준표 대통령이 모병제를 넓히면서 해마다 공개하기로 한 표였다. 형편이 어려운 지역일수록 지원병 비율이 높았다. 그 경향은 해마다 조금씩 짙어지고 있었다.

대통령은 표를 오래 보았다. 그리고 보고를 시작하려는 윤에게 다른 것을 물었다. 해군과 공군의 첨단 무기를 다룰 사람이 지금 몇 명 모자라느냐고 했다.

윤은 준비해 온 숫자를 댔다. 대통령은 고개를 끄덕였다. "몇 년 전에 제가 이 문제로 글을 쓴 적이 있어요. 모병제냐 징병제냐부터 정하면 안 된다고. 무기를 먼저 정하고, 그 무기를 다룰 사람이 몇 명 필요한지 세고, 그다음에 어떻게 뽑을지 정해야 한다고요." 그는 표를 내려놓았다. "그때 국방까지 포퓰리즘으로 칠갑하지 말라고 썼어요. 말이 좀 셌죠."

윤은 그 글을 알았다. 국방부 안에서도 한동안 돌던 글이었다. 그는 보고서 뒤쪽을 넘겨 부사관 정원표를 꺼냈다. 해마다 정원을 다 못 채운 칸이 빨갛게 칠해져 있었다.

"병영 문제도 같이 봐야 해요." 대통령이 말했다. "사람이 들어오고 싶은 군대가 돼야 오래 있어요. 사건을 덮는 지휘관이 있으면 정원을 아무리 늘려도 소용없어요."

회의는 한 시간 넘게 이어졌다. 윤이 회의실을 나올 때 손에 든 부사관 정원표에는 대통령이 볼펜으로 그은 동그라미가 여섯 개 있었다.''')
EV[7559] = ('다섯 칸', '''대전 연구단지의 한 회의실에서 다섯 번째 초격차 펀드 약정서에 서명이 끝났다. 과학기술부 서기관 문은 서명란에 도장이 찍히는 것을 보고 노트북을 열어 국정 백신 센터 화면을 띄웠다. 초격차 줄의 다섯 칸이 모두 파랗게 차 있었다.

문은 이 계획이 처음 나왔을 때를 기억했다. 다섯 가지 초격차 기술로 세계적 기업 다섯 개를 키워 세계 다섯 번째 경제 강국이 된다는 것이었다. 기자들은 숫자 맞추기라고 비웃었다. 문도 그때는 반쯤 그렇게 생각했다.

디스플레이, 2차전지, 소형 원전, 수소, 바이오. 칸 하나를 채울 때마다 반대가 있었다. 예산이 한쪽으로 쏠린다는 말, 이미 잘하는 것에 또 돈을 붓는다는 말이 나왔다. 대통령은 그때마다 같은 답을 했다. 2등이 넘볼 수 없을 만큼 앞서야 기술이 무기가 된다고 했다.

오후에 대통령이 회의실에 들렀다. 연구자들과 짧게 악수를 하고, 문의 노트북 화면을 들여다보았다. 다섯 칸을 손가락으로 하나씩 짚었다.

"칸이 찬 거지, 기업이 생긴 건 아니에요." 대통령이 말했다. "이제부터가 오래 걸려요."

그러고는 연구자 한 사람에게 물었다. 지금 연구실에서 일하는 사람들 가운데 의대에 가려다 이쪽으로 온 사람이 몇 명이냐고 했다. 연구자가 웃으며 자기도 그중 하나라고 했다. 대통령도 웃었다.''')

OPT = {7556: '엔진 버전 1.0이 깜빡였다.', 7557: '내일은 몇 시까지 올까요.', 7558: '부사관 정원표에 동그라미를 친다.', 7559: '다섯 번째 칸이 찼다.'}

def policies():
    v = VAR
    E = ['add_namespace = tfrkphn', '# [안내] 안철수 루트 「국정 백신 센터」 사건 (7553~7559). tools/ahn_sec.py 가 만든다.']
    for i in (1, 2, 3):
        eid = 7552 + i
        E.append(f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = GFX_TFRKPHN_ph_7030\n\tis_triggered_only = yes')
        for j, (suf, nm, mul, reg, ex, ext) in enumerate(POL[i]):
            lt = 20 + (i - 1) * 3 + j + 1
            o = f'\toption = {{\n\t\tname = tfrkphn.{eid}.{suf}\n\t\tadd_political_power = -50\n\t\tcustom_effect_tooltip = tfrkphn.{eid}.{suf}_tt\n\t\thidden_effect = {{\n'
            o += f'\t\t\tset_temp_variable = {{ ahn_p = 12 }} if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_patch_plus }} set_temp_variable = {{ ahn_p = 16 }} }}\n'
            o += f'\t\t\tmultiply_temp_variable = {{ ahn_p = {mul} }} round_temp_variable = ahn_p\n'
            o += f'\t\t\tsubtract_from_variable = {{ {v}v{i} = ahn_p }} set_variable = {{ {v}lastp = {v}day }}\n'
            o += f'\t\t\tset_temp_variable = {{ ahn_lt = {lt} }} set_temp_variable = {{ ahn_ln = ahn_p }} TFRKPHN_ahn_log_push = yes\n'
            if reg:
                tg, ch, amt = reg
                o += f'\t\t\trandom = {{ chance = {ch} add_to_variable = {{ {v}v{tg} = {amt} }} set_temp_variable = {{ ahn_lt = {tg + 3} }} set_temp_variable = {{ ahn_ln = {amt} }} TFRKPHN_ahn_log_push = yes }}\n'
            o += '\t\t\tTFRKPHN_ahn_sec_refresh = yes\n\t\t}\n'
            if ex: o += f'\t\t{ex}\n'
            o += f'\t\tai_will_do = {{ factor = 1 }}\n\t}}'
            E.append(o)
        E.append('}')
    for eid in (7556, 7557, 7558, 7559):
        pic = {7556: 'GFX_TFRKPHN_ph_7030', 7557: 'GFX_TFRKPHN_ph_7030', 7558: 'GFX_TFRKPHN_ph_7030', 7559: 'GFX_TFRKPHN_ph_7030'}[eid]
        eff = ''
        if eid == 7559: eff = '\t\tadd_stability = 0.05\n\t\tcustom_effect_tooltip = tfrkphn.7559.a_tt\n\t\thidden_effect = { set_country_flag = TFRKPHN_ahn_g5 set_temp_variable = { ahn_lt = 36 } set_temp_variable = { ahn_ln = 0 } TFRKPHN_ahn_log_push = yes TFRKPHN_ahn_sec_refresh = yes }\n'
        E.append(f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{\n\t\tname = tfrkphn.{eid}.a\n{eff}\t}}\n}}')
    open(R + 'events/TFRKPHN_ahn_sec_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(E) + '\n')
    # 초격차 칸 사기
    s = '# [안내] 안철수 루트 초격차 5-5-5 칸. tools/ahn_sec.py 가 만든다.\n'
    for i, nm in enumerate(K555, 1):
        s += f'''TFRKPHN_ahn_k{i}_buy = {{
	add_political_power = -100
	set_variable = {{ {v}k{i}f = 2 }} add_to_variable = {{ {v}n555 = 1 }}
	set_temp_variable = {{ ahn_lt = {30 + i} }} set_temp_variable = {{ ahn_ln = 0 }} TFRKPHN_ahn_log_push = yes
	TFRKPHN_ahn_sec_refresh = yes
	if = {{ limit = {{ check_variable = {{ {v}n555 > 4.5 }} NOT = {{ has_country_flag = TFRKPHN_ahn_g5 }} }} country_event = {{ id = tfrkphn.7559 days = 1 }} }}
}}
'''
    open(R + 'common/scripted_effects/TFRKPHN_ahn_555_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(s)
    # 글
    L = {}
    for eid, (t, d) in EV.items():
        L[f'tfrkphn.{eid}.t'] = t; L[f'tfrkphn.{eid}.d'] = d
    for i in (1, 2, 3):
        eid = 7552 + i
        for j, (suf, nm, mul, reg, ex, ext) in enumerate(POL[i]):
            L[f'tfrkphn.{eid}.{suf}'] = nm
            tt = f'정치력 §R50§!을 씁니다.\n{NAMES[i]} 위험도 §G-{round(12 * mul)}§! (중점 아리스를 보며 뒤에는 §G-{round(16 * mul)}§!)'
            if reg: tt += f'\n{reg[1]}% 확률로 {NAMES[reg[0]]}에 §R회귀 오류§!(위험도 +{reg[2]})'
            else: tt += '\n회귀 오류가 없습니다.'
            if ext: tt += f'\n{ext}'
            L[f'tfrkphn.{eid}.{suf}_tt'] = tt
    for eid, o in OPT.items(): L[f'tfrkphn.{eid}.a'] = o
    L['tfrkphn.7559.a_tt'] = '연구 속도 §G+5%§! (국민정신 국정 취약점에 더함)'
    for i, nm in enumerate(K555, 1):
        L[f'TFRKPHN_ahn_sec_k{i}_tt'] = f'§Y초격차: {nm}§!\n정치력 §R100§!을 들여 초격차 펀드를 투자합니다.\n칸 하나마다 연구 속도 §G+1%§!. 다섯 칸을 모두 채우면 §YG5§!에 들어섭니다.\n\n중점 OPEN AI의 자산을 마친 뒤에 열립니다.'
    L['TFRKPHN_ahn_sec_k_n'] = '[GetAhnSecK]'
    L['TFRKPHN_ahn_k_lock'] = '§g잠김§!'
    L['TFRKPHN_ahn_k_open'] = '§gG5까지 [?TFRKPHN_ahn_n555|0]/5§!'
    L['TFRKPHN_ahn_k_done'] = '§YG5 진입§!'
    out = ['l_korean:', ' # [안내] 안철수 루트 「국정 백신 센터」 사건과 초격차. tools/ahn_sec.py 가 만든다.']
    for k, val in L.items():
        out.append(f' {k}:0 "{val.replace(chr(34), chr(92)+chr(34)).replace(chr(10), chr(92)+"n")}"')
    open(R + 'localisation/korean/TFRKPHN_ahn_sec2_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(out) + '\n')
    sl = open(R + 'common/scripted_localisation/TFRKPHN_ahn_sec_scripted_loc.txt', encoding='utf-8').read()
    sl += f'defined_text = {{\n\tname = GetAhnSecK\n\ttext = {{ trigger = {{ has_country_flag = TFRKPHN_ahn_g5 }} localization_key = TFRKPHN_ahn_k_done }}\n\ttext = {{ trigger = {{ has_country_flag = TFRKPHN_ahn_555_open }} localization_key = TFRKPHN_ahn_k_open }}\n\ttext = {{ localization_key = TFRKPHN_ahn_k_lock }}\n}}\n'
    open(R + 'common/scripted_localisation/TFRKPHN_ahn_sec_scripted_loc.txt', 'w', encoding='utf-8', newline='\n').write(sl)

if __name__ == '__main__':
    main_all(); policies()
