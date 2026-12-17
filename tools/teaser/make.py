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
    def quote(self, q, who, y, x=62, width=1060, size=23):
        f = font(FBo, size); d = ImageDraw.Draw(self.im)
        words = ('\u201c' + q + '\u201d').split(' '); lines = []; cur = ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=f) > width and cur: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        for i, l in enumerate(lines):
            d.text((x, y + i * (size + 10)), l, font=f, fill=(255, 205, 218, 255), stroke_width=2, stroke_fill=(0, 0, 0, 230))
        d.text((x + 4, y + len(lines) * (size + 10) + 2), '- ' + who, font=font(FR, size - 5), fill=(255, 150, 175, 255), stroke_width=1, stroke_fill=(0, 0, 0, 230))
        return y + len(lines) * (size + 10) + size + 6
    def save(self, n):
        p = OUT + '/%s.png' % n; self.im.convert('RGB').save(p); print(p)

HONG_GRIM = 'TFRKPHN_hong_joon_pyo'
HONG_DEF = 'TFRKPHN_hong_joon_pyo_defeat'  # 패전 초상 (2026-12-18)  # 홍준표는 게임 속 초상화만 쓴다 (사용자 2026-12-17)
# 한 장에 한 장면 (2026-12-17 사용자 "나머지도 한장씩")
def box(c, x0, y0, x1, y1):
    c.im = Image.alpha_composite(c.im, glow_layer((W, H), lambda dd: dd.rounded_rectangle([x0, y0, x1, y1], 10, outline=NEON + (255,), width=2, fill=(12, 4, 10, 215)), 5, 1))

def wrap(d, t, f, width):
    out = []
    for para in t.split('\n'):
        cur = ''
        for w in para.split(' '):
            tt = (cur + ' ' + w).strip()
            if d.textlength(tt, font=f) > width and cur: out.append(cur); cur = w
            else: cur = tt
        out.append(cur)
    return out

# 한 장에 한 장면. 글은 모두 네모 칸 안에, 가운데 정렬 (2026-12-17 사용자 "글씨 모두 네모칸에 들어가게, 정가운데 위치")
def one(fn, title, bg, head, sub, people, tags=(), dark=0.42, hsize=56, vertical=False, q=None):
    c = Card(title)
    c.panel(30, 72, 1140, 573, bg, dark)
    d = ImageDraw.Draw(c.im); CX = 600; MAXW = 980
    sub = ''  # 제목 아래 설명 줄은 넣지 않는다 (사용자 2026-12-18 "너가 추가한 말은 빼")
    fh = font(FB, hsize); fs = font(FR, 19); fq = font(FBo, 21); fw = font(FR, 16)
    rows = []  # (글, 글꼴, 색, 줄 높이)
    for l in head.split('\n'): rows.append((l, fh, (255, 255, 255, 255), int(hsize * 1.15)))
    if sub: rows.append(('', fs, None, 8)); rows += [(l, fs, (235, 225, 230, 255), 28) for l in wrap(d, sub, fs, MAXW)]
    if q:
        rows.append(('', fs, None, 10))
        rows += [(l, fq, (255, 205, 218, 255), 31) for l in wrap(d, '\u201c' + q[0] + '\u201d', fq, MAXW)]
        rows.append(('- ' + q[1], fw, (255, 150, 175, 255), 26))
    tw = max(d.textlength(t, font=f) for t, f, col, lh in rows if t)
    th = sum(lh for *_, lh in rows)
    bx0 = CX - tw / 2 - 26; bx1 = CX + tw / 2 + 26; by0 = 92; by1 = by0 + th + 28
    box(c, bx0, by0, bx1, by1)
    d = ImageDraw.Draw(c.im); y = by0 + 14
    for t, f, col, lh in rows:
        if t: d.text((CX, y), t, font=f, fill=col, anchor='ma')
        y += lh
    # 초상: 가운데 한 줄, 이름은 초상 아래 네모 칸
    ty = 596 if tags else 640
    n = len(people); gap = 40
    avail = ty - 14 - (by1 + 18) - 52
    pw = int(min(130 if n == 1 else 112, avail * 156 / 210)); ph = int(pw * 210 / 156)
    lw = max(pw, 170)
    total = n * lw + (n - 1) * gap; x = CX - total / 2; py = by1 + 18
    for n0, nm, sb in people:
        p = pt(n0).resize((pw, ph), Image.LANCZOS); px = int(x + (lw - pw) / 2)
        c.im.alpha_composite(p, (px, py))
        c.im = Image.alpha_composite(c.im, glow_layer((W, H), lambda dd: dd.rectangle([px, py, px + pw, py + ph], outline=NEON2 + (255,), width=2), 5, 2))
        box(c, x, py + ph + 6, x + lw, py + ph + 52)
        d = ImageDraw.Draw(c.im)
        d.text((x + lw / 2, py + ph + 10), nm, font=font(FB, 19), fill=(255, 255, 255, 255), anchor='ma')
        d.text((x + lw / 2, py + ph + 33), sb, font=font(FR, 13), fill=(235, 220, 228, 255), anchor='ma')
        x += lw + gap
    # 태그: 가운데 한 줄
    if tags:
        ft = font(FBo, 16); d = ImageDraw.Draw(c.im)
        ws = [d.textlength(t, font=ft) + 24 for t in tags]; total = sum(ws) + 14 * (len(ws) - 1); x = CX - total / 2
        for t, w0 in zip(tags, ws):
            box(c, x, ty, x + w0, ty + 34)
            ImageDraw.Draw(c.im).text((x + w0 / 2, ty + 8), t, font=ft, fill=(255, 220, 228, 255), anchor='ma')
            x += w0 + 14
    c.save(fn)

one('01_참전', "HONG'S WAR", 'landing_fleet', '약속은 지킨다', '대만지원법이 국회를 넘었다. 대한민국은 바다를 건넌다.',
    [('TFRKPHN_hong_joon_pyo_war', '홍준표', '대한민국 제20대 대통령')], ['양안전쟁 참전', '의용군과 장병, 이름 없는 사람들'], q=('우리가 튼튼하게 기대고 의지했던 담벼락은 무너졌습니다. 홍준표가 새로운 든든하고 튼튼한 그런 담벼락 대통령이 되도록 하겠습니다.', '홍준표, 2017년 3월 31일 대선 후보 수락 연설'))
one('02_승리의_날', 'VICTORY', 'hong_tribute', '승리의 날', '대만은 살아남았고, 대한민국은 승전국이 됩니다.',
    [('TFRKPHN_hong_joon_pyo_victory', '홍준표', '승전 대통령')], ['진, 충, 보, 국 네 갈래', '모래시계의 칼, 채무 제로, G7의 문턱', '홍준표의 대한민국'], q=('선진국 시대에 걸맞게 체제를 개혁할 만한 사람이, 그런 강한 추진력이 있는 사람이 홍준표밖에 더 있나.', '홍준표, 2021년 8월 인터뷰'))
one('03_최악의_결과', 'DEFEAT', 'imp_crowd', '최악의 결과', '무엇을 골랐든 결과는 같았다. 여론조사 숫자는 한 자리까지 내려갔다.',
    [(HONG_DEF, '홍준표', '패전 대통령')], ['책임회피냐 역공이냐', '흩어진 책임, 두 개의 국정조사'], q=('이번 대선의 패배는 우리가 자초한 결과입니다. 보수는 안일했고 나태했습니다.', '홍준표, 2017년 6월 당 대표 출마 선언'))
one('04_다시_성장이다', 'AFTER HONG', 'oh_conv', '다시 성장이다', '이긴 전쟁의 청구서를 서울과 수도권이 가장 많이 내고 있다.',
    [('TFRKPHN_oh_se_hoon', '오세훈', '서울시장, 소장파의 후보'), ('TFRKPHN_yoo_seong_min', '유승민', '소장파 대표')], ['당내 저울: 소장파', '이준석의 출마, 빈 대표 자리'], q=('진영을 넘어 미래를 위한 합의의 정치를 합시다.', '유승민, 2015년 4월 8일 교섭단체 대표연설'))
one('05_한라에서_백두를_보네', 'AFTER HONG', 'lee_oath', '한라에서 백두를 보네', '시작한 일을 끝내는 사람이 필요하다.',
    [('TFRKPHN_lee_in_je', '이인제', '국무총리, 친홍계의 후보'), ('TFRKPHN_yoon_han_hong', '윤한홍', '친홍계 대표')], ['당내 저울: 친홍계', '대통령의 한마디, 봉투 속 이름'], hsize=50, q=('민심은 바닷물과 같아 평행을 이룰 것.', '이인제, 2017년 2월 방송 토론'))
one('06_백두에서_한라를_걷네', 'PRESIDENT LEE IN-JE', 'north_ready', '백두에서\n한라를 걷네', '가장 늙은 대통령이 가장 먼 길을 간다.',
    [('TFRKPHN_lee_in_je', '이인제', '대한민국 제21대 대통령')], ['북진, 그리고 통일', '대아대전', '대통령의 건강'], q=('13대 국회의원에 도전할 때도 한 점에서 출발했다.', '이인제, 2017년 2월 방송 토론'))
one('07_맞상대', 'PRESIDENT LEE IN-JE', 'hp_7671', '맞상대', '센 쪽은 누르고 약한 쪽은 붙든다.',
    [('KOR_lee_jae_myung_president', '이재명', '더불어민주당 대표'), ('KOR_jeong_chung_rae', '정청래', '참패 뒤 새 대표')], ['억강부약, 초과이윤세', '물러나지 않는 대표, 패장의 사퇴', '다음 이름'], q=('특권과 반칙에 기반한 강자의 욕망을 절제시키고 약자의 삶을 보듬는 억강부약 정치로 모두 함께 잘 사는 대동세상을 향해가야 합니다.', '이재명, 2021년 7월 1일 대선 출마 선언'))
one('08_끝까지_채운_임기', 'PRESIDENT OH SE-HOON', 'oh_inaug', '끝까지 채운 임기', '서울시장 자리를 두 번 내려놓은 사람이 이번에는 끝까지 왔다.',
    [('TFRKPHN_oh_se_hoon_pres', '오세훈', '대한민국 제21대 대통령')], ['따뜻한 보수', '서울시처럼 운영한 나라', '2030 대아대전'], q=('과잉복지는 반드시 증세를 가져오거나 미래세대에게 무거운 빚을 지운다.', '오세훈, 2011년 8월 26일'))
one('09_동대문의_오후', 'PRESIDENT OH SE-HOON', 'oh_walk', '동대문의 오후', '차까지 열다섯 걸음. 오늘은 저희 모두 국민의힘입니다.',
    [('TFRKPHN_oh_se_hoon_imp', '오세훈', '대통령')], ['동정의 날들', '경호구역', '탄핵소추안'], q=('누군가는 반드시 해야 할 일이었다. 후회는 없다.', '오세훈, 2011년 8월 26일 서울시장 이임사'))
one('10_찬성_200표', 'THE FALL', 'imp_gavel', '찬성 200표', '패전 대통령에게 남은 것은 탄핵소추안 가결뿐이었다.',
    [(HONG_DEF, '홍준표', '탄핵소추')], ['여당 안의 탄핵파', '여당 내의 배신'], hsize=60, q=('DJ가 대통령이 됐을 때 새정치국민회의 의석이 79석이었어요. DJ정권 내내 여소야대였는데 정권 운영이 가능했던 건 대통령의 통치력이고 정치력 때문이죠.', '홍준표, 2025년 4월 인터뷰'))
one('11_제21대_대통령_선거', 'THE FALL', 'ph_7030', '제21대 대통령 선거', '두 거대 정당이 함께 무너진 자리.',
    [('TFRKPHN_ahn_cheol_soo', '안철수', '제3지대 연합'), ('KOR_sim_sang_jung', '심상정', '제3지대 연합'), ('TFRKPHN_cho_won_jin_new', '조원진', '우리공화당')], dark=0.5, q=('이제는 34년 묵은 낡은 양당체제의 불판을 갈아야 한다.', '심상정, 2021년 8월 대선 출마 선언'))
one('12_안철수', 'PRESIDENT AHN CHEOL-SOO', 'ph_7028', '제3지대 대통령', '극우만은 안 된다며 맺은 임시 타협.',
    [('TFRKPHN_ahn_cheol_soo', '안철수', '대한민국 제21대 대통령')], ['아리스를 보며', '5-5-2, 동맹 서명', '제3의 길 / 또 하나의 여당 / 원점 / 흡수'], q=('세상을 움직이는 것은 진심이다. 진심의 정치를 하겠다.', '안철수, 2012년 9월 19일 대선 출마 선언'))
one('13_심상정', 'PRESIDENT SIM SANG-JUNG', 'sim_inaug', '갈아엎자\n불평등 세상', '10대 개혁, 시지프스의 바위.',
    [('KOR_sim_sang_jung', '심상정', '대한민국 제21대 대통령')], ['70년 불판 갈기', '주4일제 복지국가', '강남역에 서서'], q=('저 심상정, 오직 국민에게만 빚을 진 사람입니다.', '심상정, 2021년 8월 대선 출마 선언'))
one('14_광화문의_대통령', 'OUR REPUBLIC', 'ph_7031', '광화문의 대통령', '천막에서 청와대로.',
    [('TFRKPHN_cho_won_jin_new', '조원진', '우리공화당 대통령')], ['안보 생중계', '천막에서 벙커로', '다가오는 전쟁'], q=('우리 당은 대통령 후보를 반드시 내겠다.', '조원진, 2020년 7월 우리공화당 대표 수락 연설'))
one('15_여의도의_포성', 'THREE DAYS IN YEOUIDO', 'e21_shell', '여의도의 포성', '해산 명령, 봉쇄, 그리고 국회의사당 위의 포성.',
    [('TFRKPHN_cho_won_jin_new', '조원진', '우리공화당 대통령'), ('TFRKPHN_woo_won_shik', '우원식', '국회의장')], ['국회의장 담화', '돔 아래에서', '본회의장의 마지막 표결'],
    q=('국민의 뜻을 실현하고 국민 삶에 보탬이 되는 국회를 만들겠다.', '우원식, 2024년 6월 5일 국회의장 당선 인사'), dark=0.45)
one('16_후계자', 'OUR REPUBLIC', 'kjt_decl', '후계자', '광장을 물려받은 사람.',
    [('TFRKPHN_kim_jin_tae', '김진태', '시국특별선언')], ['수사 카드', '발포 명령을 내리지 않는다'], q=('사적으로 친한 것과 공적으로 서로 신뢰하는 것은 분명히 다릅니다.', '김진태, 2022년 4월 인터뷰'))
one('17_투표함의_대통령', 'OUR REPUBLIC', 'cho_ev_7519', '투표함의 대통령', '공단의 표, 다리와 공항.',
    [('KOR_kim_moon_soo', '김문수', '대통령')], ['개표 결과를 그대로 발표하게 한다', '인정'], q=('제 한몸이 산산이 부서지더라도, 반드시 승리하겠습니다.', '김문수, 2025년 5월 3일 대선 후보 수락 연설'))

one('18_헌정회복', 'CONSTITUTION RESTORED', 'ph_7051', '헌정 회복을 위한\n임시 지도자', '헌정을 되살릴 때까지만 나라를 맡고, 다음 총선 때 물러나겠다고 약속한 대통령.',
    [('TFRKPHN_woo_won_shik', '우원식', '헌정회복연대')], ['진실 위원회냐 망각의 협약이냐', '여의도 협약, 국민 헌법', '전차에서 내려온 사람 / 너무 이른 봄'],
    q=('국회의장단 선출은 국회에 부여된 헌법적 의무입니다.', '우원식, 2024년 6월 5일 국회의장 당선 인사'))
one('19_세사람의_시대', 'THREE KIMS', Image.open(W0 + 'tools/teaser/samkim_bg.jpg').convert('RGB'), '세 사람의 시대', '신민당, 단일화 협상, 세 사람의 저녁.',
    [('TFRKPHN_kbg', '김부겸', '개혁의 칼'), ('TFRKPHN_kdy', '김동연', '빚을 갚는 나라'), ('TFRKPHN_kms', '김무성', '내각제의 꿈')], ['장기, 체스, 바둑'],
    q=('정치의 주인은 시민이고 정치인은 머슴.', '김부겸, 2026년 3월 30일'))

one('20_국가장', 'PRESIDENT LEE IN-JE', 'ph_7080', '국가장', '연단 위의 현기증, 닫힌 병실, 새벽의 비보.',
    [('TFRKPHN_lee_in_je', '이인제', '대한민국 제21대 대통령'), ('TFRKPHN_chung_jin_suk', '정진석', '대통령 권한대행')], ['대통령의 건강', '일정 비우기, 주치의의 경고'],
    q=('당선 가능성 여부를 따져 행동하는 것은 방법이 아니라고 생각한다.', '이인제, 2017년 2월 방송 토론'), dark=0.38)

# 20 루트 갈림길: 선을 먼저 긋고 칸을 위에 얹는다
c = Card('ROUTE MAP')
c.panel(30, 72, 1140, 573, 'hong_tribute', 0.18)
N = [('st', 600, 92, '홍준표, 대만에 개입하다', '대만지원법, 양안전쟁 참전', 'TFRKPHN_hong_joon_pyo_war', 230),
     ('win', 330, 182, '승전', '승리의 날', None, 130),
     ('lose', 860, 182, '패전', '최악의 결과, 탄핵소추', None, 170),
     ('conv', 330, 268, '2027 경선', '친홍계 대 소장파', None, 160),
     ('lee', 215, 360, '이인제 정부', '북진과 통일, 대아대전', 'TFRKPHN_lee_in_je', 170),
     ('oh', 470, 360, '오세훈 정부', '다시 성장, 2030 대아대전', 'TFRKPHN_oh_se_hoon_pres', 180),
     ('nat', 215, 452, '국가장', '과로 끝에 쓰러지면', None, 150),
     ('e21', 860, 268, '제21대 대통령 선거', '두 거대 정당이 무너진 자리', None, 220),
     ('ahn', 680, 360, '안철수 정부', '제3지대 연합', 'TFRKPHN_ahn_cheol_soo', 140),
     ('sim', 872, 360, '심상정 정부', '10대 개혁', 'KOR_sim_sang_jung', 130),
     ('cho', 1068, 360, '조원진 정부', '우리공화당', 'TFRKPHN_cho_won_jin_new', 140),
     ('kjt', 975, 452, '장기 집권', '김진태, 김문수', None, 140),
     ('woo', 1112, 452, '헌정 회복', '우원식', None, 100),
     ('sk', 1045, 540, '세 사람의 시대', '김부겸, 김동연, 김무성', None, 210)]
NODES = {k: (x, y, 62) for k, x, y, *_ in N}
for a, b in [('st', 'win'), ('st', 'lose'), ('win', 'conv'), ('conv', 'lee'), ('conv', 'oh'), ('lee', 'nat'), ('lose', 'e21'), ('e21', 'ahn'), ('e21', 'sim'), ('e21', 'cho'), ('cho', 'kjt'), ('cho', 'woo'), ('woo', 'sk')]:
    xa, ya, ha = NODES[a]; xb, yb, hb = NODES[b]; y0 = ya + ha; ym = (y0 + yb) / 2
    c.im = Image.alpha_composite(c.im, glow_layer((W, H), lambda dd: dd.line([(xa, y0), (xa, ym), (xb, ym), (xb, yb)], fill=NEON + (255,), width=3), 4, 1))
for k, x, y, title, sub, face, w in N:
    box(c, x - w / 2, y, x + w / 2, y + 62)
    d = ImageDraw.Draw(c.im)
    d.text((x, y + 7), title, font=font(FB, 17), fill=(255, 255, 255, 255), anchor='ma')
    d.text((x, y + 34), sub, font=font(FR, 12), fill=(255, 200, 215, 255), anchor='ma')
    if face:
        p = pt(face).resize((36, 48), Image.LANCZOS); c.im.alpha_composite(p, (int(x - w / 2 - 41), int(y + 7)))
c.save('21_루트_갈림길')
