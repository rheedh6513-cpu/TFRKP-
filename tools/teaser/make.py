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
# 한 장에 한 장면 (2026-12-17 사용자 "나머지도 한장씩")
def one(fn, title, bg, head, sub, people, tags=(), dark=0.42, hsize=68, vertical=False):
    c = Card(title)
    c.panel(30, 72, 1140, 573, bg, dark)
    if vertical: c.head(head, 1120, 92, hsize, vertical=True)
    else: c.head(head, 60, 100, hsize)
    if sub: c.text(sub, 62, 100 + int(hsize * 1.12) * (head.count('\n') + 1) + 14, 20)
    if len(people) == 1:
        n, nm, sb = people[0]; c.portrait(n, 60, 360, 170, nm, sb)
    else:
        for q, (n, nm, sb) in enumerate(people): c.portrait(n, 80 + q * 230, 350, 150, nm, sb, 'below')
    for q, t in enumerate(tags): c.tag(t, 640, 470 + q * 55, 20)
    c.save(fn)

one('01_참전', "HONG'S WAR", 'landing_fleet', '약속은 지킨다', '대만지원법이 국회를 넘었다. 대한민국은 바다를 건넌다.',
    [('TFRKPHN_hong_joon_pyo_war', '홍준표', '대한민국 제20대 대통령')], ['양안전쟁 참전', '의용군과 장병, 이름 없는 사람들'])
one('02_승리의_날', 'VICTORY', 'hong_tribute', '승리의 날', '대만은 살아남았고, 대한민국은 승전국이 됩니다.',
    [('TFRKPHN_hong_joon_pyo_victory', '홍준표', '승전 대통령')], ['진, 충, 보, 국 네 갈래', '모래시계의 칼, 채무 제로, G7의 문턱', '홍준표의 대한민국'])
one('03_최악의_결과', 'DEFEAT', 'imp_crowd', '최악의 결과', '무엇을 골랐든 결과는 같았다. 여론조사 숫자는 한 자리까지 내려갔다.',
    [(HONG_GRIM, '홍준표', '패전 대통령')], ['책임회피냐 역공이냐', '흩어진 책임, 두 개의 국정조사'])
one('04_다시_성장이다', 'AFTER HONG', 'oh_conv', '다시\n성장이다', '이긴 전쟁의 청구서를 서울과 수도권이 가장 많이 내고 있다.',
    [('TFRKPHN_oh_se_hoon', '오세훈', '서울시장, 소장파의 후보'), ('TFRKPHN_yoo_seong_min', '유승민', '소장파 대표')], ['당내 저울: 소장파', '이준석의 출마, 빈 대표 자리'])
one('05_한라에서_백두를_보네', 'AFTER HONG', 'lee_oath', '한라에서 백두를 보네', '시작한 일을 끝내는 사람이 필요하다.',
    [('TFRKPHN_lee_in_je', '이인제', '국무총리, 친홍계의 후보'), ('TFRKPHN_yoon_han_hong', '윤한홍', '친홍계 대표')], ['당내 저울: 친홍계', '대통령의 한마디, 봉투 속 이름'], hsize=44, vertical=True)
one('06_백두에서_한라를_걷네', 'PRESIDENT LEE IN-JE', 'north_ready', '백두에서\n한라를 걷네', '가장 늙은 대통령이 가장 먼 길을 간다.',
    [('TFRKPHN_lee_in_je', '이인제', '대한민국 제21대 대통령')], ['북진, 그리고 통일', '대아대전', '대통령의 건강'])
one('07_맞상대', 'PRESIDENT LEE IN-JE', 'hp_7671', '맞상대', '센 쪽은 누르고 약한 쪽은 붙든다.',
    [('KOR_lee_jae_myung_president', '이재명', '더불어민주당')], ['억강부약, 초과이윤세', '물러나지 않는 대표', '다음 이름'])
one('08_전임자의_글', 'PRESIDENT LEE IN-JE', 'hong_return', '전임자의 글', '누구 덕분에 대통령이 됐는데.',
    [(HONG_GRIM, '홍준표', '전 대통령')], ['막걸리 두 병', '핵에는 핵', '맨 뒷줄'])
one('09_끝까지_채운_임기', 'PRESIDENT OH SE-HOON', 'oh_inaug', '끝까지\n채운 임기', '서울시장 자리를 두 번 내려놓은 사람이 이번에는 끝까지 왔다.',
    [('TFRKPHN_oh_se_hoon', '오세훈', '대한민국 제21대 대통령')], ['따뜻한 보수', '서울시처럼 운영한 나라', '2030 대아대전'])
one('10_동대문의_오후', 'PRESIDENT OH SE-HOON', 'oh_walk', '동대문의 오후', '차까지 열다섯 걸음. 오늘은 저희 모두 국민의힘입니다.',
    [('TFRKPHN_oh_se_hoon', '오세훈', '대통령')], ['동정의 날들', '경호구역', '탄핵소추안'])
one('11_부르면_간다', 'PRESIDENT OH SE-HOON', 'hong_speech', '부르면 간다', '부를 거면 연설문에 손대지 마라.',
    [(HONG_GRIM, '홍준표', '전 대통령')], ['내가 건 비상', '2028 총선 영남 유세', '전쟁 앞의 충성 선언, 동주공제'])
one('12_찬성_200표', 'THE FALL', 'imp_gavel', '찬성\n200표', '패전 대통령에게 남은 것은 탄핵소추안 가결뿐이었다.',
    [(HONG_GRIM, '홍준표', '탄핵소추')], ['여당 안의 탄핵파', '여당 내의 배신'], hsize=76)
one('13_제21대_대통령_선거', 'THE FALL', 'ph_7030', '제21대 대통령 선거', '두 거대 정당이 함께 무너진 자리.',
    [('TFRKPHN_ahn_cheol_soo', '안철수', '제3지대 연합'), ('KOR_sim_sang_jung', '심상정', '제3지대 연합'), ('TFRKPHN_cho_won_jin_new', '조원진', '우리공화당')], hsize=60, dark=0.5)
one('14_광화문의_대통령', 'OUR REPUBLIC', 'ph_7031', '광화문의\n대통령', '천막에서 청와대로.',
    [('TFRKPHN_cho_won_jin_new', '조원진', '우리공화당 대통령')], ['안보 생중계', '천막에서 벙커로', '다가오는 전쟁'])
one('15_후계자', 'OUR REPUBLIC', 'kjt_decl', '후계자', '광장을 물려받은 사람.',
    [('TFRKPHN_kim_jin_tae', '김진태', '시국특별선언')], ['수사 카드', '발포 명령을 내리지 않는다'])
one('16_투표함의_대통령', 'OUR REPUBLIC', 'cho_ev_7519', '투표함의 대통령', '공단의 표, 다리와 공항.',
    [('KOR_kim_moon_soo', '김문수', '대통령')], ['개표 결과를 그대로 발표하게 한다', '인정'])

# 7 헌정 회복 (우원식)
c = Card('CONSTITUTION RESTORED')
c.panel(30, 72, 1140, 573, 'ph_7051', 0.42)
c.head('헌정 회복을 위한\n임시 지도자', 60, 100, 68)
c.text('헌정을 되살릴 때까지만 나라를 맡고, 다음 총선 때 물러나겠다고 약속한 대통령.', 62, 280, 20)
c.portrait('TFRKPHN_woo_won_shik', 60, 360, 170, '우원식', '헌정회복연대')
c.tag('진실 위원회냐 망각의 협약이냐', 640, 470, 20)
c.tag('여의도 협약, 국민 헌법', 640, 525, 20)
c.tag('전차에서 내려온 사람 / 너무 이른 봄', 640, 580, 20)
c.save('17_헌정회복')

# 8 세 사람의 시대 (삼김)
c = Card('THREE KIMS')
c.panel(30, 72, 1140, 573, Image.open(W0 + 'tools/teaser/samkim_bg.jpg').convert('RGB'), 0.42)
c.head('세 사람의 시대', 1120, 92, 52, vertical=True)
for i, (n, nm, sub) in enumerate([('TFRKPHN_kbg', '김부겸', '개혁의 칼'), ('TFRKPHN_kdy', '김동연', '빚을 갚는 나라'), ('TFRKPHN_kms', '김무성', '내각제의 꿈')]):
    c.portrait(n, 80 + i * 230, 360, 150, nm, sub, 'below')
c.tag('신민당, 단일화 협상, 세 사람의 저녁', 60, 96, 20)
c.tag('장기, 체스, 바둑', 60, 150, 20)
c.save('18_세사람의_시대')
