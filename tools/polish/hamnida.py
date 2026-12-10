# 해라체 -> 합니다체 (2026-12-10 20시 48분 사용자 "합니다 가 어울리는건 바꿔")
# 따옴표 안, §색, [..], $..$ 는 건드리지 않는다. 문장 끝 "~다." "~다?" 와 줄 끝 "~다" 만 바꾼다.
import re
_PROT = re.compile(r'(\\"(?:[^\\]|\\(?!"))*?\\"|§.|\[[^\]]*\]|\$[^$]*\$)')
B = 0xAC00
def _j(c):
    o = ord(c)
    return (o - B) % 28 if B <= o <= 0xD7A3 else -1
def _setj(c, j):
    o = ord(c); return chr(o - (o - B) % 28 + j)
NOUN_DA = ('바다', '사다리', '보다')
def conv_word(w):
    if w.endswith(NOUN_DA) and not w.endswith('보다'): return w
    if w.endswith('니다'): return w
    # 받침 없는 명사 + 다 (이다 줄임): 하나다 -> 하나입니다
    for nn in ('까지', '거리', '장치', '하나', '자리', '이유', '사이', '차례', '처리', '의미', '시대', '정도', '때문', '뿐', '마지막', '문제', '과제', '기회', '조치', '제도', '계기', '부서', '주기', '비리', '수치', '지표'):
        if w[:-1].endswith(nn): return w[:-1] + '입니다'
    # w 는 '다'로 끝나는 어절
    if len(w) < 2 or not w.endswith('다'): return w
    a = w[:-1]; c = a[-1]; j = _j(c)
    if j < 0: return w
    if c == '는' and len(a) >= 2 and _j(a[-2]) > 0:          # 받는다 -> 받습니다
        return a[:-1] + '습니다'
    if c == '는' and len(a) >= 2 and _j(a[-2]) == 0:         # 가는다(드묾) 그대로
        return w
    if j == 0:                                                # 이다/크다 -> 입니다/큽니다
        return a[:-1] + _setj(c, 17) + '니다'
    if j == 4:                                                # 한다/간다/된다 -> 합니다
        return a[:-1] + _setj(c, 17) + '니다'
    if j == 8:                                                # 길다 -> 깁니다
        return a[:-1] + _setj(c, 17) + '니다'
    return a + '습니다'                                       # 했다/있다/없다/많다/않다 -> ~습니다
def conv(t):
    parts = _PROT.split(t)
    for i in range(0, len(parts), 2):
        def f(m):
            w = conv_word(m.group(1))
            if m.group(2) == '?' and w.endswith('니다'): w = w[:-1] + '까'
            return w + m.group(2)
        parts[i] = re.sub(r'(\S*다)([.?!]|(?=\\n)|$)', f, parts[i])
    return ''.join(parts)
