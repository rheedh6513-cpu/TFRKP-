# 합니다체 → 해라체 (따옴표 안, §코드, [..], $..$ 는 건드리지 않는다)
import re
B=0xAC00
def dec(c):
    o=ord(c)-B
    if not (0<=o<11172): return None
    return o//588,(o%588)//28,o%28
def com(i,m,f): return chr(B+i*588+m*28+f)
# 받침 번호
F_B=17; F_N=4
# 형용사(ㅂ니다 꼴): 받침 ㅂ 빼고 '다'
ADJ_V={'크','아프','바쁘','기쁘','슬프','나쁘','예쁘','비싸','싸','짜','다르','빠르','느리','흐리','드무','고프','가쁘','이','아니','그러','이러','저러','어떠','시'}
ADJ_L={'기':'길','머':'멀','가느':'가늘','드무':'드물'}  # ㄹ 형용사 (깁니다→길다)
ADJ_S={'있','없','같','많','좋','작','높','낮','넓','좁','깊','얕','적','싫','옳','짧','괜찮','않','어렵','쉽','가깝','무겁','가볍','두껍','덥','춥','뜨겁','차갑','아름답','새롭','어지럽','외롭','즐겁','반갑','부드럽','무섭','두렵','시끄럽','부끄럽','놀랍','고맙','안타깝','아깝','밉','가렵','더럽','까다롭','지루','늦','멀쩡','길','멀','맞','그렇','이렇','저렇','어떻','까맣','하얗','빨갛','파랗','노랗'}
HA_ADJ=set('여전 예민 민감 과감 무관 막연 필요 중요 가능 불가능 분명 충분 확실 부족 조용 유리 불리 비슷 똑같 깨끗 위험 안전 심각 익숙 행복 피곤 당연 마땅 시급 절실 팽팽 치열 미미 뚜렷 확고 단단 유일 유명 무관 무사 정확 복잡 간단 다양 풍부 막대 거대 엄청 상당 적당 적절 정당 부당 공정 투명 불투명 무리 무능 유능 성실 솔직 냉정 차분 침착 신중 불안 불편 편안 평화 평온 한산 썰렁 쓸쓸 고요 잠잠 분주 활발 저조 미흡 불충분 미비 시원 따뜻 궁금 답답 섭섭 서운 당당 떳떳 곤란 난감 막막 급 긴급 동일 유사 상이 대등 우세 열세 비싸 확연 명확 불확실 불분명 선명 희미 강력 막강 유효 무효 합법 불법 위법 적법 정상 비정상 이상 특별 평범 단순 순수 무고 무력 허술 엄격 엄정 철저 꼼꼼 느슨 넉넉 빠듯 가난 부유 건강 튼튼 약 강 편 흔 드물 독특 특이 생소 낯설 친숙 친밀 소중 귀중 귀 진지 심상 원활 순조 활발 미안 죄송 감사 다행 불행 참혹 처참 끔찍 비참 초라 화려 성대 조촐 빈약 허약 연약 나약 유약 완강 완고 고집 확고 명백 자명 분분 무성 요란 소란 혼란 번잡 한가 여유 넉넉 각박 팍팍 빡빡 어색 서먹 애매 모호 미묘 묘 기묘 수상 의아 이상 부진 미진 미약 취약 열악 양호 우수 탁월 출중 뛰어 유창 능숙 서툴 미숙 성숙 원만 온전 완전 불완전 완벽 충실 착실 근면 나태 태만 게으 부지런 무심 무관심 냉담 담담 덤덤 태연 의연 꿋꿋 묵묵 잠잠 조심 신통 대단 굉장 상관 무방 마찬가지 그만 지나 대 한 별 못 만 비 허 엄 무'.split())
def conv_word(w):
    """w: '~니다' 로 끝나는 낱말(앞부분 포함). 바꾼 낱말 또는 None"""
    if w.endswith('습니다'):
        stem=w[:-3]
        if not stem: return None
        last=stem[-1]
        d=dec(last)
        # 과거·미래
        if d and d[2] in (20,21) and last in '았었였했겠됐왔갔섰냈렸졌웠쳤켰텼폈혔줬꿨뒀봤찼났탔샀랐팠댔뤘뀄셨겼녔쳤웠꼈떴썼컸잤놨봤쐈뺐숐했':
            return stem+'다'
        if last in '았었였했겠':
            return stem+'다'
        if d and d[2]==20:  # ㅆ 받침 = 과거
            return stem+'다'
        # 형용사?
        if stem.endswith('않'): return stem+'는다'
        for a in sorted(ADJ_S,key=len,reverse=True):
            if stem.endswith(a): return stem+'다'
        # 동사: 는다
        return stem+'는다'
    if w.endswith('니다'):
        pre=w[:-2]
        if not pre: return None
        last=pre[-1]; d=dec(last)
        if not d or d[2]!=F_B: return None
        base=pre[:-1]; s=com(d[0],d[1],0)
        stem=base+s
        if pre.endswith('입') :  # 입니다 → 이다 (보입니다 같은 동사는 인다)
            for v in ('보','쓰','놓','쌓','모','줄','붙','먹','죽','녹','묶','섞','기울','덮','숙','끓','높','깎','꺾','닦','엮','꼬','파묻','움직'):
                if pre[:-1].endswith(v): return pre[:-1]+'인다'
            b=pre[:-1]
            if b and dec(b[-1]) and dec(b[-1])[2]==0: return b+'다'
            return b+'이다'
        if pre.endswith('아닙'): return pre[:-2]+'아니다'
        # 하다
        if s=='하':
            for a in sorted(HA_ADJ,key=len,reverse=True):
                if base.endswith(a): return stem+'다'
            return base+'한다'
        for k,v in ADJ_L.items():
            if stem==k or (len(k)>1 and stem.endswith(k)): return stem[:-len(k)]+v+'다'
        for a in ADJ_V:
            if stem.endswith(a) and (len(stem)==len(a) or True) and a in ('크','아프','바쁘','기쁘','슬프','나쁘','예쁘','비싸','다르','빠르','느리','흐리','고프','그러','이러','저러','어떠'):
                if stem.endswith(a): return stem+'다'
        if stem.endswith('되') or True:
            return base+com(d[0],d[1],F_N)+'다'
    return None
PROT=re.compile(r'(\\"(?:[^\\]|\\(?!"))*?\\"|§.|\[[^\]]*\]|\$[^$]*\$|\'[^\']*\')')
WORD=re.compile(r'([가-힣]+니다)(?=[.!?,\s\\]|$)')
QW=re.compile(r'([가-힣]+)니까\?')
def conv(text,log=None):
    parts=PROT.split(text)
    out=[]
    for i,p in enumerate(parts):
        if i%2==1: out.append(p); continue
        def rep(m):
            w=m.group(1); r=conv_word(w)
            if r is None: return w
            if log is not None: log.append((w,r))
            return r
        p=WORD.sub(rep,p)
        out.append(p)
    return ''.join(out)
