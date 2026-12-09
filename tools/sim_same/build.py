# -*- coding: utf-8 -*-
# [안내] 심상정 루트 중점 「변화의 시간」의 사건 7591 「같은 내일」 (사용자 2026-12-09 13시 30분) [사람이 씀].
# 사건 제목, 본문, 선택지는 사용자가 쓴 글 그대로. 한 글자도 고치지 않는다.
# 중점 이름, 설명, 효과는 tools/sim_br2/build.py 의 t0 에 있다 (역시 사용자 글).
# 여기서 하는 일: 사건, 그림(편의점 사진, 이벤트 필터), 확보 의석 보너스 변수 TFRKPHN_sim_seat_bonus 를 의석 셈에 넣기.
# 다시 돌리는 순서: sim_rf5 → sim_ahn → sim_same (seats_calc 에 # sim_same 줄을 다시 넣는다).
import os, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

T = '같은 내일'
D = '''편의점 알바생인 서완은 시사나 정치 관련해서는 조금도 관심없는, 정치권에서 흔히 "보수화된 세대" 또는 "개인주의적인 청년세대"로 불리는 사람이였다.

언제부터였을까 서완을 포함한 또래 친구들은 정치에 관심을 껏다.
학창시절 교내에 한두명 있는 "운동권"이나 "뉴라이트 극우"를 제외하면 우리나라에 정당이 몇개나 있는지 좌파니 우파니 정치 구도가 어떻게 되니.. 이런건 보통 아이들에겐 딴세상 이야기였다.
정치 이야기를 하면 어른들은 웃고 넘기거나
어른 따라한다며 넘기기 일수였다.

진지하게 뉴스나 토론회를 봐도
그곳에서 나오는 어른 정치인들의 모습은 부끄럽고 수준낮기만 했다.
곤란한 질문에 동문서답 하거나 말을 끊고 끼어들기,각종 범죄 전과와,폭언,남탓 돌리기 등 과연 우리나라 최고 엘리트가 맞나싶은 정도의 수준이였다.

촛불혁명..이라 불리던 때에는 희망을 품어보기도 했었다.
그러나 그후 5년 바뀌나 마나한 변화였다는걸 깨닫기까지는 시간이 얼마 걸리지 않았다.
국민의힘,더불어민주당 누가 되던간에 진정 나의 목소리를 들어줄 사람은 어디에도 없는것 같았다. 생각해보면 그때부터였다.
양당정 누구도 우리의 삶을 대변해주지 않기에, 우리는 그들에게 관심을 껏다.
또다시 다가올 "같은 내일"에 희망을 걸지 않기로 했다.

그런 그도 근래들어 알바시간 짬짬히 신문이나 뉴스를 챙겨보는 습관이 생겼다.

이번에 대통령이 된 심상정이라는 사람은 무언가 정말 바꿔보려는 사람인것 같았다.
그녀의 인생사와 언행을 들여다보면 언제나 약자들의 편이였다.
정의당이 하는 말도 과거 양당과는 다른 이야기였다. 서완은 자신이 또다시 속아넘어갈지도 모른다고 생각하면서도
한번 더 믿어보기로 했다.'''
A = '이번엔 뭔가 다를지도 몰라'

def picture():
    im = Image.open(R + 'tools/sim_same/src_cvs.jpg').convert('RGB')
    w = im.width; h = w // 2; y0 = 38
    im = im.crop((0, y0, w, y0 + h)).resize((500, 250), Image.LANCZOS)
    p = 'gfx/event_pictures/TFRKPHN_sim_same_cvs.png'
    im.save(R + p, optimize=True)
    subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + p], check=True)
    wr('interface/TFRKPHN_sim_same.gfx', '# [안내] tools/sim_same/build.py 가 만든다.\nspriteTypes = {\n'
       f'\tspriteType = {{ name = "GFX_TFRKPHN_sim_same_cvs" texturefile = "{p}" }}\n}}\n')

def event():
    wr('events/TFRKPHN_sim_same_events.txt', '# [안내] 심상정 루트 사건 7591 「같은 내일」 [사람이 씀]. tools/sim_same/build.py 가 만든다.\nadd_namespace = tfrkphn\n'
       'country_event = {\n\tid = tfrkphn.7591\n\ttitle = tfrkphn.7591.t\n\tdesc = tfrkphn.7591.d\n\tpicture = GFX_TFRKPHN_sim_same_cvs\n'
       '\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7591.a\n\t}\n}\n')
    wr('localisation/korean/TFRKPHN_sim_same_l_korean.yml',
       'l_korean:\n # [안내] tools/sim_same/build.py 가 만든다. 사용자가 쓴 글 [사람이 씀], 한 글자도 고치지 않는다.\n'
       f' tfrkphn.7591.t:0 "{esc(T)}"\n tfrkphn.7591.d:0 "{esc(D)}"\n tfrkphn.7591.a:0 "{esc(A)}"\n', bom=True)

MARK = '\t# sim_same'
LINE = '\tif = { limit = { has_variable = TFRKPHN_sim_seat_bonus } add_to_variable = { TFRKPHN_sim_seats = TFRKPHN_sim_seat_bonus } }' + MARK + ' 중점 보너스 의석\n'
def seats():
    p = R + 'common/scripted_effects/TFRKPHN_sim_tabs_scripted_effects.txt'
    s = open(p, encoding='utf-8').read()
    s = ''.join(l for l in s.splitlines(True) if MARK not in l)
    i = s.index('TFRKPHN_sim_seats_calc = {'); j = s.index('\tround_variable = TFRKPHN_sim_seats\n', i)
    s = s[:j] + LINE + s[j:]
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    picture(); event(); seats(); print('ok')
