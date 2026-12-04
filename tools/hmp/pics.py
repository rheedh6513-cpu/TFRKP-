# 홍문표 정부 사건 그림 (2026-12-04 사용자가 보낸 홍문표 사진).
# 그림에 이인제가 나오는 사건은 홍문표 판 사건(같은 글과 효과, 그림만 다름)을 따로 두고,
# 부르는 곳마다 홍문표 정부(TFRKPHN_hmp_pres)면 홍문표 판을 부르게 한다.
# 홍문표 전용 사건(7442 전당대회, 7443 당선, 7444 쓰러짐)은 그림만 바꾼다. 다시 돌려도 된다 (# hmp_pic 표시).
import os, re, glob
from PIL import Image, ImageEnhance, ImageDraw, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# hmp_pic'
F = 'TFRKPHN_hmp_pres'
P = R + 'tools/hmp/photos/'
# 이름: (사진, x0, x1, y0 비율, 흑백 정도)
PICS = {
 'conv': ('ea648602-image.jpg', 0.0, 0.78, 0.15, 1.0),
 'win': ('a96e2789-image.jpg', 0.0, 1.0, 0.12, 1.0),
 'tired': ('0fd67361-image.jpg', 0.0, 1.0, 0.16, 0.35),
 'office': ('b5b2b131-image.jpg', 0.0, 1.0, 0.08, 1.0),
 'quiet': ('1fa345ab-image.webp', 0.0, 1.0, 0.05, 1.0),
 'sign': ('79e5817c-image.jpg', 0.0, 1.0, 0.0, 1.0),
 'hong': ('7202e3cf-image.jpg', 0.0, 1.0, 0.0, 1.0),
 'report': ('ea36dcb6-image.jpg', 0.0, 1.0, 0.07, 1.0),
 'market': ('82f5bd4b-image.jpg', 0.0, 1.0, 0.07, 1.0),
 'meeting': ('88bb8512-image.jpg', 0.0, 1.0, 0.03, 1.0),
 'lee': ('78b46007-image.webp', 0.0, 1.0, 0.05, 1.0),
 'assembly': ('b3bb348a-image.webp', 0.0, 1.0, 0.07, 1.0),
 'ge28': ('9090f24a-image.jpg', 0.0, 1.0, 0.05, 1.0),
 'poster': ('36278a9d-image.webp', 0.0, 1.0, 0.12, 1.0),
 'elder': ('e894184b-image.jpg', 0.0, 1.0, 0.1, 1.0),   # 이정현 이야기 계룡의 노인
 'ban': ('e059d0d0-image.jpg', 0.0, 1.0, 0.12, 1.0),   # 돌아온 사무총장 (7458)
 'gyeryong': ('15ea0629-image.jpg', 0.0, 1.0, 0.1, 1.0),   # 빈 지휘소 (7459) 계룡대
}
# 홍문표 판을 둘 사건: 원래 id -> (새 id, 그림)
DUP = {
 547: (7445, 'office'), 556: (7446, 'quiet'), 558: (7447, 'sign'), 561: (7448, 'hong'),
 562: (7450, 'report'), 861: (7451, 'market'), 862: (7452, 'meeting'), 863: (7453, 'lee'), 864: (7454, 'assembly'),
 7008: (7455, 'ge28'), 7009: (7456, 'poster'),
}
OWN = {'7442': 'conv', '7443': 'win', '7444': 'tired'}

def make(name, spec):
    f, x0, x1, y0, sat = spec
    im = Image.open(P + f).convert('RGB'); W, H = im.size
    a, b = int(W * x0), int(W * x1); h = (b - a) // 2; t = min(int(H * y0), H - h)
    im = im.crop((a, t, b, t + h)).resize((500, 250), Image.LANCZOS)
    if sat != 1.0: im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Brightness(im).enhance(0.8)
    im.save(R + f'gfx/event_pictures/TFRKPHN_hmpp_{name}.png')

def rd(p): return open(R + p, encoding='utf-8-sig', newline='').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s)

if __name__ == '__main__':
    for n, s in PICS.items(): make(n, s)
    wr('interface/TFRKPHN_hmp_pics.gfx', 'spriteTypes = {\n' + ''.join(f'\tspriteType = {{ name = "GFX_TFRKPHN_hmpp_{n}" texturefile = "gfx/event_pictures/TFRKPHN_hmpp_{n}.png" }}\n' for n in PICS) + '}\n')
    # 1. 홍문표 판 사건 베끼기
    blocks = {}
    for f in glob.glob(R + 'events/*.txt'):
        if f.endswith('TFRKPHN_hmp_pics_events.txt'): continue
        t = open(f, encoding='utf-8-sig').read().replace('\r\n', '\n')
        for m in re.finditer(r'\n((?:country|news)_event) = \{[^\n]*\n\s*id = tfrkphn\.(\d+)\s*\n(.*?)\n\}', t, re.S):
            if int(m.group(2)) in DUP: blocks[int(m.group(2))] = (m.group(1), m.group(3))
    out = ['# [안내] 홍문표 정부 판 사건 (그림만 다르다). tools/hmp/pics.py 가 만든다.', 'add_namespace = tfrkphn']
    for e, (nid, pic) in DUP.items():
        kind, body = blocks[e]
        body = re.sub(r'\n\tpicture = GFX_\w+', f'\n\tpicture = GFX_TFRKPHN_hmpp_{pic}', body, count=1)
        lines = [l for l in body.split('\n') if not (l.strip().startswith('desc = { trigger = { NOT = { has_country_flag = ' + F))]
        out.append(f'{kind} = {{\t{M} tfrkphn.{e} 의 홍문표 판\n\tid = tfrkphn.{nid}\n' + '\n'.join(lines) + '\n}')
    wr('events/TFRKPHN_hmp_pics_events.txt', '\n'.join(out) + '\n')
    # 2. 부르는 곳: 홍문표 정부면 홍문표 판
    n = 0
    for f in glob.glob(R + 'common/**/*.txt', recursive=True) + glob.glob(R + 'events/*.txt'):
        s = open(f, encoding='utf-8-sig', newline='').read(); s0 = s; bom = open(f, 'rb').read(3) == b'\xef\xbb\xbf'
        for e, (nid, _) in DUP.items():
            def rep(m):
                return (f'if = {{ limit = {{ has_country_flag = {F} }} {m.group(1)} = {{ id = tfrkphn.{nid}{m.group(2)} }} }} '
                        f'else = {{ {m.group(1)} = {{ id = tfrkphn.{e}{m.group(2)} }} }}')
            s = re.sub(r'(?<!else = \{ )\b((?:country|news)_event) = \{ id = tfrkphn\.' + str(e) + r'((?: \w+ = [\w.]+)*) \}', rep, s)
        if s != s0: n += 1; open(f, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s)
    # 3. 홍문표 전용 사건 그림
    for p, a, b in [('events/TFRKPHN_hmp_succ_events.txt', '\tid = tfrkphn.7442\n\ttitle = tfrkphn.7442.t\n\tdesc = tfrkphn.7442.d\n\tpicture = GFX_TFRKPHN_empty_desk', 'GFX_TFRKPHN_hmpp_conv'),
                    ('events/TFRKPHN_hmp_succ_events.txt', '\tid = tfrkphn.7443\n\ttitle = tfrkphn.7443.t\n\tdesc = tfrkphn.7443.d\n\tpicture = GFX_TFRKPHN_hmp_conv', 'GFX_TFRKPHN_hmpp_win'),
                    ('events/TFRKPHN_lij_events.txt', '\tid = tfrkphn.7444\n\ttitle = tfrkphn.7077.t\n\tdesc = tfrkphn.7077.d\n\tpicture = GFX_TFRKPHN_hmp_tired', 'GFX_TFRKPHN_hmpp_tired')]:
        t = rd(p); nl = '\r\n' if '\r\n' in t else '\n'; aa = a.replace('\n', nl)
        if aa in t: wr(p, t.replace(aa, aa.rsplit('GFX_', 1)[0] + b))
    print('ok', len(DUP), 'dups,', n, 'files call-patched')

import subprocess, sys as _sys
def _filter(paths): subprocess.run([_sys.executable, R + 'tools/event_filter.py', '--force'] + [R + p for p in paths], check=True)  # 사용자 이벤트 사진 필터 (그림_규칙)
_filter([f'gfx/event_pictures/TFRKPHN_hmpp_{n}.png' for n in PICS])
