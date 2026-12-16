# [안내] 해라체 문장 끝을 합니다체로 바꾼다 (따옴표 안 대사는 그대로). style_hap/build.py 가 쓴다.
import re
def _jong(c): return (ord(c)-0xAC00)%28 if '가'<=c<='힣' else -1
def _setj(c,j): b=ord(c)-0xAC00; return chr(0xAC00+b-b%28+j)
J_N,J_B,J_L=4,17,8
ADJ_SPECIAL={'아니다':'아닙니다','이다':'입니다'}
def end(word):
    # word: '...다' 로 끝나는 마지막 어절
    w=word[:-1]  # '다' 앞
    if not w: return None
    if word.endswith('아니다'): return word[:-3]+'아닙니다'
    if w.endswith('니'): return None           # 이미 합니다
    if word.endswith('이다') : return word[:-2]+'입니다'
    if w.endswith('는'): return w[:-1]+'습니다'      # 먹는다 → 먹습니다, 않는다 → 않습니다
    c=w[-1]; j=_jong(c)
    if j<0: return None
    if j==J_N and len(w)>=1:
        # 한다 간다 된다 만든다: ㄴ 받침을 ㅂ 으로
        return w[:-1]+_setj(c,J_B)+'니다'
    if w.endswith('시'): return None          # 갑시다, 합시다
    if j==0:
        # 받침 없는 이름씨 + 다 (선거다, 후보다) → 선거입니다. 거다 → 겁니다
        if w=='거': return '겁니다'
        return w+'입니다'
    if j==J_L:
        # 길다 → 깁니다
        return w[:-1]+_setj(c,J_B)+'니다'
    # 받침 있는 줄기: 했다 있다 없다 많다 겠다 같다
    return w+'습니다'
def conv(text):
    # 따옴표 밖에서만 바꾼다
    parts=re.split(r'(\\"[^"]*?\\"|"[^"]*?")',text)
    out=[]
    for i,p in enumerate(parts):
        if i%2==1: out.append(p); continue
        def rep(m):
            r=end(m.group(1))
            return (r if r else m.group(1))+m.group(2)
        p=re.sub(r'([가-힣]+다)([.!?])(?=\s|\\n|$|§|\[)',rep,p)
        out.append(p)
    return ''.join(out)
if __name__=='__main__':
    for t in ['그는 집에 갔다.','회의가 열린다.','숫자는 크다.','사람이 많다.','그것은 계획이다.','이제 끝이 아니다.','그는 말을 하지 않는다.','\\"가자.\\" 그가 말했다.','공장을 만든다.','이길 것이다.','그는 웃었다!']:
        print(t,'→',conv(t))
