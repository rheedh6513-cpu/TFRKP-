# 청와대와 총리공관 탭 아래 관계 막대 (2026-12-04 사용자 "아래 그래프로 둘 관계 직접적으로 알수있게").
# 관계 0~100 을 5 단위 21장 그림으로 만들고, 탭 설명에서 지금 값에 맞는 한 장을 보여 준다.
# 20 아래(빨간 금)는 총리가 사표를 내는 선, 50(흰 금)은 보너스와 벌점이 갈리는 선.
import os
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
W, H = 330, 26
def col(v):
    # 0 빨강 -> 50 노랑 -> 100 초록
    if v < 50: t = v / 50; return (int(200 + 30 * t), int(50 + 150 * t), 40)
    t = (v - 50) / 50; return (int(230 - 170 * t), int(200 - 10 * t), int(40 + 30 * t))
def bar(v):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=6, fill=(18, 20, 24, 235), outline=(120, 120, 120, 255))
    x0, x1, y0, y1 = 4, W - 5, 4, H - 5
    fx = x0 + (x1 - x0) * v / 100
    # 칸을 5 단위로 나눠 채운다 (값마다 색)
    step = (x1 - x0) / 20
    for i in range(20):
        a = x0 + step * i + 1; b = x0 + step * (i + 1) - 1
        if x0 + step * (i + 1) <= fx + 0.01: d.rectangle((a, y0, b, y1), fill=col(v) + (255,))
        else: d.rectangle((a, y0, b, y1), fill=(45, 48, 54, 255))
    for mark, c in ((20, (230, 60, 50, 255)), (50, (235, 235, 235, 255))):
        mx = x0 + (x1 - x0) * mark / 100
        d.line((mx, 1, mx, H - 2), fill=c, width=2)
    return im
if __name__ == '__main__':
    g = ['spriteTypes = {']
    for v in range(0, 101, 5):
        p = f'gfx/interface/TFRKPHN_pq_bar/TFRKPHN_pq_bar_{v}.png'
        bar(v).save(R + p)
        g.append(f'\tspriteType = {{ name = "GFX_TFRKPHN_pq_bar_{v}" texturefile = "{p}" legacy_lazy_load = no }}')
    open(R + 'interface/TFRKPHN_pq_bar.gfx', 'w', encoding='utf-8', newline='\n').write('# [안내] 청와대와 총리공관 관계 막대. tools/tnoh/pq_bar.py 가 만든다.\n' + '\n'.join(g) + '\n}\n')
    s = '# [안내] 청와대와 총리공관 관계 막대: 지금 관계에 맞는 그림. tools/tnoh/pq_bar.py 가 만든다.\ndefined_text = {\n\tname = TFRKPHN_pq_bar\n'
    for v in range(100, 0, -5):
        s += f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_pq_rel > {v - 2.5} }} }} localization_key = TFRKPHN_pq_bar_{v} }}\n'
    s += '\ttext = { localization_key = TFRKPHN_pq_bar_0 }\n}\n'
    open(R + 'common/scripted_localisation/TFRKPHN_pq_bar_scripted_localisation.txt', 'w', encoding='utf-8', newline='\n').write(s)
    L = ['l_korean:', ' # [안내] 청와대와 총리공관 관계 막대. tools/tnoh/pq_bar.py 가 만든다.']
    for v in range(0, 101, 5): L.append(f' TFRKPHN_pq_bar_{v}:0 "£GFX_TFRKPHN_pq_bar_{v}"')
    open(R + 'localisation/korean/TFRKPHN_pq_bar_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
    print('ok')
