# -*- coding: utf-8 -*-
# [안내] 홍 개입 루트 티저 (2026-12-17 사용자 "이런식으로 홍 개입만, 지금까지 만든거 티저 통합본으로 최소 5장 이상").
# 본편 티저처럼 검은 바탕, 분홍 네온 테두리, 모드의 사건 그림과 초상화로 만든다. python3 tools/teaser/make.py 출력폴더
import sys, os, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W0 = '/home/claude/work/'
KP = glob.glob('/tmp/claude-0/*/*/scratchpad/kpl/leaders/KOR/')[0]
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
NEON = (255, 70, 110); NEON2 = (255, 150, 175)
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; FBo = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; FR = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
FT = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def font(p, s): return ImageFont.truetype(p, s, index=1) if p.endswith('.ttc') else ImageFont.truetype(p, s)
W, H = 1200, 675

def glow_layer(size, draw_fn, radius, strength=2):
    g = Image.new('RGBA', size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(g))
    b = g.filter(ImageFilter.GaussianBlur(radius))
    out = Image.new('RGBA', size, (0, 0, 0, 0))
    for _ in range(strength): out = Image.alpha_composite(out, b)
    return Image.alpha_composite(out, g)

def ev(name): return Image.open(W0 + 'gfx/event_pictures/TFRKPHN_%s.png' % name).convert('RGB')
def pt(name):
    if not isinstance(name, str): return name
    for p in (W0 + 'gfx/leaders/KOR/%s.png' % name, KP + '%s.png' % name):
        if os.path.exists(p): return Image.open(p).convert('RGBA')
    raise FileNotFoundError(name)

def cover(im, w, h):
    sc = max(w / im.width, h / im.height); im = im.resize((int(im.width * sc + 1), int(im.height * sc + 1)), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

class Card:
    def __init__(self, title):
        self.im = Image.new('RGBA', (W, H), (8, 6, 10, 255))
        d = ImageDraw.Draw(self.im)
        for y in range(0, H, 3): d.line([(0, y), (W, y)], fill=(14, 10, 16, 255))
        f = font(FT, 34); t = 'TFR KOREA PLUS :  ' + title
        sp = 4; tw = sum(d.textlength(c, font=f) + sp for c in t) - sp; x0 = (W - tw) / 2
        def dt(dd, col):
            x = x0
            for c in t: dd.text((x, 14), c, font=f, fill=col); x += dd.textlength(c, font=f) + sp
        self.im = Image.alpha_composite(self.im, glow_layer((W, H), lambda dd: dt(dd, NEON + (255,)), 8, 3))
        dt(ImageDraw.Draw(self.im), (255, 225, 232, 255))
    def panel(self, x, y, w, h, bg, dark=0.45, focus=None):
        img = cover(ev(bg) if isinstance(bg, str) else bg, w, h)
        img = ImageEnhance.Brightness(img).enhance(dark).convert('RGBA')
        self.im.alpha_composite(img, (x, y))
        self.im = Image.alpha_composite(self.im, glow_layer((W, H), lambda dd: dd.rectangle([x, y, x + w, y + h], outline=NEON + (255,), width=3), 6, 2))
    def head(self, text, x, y, size=58, vertical=False, col=(255, 255, 255, 255), anchor='la'):
        f = font(FB, size); d = ImageDraw.Draw(self.im)
        if vertical:
            yy = y
            for c in text:
                if c == ' ': yy += size * 0.45; continue
                d.text((x, yy), c, font=f, fill=col, anchor='ma', stroke_width=2, stroke_fill=(0, 0, 0, 200)); yy += size * 1.02
        else:
            for i, l in enumerate(text.split('\n')):
                d.text((x, y + i * size * 1.12), l, font=f, fill=col, anchor=anchor, stroke_width=2, stroke_fill=(0, 0, 0, 200))
    def text(self, t, x, y, size=18, col=(235, 225, 230, 255), fnt=FR, anchor='la'):
        ImageDraw.Draw(self.im).text((x, y), t, font=font(fnt, size), fill=col, anchor=anchor, stroke_width=1, stroke_fill=(0, 0, 0, 220))
    def portrait(self, name, x, y, w, label, sub, side='right'):
        p = pt(name); h = int(w * p.height / p.width)
        p = p.resize((w, h), Image.LANCZOS)
        self.im.alpha_composite(p, (x, y))
        self.im = Image.alpha_composite(self.im, glow_layer((W, H), lambda dd: dd.rectangle([x, y, x + w, y + h], outline=NEON2 + (255,), width=2), 5, 2))
        if side == 'right':
            self.text(label, x + w + 12, y + h - 52, 26, (255, 255, 255, 255), FB); self.text(sub, x + w + 12, y + h - 20, 15)
        else:
            self.text(label, x + w // 2, y + h + 6, 22, (255, 255, 255, 255), FB, 'ma'); self.text(sub, x + w // 2, y + h + 36, 14, anchor='ma')
        return h
    def tag(self, t, x, y, size=17):
        f = font(FBo, size); d = ImageDraw.Draw(self.im); tw = d.textlength(t, font=f)
        self.im = Image.alpha_composite(self.im, glow_layer((W, H), lambda dd: dd.rounded_rectangle([x, y, x + tw + 24, y + size + 16], 6, outline=NEON + (255,), width=2, fill=(30, 6, 14, 230)), 4, 1))
        ImageDraw.Draw(self.im).text((x + 12, y + 7), t, font=f, fill=(255, 220, 228, 255))
    def save(self, n):
        p = OUT + '/%s.png' % n; self.im.convert('RGB').save(p); print(p)

HONG_GRIM = ev('hong_neutral').crop((95, 12, 250, 220)).convert('RGBA')
# 1 개입
c = Card('HONG\'S WAR')
c.panel(30, 72, 700, 573, 'landing_fleet', 0.5)
c.head('약속은\n지킨다', 60, 100, 72)
c.portrait('TFRKPHN_hong_joon_pyo_war', 60, 350, 170, '홍준표', '대한민국 제20대 대통령')
c.tag('대만지원법 통과, 양안전쟁 참전', 400, 600)
c.panel(760, 72, 410, 280, 'hong_tribute', 0.5)
c.head('승리의 날', 785, 92, 44)
c.text('대만은 살아남았고 대한민국은 승전국이 됩니다.', 785, 150, 16)
c.portrait('TFRKPHN_hong_joon_pyo_victory', 785, 190, 100, '승전', '진, 충, 보, 국 네 갈래', 'right')
c.panel(760, 365, 410, 280, 'imp_crowd', 0.45)
c.head('최악의 결과', 785, 385, 44)
c.text('패전, 그리고 국회의 탄핵소추안.', 785, 443, 16)
c.portrait(HONG_GRIM, 785, 480, 100, '패전', '책임회피냐 역공이냐', 'right')
c.save('01_홍준표의_전쟁')

# 2 경선
c = Card('AFTER HONG')
c.panel(30, 72, 560, 470, 'oh_conv', 0.4)
c.head('다시\n성장이다', 60, 92, 66)
c.portrait('TFRKPHN_oh_se_hoon', 60, 300, 150, '오세훈', '서울시장, 소장파의 후보')
c.portrait('TFRKPHN_yoo_seong_min', 440, 330, 110, '유승민', '소장파 대표', 'below')
c.panel(610, 72, 560, 470, 'lee_oath', 0.4)
c.head('한라에서 백두를 보네', 1130, 88, 41, vertical=True)
c.portrait('TFRKPHN_lee_in_je', 640, 300, 150, '이인제', '국무총리, 친홍계의 후보')
c.portrait('TFRKPHN_yoon_han_hong', 640, 92, 110, '윤한홍', '친홍계 대표', 'below')
c.tag('당내 저울  친홍계 대 소장파', 30, 560, 20)
c.tag('후보는 대통령이 고른다: 봉투 속 이름은?', 30, 610, 20)
c.text('이준석의 출마, 빈 대표 자리, 대통령의 한마디', 1170, 622, 17, anchor='ra')
c.save('02_홍준표_이후')

# 3 이인제
c = Card('PRESIDENT LEE IN-JE')
c.panel(30, 72, 740, 573, 'north_ready', 0.45)
c.head('백두에서\n한라를 걷네', 60, 92, 70)
c.portrait('TFRKPHN_lee_in_je', 60, 380, 150, '이인제', '대한민국 제21대 대통령')
c.tag('북진, 그리고 통일', 480, 600)
c.panel(790, 72, 380, 280, 'hp_7671', 0.45)
c.head('맞상대', 810, 90, 40)
c.portrait('KOR_lee_jae_myung_president', 810, 150, 90, '이재명', '억강부약, 초과이윤세')
c.panel(790, 365, 380, 280, 'hong_return', 0.45)
c.head('전임자의 글', 810, 383, 40)
c.text('누구 덕분에 대통령이 됐는데.', 810, 440, 17)
c.text('막걸리 두 병, 핵에는 핵, 맨 뒷줄.', 810, 470, 17)
c.tag('대아대전  /  대통령의 건강', 810, 600)
c.save('03_이인제_정부')

# 4 오세훈
c = Card('PRESIDENT OH SE-HOON')
c.panel(30, 72, 740, 573, 'oh_inaug', 0.45)
c.head('끝까지\n채운 임기', 60, 92, 70)
c.portrait('TFRKPHN_oh_se_hoon', 60, 380, 150, '오세훈', '대한민국 제21대 대통령')
c.tag('따뜻한 보수, 서울시처럼 운영한 나라', 360, 600)
c.panel(790, 72, 380, 280, 'oh_walk', 0.45)
c.head('동대문의 오후', 810, 90, 38)
c.text('차까지 열다섯 걸음.', 810, 145, 17)
c.text('오늘은 저희 모두 국민의힘입니다.', 810, 175, 17)
c.panel(790, 365, 380, 280, 'hong_speech', 0.45)
c.head('부르면 간다', 810, 383, 40)
c.text('홍준표 전 대통령의 비상과 유세.', 810, 440, 17)
c.tag('2030 대아대전  /  동주공제', 810, 600)
c.save('04_오세훈_정부')

# 5 패전
c = Card('THE FALL')
c.panel(30, 72, 560, 573, 'imp_gavel', 0.45)
c.head('찬성\n200표', 60, 92, 76)
c.text('패전 대통령에게 남은 것은 탄핵소추안 가결뿐이었다.', 60, 270, 18)
c.portrait(HONG_GRIM, 60, 380, 150, '홍준표', '탄핵소추')
c.panel(610, 72, 560, 573, 'ph_7030', 0.5)
c.head('제21대\n대통령 선거', 640, 92, 56)
c.portrait('TFRKPHN_ahn_cheol_soo', 640, 330, 120, '안철수', '제3지대 연합', 'below')
c.portrait('KOR_sim_sang_jung', 820, 330, 120, '심상정', '제3지대 연합', 'below')
c.portrait('TFRKPHN_cho_won_jin_new', 1000, 330, 120, '조원진', '우리공화당', 'below')
c.save('05_패전과_탄핵')

# 6 우리공화당
c = Card('OUR REPUBLIC')
c.panel(30, 72, 740, 573, 'ph_7031', 0.45)
c.head('광화문의\n대통령', 60, 92, 72)
c.portrait('TFRKPHN_cho_won_jin_new', 60, 380, 150, '조원진', '우리공화당 대통령')
c.tag('안보 생중계, 천막에서 벙커로, 다가오는 전쟁', 300, 600)
c.panel(790, 72, 380, 280, 'kjt_decl', 0.45)
c.head('후계자', 810, 90, 40)
c.portrait('TFRKPHN_kim_jin_tae', 810, 150, 90, '김진태', '시국특별선언')
c.panel(790, 365, 380, 280, 'cho_ev_7519', 0.45)
c.head('투표함의 대통령', 810, 383, 36)
c.portrait('KOR_kim_moon_soo', 810, 440, 90, '김문수', '공단의 표, 다리와 공항')
c.save('06_우리공화당_정부')

# 7 헌정 회복 (우원식)
c = Card('CONSTITUTION RESTORED')
c.panel(30, 72, 1140, 573, 'ph_7051', 0.42)
c.head('헌정 회복을 위한\n임시 지도자', 60, 100, 68)
c.text('헌정을 되살릴 때까지만 나라를 맡고, 다음 총선 때 물러나겠다고 약속한 대통령.', 62, 280, 20)
c.portrait('TFRKPHN_woo_won_shik', 60, 360, 170, '우원식', '헌정회복연대')
c.tag('진실 위원회냐 망각의 협약이냐', 640, 470, 20)
c.tag('여의도 협약, 국민 헌법', 640, 525, 20)
c.tag('전차에서 내려온 사람 / 너무 이른 봄', 640, 580, 20)
c.save('07_헌정회복')

# 8 세 사람의 시대 (삼김)
c = Card('THREE KIMS')
c.panel(30, 72, 1140, 573, Image.open(W0 + 'tools/teaser/samkim_bg.jpg').convert('RGB'), 0.42)
c.head('세 사람의 시대', 1120, 92, 52, vertical=True)
for i, (n, nm, sub) in enumerate([('TFRKPHN_kbg', '김부겸', '개혁의 칼'), ('TFRKPHN_kdy', '김동연', '빚을 갚는 나라'), ('TFRKPHN_kms', '김무성', '내각제의 꿈')]):
    c.portrait(n, 80 + i * 230, 360, 150, nm, sub, 'below')
c.tag('신민당, 단일화 협상, 세 사람의 저녁', 60, 96, 20)
c.tag('장기, 체스, 바둑', 60, 150, 20)
c.save('08_세사람의_시대')
