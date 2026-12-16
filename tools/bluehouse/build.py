# 이 세계에는 용산 대통령실이 없다 (2026-12-16 사용자). 사건 글의 "대통령실"을 "청와대"로 바꾼 덮어쓰기 파일을 만든다.
# 다른 글 빌더(len650, style_hap 등)를 돌린 뒤에는 이것을 마지막에 다시 돌린다.
# 건드리지 않는 것: 사람이 쓴 글(HUMAN), 국회 포격 줄기(SHELL), 인물 약력(이명박 정부 때의 실제 직함 "대통령실 ...비서관").
import glob,re,os
W='/home/claude/work/'
OUT=W+'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_zzzzblue_l_korean.yml'
HUMAN={7115,7118,7163,7259,7119,7312,7313,7337,7338,7339,7360,7371,7374,7394,7218,7440,7582,292,7262,7830}
SHELL={7041,7042,7044,7054,7264,7268,7269,7271,7835,7838,7856,7837,7860,7778,7781}
def load():
    best={}
    for f in glob.glob(W+'localisation/korean/**/*.yml',recursive=True):
        if '_my_' in f or 'TFRKP_HN_l_korean' in f or f==OUT: continue
        b=os.path.basename(f); pr=(1 if '/replace/' in f else 0, len(b)-len(b.lstrip('z')), b)
        for m in re.finditer(r'^ ([A-Za-z0-9_.]+):\d* "(.*)"\s*$',open(f,encoding='utf-8-sig').read(),re.M):
            k=m.group(1)
            if k not in best or pr>best[k][0]: best[k]=(pr,m.group(2))
    return {k:v[1] for k,v in best.items()}
def conv(v):
    def r(m):
        pre=v[max(0,m.start()-12):m.start()]
        if re.search(r'\d년(까지)? ?$|정부 $|시절 $',pre): return m.group(0)   # 실제 옛 직함
        p={'은':'는','이':'가','을':'를','과':'와'}
        g=m.group(1) or ''
        return '청와대'+p.get(g,g)
    return re.sub(r'대통령실([은이을과]?)(?![가-힣])|대통령실()',r,v)
L=load(); out=[]; skip=[]
for k,v in sorted(L.items()):
    if not k.startswith(('tfrkphn','TFRKPHN')) or '대통령실' not in v: continue
    m=re.search(r'(?:tfrkphn\.|_lg_)(\d+)',k); n=int(m.group(1)) if m else None
    if n in HUMAN or n in SHELL: skip.append(k); continue
    nv=conv(v)
    if nv!=v: out.append(' %s:0 "%s"'%(k,nv))
open(OUT,'w',encoding='utf-8',newline='\n').write('﻿l_korean:\n'+'\n'.join(out)+'\n')
print('바꿈',len(out),'건너뜀',len(skip)); print(skip)
